# AtomicChat/Nemotron-Labs-Image-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Image-30B-A3B es un modelo de generación de imágenes autorregresivo desarrollado por NVIDIA, publicado bajo licencia propia (nvidia-license). A diferencia de los modelos de difusión convencionales, genera imágenes como secuencias de tokens visuales discretos, lo que permite tratarlo con las mismas herramientas que un modelo de lenguaje. La versión aquí descrita es una conversión a GGUF realizada por AtomicChat, que la hace ejecutable en llama.cpp con aceleración CUDA.

El modelo base cuenta con 32.634.904.896 parámetros totales y una arquitectura de mezcla de expertos (MoE) con 30B de parámetros totales y 3B activos, según indica el nombre del modelo. Emplea un vocabulario de 327.680 entradas, de las cuales 196.560 son tokens de un codebook visual cuyos identificadores se preservan íntegramente durante la cuantización, un detalle técnico crítico para que la reconstrucción de la imagen sea correcta.

La relevancia de esta ficha radica en que AtomicChat ofrece doce cuantizaciones GGUF más una referencia BF16, todas validadas estructuralmente y mediante pruebas de generación de imagen a 1024 × 1024 píxeles. Esto permite ejecutar un generador de imágenes de 32B parámetros en una única GPU A100 de 40 GB, algo inviable con los pesos en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) autorregresiva para generación de imágenes; transformer con vocabulario visual discreto |
| Parametros totales | 32.634.904.896 |
| Parametros activos | 3B (según nomenclatura A3B del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q5_K_S, Q4_K_S, Q5_0, Q4_1, Q3_K_M, Q4_0, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | nvidia-license (other) |
| Formato de pesos | GGUF (llama.cpp); referencia BF16 incluida |

## Arquitectura y entrenamiento

El modelo es un generador de imágenes autorregresivo construido sobre una arquitectura de mezcla de expertos con 32.634.904.896 parámetros totales y aproximadamente 3B activos por token. En lugar de operar en el espacio continuo de píxeles o latentes como los modelos de difusión, predice secuencias de tokens visuales discretos extraídos de un codebook de 196.560 entradas. El vocabulario total del modelo asciende a 327.680 entradas, combinando tokens textuales y visuales.

La conversión de AtomicChat requirió una adaptación personalizada del conversor de llama.cpp para preservar el vocabulario virtual de tokens visuales, manteniendo los identificadores originales del codebook. Las cuantizaciones se generaron sin matriz de importancia (importance matrix), y las trece variantes superaron validación estructural y pruebas de humo de generación de imagen de extremo a extremo a 1024 × 1024. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de imágenes texto-a-imagen a resolución validada de 1024 × 1024 píxeles.
- Generación autorregresiva de tokens visuales discretos mediante decodificación secuencial.
- Inferencia en llama.cpp con soporte CUDA.
- Pipeline completo de generación: descarga del GGUF, tokenizador y decodificador visual de NVIDIA, arranque de llama-server, generación y validación de tokens visuales, liberación de memoria de la GPU y reconstrucción del PNG final.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Naturaleza conversacional del modelo base (tag conversational), aunque la pipeline declarada es text-to-image.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Generación de ilustraciones para prototipado de producto: el modelo produce imágenes a 1024 × 1024 en aproximadamente 35 segundos con cuantizaciones Q4, lo que permite iterar sobre bocetos visuales en un flujo local sin depender de APIs externas.
- Despliegue local y offline de generación de imágenes: gracias a las cuantizaciones GGUF y a llama.cpp, un equipo con una A100 40 GB puede ejecutar el generador de forma completamente local, útil en entornos con requisitos de privacidad o sin conectividad.
- Creación de contenido editorial asistida: con la variante Q8_0 como opción conservadora de alta precisión, se pueden generar imágenes de acompañamiento para artículos manteniendo una calidad cercana a la referencia BF16.
- Investigación sobre modelos autorregresivos de imagen: al preservar el vocabulario visual y ofrecer trece variantes de precisión, el repositorio sirve para estudiar el impacto de la cuantización en la calidad de imagen generada.
- Integración en aplicaciones de escritorio: el cliente Atomic Chat ejecuta modelos de pesos abiertos de forma local y offline, por lo que este GGUF puede integrarse en aplicaciones de escritorio que generen imágenes sin backend en la nube.
- Pruebas de rendimiento y benchmarking de cuantización: las métricas de tokens/s y tiempo de generación publicadas por variante permiten seleccionar el equilibrio entre tamaño, velocidad y calidad para un hardware concreto.
- Generación de imágenes en pipelines automatizados con llama-server: el CLI de AtomicChat automatiza descarga, arranque del servidor y reconstrucción de la imagen, lo que facilita su orquestación en scripts de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la información disponible. La model card proporciona métricas de rendimiento de inferencia medidas en una única GPU NVIDIA A100 40 GB:

| Cuantizacion | Tamano (GB) | BPW efectivo | Tokens/s | Tiempo de generacion (s) | Validacion |
|---|---:|---:|---:|---:|---|
| BF16 | 65.300 | 16.0043 | 67.51 | 62.26 | PASS |
| Q8_0 | 34.714 | 8.5064 | 99.54 | 42.34 | PASS |
| Q6_K | 34.636 | 8.4874 | 102.67 | 40.96 | PASS |
| Q5_K_M | 27.003 | 6.6163 | 114.86 | 36.65 | PASS |
| Q4_K_M | 25.445 | 6.2343 | 115.03 | 36.60 | PASS |
| Q5_K_S | 24.773 | 6.0696 | 118.63 | 35.47 | PASS |
| Q4_K_S | 22.850 | 5.5983 | 118.66 | 35.48 | PASS |
| Q5_0 | 22.809 | 5.5882 | 118.53 | 35.50 | PASS |
| Q4_1 | 20.825 | 5.1018 | 121.75 | 34.55 | PASS |
| Q3_K_M | 20.713 | 5.0744 | 117.53 | 35.83 | PASS |
| Q4_0 | 18.841 | 4.6154 | 118.75 | 35.43 | PASS |
| Q3_K_S | 18.798 | 4.6050 | 119.12 | 35.32 | PASS |
| Q2_K | 18.773 | 4.5987 | 119.51 | 35.22 | PASS |

Los tamanos se expresan en GB decimales y el BPW efectivo refleja la distribución real de precisión de los tensores. Las pruebas realizadas son de validación funcional y rendimiento medido, no un benchmark exhaustivo de calidad de imagen.

## Requisitos de hardware

- VRAM estimada: la variante BF16 ocupa 65,3 GB; Q8_0 y Q6_K rondan 34,7 GB; Q5_K_M y Q4_K_M entre 25 y 27 GB; Q4_0, Q3_K_S y Q2_K aproximadamente 18,8 GB.
- GPU recomendada: una única NVIDIA A100 de 40 GB es suficiente para todas las variantes cuantizadas, según la validación del autor. El pipeline completo se validó en A100 40 GB con CUDA 12.8 y la variante Q2_K.
- GPU de consumo: no se documenta soporte ni validación en GPUs consumer como RTX 4090; las variantes de menor tamaño (Q2_K, Q3_K_S, Q4_0, en torno a 18,8 GB) podrían caber en GPUs con 24 GB de VRAM, pero no está confirmado por el autor.
- Despliegue: llama.cpp con soporte CUDA (revisión fijada por el script setup.sh), mediante llama-server; para A100 se recomienda compilar con CUDA_ARCH=80.
- Software requerido: Linux x86_64, Python 3.12 con venv, CUDA Toolkit con nvcc, Git, CMake y compilador C/C++.
- Latencia y throughput: medidos en A100 40 GB; entre 67,51 tokens/s (BF16) y 121,75 tokens/s (Q4_1), con tiempos de generación de 62,26 s (BF16) a 34,55 s (Q4_1) por imagen.
- Memoria del sistema: se requiere RAM y espacio en disco suficientes; el repositorio completo ocupa 355,5 GB.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base (nvidia/Nemotron-Labs-Image-30B-A3B) es la referencia directa, y esta conversión GGUF se diferencia de él por el formato de pesos (GGUF frente a safetensors) y por ofrecer trece variantes de cuantización ejecutables en llama.cpp. No se dispone de datos de rendimiento de terceros para establecer una comparativa fiable con otros generadores de imagen.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Image-30B-A3B (GGUF, AtomicChat) | 32,6B totales / 3B activos | no disponible | GGUF | nvidia-license | Hugging Face |
| Nemotron-Labs-Image-30B-A3B (base, NVIDIA) | 32,6B totales / 3B activos | no disponible | safetensors | nvidia-license | Hugging Face |

## Limitaciones y advertencias

- No se han publicado evaluaciones exhaustivas de calidad de imagen; las validaciones del autor son estructurales y de humo, no benchmarks de fidelidad o coherencia visual.
- Las cuantizaciones se generaron sin matriz de importancia, lo que puede afectar a la calidad en las variantes de menor precisión (Q2_K, Q3_K_S, Q4_0).
- La licencia nvidia-license es una licencia propia ("other") y debe revisarse antes de cualquier uso comercial; no es una licencia de código abierto estándar.
- El pipeline validado requiere Linux x86_64, CUDA y compilación de llama.cpp; no se documenta soporte para macOS, Windows ni CPU.
- El repositorio completo ocupa 355,5 GB, lo que exige espacio de disco considerable si se descargan todas las variantes.
- No se dispone de información sobre sesgos, riesgo de alucinación visual, idiomas soportados ni longitud de contexto.
- La generación de imágenes autorregresiva puede ser más lenta que la difusión en algunos escenarios; los tiempos medidos rondan los 35-62 segundos por imagen en A100 40 GB.
- El modelo base se distribuye con el tag conversational, pero la pipeline declarada es text-to-image; conviene validar el comportamiento conversacional antes de usarlo en ese modo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AtomicChat/Nemotron-Labs-Image-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B
- Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_nemotron_labs_image_30b_a3b_gguf&utm_content=btn_atomic
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter) de AtomicChat: https://x.com/atomic_chat_hq
