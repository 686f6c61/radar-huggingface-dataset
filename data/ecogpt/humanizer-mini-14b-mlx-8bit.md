# ecogpt/humanizer-mini-14b-MLX-8bit

## Resumen

EcoHuman Mini 14B (MLX 8-bit) es un modelo de generacion de texto especializado en "humanizar" borradores: reescribe textos con voz, registro y estructura natural de escritura humana preservando hechos, cifras y citas. Lo desarrolla Karsten Palmer para EcoGPT, y se obtiene por destilacion one-shot del modelo profesor EcoHuman-1 (122.6B, derivado de Mistral-Large-Instruct-2411) sobre el modelo base denso Qwen/Qwen3-14B (14.8B parametros, arquitectura Qwen3).

La variante publicada aqui esta cuantizada a 8 bits en formato MLX (safetensors), pensada para ejecucion en Apple Silicon mediante `mlx-lm`. Usa una plantilla ChatML directa sin modo de razonamiento (sin etiquetas think), de modo que devuelve la reescritura de forma inmediata en vLLM, llama.cpp, Ollama, LM Studio y MLX.

Su relevancia radica en que comprime un profesor de 122.6B en un modelo de 14B ejecutable en hardware de consumo, con una fidelidad mecanica superior a la del propio profesor en la evaluacion publicada (75.0% frente a 53.1%) y una tasa de retencion de numeros tambien superior (0.936 frente a 0.889).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 (modelo base Qwen/Qwen3-14B) |
| Parametros totales | 14.8B (segun model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); la familia incluye variantes FP8, GGUF, MLX-4bit y pesos sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | MRL-0.1 (Mistral AI Research License, solo investigacion y uso no comercial) |
| Formato de pesos | MLX safetensors (8-bit) |

## Arquitectura y entrenamiento

El modelo es una destilacion one-shot de EcoHuman-1 (122.6B, derivado de Mistral-Large-Instruct-2411) sobre el backbone denso de Qwen/Qwen3-14B, con 14.8B parametros. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; estos datos figuran como no disponibles.

La innovacion principal es el proceso de destilacion: transferir la capacidad de reescritura de un profesor de 122.6B a un estudiante de 14B manteniendo la fidelidad mecanica de hechos. En la evaluacion publicada, el estudiante obtiene una fidelidad mecanica del 75.0% frente al 53.1% del profesor, y una tasa de retencion de numeros de 0.936 frente a 0.889. El modelo emplea una plantilla ChatML directa sin modo thinking, lo que elimina la sobrecarga de razonamiento y reduce la latencia en reescrituras de un solo paso.

## Capacidades

- Reescritura de texto ("humanizacion") en un solo paso, preservando estructura de parrafos, listas numeradas y con vinetas.
- Retencion de hechos, nombres propios, numeros, fechas, citas directas, URLs, placeholders, cabeceras de memo o seccion y hedge verbs.
- Control de longitud: la model card reporta una ratio de longitud mediana de 0.95x respecto al original.
- Generacion de texto en ingles con voz, registro y punto de vista coherentes con el borrador de entrada.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.
- Modelo monoidioma (ingles); no se declara soporte multilingue.

## Casos de uso

- Reescritura de memorandos y correos internos: el modelo convierte borradores generados por IA en textos con registro humano manteniendo intactos cifras, fechas y nombres, lo que lo hace adecuado para comunicaciones corporativas donde la exactitud de los datos es critica.
- Edicion de ensayos academicos: permite reescribir prosa generada por IA en trabajos de estudiantes preservando citas directas, referencias y estructura de secciones, con una ratio de longitud de 0.95x que evita recortes o expansiones no deseadas.
- Explicaciones tecnicas y documentacion: reescribe textos tecnicos manteniendo URLs, placeholders y cabeceras de seccion, util para equipos que redactan guias o articulos con asistencia de IA y quieren un tono mas natural.
- Preparacion de borradores para publicacion en blogs: el modelo conserva hedge verbs y salvaguardas requeridas, lo que reduce el riesgo de que la reescritura introduzca afirmaciones no presentes en el original.
- Evaluacion y benchmarking de detectores de IA: al ser un humanizador con evaluacion publicada frente a un detector calibrado (ecogpt/dualdet-v3-9b), sirve como referencia para investigadores que prueban robustez de detectores.
- Prototipado local en Apple Silicon: la variante MLX 8-bit permite ejecutar el modelo en Macs de 16-24 GB de memoria unificada sin GPU dedicada, adecuado para desarrolladores que quieren probar el pipeline de humanizacion sin infraestructura en la nube.
- Investigacion sobre destilacion de modelos: el par profesor 122.6B / estudiante 14B con metricas publicadas de fidelidad mecanica y retencion de numeros lo convierte en un caso de estudio para experimentos de compresion.

## Benchmarks y rendimiento

Evaluacion sobre 64 borradores AI held-out, single-pass (K=1), puntuados con ecogpt/dualdet-v3-9b (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no puntuaciones en vivo de APIs de terceros) y comprobaciones automaticas de fidelidad mecanica:

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor EcoHuman-1-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 14B (MLX 8-bit) | 24/64 (37.5%) | 44/64 (68.8%) | 24/64 (37.5%) | 75.0% | 28.1% | 0.95x | 0.936 |

El estudiante 14B mejora al profesor en fidelidad mecanica (75.0% frente a 53.1%), en tasa de retencion de numeros (0.936 frente a 0.889) y en la metrica estricta (28.1% frente a 20.3%), aunque queda por debajo en las tasas de evasion de detectores (EcoSlop GZ5 37.5% frente a 48.4%, PG41 68.8% frente a 81.2%). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la model card indica que la familia 14B "corre en 12-16 GB de VRAM / 16-24 GB de Mac" para las variantes cuantizadas; el repo de esta variante MLX 8-bit ocupa 15.7 GB en disco.
- GPU recomendadas: no se especifican modelos concretos; por el rango de VRAM, cabria en RTX 4090 (24 GB) y en GPUs de 16 GB o mas, aunque esta variante concreta esta pensada para Apple Silicon via MLX.
- Cabe en GPU de consumo: si, en GPUs de 16 GB o mas segun la model card; en Mac con 16-24 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (libreria declarada), y la model card menciona compatibilidad con vLLM, llama.cpp, Ollama y LM Studio para la plantilla ChatML; otras variantes de la familia ofrecen GGUF y FP8.
- Latencia y throughput: no disponible. Parametros de decodificacion recomendados: temperature 0.95, top_p 0.96, min_p 0.020, presence_penalty 0.08, stop tokens `<|im_end|>` y `<|endoftext|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Strict eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 14B MLX 8-bit | 14.8B | no disponible | 28.1% Strict; 75.0% Mech Fidelity | MRL-0.1 (no comercial) | Hugging Face, MLX 8-bit |
| EcoHuman-1-FP8 (profesor) | 122.6B | no disponible | 20.3% Strict; 53.1% Mech Fidelity | MRL-0.1 (no comercial) | Hugging Face, FP8/NVFP4 |
| EcoHuman Mini 9B | 9B (familia) | no disponible | no disponible | MRL-0.1 (no comercial) | Hugging Face, FP8/GGUF/MLX |
| EcoHuman Mini 27B | 27B (familia) | no disponible | no disponible | MRL-0.1 (no comercial) | Hugging Face, FP8/GGUF/MLX |
| Qwen/Qwen3-14B (base) | 14.8B | no disponible | no disponible (no es humanizador) | Apache 2.0 | Hugging Face |

La comparativa con humanizadores de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso exclusivamente no comercial y de investigacion. Cualquier uso comercial requiere licencia separada de Mistral AI. La atribucion a EcoGPT con enlaces a ecogpt.com y al modelo es obligatoria segun MRL 2.3.
- Modelo monoidioma (ingles): no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinacion: aunque la evaluacion reporta retencion de numeros de 0.936 y fidelidad mecanica del 75.0%, un 25% de los casos no supera las comprobaciones mecanicas, por lo que en produccion conviene validar hechos, cifras y citas del texto reescrito.
- Las metricas EcoSlop se obtienen con un detector sustituto calibrado (ecogpt/dualdet-v3-9b), no con APIs en vivo de GPTZero o Pangram; los resultados reales frente a detectores de terceros pueden diferir.
- La longitud de contexto no esta documentada; no se recomienda asumir ventanas largas sin verificacion.
- El modelo esta especializado en reescritura: no es adecuado para generacion abierta, codigo, matematicas, tool calling ni tareas de agente.
- La variante MLX 8-bit esta orientada a Apple Silicon; en GPUs NVIDIA conviene usar las variantes FP8 o GGUF de la misma familia.
- El recuento de parametros de la model card figura como no verificado por la plataforma; el tamano del repo (15.7 GB) corresponde a pesos cuantizados a 8 bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-8bit
- Modelo profesor EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Detector de evaluacion: https://huggingface.co/ecogpt/dualdet-v3-9b
- Familia Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Familia Mini 14B (sin cuantizar): https://huggingface.co/ecogpt/humanizer-mini-14b
- Familia Mini 14B FP8: https://huggingface.co/ecogpt/humanizer-mini-14b-FP8
- Familia Mini 14B GGUF: https://huggingface.co/ecogpt/humanizer-mini-14b-GGUF
- Familia Mini 14B MLX 4-bit: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- Familia Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Flagship EcoHuman-1 NVFP4: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Perfil del autor: https://huggingface.co/karsten-ml
- Sitio de EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Proyecto ecogpt.co: https://www.ecogpt.co/
- Sobre ecogpt.co: https://www.ecogpt.co/about
- Contacto de licencias Mistral AI: https://mistral.ai/contact/
