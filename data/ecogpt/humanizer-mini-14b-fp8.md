# ecogpt/humanizer-mini-14b-FP8

## Resumen

EcoGPT Humanizer Mini 14B (FP8 Dynamic) es un modelo de generacion de texto especializado en reescritura ("humanizacion") de textos generados por IA, destilado por Karsten Palmer para EcoGPT a partir de su modelo profesor Humanizer v195b (122.600 millones de parametros) sobre la base de Qwen/Qwen3-14B. El resultado es un modelo denso de 14.768.307.200 parametros en formato FP8 dinamico, pensado para reescribir borradores manteniendo hechos, nombres, cifras, fechas y estructura, pero con un estilo que se aleja de las marcas tipicas de texto generado por IA.

Su relevancia practica radica en que ofrece una fraccion del coste de inferencia del profesor (14B frente a 122,6B) con una fidelidad mecanica superior (71,9% frente a 53,1% en la suite de evaluacion del autor) y una tasa de aprobacion conjunta en el detector interno de 34,4% frente al 48,4% del profesor. Usa una plantilla ChatML directa sin etiquetas think, de modo que produce la reescritura en un unico paso, y se distribuye en variantes FP8, GGUF, MLX-8bit y MLX-4bit para cubrir desde GPUs de consumo hasta Macs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), destilado del profesor humanizer-v195b |
| Parametros totales | 14.768.307.200 (14,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | FP8 dinamico (compressed-tensors); el repositorio familiar incluye GGUF, MLX-8bit y MLX-4bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Mistral AI Research License (MRL-0.1), uso no comercial / solo investigacion |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un transformer denso basado en Qwen/Qwen3-14B (arquitectura Qwen3, licencia Apache 2.0), sobre el que se ha realizado una destilacion one-shot desde EcoGPT Humanizer v195b, un modelo profesor de 122.600 millones de parametros derivado a su vez de mistralai/Mistral-Large-Instruct-2411. La destilacion transfiere la tarea de reescritura estilistica del profesor a un estudiante de 14,8B, lo que reduce el coste de inferencia en aproximadamente un orden de magnitud.

El modelo emplea una plantilla ChatML directa sin etiquetas think, de modo que no genera bloques de razonamiento intermedios y devuelve la reescritura inmediatamente. Los pesos se publican en FP8 dinamico mediante compressed-tensors. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reescritura de textos generados por IA para aproximarlos a un estilo humano, preservando voz, registro y punto de vista.
- Fidelidad mecanica: mantiene estructura de parrafos, listas numeradas o con vinetas, hechos, nombres propios, cifras, fechas, citas directas, URL, marcadores de posicion, encabezados y salvaguardas.
- Control de longitud: la mediana de ratio de longitud es 0,978x respecto al original y la retencion de numeros es 0,936.
- Generacion de texto en un unico paso (single-pass), sin modo de razonamiento ni etiquetas think.
- Plantilla ChatML directa compatible con vLLM, llama.cpp, Ollama, LM Studio y MLX.
- Capacidad multilingue limitada: el modelo esta etiquetado solo para ingles (en), aunque la instruccion recomendada pide mantener el idioma original.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni uso como agente multi-paso.

## Casos de uso

- Reescritura de borradores academicos: el modelo recibe un texto generado por IA (ensayos, prosa academica de estudiantes) y devuelve una version con estilo mas natural manteniendo citas, cifras y estructura, gracias a la instruccion de preservar hechos y numeros verbatim.
- Normalizacion de memorandos y correos internos: en flujos de comunicacion corporativa, se usa para pasar borradores generados por IA a un registro mas humano antes de enviarlos, aprovechando la retencion de encabezados y elementos de lista.
- Explicaciones tecnicas para documentacion: reescribe textos tecnicos generados automaticamente para que suenen menos mecanicos, manteniendo URL, marcadores de posicion y cifras exactas.
- Pipeline de publicacion editorial: integrado via vLLM con prefix caching, permite procesar lotes de borradores en una unica pasada por documento, con una ventana de 4096 tokens adecuada para articulos cortos y medios.
- Prototipado de investigacion sobre deteccion de IA: al ser un modelo abierto con evaluacion contra un detector calibrado (dualdet-v3-9b), sirve como sujeto de estudio para medir evasion de detectores en entornos de investigacion no comercial.
- Despliegue local en estaciones de trabajo: las variantes GGUF y MLX permiten ejecutar la reescritura en GPUs de consumo o Macs de 16-24 GB de memoria unificada, sin depender de APIs externas.
- Evaluacion comparativa de destilacion: como estudiante de 14,8B destilado de un profesor de 122,6B, es un caso de referencia para medir la brecha de calidad en tareas de reescritura estilistica.

## Benchmarks y rendimiento

Evaluacion del autor sobre una suite de 64 borradores generados por IA estrictamente disjuntos (memorandos, ensayos, prosa academica y explicaciones tecnicas), en una sola pasada (K=1), puntuada con ecogpt/dualdet-v3-9b (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no puntuaciones de API en vivo) y comprobaciones automaticas de fidelidad mecanica:

| Modelo | DualDet GZ5 Pass | DualDet PG41 Pass | DualDet Joint Pass | Fidelidad mecanica | Strict (Joint + Mech) | Mediana ratio longitud | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor v195b-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 14B (FP8 Dynamic) | 22/64 (34,4%) | 43/64 (67,2%) | 22/64 (34,4%) | 71,9% | 23,4% | 0,978x | 0,936 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: segun el autor, la familia de 14B esta pensada para ejecutarse en 12-16 GB de VRAM en GPU o 16-24 GB de memoria unificada en Mac. El repositorio FP8 ocupa 17,7 GB en disco; las variantes GGUF y MLX reducen el requisito.
- GPU recomendadas: la model card cita vLLM como opcion de despliegue; no se especifican modelos de GPU concretos. Por tamano, encaja en GPUs de 16 GB o mas (por ejemplo, RTX 4080/4090 con cuantizacion adecuada) y en aceleradores de datacenter (A100, H100) para servicio con vLLM.
- Cabe en GPU de consumo: si, segun el autor, en el rango de 12-16 GB de VRAM con las variantes cuantizadas (FP8, GGUF, MLX-8bit/4bit).
- Opciones de despliegue: vLLM (ejemplo oficial con `--max-model-len 4096 --enable-prefix-caching`), llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer Mini 14B (FP8) | 14,8B denso | 4096 | Reescritura / humanizacion | MRL-0.1 (no comercial) | Hugging Face (FP8, GGUF, MLX) |
| EcoGPT Humanizer Mini 9B | 9B (no disponible detalle) | no disponible | Reescritura / humanizacion | MRL-0.1 (no comercial) | Hugging Face (FP8, GGUF, MLX) |
| EcoGPT Humanizer Mini 27B | 27B (no disponible detalle) | no disponible | Reescritura / humanizacion | MRL-0.1 (no comercial) | Hugging Face (FP8, GGUF, MLX) |
| EcoGPT Humanizer v195b | 122,6B | no disponible | Reescritura / humanizacion (profesor) | MRL-0.1 (no comercial) | Hugging Face (nvfp4) |
| Qwen/Qwen3-14B | 14,8B denso | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Licencia restrictiva: los pesos y sus salidas estan gobernados por la Mistral AI Research License (MRL-0.1), solo para uso no comercial e investigacion. Cualquier uso comercial requiere una licencia comercial separada de Mistral AI.
- Obligacion de atribucion: la seccion 2.3 de la MRL exige acreditar a EcoGPT con enlaces a ecogpt.com y a ecogpt/humanizer-mini-14b-FP8 en cualquier uso, derivado, benchmark o publicacion permitidos.
- Idiomas: el modelo esta etiquetado solo para ingles; su comportamiento en castellano u otros idiomas no esta documentado.
- Contexto limitado: el ejemplo de despliegue usa 4096 tokens, por lo que borradores largos pueden requerir truncado o particionado.
- Riesgo de alucinacion: aunque la instruccion exige preservar hechos y no inventar detalles, el modelo es generativo y puede introducir cambios sutiles; la retencion de numeros es 0,936, no 1,0.
- Evaluacion no independiente: las metricas de deteccion provienen de un detector propio (dualdet-v3-9b) descrito como sustituto calibrado, no de APIs de terceros en vivo; la tasa de aprobacion conjunta es del 34,4%.
- Sin modo de razonamiento: la plantilla no incluye etiquetas think, por lo que no es adecuado para tareas que requieran cadena de pensamiento explicita.
- Modelo muy reciente y sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-14b-FP8
- Profesor Humanizer v195b: https://huggingface.co/ecogpt/humanizer-v195b
- Detector dualdet-v3-9b: https://huggingface.co/ecogpt/dualdet-v3-9b
- Modelo base Qwen/Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Familia Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Familia Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Familia Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Flagship v195b nvfp4: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Perfil del autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio de EcoGPT: https://ecogpt.com/study
- ecogpt.co: https://www.ecogpt.co/
- Contacto de licencias comerciales de Mistral AI: https://mistral.ai/contact/
