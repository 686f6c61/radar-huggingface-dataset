# listeningpost/gemma-4-31B-it-LookAtMyQuant

## Resumen

Gemma-4-31B-it-LookAtMyQuant es una versión cuantizada del modelo multimodal google/gemma-4-31B-it, publicada por el usuario listeningpost bajo el marco de compresión LookAtMyQuant. Se trata de un checkpoint de 14,80 GB en disco que reduce 4,23 veces el tamaño del original en BF16 (62,55 GB), manteniendo la torre de visión en BF16 sin tocar y comprimiendo los pesos de texto a 3,55 bits efectivos por peso. El objetivo es hacer viable el despliegue de un modelo de 31B parámetros con visión en hardware de consumo de gama alta, sin renunciar a la fidelidad multimodal.

El modelo hereda la arquitectura de Gemma 4: 60 capas densas, dimensión oculta de 5376, dimensión intermedia de 21504, 50 capas de atención deslizante y 10 de atención completa, con embeddings atados de 262.144 tokens. La cuantización emplea rotaciones de Hadamard Kronecker Sylvester x Paley-84, un trellis EMA de 4096 estados resuelto con Viterbi en Triton y adaptadores LoRA de rango 4 por SVD para recuperar el error residual.

Su relevancia radica en que demuestra que es posible preservar la visión bit a bit (diferencia máxima absoluta de 0,000000 en el codificador visual y el proyector) mientras se comprime el texto con una pérdida de perplejidad de solo +1,64 % en held-out. La contrapartida es que requiere un runtime propio incluido en el repositorio, ya que transformers estándar, vLLM y llama.cpp no pueden cargarlo directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4), 60 capas, atencion deslizante + completa |
| Parametros totales | 30,70B de texto + 356 tensores de vision/proyector en BF16 (31B nominales) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (embeddings de 262.144 tokens) |
| Tipos de cuantizacion | Formato propietario `gemma4-packed-1` a 3,55 bits efectivos por peso (lm4, lm5, lm6, rtr3, rtr4) + torre de vision en BF16 |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | Formato packed propietario LookAtMyQuant (no safetensors estandar, no GGUF); vision.safetensors en BF16 |
| Tamano en disco | 14,80 GB (13,615 GB texto empaquetado + 1,152 GB vision BF16) |
| VRAM pico medida | 18,37 GB multimodal / 15,96 GB solo texto |
| Runtime | `runtime_cuda/` propio en PyTorch/Triton, CLI `run.py` incluida |
| Requisitos | Python 3.10+, PyTorch con CUDA o ROCm + Triton, transformers >= 5.5.0 |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-31B-it es un transformer denso de 60 capas con dimensión oculta H=5376 (descomponible como 64x84) y dimensión intermedia I=21504 (256x84). Emplea 50 capas de atención deslizante y 10 de atención completa con `attention_k_eq_v=True` y RoPE proporcional, además de embeddings atados de 262.144 tokens. La torre de visión y el proyector multimodal se conservan íntegramente en BF16, con buffers RoPE de visión en FP32 y el enmascaramiento bidireccional de ventana deslizante junto con atención causal completa que usa Gemma 4.

La innovación de esta ficha no está en el entrenamiento (no se ha reentrenado el modelo; se parte del checkpoint oficial de Google) sino en la compresión. Las dimensiones no potencia de dos se rotan con transformadas de Hadamard Kronecker Sylvester x Paley-84 antes de cuantizar. Las matrices trellis (o_proj con rtr4, gate/up/down del MLP con rtr3) se resuelven con un codificador Viterbi Triton fusionado de 4096 estados sobre codebooks gaussianos convergidos por EMA, y se complementan con adaptadores LoRA de rango 4 por SVD en 410 capas lineales. El resultado es un peso efectivo de 3,548 bits que mantiene una precisión macro del 82,08 % frente al 81,67 % del BF16 en seis benchmarks.

## Capacidades

- Generación de texto en inglés con calidad cercana al BF16 original (+1,64 % de perplejidad en held-out).
- Razonamiento multimodal: procesa imágenes junto con texto (pipeline image-text-to-text).
- Comprensión de imágenes con fidelidad bit a bit respecto al modelo original (diferencia máxima absoluta de 0,000000 en el codificador visual).
- Lectura de texto en imágenes (OCR) y descripción de escenas, según los ejemplos de la model card.
- Modo thinking activable o desactivable mediante el parámetro `enable_thinking` del procesador.
- Conversación multi-turno interactiva mediante `run.py --chat`, con soporte para adjuntar imágenes en mitad de la conversación con el comando `/image`.
- Generación en streaming por tokens a través de la función `stream_gemma4_cuda`.
- Operaciones aritméticas básicas (el ejemplo de la model card incluye una multiplicación).
- No se documenta soporte explícito de tool calling, function calling ni uso como agente multi-paso en la información disponible.

## Casos de uso

- Asistencia multimodal en local para desarrolladores: un equipo con una GPU de 24 GB puede ejecutar un modelo de 31B con visión sin depender de APIs externas, usando el runtime incluido y el modo `--no-vision` cuando no se necesiten imágenes.
- Procesamiento de documentos escaneados: extracción de texto y descripción de contenido visual en pipelines de digitalización, aprovechando la torre de visión intacta en BF16 y la ventana de contexto amplia del modelo base.
- Prototipado de aplicaciones image-text-to-text: el CLI `run.py` permite validar prompts multimodales con estadísticas de velocidad y VRAM antes de integrar la API de Python en una aplicación mayor.
- Investigación en cuantización: el checkpoint sirve como referencia reproducible para estudiar el impacto de rotaciones de Hadamard, trellis Viterbi y LoRA de rango 4 en la calidad de modelos multimodales, con benchmarks apples-to-apples frente al BF16.
- Despliegue en estaciones de trabajo con memoria unificada: la model card cita un host AMD Ryzen AI Max+ 395 con 96 GiB y ROCm 7.2, un escenario típico de mini-PC o portátil de gama alta donde el modelo cabe holgadamente.
- Chat interactivo con imágenes en entornos sin conectividad: al ejecutarse íntegramente en local con pesos descargados, es adecuado para escenarios con requisitos de privacidad o redes aisladas.
- Evaluación comparativa de runtimes: útil para medir latencia y throughput de un runtime Triton propio frente a alternativas estándar en el mismo hardware.

## Benchmarks y rendimiento

La model card reporta una comparación apples-to-apples frente al BF16 original en el mismo host (AMD Ryzen AI Max+ 395 / Radeon 8060S, 96 GiB, ROCm 7.2), con temperatura 0, token BOS explícito y thinking desactivado. Solo se ofrecen agregados; no se detallan resultados por benchmark individual.

| Metrica | LookAtMyQuant 3,55 bpw | BF16 original |
|---|---|---|
| Perplejidad en held-out | 82,08 % (precision macro, 6 benchmarks) | 81,67 % |
| Precision macro (6 benchmarks) | 82,08 % | 81,67 % |
| Diferencia maxima absoluta en vision | 0,000000 | referencia |
| VRAM pico multimodal | 18,37 GB | 63,85 GB |
| VRAM pico solo texto | 15,96 GB | 58,77 GB |
| Tamano en disco | 14,80 GB | 62,55 GB |

No se han publicado resultados desglosados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM pico medida: 18,37 GB con visión cargada; 15,96 GB en modo solo texto (`--no-vision`).
- Recomendación del autor: 24 GB o más de VRAM o memoria unificada para tener margen de KV-cache; mínimo 20 GB para visión con contexto corto y 18 GB para solo texto.
- GPU consumer compatibles: RTX 3090, RTX 4090, RTX 5090 (24 GB o más), así como equipos con memoria unificada de 32 GB o superior.
- GPU profesionales: A100, H100 y similares funcionan sobradamente, aunque el modelo está pensado para hardware más modesto.
- Aceleración: PyTorch con CUDA o ROCm y Triton; se contempla un fallback en CPU (rendimiento no especificado).
- Opciones de despliegue: únicamente el runtime propio `runtime_cuda/` incluido en el repositorio y la CLI `run.py`. No es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; el CLI `--stats` permite medirlas en el host del usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / runtime | Tamano en disco |
|---|---|---|---|---|---|---|
| gemma-4-31B-it-LookAtMyQuant | 31B (30,70B texto) | No disponible | Si (BF16 intacta) | Apache 2.0 | Packed propietario + runtime Triton | 14,80 GB |
| google/gemma-4-31B-it (BF16) | 31B | No disponible | Si | Licencia Gemma 4 | Safetensors, transformers/vLLM | 62,55 GB |
| Cuantizaciones GGUF tipicas de 31B (Q4_K_M) | ~31B | Segun modelo base | Depende del soporte del runtime | Segun modelo base | GGUF, llama.cpp/Ollama | ~18-20 GB (estimado, no verificado) |

La ventaja principal frente al BF16 es el tamano y la VRAM; frente a GGUF, la preservacion exacta de la torre de visión y la recuperacion de error mediante trellis y LoRA, a costa de perder compatibilidad con el ecosistema estandar de inferencia.

## Limitaciones y advertencias

- No es cargable con `transformers.AutoModelForCausalLM`, vLLM, llama.cpp, Ollama ni TGI; requiere el runtime propio del repositorio, lo que limita la integracion en infraestructuras existentes.
- El formato `gemma4-packed-1` es propietario y especifico de este autor; no hay garantia de soporte a largo plazo ni de mantenimiento del runtime.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validación comunitaria independiente de los resultados reportados.
- Riesgo de alucinación inherente a los modelos de lenguaje de 31B, sin datos específicos de mitigación en la información disponible.
- Los benchmarks reportados son agregados sobre seis tareas y no se desglosan; la comparación se hizo en un único host con ROCm, por lo que la reproducibilidad en CUDA no está verificada.
- La licencia Apache 2.0 del checkpoint convive con el `license_link` a la licencia de Gemma 4 de Google; conviene revisar los términos del modelo base antes de uso comercial.
- El modo thinking debe desactivarse explícitamente (`enable_thinking=False`) si se busca el comportamiento evaluado en los benchmarks.
- La VRAM pico de 18,37 GB deja poco margen en GPUs de 24 GB con contextos largos o imágenes de alta resolución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/listeningpost/gemma-4-31B-it-LookAtMyQuant
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos asociados a esta ficha.
