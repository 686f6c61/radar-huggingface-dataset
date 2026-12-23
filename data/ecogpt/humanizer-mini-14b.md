# ecogpt/humanizer-mini-14b

## Resumen

EcoHuman Mini 14B (BF16) es un modelo de generacion de texto especializado en reescritura para dar voz humana a borradores generados por IA. Lo desarrollan Karsten Palmer (@karsten-ml) y EcoGPT, y se obtiene por destilacion del modelo docente EcoHuman-1 (122.6B) sobre la base Qwen/Qwen3-14B. El modelo resuelve un problema concreto: tomar un texto redactado con estilo de IA y reescribirlo para que suene a escritura humana natural, preservando hechos, cifras, estructura y citas.

Es relevante porque ofrece una alternativa local y de menor coste computacional (14.8B densos en BF16) a modelos mucho mayores para una tarea de postprocesado de texto, con soporte directo en vLLM, llama.cpp, Ollama, LM Studio y MLX mediante una plantilla ChatML sin modo de razonamiento (sin etiquetas think). Su contexto de trabajo recomendado es de 4096 tokens, y esta pensado para un unico paso de reescritura (K=1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (Qwen/Qwen3-14B) |
| Parametros totales | 14.8B (modelo denso, sin parametros activos separados) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (configuracion recomendada en vLLM con `--max-model-len 4096`) |
| Tipos de cuantizacion | BF16 nativo; existen variantes FP8, GGUF, MLX-8bit y MLX-4bit en la familia Mini 14B |
| Idiomas soportados | ingles (en) |
| Licencia | MRL-0.1 (Mistral AI Research License), uso no comercial / solo investigacion |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso heredado de Qwen/Qwen3-14B (Apache 2.0), con 14.8B parametros y sin capas de mezcla de expertos. El modelo se entrena por destilacion de un docente de 122.6B, EcoHuman-1 (ecogpt/humanizer-v195b), que a su vez deriva de mistralai/Mistral-Large-Instruct-2411; de ahi que la licencia resultante sea MRL-0.1. La destilacion busca transferir la capacidad de reescritura humana del docente a un modelo mucho menor, apto para despliegue local.

La plantilla es un ChatML directo sin bloques de razonamiento (no usa etiquetas think), de modo que la reescritura se emite de inmediato en un solo paso. El autor recomienda una instruccion fija de sistema/usuario y unos parametros de muestreo concretos (temperature=0.95, top_p=0.96, min_p=0.020, presence_penalty=0.08, stop tokens `<|im_end|>` y `<|endoftext|>`). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Reescritura de texto para dar estilo de escritura humana (humanizer) en un unico paso.
- Preservacion de hechos, nombres propios, numeros, fechas, citas directas, URL, marcadores de posicion y encabezados de memo o seccion.
- Mantenimiento de la estructura de parrafos y de listas numeradas o con vinetas.
- Control de longitud cercano al original (ratio mediano de longitud 0.95x en la evaluacion del autor).
- Generacion de texto en ingles con registro y punto de vista consistentes.
- No dispone de modo de razonamiento explicito ni de capacidades de vision, audio o tool calling documentadas.

## Casos de uso

- Postprocesado de borradores generados por IA en herramientas de escritura: el modelo reescribe el texto en un solo paso y con plantilla sin razonamiento, adecuado para integrarse en un pipeline de edicion automatica.
- Redaccion de correos y memorandos internos: preserva numeros, fechas y encabezados, lo que permite humanizar comunicaciones corporativas sin alterar datos criticos.
- Revision de prosa academica de estudiantes: reescribe textos tecnicos o ensayos manteniendo citas y terminos, con la salvedad de que solo trabaja en ingles.
- Generacion de contenido editorial y blogs: convierte borradores con estilo de IA en prosa mas natural manteniendo la estructura de secciones.
- Integracion en flujos de CI/CD de contenido: via vLLM o llama.cpp, permite procesar lotes de documentos con la instruccion fija recomendada y parametros de muestreo deterministas.
- Despliegue local en portatiles o estaciones de trabajo: las variantes GGUF y MLX permiten ejecutar la reescritura en equipos con 12-16 GB de VRAM o 16-24 GB de memoria unificada en Mac.

## Benchmarks y rendimiento

Evaluacion del autor sobre un conjunto retenido de 64 documentos redactados por IA (suite AI-Draft, paso unico K=1), puntuada con el modelo ecogpt/dualdet-v3-9b (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no puntuaciones de API en vivo) y con comprobaciones automaticas de fidelidad mecanica:

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher EcoHuman-1-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 14B (BF16) | 24/64 (37.5%) | 44/64 (68.8%) | 24/64 (37.5%) | 75.0% | 28.1% | 0.95x | 0.936 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 29.5 GB de pesos (tamano del repo), por lo que requiere del orden de 30-32 GB de VRAM para cargar en precision completa.
- Variante FP8: reduce el requisito a aproximadamente la mitad, en torno a 15-16 GB de VRAM.
- Variantes GGUF y MLX-4bit: el autor indica que la familia Mini 14B corre en 12-16 GB de VRAM o en Mac con 16-24 GB de memoria unificada.
- GPU recomendadas: A100, H100 o GPUs consumer de gama alta con 24 GB (RTX 3090/4090) para BF16; GPUs de 16 GB para cuantizaciones.
- Opciones de despliegue: vLLM (comando de ejemplo con `--max-model-len 4096 --enable-prefix-caching`), llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Joint Pass / Strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 14B (BF16) | 14.8B denso | 4096 (recomendado) | 37.5% / 28.1% | MRL-0.1 (no comercial) | Hugging Face, variantes FP8/GGUF/MLX |
| EcoHuman-1-FP8 (docente) | 122.6B | no disponible | 48.4% / 20.3% | MRL-0.1 (no comercial) | Hugging Face |
| EcoHuman Mini 9B | no disponible | no disponible | no disponible | MRL-0.1 (no comercial) | Hugging Face, variantes FP8/GGUF/MLX |
| EcoHuman Mini 27B | no disponible | no disponible | no disponible | MRL-0.1 (no comercial) | Hugging Face, variantes FP8/GGUF/MLX |

El Mini 14B obtiene un Joint Pass inferior al docente (37.5% frente a 48.4%) pero una fidelidad mecanica y una retencion de numeros superiores (75.0% frente a 53.1% y 0.936 frente a 0.889), lo que se traduce en un Strict superior (28.1% frente a 20.3%). No se dispone de comparativas con modelos humanizer de terceros.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso no comercial y solo para investigacion; cualquier uso comercial requiere una licencia separada de Mistral AI.
- Obligacion de atribucion (MRL §2.3): todo uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y a ecogpt/humanizer-mini-14b.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Contexto recomendado de 4096 tokens, lo que limita documentos largos en un unico paso.
- Disenado para reescritura en un solo paso (K=1); no se documenta su comportamiento en tareas generativas generales, razonamiento o codigo.
- Riesgo de alucinacion y de omision de contenido: la instruccion recomendada exige no inventar detalles ni omitir puntos, pero la evaluacion muestra una fidelidad mecanica del 75.0%, no del 100%.
- Las puntuaciones de deteccion se obtuvieron con un modelo sustituto calibrado (dualdet-v3-9b), no con APIs de terceros en vivo, por lo que no equivalen a resultados de GPTZero o Pangram reales.
- No se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-14b
- Modelo docente EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Modelo evaluador dualdet-v3-9b: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variante Mini 14B FP8: https://huggingface.co/ecogpt/humanizer-mini-14b-FP8
- Variante Mini 14B GGUF: https://huggingface.co/ecogpt/humanizer-mini-14b-GGUF
- Variante Mini 14B MLX-8bit: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-8bit
- Variante Mini 14B MLX-4bit: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- Familia Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Familia Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Flagship EcoHuman-1-NVFP4: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Perfil del autor: https://huggingface.co/karsten-ml
- Web de EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Contacto de licencias Mistral AI: https://mistral.ai/contact/
