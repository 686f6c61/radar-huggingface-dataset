# mobilint/EXAONE-4.0-1.2B-Batch16-aries-rb

## Resumen

EXAONE-4.0-1.2B-Batch16-aries-rb es una compilación del modelo EXAONE-4.0-1.2B de LG AI Research realizada por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo nuevo, sino de un artefacto de despliegue que contiene el grafo compilado (`decoder.mxq`) junto con los pesos en safetensors y el runtime necesario para ejecutarlo sobre hardware específico de Mobilint.

El modelo base es un transformer causal de 209,7 millones de parámetros de pesos publicados (etiquetado comercialmente como 1.2B) orientado a generación de texto conversacional en inglés, coreano y español. La compilación fija una longitud máxima de secuencia de 1024 tokens, una caché máxima de 4096 y un tamaño de lote de 16, con cuantización de pesos a 8 bits y activaciones mixtas de 8 y 16 bits según la proyección.

Su relevancia radica en que demuestra el flujo de cuantización y compilación de un modelo abierto de LG AI Research sobre una NPU propietaria, con métricas de retención de precisión publicadas (94,25 % en MMLU frente al modelo en coma flotante). Es un artefacto de interés para equipos que despliegan inferencia en edge o en aceleradores dedicados, no para quienes buscan el modelo en su forma genérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decodificador), compilado para NPU aries-rb |
| Parametros totales | 209.715.200 (según metadatos del Hub); etiquetado como 1.2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia máxima; caché máxima de 4096 |
| Tipos de cuantizacion | Pesos W8 en todas las proyecciones; activaciones 16 bits en ffn.down, ffn.gate, ffn.up y output; 8 bits en head, key, query, value y router |
| Idiomas soportados | Inglés (en), coreano (ko), español (es) |
| Licencia | `exaone-4.0` (identificador `other`), heredada del modelo base |
| Formato de pesos | `model.safetensors` (419 MB) y `decoder.mxq` (1,4 GB, grafo compilado para NPU) |
| Variante de compilación | `w8-b16-s1024-c4k-cut3-global8` |
| Tamaño de lote en runtime | 16 |
| Tamaño del repositorio | 3,4 GB |
| Librería | transformers (con `transformers-mblt==0.8.0`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del EXAONE-4.0-1.2B de LG AI Research: un transformer causal de decodificador con atención completa y proyecciones estándar (query, key, value, output, router, gate, up, down, head). El repositorio no documenta detalles del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la model card del modelo original.

La innovación técnica de este artefacto está en el pipeline de compilación de Mobilint. El grafo se compila con esquema de inferencia `global8`, modos de núcleo mixtos (`core_mode: auto`), tamaño de chunk de prefill de 256 tokens por modo de núcleo y longitudes de caché de prefill de 1024, 2048 y 3072. La cuantización es heterogénea: los pesos se almacenan en 8 bits en todas las proyecciones, mientras que las activaciones usan 16 bits en las capas FFN y en la proyección de salida, y 8 bits en atención y router. El dataset de calibración empleado está publicado en el Hub (`mobilint/EXAONE-4.0-1.2B_CalibrationDataset`).

## Capacidades

- Generación de texto conversacional multi-turno en inglés, coreano y español.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en MMLU).
- Instrucciones conversacionales mediante plantilla de chat (`chat_template.jinja`).
- Ejecución en lote de hasta 16 secuencias simultáneas en la NPU aries-rb.
- Soporte de prefill por chunks (256 tokens) para secuencias de hasta 1024 tokens.
- No se documentan capacidades de visión, audio, tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente conversacional en dispositivo edge: el modelo cabe en una NPU aries-rb con 1024 tokens de contexto y lote 16, adecuado para asistentes locales en inglés, coreano o español sin depender de la nube.
- Clasificación y respuesta a preguntas en lote: el tamaño de lote 16 permite procesar lotes de consultas cortas en una sola pasada, útil para tareas de extracción de información o etiquetado masivo.
- Atención al cliente en coreano y español: el soporte multilingüe (en, ko, es) y la plantilla de chat permiten gestionar diálogos de soporte de hasta 1024 tokens por turno acumulado.
- Prototipado de pipelines de inferencia en NPU: sirve como referencia para validar el flujo `transformers-mblt` y `vllm-mblt` antes de compilar modelos mayores para el mismo acelerador.
- Evaluación de retención de precisión tras cuantización: el repositorio publica métricas NPU frente a coma flotante, útil para equipos que necesitan justificar el impacto de la cuantización W8 en producción.
- Generación de texto en entornos con restricciones de conectividad: al ejecutarse sobre hardware local, permite resúmenes o respuestas generativas sin salida a internet.
- Investigación sobre despliegue de modelos abiertos en aceleradores propietarios: documenta el proceso de calibración, compilación y evaluación reproducible con hashes SHA-256 por fichero.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0,3534 | 0,3749 | 94,25 % |

Solo se ha publicado el resultado de MMLU en el conjunto completo de validación. No hay datos de HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb (no GPU convencional). El repositorio incluye el grafo compilado `decoder.mxq` específico para este acelerador.
- VRAM o memoria equivalente: no disponible de forma explícita; el grafo compilado ocupa 1,4 GB y los pesos safetensors 419 MB, por lo que el consumo de memoria del dispositivo debe rondar varios GB sumando caché y activaciones.
- GPU recomendadas: no aplica; el artefacto está compilado para NPU aries-rb y no se documenta ejecución en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el artefacto no está pensado para GPU.
- Opciones de despliegue: `transformers-mblt==0.8.0` con `transformers` y `vllm-mblt==0.11.0` con `vLLM`, ambos con `trust_remote_code=True`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mobilint/EXAONE-4.0-1.2B-Batch16-aries-rb | 209,7 M (etiquetado 1.2B) | 1024 tokens | exaone-4.0 | Hugging Face, compilado para NPU aries-rb |
| LGAI-EXAONE/EXAONE-4.0-1.2B | 209,7 M (etiquetado 1.2B) | No disponible en esta ficha | exaone-4.0 | Hugging Face, pesos en coma flotante |
| Otros modelos de ~1B en el Hub | No disponible | No disponible | Variable | No disponible |

La única comparación directa documentada es con el modelo base en coma flotante, del que este artefacto retiene el 94,25 % de precisión en MMLU. No se han incluido en la información modelos comparables de terceros.

## Limitaciones y advertencias

- El artefacto está acoplado a la NPU aries-rb; no es portable a GPU ni a CPU sin recompilación.
- La longitud de contexto efectiva es de 1024 tokens, muy inferior a la de modelos contemporáneos; la caché máxima de 4096 no amplía la ventana de secuencia.
- La cuantización W8 reduce la precisión en aproximadamente un 5,75 % en MMLU respecto al modelo en coma flotante; el impacto en otras tareas no está medido.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo es de 209,7 M de parámetros, por lo que la capacidad de razonamiento factual es limitada.
- Sesgos conocidos del modelo base no documentados en este repositorio; deben consultarse en la model card de LGAI-EXAONE/EXAONE-4.0-1.2B.
- La licencia `exaone-4.0` es de tipo `other`; las restricciones de uso comercial deben revisarse en el enlace de licencia del modelo base antes de desplegar en producción.
- El repositorio no otorga derechos adicionales más allá de los del modelo upstream.
- El tamaño de lote fijo de 16 puede desaprovechar recursos en cargas de trabajo de una sola consulta.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/EXAONE-4.0-1.2B-Batch16-aries-rb
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B
- Licencia: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B
- Dataset de calibración: https://huggingface.co/datasets/mobilint/EXAONE-4.0-1.2B_CalibrationDataset/tree/33fbee691ee9eecbac320fd8ca7db6079eca45ca
- Checkpoint de referencia: `LGAI-EXAONE/EXAONE-4.0-1.2B@3abf2810673c7c0778df64a73c2d52eab32d91c4`
