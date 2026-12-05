# kyuz0/DeepSeek-V4.1-Flash-1017-vllm-amd-engram-tp2

## Resumen

Este repositorio no contiene un modelo de lenguaje independiente, sino un artefacto complementario para el despliegue del modelo DeepSeek V4.1 Flash1017 en la ruta de tensor-parallel de dos nodos sobre vLLM-AMD. Concretamente, aloja las tablas Engram pre-extraidas que el motor de inferencia necesita para funcionar con el checkpoint nativo oficial, evitando así tener que descargar los 365,71 GB del GGUF de origen y repetir el proceso de extracción.

El modelo subyacente es DeepSeek V4.1 Flash1017, desarrollado por DeepSeek y publicado con licencia MIT. Este repositorio, mantenido por el usuario kyuz0, es una partición de tablas binarias (rank0 y rank1) que se corresponden con una topología concreta de 24 cabezas Engram repartidas entre dos nodos. Los pesos de inferencia reales siguen siendo los safetensors nativos MXFP4/MXFP8 del checkpoint oficial.

Su relevancia es operativa: permite reproducir el despliegue validado en vLLM-AMD sin rehacer la extracción ni adquirir el GGUF intermedio. No debe confundirse con un modelo autónomo; sin el checkpoint oficial de DeepSeek y la receta del motor, estas tablas no son utilizables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de tablas Engram; el modelo base es DeepSeek V4.1 Flash1017) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (las tablas usan FP8-E4M3 con escalas E8M0; el checkpoint base es MXFP4/MXFP8) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | tablas binarias `.bin` (`e4m3_e8m0_32_row264`, 264 bytes por fila) + `engram_manifest.json`; el checkpoint base en safetensors |

## Arquitectura y entrenamiento

Este repositorio no entrena ni modifica ningún modelo. Contiene las salidas sin alterar del extractor estándar `tools/ds41_engram_extract.py` del motor vLLM-AMD (commit `631bf2a37e61f30b8865b9f3ba1ac933370c8e0d`), que genera tablas Engram a partir del GGUF de origen `DeepSeek-V4.1-Flash-1017-Q2.gguf` (365.713.686.528 bytes, SHA256 `5365629079214ff28becbbab7c0900ef9865b79c0f0c64d951924bb362ae5b67`).

La partición está pensada para una topología de dos nodos con 24 cabezas: `rank0` (nodo API/coordinador) aloja las cabezas 0–11 de cada capa y `rank1` (nodo trabajador) las cabezas 12–23. Cada directorio incluye dos tablas (`engram-L1.bin` y `engram-L14.bin`) y el `engram_manifest.json` original. La codificación es FP8-E4M3 nativo con escalas E8M0, sin recuantización ni cambio de precisión. Los tamaños en disco son: rank0 101.378.311.584 bytes, rank1 101.379.720.816 bytes, total combinado 202.758.032.400 bytes. La extracción se validó contra las filas nativas oficiales (504 por capa y rank, 2.016 coincidencias totales) y el modelo cargó correctamente en la cualificación DSpark.

## Capacidades

- No es un modelo autónomo: no genera texto, código ni razonamiento por sí mismo.
- Proporciona las tablas Engram necesarias para que el checkpoint oficial DeepSeek V4.1 Flash1017 arranque en la ruta tensor-parallel de dos nodos de vLLM-AMD.
- Compatible con el extractor estándar del motor y con el lector de tablas extraídas del mismo.
- Requiere el checkpoint nativo MXFP4/MXFP8 del repositorio oficial de DeepSeek; las tablas no sustituyen a los pesos.
- Las capacidades reales (generación, tool calling, agentes, multilingüismo) corresponden al modelo base, no a este artefacto, y no están documentadas en la información disponible.

## Casos de uso

- Despliegue reproducido en clúster de dos nodos: instalar los tres ficheros del directorio elegido en `engram/` dentro del checkpoint nativo preparado y fijar `VLLM_STRIX_DS41_ENGRAM=/models/deepseek/engram/engram_manifest.json`; evita descargar el GGUF de 365,71 GB y repetir la extracción.
- Ahorro de ancho de banda y almacenamiento: frente a los 365,71 GB del GGUF de origen, las tablas combinadas ocupan 202,76 GB en disco, lo que reduce la transferencia necesaria en entornos con cuotas ajustadas.
- Reproducibilidad de despliegues: al conservar el manifest byte a byte y las tablas sin modificar, permite reconstruir exactamente la configuración validada en la cualificación DSpark.
- Partición por rol de nodo: asignar `rank0` al nodo coordinador y `rank1` al trabajador según la topología de 24 cabezas, sin mezclar ranks.
- Auditoría de procedencia: verificar la cadena de custodia (GGUF de origen, mirror, extractor y revisiones fijadas) para cumplir requisitos de trazabilidad en producción.
- Base para variantes de despliegue: servir como referencia para validar extracciones propias antes de migrar a otra revisión del modelo o a otro grado de tensor-parallel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta validaciones de integridad: 504 filas nativas coincidentes por capa y rank (2.016 en total) y 96 coincidencias de filas de destino, además de la carga correcta del modelo en dos nodos y la superación de las cualificaciones baseline y DSpark adaptativa.

## Requisitos de hardware

- Almacenamiento: 202,76 GB combinados para las tablas (101,38 GB por rank), más el checkpoint nativo oficial, cuyo tamaño no se detalla en la información disponible.
- Memoria: los tamaños indicados son de disco, no de memoria residente; el requisito de VRAM depende del checkpoint base y de la configuración del motor, y no está disponible.
- GPU: no se especifican modelos concretos; el despliegue validado es de dos nodos con tensor-parallel, orientado a GPUs AMD mediante vLLM-AMD.
- GPU de consumo: no hay datos que permitan confirmar compatibilidad con GPUs consumer.
- Despliegue: vLLM-AMD (commit `631bf2a37e61f30b8865b9f3ba1ac933370c8e0d`), siguiendo la receta de modelo y serving del repositorio del motor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Contenido | Tamano | Licencia | Uso |
|---|---|---|---|---|
| kyuz0/DeepSeek-V4.1-Flash-1017-vllm-amd-engram-tp2 | Tablas Engram pre-extraidas, partición TP2 | 202,76 GB | MIT | Complemento para vLLM-AMD |
| kyuz0/deepseek-v4.1-flash-gguf | GGUF de origen para extracción | 365,71 GB | MIT | Entrada del extractor |
| hyukudan/deepseek-v4.1-flash-gguf-mirror | Mirror exacto del GGUF | 365,71 GB | MIT | Verificación y respaldo |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | Checkpoint nativo MXFP4/MXFP8 | no disponible | MIT | Pesos de inferencia |

## Limitaciones y advertencias

- No es un modelo independiente: sin el checkpoint oficial de DeepSeek y la receta del motor no es utilizable.
- Partición específica: solo válida para la topología de dos nodos y 24 cabezas probada; no sirve como reemplazo general para otra revisión, grado de tensor-parallel, partición de cabezas o codificación de tablas.
- No mezclar ranks: cada directorio debe usarse completo (dos tablas y manifest) y desde la misma revisión del repositorio.
- El manifest conserva el campo histórico `source=/models/engram-source.gguf`; el lector de tablas extraídas no necesita ese fichero, pero los bytes del manifest no deben modificarse.
- Riesgo de alucinación y sesgos: no aplica al artefacto, pero sí al modelo base, cuyas características no están documentadas en la información disponible.
- Licencia MIT heredada del modelo original; se conserva el aviso original en `LICENSE`, pero no se detallan restricciones adicionales de uso comercial.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de adopción por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kyuz0/DeepSeek-V4.1-Flash-1017-vllm-amd-engram-tp2
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/tree/08c8657f02291e11b6f6b63e0e16014f8e748518
- GGUF de origen: https://huggingface.co/kyuz0/deepseek-v4.1-flash-gguf/tree/20408f699619df7071aa7cda6034e9cef5bf804b
- Mirror del GGUF: https://huggingface.co/hyukudan/deepseek-v4.1-flash-gguf-mirror/tree/311b7b64963b8eaa38ef18800c62e8046fd44faf
- Motor vLLM-AMD: https://github.com/charlie12345/vLLM-AMD/tree/631bf2a37e61f30b8865b9f3ba1ac933370c8e0d
- Extractor: https://github.com/charlie12345/vLLM-AMD/blob/631bf2a37e61f30b8865b9f3ba1ac933370c8e0d/tools/ds41_engram_extract.py
- Receta de serving: https://github.com/charlie12345/vLLM-AMD/blob/631bf2a37e61f30b8865b9f3ba1ac933370c8e0d/README.md
