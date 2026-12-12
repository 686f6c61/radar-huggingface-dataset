# jarrelscy/MiMo-V2.6-Pro-EXL3

## Resumen

MiMo-V2.6-Pro-EXL3 es un checkpoint de cuantizacion experimental del modelo MiMo-V2.6-Pro-RL, desarrollado originalmente por Xiaomi (organizacion XiaomiMiMo) y cuantizado por el usuario independiente jarrelscy. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 69 capas MoE (la capa 0 es densa), orientado a generacion de texto y razonamiento. Esta version no es un modelo nuevo, sino un artefacto de pesos comprimidos con un esquema propietario EXL3 de tasa mixta por experto, pensado para servir el modelo en hardware Blackwell de gama profesional.

La relevancia de este checkpoint es practica: reduce el modelo a un formato servible en 4 GPU RTX PRO 6000 Blackwell (96 GB cada una) con un throughput medido de aproximadamente 83 tok/s en decodificacion de un solo flujo y 11.8 ms por paso. No obstante, no es un directorio EXL3 estandar: requiere un loader y kernels personalizados publicados en un repositorio de GitHub aparte, y no puede cargarse directamente con exllamav3/TabbyAPI, vLLM ni SGLang.

El checkpoint esta incompleto como producto: la model card lo describe como experimental, el repositorio pesa 425.6 GB, la licencia no esta declarada y las capacidades de vision y audio del modelo base no estan conectadas en este despliegue. Solo se sirve texto, con un contexto por defecto de 32K tokens y una peticion simultanea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (69 capas MoE, capa 0 densa); pesos cuantizados EXL3 de tasa mixta por experto |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens por defecto (`MIMO_LMAX`), configurable |
| Tipos de cuantizacion | EXL3 trellis de tasa mixta a <=2 bits empaquetados por peso en expertos frios; NVFP4 en 1.325 expertos calientes; backbone en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Artefactos binarios propietarios (`selected.bin`, `experts.tar`), backbone en `backbone/`, expertos calientes en `hot/`; decodificables a BF16 con `decode.py` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 69 capas de mezcla de expertos y una capa inicial densa. La cuantizacion preserva la estructura original: el backbone (atencion, router, normas, embeddings, lm_head y MTP) se mantiene en `backbone/`, los 1.325 expertos calientes (5.00075% del total global) conservan sus pesos NVFP4 y su asignacion original, y el resto de expertos se comprime con codigos trellis EXL3 de tasa mixta a un maximo de 2 bits empaquetados por peso. No se elimina ninguna neurona.

El proceso de cuantizacion es secuencial y guiado por validacion. Cada capa completa recorre los 18.006.461 tokens de entrenamiento, y la validacion selecciona el checkpoint retenido, que puede ser anterior al final del recorrido o mantener el ajuste inicial si este es mejor. Las capas 1 a 22 conservan sus pesos previos; a partir de la capa 23 se aplica una reparacion secuencial que ajusta candidatos sobre todos los ejemplos enrutados a cada experto frio y descarta el cambio si la validacion con las mismas entradas no mejora. Las capas posteriores usan entradas propagadas a traves de las capas EXL3 ya aceptadas. La validacion y la auditoria emplean 16.384 tokens reservados en cada caso.

Una innovacion destacable es la optimizacion conjunta de escalas de entrada y salida (joint-PV) sobre la salida combinada de la capa enrutada, manteniendo fijos los codigos trellis. El modelo base incluye decodificacion especulativa MTP, que en este despliegue es experimental y esta desactivada por defecto (`MIMO_SPEC=K`). Los errores L2 relativos registrados en `reports/layer_errors.csv` son metricas de reconstruccion por capa, no de precision, perplejidad o KL del modelo completo.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno a traves de una API compatible con OpenAI (`/v1/completions` y `/v1/chat/completions`).
- Soporte de tool calling / function calling en el servidor de inferencia.
- Exposicion de `reasoning_content` en las respuestas, lo que permite separar el razonamiento interno de la respuesta final.
- Streaming de respuestas.
- Capacidades multilingues: no documentadas en esta ficha.
- Vision y audio: presentes en el modelo base segun la referencia a MTP y a modalidades no conectadas, pero no estan operativas en este despliegue (solo texto).
- Decodificacion especulativa MTP disponible de forma experimental.

## Casos de uso

- Evaluacion de cuantizacion extrema en produccion: investigadores que quieran medir la degradacion real de un MoE de gran tamano comprimido a <=2 bits por peso en expertos frios, usando los informes de error de reconstruccion por capa como referencia.
- Despliegue on-premise con GPU Blackwell profesionales: equipos con 4 RTX PRO 6000 que necesiten servir un modelo de razonamiento grande sin depender de APIs externas, aprovechando los ~83 tok/s medidos.
- Asistentes de codigo con tool calling: el servidor expone function calling y puede integrarse en flujos de edicion y ejecucion de herramientas, siempre que se acepte el limite de una peticion simultanea.
- Razonamiento de un solo flujo con contexto medio: tareas de analisis de documentos de hasta 32K tokens (contratos, informes tecnicos) donde el throughput por usuario es aceptable.
- Reproduccion de investigacion en cuantizacion: el checkpoint publica manifiestos, recibos y hashes SHA-256 por experto, lo que facilita auditar el proceso de compresion capa a capa.
- Prototipado de agentes con razonamiento explicito: el campo `reasoning_content` permite construir pipelines que inspeccionen el razonamiento antes de actuar, util en entornos de validacion internos.
- Pruebas de decodificacion especulativa: activando `MIMO_SPEC=K` se puede evaluar la ganancia de MTP en hardware SM120, aunque sea una funcion experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son de serving:

| Metrica | Valor | Entorno |
|---|---|---|
| Throughput decodificacion (1 flujo) | ~83 tok/s | 4x RTX PRO 6000 Blackwell, TP4 |
| Latencia por paso | 11.8 ms/step | 4x RTX PRO 6000 Blackwell, TP4 |
| VRAM por GPU | ~72 GiB | TP4, 4 GPU |
| Contexto por defecto | 32K tokens | `MIMO_LMAX` |
| Espacio en disco | ~283 GB | Requerido para servir |

## Requisitos de hardware

- VRAM: aproximadamente 72 GiB por GPU en configuracion TP4, es decir, unos 288 GiB totales. No cabe en una sola GPU de consumo.
- GPU recomendadas: 4x NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB, PCIe P2P, sin NVLink). El loader esta compilado para SM120; no se documenta soporte para A100, H100 ni otras arquitecturas.
- GPU de consumo: no es viable. Ni una RTX 4090 (24 GB) ni una RTX 5090 cubren los ~72 GiB por GPU ni el requisito de arquitectura SM120.
- Software: CUDA 12.8, Python 3.12, entorno virtual con `requirements.txt` del repositorio, compilacion JIT de extensiones en el primer arranque.
- Despliegue: servidor propio del repositorio `mimo-v2.6-pro-exl3-sm120` en el puerto 8003, compatible con OpenAI. No funciona con vLLM, SGLang, exllamav3 ni TabbyAPI.
- Almacenamiento: ~283 GB de disco; el repositorio completo ocupa 425.6 GB.
- Latencia y throughput: 11.8 ms/step y ~83 tok/s en decodificacion de un solo flujo con TP4. El servidor atiende una peticion a la vez.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria, y este checkpoint no es directamente comparable con modelos EXL3 estandar porque usa un formato y un loader propietarios.

## Limitaciones y advertencias

- Checkpoint experimental: la propia model card lo etiqueta como experimental y no como un directorio EXL3 listo para usar.
- Incompatibilidad con herramientas estandar: no se puede cargar con exllamav3/TabbyAPI, vLLM ni SGLang; requiere el loader y los kernels del repositorio de GitHub.
- Licencia no declarada: no hay informacion sobre permisos de uso comercial. Debe verificarse la licencia del modelo base XiaomiMiMo/MiMo-V2.6-Pro-RL antes de cualquier uso en produccion.
- Idiomas no documentados: se desconoce el soporte multilingue real de este checkpoint.
- Solo texto: vision y audio no estan conectados, pese a existir en el modelo base.
- Una peticion simultanea: el servidor no ofrece batching concurrente, lo que limita el uso multiusuario.
- Contexto por defecto de 32K: inferior al que podria soportar el modelo base; requiere ajustar `MIMO_LMAX`.
- Decodificacion especulativa MTP experimental y desactivada por defecto.
- Riesgo de alucinacion: no cuantificado. Los errores L2 publicados son de reconstruccion por capa y no permiten estimar la precision del modelo completo.
- Dependencia de hardware especifico: SM120 y CUDA 12.8 limitan el despliegue a Blackwell profesional.
- Repositorio de 425.6 GB y ~283 GB necesarios para servir: coste de almacenamiento y descarga considerable.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jarrelscy/MiMo-V2.6-Pro-EXL3
- Loader y kernels de serving: https://github.com/jarrelscy/mimo-v2.6-pro-exl3-sm120
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Revision del modelo base: `73875d00b30a89ef8cc353a0b60b0e9f9561952d`
