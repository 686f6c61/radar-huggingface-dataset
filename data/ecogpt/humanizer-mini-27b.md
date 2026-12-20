# ecogpt/humanizer-mini-27b

## Resumen

EcoGPT Humanizer Mini 27B es un modelo de generacion de texto especializado en reescritura de textos para que suenen a escritura humana ("humanizer"), desarrollado por Karsten Palmer y EcoGPT. Se trata de un destilado del modelo docente EcoGPT Humanizer v195b (122.6B de parametros) sobre la arquitectura densa Qwen3.5-27B, con el objetivo de ofrecer la misma tarea de reescritura en un modelo mucho mas pequeno y desplegable en hardware de consumo.

El modelo resuelve un problema concreto: tomar un borrador generado por IA y reescribirlo para que conserve hechos, numeros, fechas, citas y estructura, pero con una voz y registro mas naturales, reduciendo la probabilidad de ser detectado como texto generado por IA. Es relevante porque, segun la evaluacion del autor, el estudiante de 27B supera al docente de 122.6B en las metricas de deteccion empleadas, lo que demuestra que la destilacion especifica de tarea puede ser mas efectiva que escalar parametros.

Usa una plantilla ChatML directa sin modo de razonamiento (sin etiquetas think), lo que permite inferencia inmediata en vLLM, llama.cpp, Ollama, LM Studio y MLX. El repo ocupa 54.7 GB en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5 (Qwen/Qwen3.5-27B) |
| Parametros totales | 27B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | bf16 en este repo; el autor publica variantes FP8, GGUF, MLX-8bit y MLX-4bit |
| Idiomas soportados | Ingles (en) |
| Licencia | MRL (Mistral AI Research License 0.1), uso no comercial / solo investigacion |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parametros cuya arquitectura base procede de Qwen/Qwen3.5-27B (Apache 2.0). Sobre esa base se realizo una destilacion de la tarea de humanizacion desde el docente ecogpt/humanizer-v195b (122.6B), que a su vez deriva de mistralai/Mistral-Large-Instruct-2411. El entrenamiento se orienta a una tarea unica: reescritura de un borrador en un solo paso (single-pass, K=1).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la propia destilacion de tarea: el estudiante de 27B obtiene mejores metricas de evasion de deteccion que el docente de 122.6B en el conjunto de evaluacion del autor. El modelo emplea una plantilla ChatML directa sin bloques de razonamiento (etiquetas think), disenada para producir la reescritura de forma inmediata.

## Capacidades

- Reescritura de texto en un solo paso: transforma borradores generados por IA en texto con voz humana, manteniendo registro, punto de vista y estructura de parrafos.
- Preservacion de fidelidad mecanica: conserva hechos, nombres propios, numeros, fechas, citas directas, URL, marcadores de posicion, encabezados y elementos numerados o con vinetas.
- Control de longitud: intenta mantener la longitud cercana al original (ratio mediano de 0.823x en la evaluacion del autor).
- Generacion de texto conversacional en ingles con plantilla ChatML.
- No dispone de modo de razonamiento (thinking), vision, audio ni capacidades multimodales.
- No se documenta soporte de tool calling ni de agentes multi-paso; el modelo esta especializado en una unica tarea de reescritura.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Reescritura de correos y memorandos corporativos: el modelo toma un borrador y lo reescribe manteniendo cifras, fechas y nombres verbatim, util para equipos que redactan con asistencia de IA y necesitan un tono mas natural.
- Edicion de ensayos academicos: estudiantes o editores pueden pasar un texto por el modelo para ajustar la voz sin alterar citas ni datos, gracias a las comprobaciones de retencion de numeros y citas documentadas.
- Generacion de contenido editorial con voz de marca: el prompt recomienda mantener registro y punto de vista, lo que permite adaptar borradores a un estilo concreto sin reescribir manualmente.
- Pipelines de publicacion automatizada: al no usar modo de razonamiento y soportar vLLM con prefix caching, se integra en flujos de procesamiento por lotes de documentos.
- Localizacion de tono en comunicaciones internas: conversacion multi-turno no es el foco, pero el modelo puede procesar cada documento de forma independiente con la plantilla ChatML recomendada.
- Prototipado en hardware de consumo: con variantes GGUF y MLX publicadas por el autor, puede ejecutarse en un Mac de 32 GB o en GPU de 24 GB para pruebas de investigacion sobre deteccion de texto IA.

## Benchmarks y rendimiento

Evaluacion del autor sobre 64 borradores generados por IA estrictamente disjuntos (memorandos, ensayos, prosa academica, explicaciones tecnicas), puntuados con ecogpt/dualdet-v3-9b (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no puntuaciones de API en vivo) mas comprobaciones mecanicas de fidelidad:

| Modelo | DualDet GZ5 Pass | DualDet PG41 Pass | DualDet Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher v195b-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 27B (BF16) | 51/64 (79.7%) | 57/64 (89.1%) | 51/64 (79.7%) | 60.9% | 42.2% | 0.823x | 0.911 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 54 GB de pesos (el repo ocupa 54.7 GB), por lo que requiere al menos 60-64 GB de VRAM para inferencia comoda.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para bf16. El autor indica que la variante 27B "runs on 24 GB VRAM / 32 GB Mac" mediante cuantizacion (FP8, GGUF o MLX).
- Cabe en GPU de consumo solo en variantes cuantizadas: FP8 en GPU de 24 GB (RTX 4090, RTX 3090) y GGUF/MLX en Mac de 32 GB.
- Opciones de despliegue: vLLM (ejemplo oficial con `--max-model-len 4096 --enable-prefix-caching`), llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput: no disponibles. El ejemplo de vLLM con prefix caching sugiere optimizacion para cargas repetitivas de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (evaluacion del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| humanizer-mini-27b (este) | 27B denso | No disponible | Joint 79.7%, Strict 42.2% | MRL (no comercial) | HF, variantes FP8/GGUF/MLX |
| humanizer-v195b (docente) | 122.6B | No disponible | Joint 48.4%, Strict 20.3% | MRL (no comercial) | HF, variante nvfp4 |
| humanizer-mini-14b | 14B | No disponible | No disponible | MRL | HF, FP8/GGUF/MLX |
| humanizer-mini-9b | 9B | No disponible | No disponible | MRL | HF, FP8/GGUF/MLX, 8 GB VRAM |

No se dispone de comparativas con humanizadores de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso exclusivamente no comercial y de investigacion. Cualquier uso comercial requiere licencia separada de Mistral AI.
- Obligacion de atribucion (MRL seccion 2.3): cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Solo ingles: no se documenta soporte para castellano ni otros idiomas.
- Riesgo de alucinacion y deriva: aunque el modelo se evalua en retencion de numeros (0.911) y fidelidad mecanica (60.9%), casi un 40% de las salidas no superan las comprobaciones mecanicas estrictas.
- Reduccion de longitud: el ratio mediano de 0.823x indica tendencia a acortar el texto original, lo que puede omitir matices.
- Evaluacion con sustituto calibrado (dualdet-v3-9b), no con APIs en vivo de GPTZero o Pangram; los porcentajes de evasion pueden no trasladarse a detectores reales.
- Especializacion estrecha: no es un modelo generalista; usarlo fuera de la tarea de reescritura puede dar resultados pobres.
- Recuento de parametros no verificado por la plataforma; no inferir VRAM a partir de el.
- Repo con muy pocas descargas (8) y sin likes: ecosistema de uso muy limitado y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-27b
- Docente v195b: https://huggingface.co/ecogpt/humanizer-v195b
- Docente nvfp4: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Detector dualdet-v3-9b: https://huggingface.co/ecogpt/dualdet-v3-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Familia mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Familia mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Perfil del autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio EcoGPT: https://ecogpt.com/study
- ecogpt.co: https://www.ecogpt.co/
- Contacto comercial Mistral AI: https://mistral.ai/contact/
