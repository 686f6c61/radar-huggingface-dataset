# FINAL-Bench/Darwin-28B-REASON

## Resumen

Darwin-28B-REASON es un modelo de razonamiento de tipo standalone desarrollado por FINAL-Bench (VIDRAFT), derivado de Darwin-28B-Opus mediante una etapa de destilación de trazas de razonamiento (Reasoning-Trace Distillation, RTD). Se distribuye con pesos completos en BF16, sin adaptadores externos, bajo licencia Apache 2.0, y esta construido sobre una arquitectura Qwen3.5/Qwen3.6 de tipo `Qwen3_5ForConditionalGeneration` con capacidad image-text-to-text. Cuenta con 26.895.998.464 parametros totales (27,6 B nominales) y un repositorio de 55,1 GB.

El modelo forma parte de la familia Darwin de VIDRAFT, una linea de modelos de razonamiento de origen coreano con aproximadamente 20 modelos oficiales y mas de 400 derivados de la comunidad, que la organizacion situa en el puesto #3 global en GPQA entre modelos abiertos. La propuesta de valor es el razonamiento cientifico de nivel graduado: declara un 89,39 % de acierto en GPQA Diamond cuando se combina con Darwin-DELPHI, un motor de consenso en tiempo de inferencia que no esta almacenado en los pesos.

Es relevante ahora porque combina tres piezas poco habituales en modelos abiertos de este tamano: destilacion de cadenas de razonamiento completas sobre un backbone Qwen de generacion reciente, un motor de test-time compute propietario y una licencia permisiva. La contrapartida es que el resultado de referencia solo es reproducible si se dispone del motor DELPHI, cuyo acceso no se documenta como abierto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (generacion Qwen3.6), transformer denso con soporte image-text-to-text |
| Parametros totales | 26.895.998.464 (27,6 B nominales) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el ecosistema de la familia incluye builds GGUF y MLX, sin confirmacion para este modelo) |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia Qwen3.5/Qwen3.6, registrado en la model card como `Qwen3_5ForConditionalGeneration`, con pipeline declarado de text-generation y etiquetas de image-text-to-text, lo que sugiere soporte multimodal de entrada imagen-texto. El modelo es un merge o derivado del backbone Darwin-28B-Opus, descrito por el autor como modelo de razonamiento de generacion Qwen3.6 y posicionado como GPQA #3 (88,89 %) en Hugging Face.

El entrenamiento se articula en dos fases declaradas. Primero, una etapa de Reasoning-Trace Distillation sobre el base Darwin-28B-Opus, que destila cadenas de razonamiento completas dentro del modelo para producir pesos autonomos sin adaptador. Segundo, la aplicacion en inferencia de Darwin-DELPHI, un motor de consenso propietario que actua como capa de test-time compute y que no forma parte de los pesos. La tecnica de plataforma asociada es MRI trust-weighted Evolutionary Merge, documentada en el paper arXiv:2605.14386. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento avanzado con cadenas de pensamiento explicitas (etiquetas think), incluyendo modo de razonamiento extendido.
- Razonamiento cientifico de nivel graduado, con resultados declarados en GPQA Diamond.
- Destilacion de trazas de razonamiento: el modelo incorpora internamente cadenas completas, no solo respuestas finales.
- Soporte multimodal de entrada imagen-texto segun la arquitectura y las etiquetas del modelo.
- Capacidades multilingues declaradas en ingles, chino, coreano, japones y multilingue en general.
- Conversacion multi-turno (pipeline conversational).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo de razonamiento y el motor de consenso en test-time apuntan a ese uso.

## Casos de uso

- Razonamiento cientifico asistido: el modelo esta optimizado para preguntas de nivel posgrado en fisica, quimica y biologia, por lo que encaja en herramientas de apoyo a investigadores que necesitan contrastar hipotesis con cadenas de razonamiento explicitas.
- Verificacion de respuestas tecnicas: gracias a las trazas de razonamiento destiladas, se puede auditar el proceso intermedio y no solo la respuesta final, util en revision de literatura y control de calidad de contenido cientifico.
- Tutoria avanzada en STEM: conversaciones multi-turno con explicaciones paso a paso para estudiantes de grado y posgrado, con capacidad multilingue para entornos en ingles, chino, coreano y japones.
- Evaluacion comparativa de modelos: al declarar GPQA Diamond y formar parte de una familia amplia con leaderboard propio, sirve como referencia en pipelines de evaluacion interna de modelos de razonamiento.
- Analisis de documentos tecnicos con imagenes: la entrada image-text-to-text permite procesar figuras, graficos y tablas junto al texto en informes cientificos.
- Prototipado de asistentes de investigacion: con licencia Apache 2.0 y pesos completos en safetensors, se puede integrar en pipelines de transformers y desplegar en infraestructura propia sin restricciones de uso comercial.
- Generacion de contenido divulgativo especializado: redaccion de explicaciones tecnicas con razonamiento estructurado en varios idiomas.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado | Verificado |
|---|---|---|---|
| GPQA Diamond | Accuracy | 89,39 % | No |

El resultado de 89,39 % corresponde a la ejecucion con Darwin-DELPHI, el motor de consenso en tiempo de inferencia. El modelo base Darwin-28B-Opus declara 88,89 % en el mismo benchmark. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 54 GB solo para pesos (26,9 B parametros a 2 bytes), mas overhead de activaciones y KV cache; en la practica se recomienda 80 GB o mas.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, H200 o configuraciones multi-GPU con tensor parallelism.
- Cuantizacion: no se documentan builds GGUF ni MLX especificos para este modelo en la informacion disponible; la familia Darwin dispone de builds POCKET en GGUF y MLX para otros modelos, no confirmados aqui.
- GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB). Seria necesario cuantizar a 4 bits (aproximadamente 14-15 GB) para intentar encajarlo, pero no hay artefactos publicados que lo garanticen.
- Opciones de despliegue: transformers de forma nativa (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados para este modelo concreto. El modelo es `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Notas |
|---|---|---|---|---|---|
| Darwin-28B-REASON | 26,9 B | no disponible | 89,39 % (con DELPHI) | Apache 2.0 | Este modelo; requiere motor DELPHI para el resultado declarado |
| Darwin-28B-Opus | no disponible | no disponible | 88,89 % | no disponible | Base directo del que deriva este modelo |
| Darwin-36B-Opus | no disponible | no disponible | 88,4 % | no disponible | Version mayor de la familia Darwin |
| Darwin-27B-Opus | no disponible | no disponible | 86,9 % | no disponible | Version de tamano similar |
| Darwin-9B-NEG | no disponible | no disponible | 84,3 % | no disponible | Version compacta de la familia |

No se dispone en la informacion proporcionada de comparaciones con modelos de otras familias (por ejemplo, Qwen base, Llama o DeepSeek) en GPQA Diamond.

## Limitaciones y advertencias

- El resultado de 89,39 % en GPQA Diamond no es reproducible solo con los pesos: depende de Darwin-DELPHI, un motor propietario de inferencia cuyo acceso y condiciones no se detallan.
- Los benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`); no hay evaluacion independiente en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de razonamiento con cadenas largas: las trazas pueden contener pasos plausibles pero incorrectos que conduzcan a una respuesta erronea.
- Sesgos conocidos: no documentados en la informacion disponible; la cobertura linguistica declarada (en, zh, ko, ja) sugiere un sesgo hacia esos idiomas y un rendimiento inferior en castellano.
- Longitud de contexto no especificada: no se puede garantizar el comportamiento en documentos largos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar si el motor DELPHI asociado tiene condiciones separadas.
- El modelo tiene un volumen de descargas bajo (243) y una fecha de creacion reciente (mayo de 2026), por lo que la validacion por parte de la comunidad es limitada.
- No se documentan cuantizaciones oficiales, lo que complica el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-28B-REASON
- Modelo base Darwin-28B-Opus: https://huggingface.co/FINAL-Bench/Darwin-28B-Opus
- Darwin-36B-Opus: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- Darwin-27B-Opus: https://huggingface.co/FINAL-Bench/Darwin-27B-Opus
- Darwin-9B-NEG: https://huggingface.co/FINAL-Bench/Darwin-9B-NEG
- Coleccion de la familia Darwin: https://huggingface.co/collections/FINAL-Bench/darwin-family
- Leaderboard FINAL Bench: https://huggingface.co/spaces/FINAL-Bench/Leaderboard
- Paper de plataforma (MRI trust-weighted Evolutionary Merge): https://huggingface.co/papers/2605.14386
- POCKET Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- POCKET 35B GGUF: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET KR MLX (iPhone): https://huggingface.co/FINAL-Bench/POCKET-KR-MLX
- POCKET EN GGUF: https://huggingface.co/FINAL-Bench/POCKET-EN-GGUF
- Demo CPU en vivo: https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Coleccion POCKET: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
