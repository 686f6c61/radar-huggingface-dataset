# mlboydaisuke/gemma-4-E4B-it-int4-sym-cw-ov

## Resumen

gemma-4-E4B-it-int4-sym-cw-ov es una conversión a OpenVINO IR del modelo multimodal google/gemma-4-E4B-it, publicada por el usuario mlboydaisuke. El objetivo no es entrenar un modelo nuevo, sino ofrecer una versión cuantizada a int4 simétrico (channel-wise, ratio 1.0) que cumpla los requisitos del flujo oficial de OpenVINO GenAI para ejecutar modelos de lenguaje sobre la NPU integrada en los procesadores Intel Core Ultra. El resultado es un artefacto de 6,4 GB pensado para inferencia local en portátiles con acelerador neuronal Intel, no para servidores GPU.

La relevancia de esta ficha es práctica: demuestra que un modelo de la familia Gemma 4 con capacidades de imagen y texto puede ejecutarse en hardware de consumo sin GPU dedicada, con un rendimiento medido de aproximadamente 13 tokens/s en decodificación y un primer token en torno a 1,26 s sobre una NPU de un Core Ultra 9 386H. Es, por tanto, un ejemplo de despliegue en el borde (edge) más que un modelo de propósito general para producción en la nube.

La información disponible sobre el modelo base (arquitectura, número de parámetros, contexto, idiomas) es limitada en la model card; los datos que se ofrecen a continuación proceden de la propia tarjeta del exportador y de las especificaciones del flujo de exportación. Cualquier parámetro no confirmado se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base google/gemma-4-E4B-it; detalles internos no disponibles |
| Parametros totales | no disponible (el nombre "E4B" sugiere una variante de eficiencia, pero no se confirma en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 simétrico, channel-wise (group-size -1), ratio 1.0; backup_mode int8_asym; exportado con `--sym --weight-format int4 --ratio 1.0 --group-size -1` |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO IR (.xml + .bin), librería openvino-genai 2026.4.1 |

## Arquitectura y entrenamiento

El artefacto es una cuantización del modelo google/gemma-4-E4B-it en la revisión `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`. La conversión se realizó con optimum-cli (optimum-intel 2.2.0, optimum 2.3.0, nncf 3.4.0, openvino 2026.4.1, transformers 5.5.4, torch 2.14.0), verificando previamente cada fichero del modelo base contra su sha256 en el Hub. El pipeline declarado es image-text-to-text, lo que confirma que el modelo base es multimodal, aunque las mediciones publicadas solo cubren la ruta de texto.

La decisión técnica más relevante es la elección de cuantización. La guía de OpenVINO GenAI para NPU exige `--sym`, formato int4 o nf4, group-size -1 o 128 y ratio 1.0. El export existente `OpenVINO/gemma-4-E4B-it-int4-ov` usa int4_asym con group-size 64 y AWQ, por lo que no cumple esos requisitos. El autor probó primero group-size 128 y el proceso terminó con código de salida 0xC0000005 (violación de acceso) en el driver 32.0.100.4841, de modo que la versión publicada es la channel-wise (group-size -1). Los metadatos rt_info del IR confirman: mode int4_sym, group_size -1, ratio 1.0, awq False, scale_estimation False, backup_mode int8_asym. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat propia del modelo.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la ruta de imagen no fue validada en NPU según la model card.
- Respuestas en formato de chat con un solo turno de usuario en las pruebas publicadas.
- Modo "thinking" desactivable: la comparación de respuestas con el modelo original se hizo con thinking off.
- Capacidades multilingües: no confirmadas en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Asistente local en portátil con NPU Intel: el modelo se ejecuta con openvino-genai sobre la NPU de un Core Ultra, sin GPU dedicada, con un consumo de memoria de trabajo de unos 7.037 MiB y 13,3 tokens/s en decodificación en caliente. Adecuado para asistentes de escritorio que priorizan privacidad y bajo consumo.
- Procesamiento de documentos con imagen en el borde: al ser un modelo image-text-to-text, puede emplearse para extraer información de capturas o formularios escaneados en local; conviene validar primero la ruta de imagen, no medida en NPU.
- Chat de soporte offline en aplicaciones de escritorio: la ventana de contexto no está documentada, pero el modelo puede gestionar conversaciones cortas con la plantilla de chat incluida y caché de NPU persistente para reducir el tiempo de carga a 5,3-14,2 s tras el primer arranque.
- Prototipado de pipelines multimodales en Windows: el export se integra con `VLMPipeline` de openvino-genai y permite iterar rápidamente en un equipo de desarrollo con Core Ultra antes de pasar a hardware mayor.
- Evaluación de cuantizaciones int4 para NPU: sirve como referencia reproducible para comparar acuerdos de respuesta frente al modelo bf16 original (19 de 20 coincidencias en la primera línea, con umbral de aprobado en 18).
- Despliegue en entornos con restricciones de conectividad: al ejecutarse completamente en local, encaja en escenarios de campo, kioscos o aulas donde no se permite enviar datos a la nube.
- Generación de texto de baja latencia en segundo plano: con 1.264 ms hasta el primer token en frío, es viable para tareas interactivas ligeras que no requieran respuestas instantáneas.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base. Los datos publicados son mediciones de inferencia en un portátil concreto:

| Metrica | Valor |
|---|---|
| Equipo | Intel Core Ultra 9 386H, NPU driver 32.0.100.5540, Windows 11 Home build 26200.9711, 31,5 GB RAM, modo Balanced |
| Decodificacion en frio | 13,2 tokens/s (mediana de 2 ejecuciones, dispersión 0,5 %) |
| Decodificacion en caliente | 13,3 tokens/s |
| Prefill en frio | 15,8 tokens/s, 1.264 ms hasta el primer token |
| Memoria de trabajo pico | 7.037 MiB (proceso) |
| Carga | 14,2 s en la primera ejecución; 5,5 s y 5,3 s en las siguientes (misma CACHE_DIR) |
| Primera carga con caché vacía | 89,0 s |
| Verificación de salida | 6/6 PASS (comprobación de texto de edge-llm-bench); 128 tokens nuevos por respuesta |
| Acuerdo con el modelo original | 19 de 20 preguntas cortas con la primera línea coincidente (thinking off), umbral 18 |

Estas cifras corresponden a una única sesión de medición con tres ejecuciones, descartando la primera según la regla de windows-llm-zoo. No hay datos de throughput en lote ni de la ruta de imagen.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta sobre la NPU integrada, con un working set medido de 7.037 MiB en el proceso.
- RAM del sistema: el equipo de referencia tenía 31,5 GB; no se especifica un mínimo.
- GPU recomendadas: no disponibles para esta conversión; está orientada a NPU Intel Core Ultra.
- ¿Cabe en GPU de consumo? No evaluado en la información disponible; el artefacto es específico de OpenVINO para NPU.
- Opciones de despliegue: openvino-genai 2026.4.1 con `VLMPipeline(<carpeta>, "NPU", CACHE_DIR=<dir>)`; requiere driver de NPU Intel y Python 3.12 en el entorno de referencia.
- Latencia y throughput: 13,2-13,3 tokens/s en decodificación, 15,8 tokens/s en prefill, 1.264 ms al primer token en frío, carga de 5,3-14,2 s con caché poblada y 89,0 s con caché vacía.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlboydaisuke/gemma-4-E4B-it-int4-sym-cw-ov | no disponible | no disponible | int4 simétrico channel-wise | apache-2.0 | Hugging Face, OpenVINO IR para NPU |
| OpenVINO/gemma-4-E4B-it-int4-ov | no disponible | no disponible | int4_asym, group-size 64, AWQ | no disponible | Hugging Face, OpenVINO IR |
| google/gemma-4-E4B-it | no disponible | no disponible | bf16 | no disponible en la información | Hugging Face, transformers |

La comparación se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks ni de parámetros para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La ruta de imagen no fue ejecutada en NPU según la model card; las capacidades multimodales del pipeline no están validadas en este artefacto.
- El export con group-size 128 falló con violación de acceso (0xC0000005) en el driver 32.0.100.4841, por lo que la versión publicada usa group-size -1; la reproducibilidad depende de la versión del driver y de openvino-genai.
- El acuerdo de respuestas con el modelo original mide coincidencia, no corrección: 19 de 20 no garantiza exactitud factual.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación publicada de sesgos.
- Idiomas soportados no documentados; el uso en castellano no está verificado.
- Licencia apache-2.0 declarada en el artefacto, pero la licencia del modelo base google/gemma-4-E4B-it no se detalla en la información disponible; conviene verificar las condiciones del modelo original antes de uso comercial.
- Los datos de rendimiento proceden de un único portátil y una única sesión de medición; no deben extrapolarse a otros equipos.
- El primer arranque con caché vacía tarda 89,0 s, lo que afecta a despliegues con arranques frecuentes sin caché persistente.
- No hay soporte documentado de tool calling ni de razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/gemma-4-E4B-it-int4-sym-cw-ov
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Guía de OpenVINO GenAI para NPU: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- Export alternativo: https://huggingface.co/OpenVINO/gemma-4-E4B-it-int4-ov
- Registros de medición: https://huggingface.co/mlboydaisuke/gemma-4-E4B-it-int4-sym-cw-ov/tree/main/records/2026-11-11
- Script de ejecución: https://github.com/john-rocky/windows-llm-zoo/blob/894114e9bdc9346ce66927d667a6743a12df190c/pc/run_ovgenai.py
- Registro del fallo con group-size 128: https://github.com/john-rocky/windows-llm-zoo/tree/894114e9bdc9346ce66927d667a6743a12df190c/raw/walk-npuexp3/gemma-4-E4B-it/openvino-genai_npu_npu-sym-g128/
- edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- windows-model-zoo: https://github.com/john-rocky/windows-model-zoo
