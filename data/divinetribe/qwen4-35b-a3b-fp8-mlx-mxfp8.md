# divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8

## Resumen

Qwen4-35B-A3B-FP8-MLX-mxfp8 es una conversión a formato MLX con cuantización mxfp8 (microscaling de 8 bits) del modelo Qwen4-35B-A3B de Alibaba Qwen, realizada por el usuario divinetribe para su ejecución en Apple Silicon. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parámetros nominales (A3B indica aproximadamente 3 mil millones de parámetros activos por token), aunque los pesos publicados en safetensors suman 55.964.637.075 parámetros totales, probablemente por incluir el codificador visual y los pesos en formato de precisión completa de los expertos.

La aportación de esta ficha no es un modelo nuevo, sino una distribución práctica: parte de los pesos oficiales FP8 de Qwen en lugar de los bf16, y los mantiene en mxfp8, de modo que el resultado se aproxima más a lo que Qwen publicó originalmente. Incluye capacidad de visión (pipeline image-text-to-text) y está pensado para ejecutarse en local en Macs con memoria unificada de 64 GB o más mediante la librería mlx-vlm.

Es relevante ahora porque demuestra que un MoE de 35B con visión puede correr en un MacBook de gama alta con un consumo de memoria de unos 61 GB en pico y velocidades de decodificación de aproximadamente 43,7 tokens por segundo, lo que abre la puerta a flujos agénticos y de codificación local sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con codificador visual; tipo qwen4_moe |
| Parametros totales | 55.964.637.075 (safetensors); nominal 35B segun nombre del modelo base |
| Parametros activos | Aproximadamente 3B por token (sufijo A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | mxfp8 (microscaling FP8, 8 bits); el modelo base ofrece FP8 y bf16 |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (mxfp8), libreria mlx / mlx-vlm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35 mil millones de parámetros totales y unos 3 mil millones activos por token, lo que reduce el coste computacional por token frente a un denso equivalente. Incluye un codificador visual que habilita la entrada de imágenes junto con texto (image-text-to-text).

Esta distribución concreta no entrena el modelo: parte de los pesos oficiales FP8 publicados por Qwen y los convierte a mxfp8 para MLX, conservando el escalado microscópico por bloques. Según el autor, esta ruta de conversión (FP8 oficial en lugar de bf16) obtiene mejores resultados que otras builds comunitarias de 8 bits probadas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base dentro de la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-turno.
- Generación y revisión de código; el autor reporta un 99,22% en su prueba de comprobaciones de código.
- Redacción y escritura evaluada por jueces (7,5 sobre 10 en la prueba del autor).
- Comprensión de imágenes y texto (pipeline image-text-to-text, codificador visual incluido).
- Ejecución local en Apple Silicon mediante mlx-vlm 0.8.2 o superior.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente de codificación local: el modelo alcanza un 99,22% en las comprobaciones de código de la prueba del autor y puede integrarse en editores o terminales en un Mac con 64 GB o más, sin enviar código a servicios externos.
- Atención al cliente automatizada: genera respuestas multi-turno redactadas con calidad (7,5/10 en escritura juzgada) y puede gestionar conversaciones de negocio con contexto, siempre que el contexto quepa en la ventana del modelo base.
- Automatización de tareas de negocio: el autor lo valida con 16 trabajos de negocio reales (código más escritura juzgada), lo que lo hace adecuado para pipelines internos de generación de informes, correos y resúmenes.
- Procesamiento de documentos con imágenes: al incluir visión, puede extraer información de capturas, formularios escaneados o gráficos y combinarla con texto en una sola pasada.
- Prototipado y experimentación en investigación: al ser Apache 2.0 y ejecutable en local, sirve para reproducir experimentos de MoE y cuantización sin coste de API.
- Inferencia en el borde (edge) para privacidad: al correr íntegramente en un Mac, permite tratar datos sensibles (sanitarios, legales, financieros) sin salir del dispositivo.
- Desarrollo de agentes locales: con una decodificación de unos 43,7 tokens por segundo y procesamiento de prompt de unos 2.050 tokens por segundo, es viable para bucles agénticos de varios pasos en local.

## Benchmarks y rendimiento

El autor publica una prueba propia de 16 tareas de negocio (comprobaciones de código más escritura juzgada) ejecutada en un Mac M5 de 128 GB. No son benchmarks académicos estándar (MMLU, HumanEval, GSM8K), por lo que deben interpretarse como una comparativa interna del autor.

| Puesto | Modelo | Final | Código | Escritura (0-10) | Tiempo | Memoria pico |
|---|---|---|---|---|---|---|
| 1 | Esta build (Qwen4 FP8 oficial a MLX mxfp8) | 94,30% | 99,22% | 7,5 | 39,0 min | 61,0 GB |
| 2 | Qwen4 8-bit (group size 32) | 91,41% | 97,35% | 7,0 | 36,8 min | 67,1 GB |
| 3 | Qwen4 8-bit con MTP | 91,36% | 97,20% | 7,0 | 34,0 min | 64,6 GB |
| 4 | Qwen4 6-bit | 89,47% | 96,72% | 6,4 | 36,3 min | 48,6 GB |
| 5 | DaisyRose-27B bf16 | 86,66% | 97,16% | 5,2 | 275,1 min | 59,1 GB |
| 6 | Qwen4 uncensored 8-bit | 85,66% | 92,66% | 6,8 | 44,8 min | 67,6 GB |
| 7 | Inkling 2 Mini | 84,78% | 95,94% | 4,9 | 81,8 min | 32,6 GB |
| 8 | Qwen4 4-bit | 80,72% | 88,62% | 6,1 | 63,0 min | 35,6 GB |

Rendimiento de inferencia reportado: aproximadamente 43,7 tokens por segundo en decodificación y unos 2.050 tokens por segundo en procesamiento de prompt, en un Mac M5 de 128 GB.

## Requisitos de hardware

- Memoria unificada: se recomienda un Mac con 64 GB o más; el autor reporta un pico de 61,0 GB durante su prueba.
- GPU: Apple Silicon (series M); el autor lo probó en un M5 de 128 GB. No se reportan datos para GPUs NVIDIA o AMD.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en Macs de gama alta con 64 GB o más de memoria unificada. En GPUs de consumo tipo RTX 4090 (24 GB) no cabría en mxfp8 con este tamaño de pesos.
- Despliegue: mlx-vlm 0.8.2 o superior (soporte qwen4_moe); comando de ejemplo `python -m mlx_vlm.generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: aproximadamente 43,7 tok/s de decodificación y unos 2.050 tok/s de procesamiento de prompt en M5 de 128 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la prueba del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Qwen4-35B-A3B FP8 a MLX mxfp8) | 35B nominales (55,96B en safetensors) | No disponible | 94,30% final; 43,7 tok/s | Apache 2.0 | Hugging Face (divinetribe) |
| Qwen4 8-bit (group size 32) | 35B nominales | No disponible | 91,41% final; 36,8 min | Apache 2.0 (base) | Builds comunitarias |
| Qwen4 6-bit | 35B nominales | No disponible | 89,47% final; 48,6 GB pico | Apache 2.0 (base) | Builds comunitarias |
| DaisyRose-27B bf16 | 27B | No disponible | 86,66% final; 275,1 min | No disponible | Builds comunitarias |
| Inkling 2 Mini | No disponible | No disponible | 84,78% final; 32,6 GB pico | No disponible | Builds comunitarias |

## Limitaciones y advertencias

- Modelo derivado: no es un entrenamiento propio, sino una conversión de pesos del Qwen4-35B-A3B oficial; cualquier sesgo o limitación del base se hereda.
- Idiomas: la etiqueta de idioma solo declara inglés; el rendimiento en castellano no está verificado.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide garantizar conversaciones o documentos largos.
- Alucinación: no se han publicado evaluaciones de veracidad ni de tasa de alucinación; como en cualquier LLM, debe validarse la salida en producción.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen4-35B-A3B y los términos de los pesos originales.
- Plataforma: diseñado exclusivamente para Apple Silicon con MLX; no es portable a CUDA sin reconversión.
- Memoria: requiere 64 GB o más de memoria unificada; en Macs con menos memoria no es viable en mxfp8.
- Madurez: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y los benchmarks son internos del autor, no revisados por pares.
- Dependencia de versión: requiere mlx-vlm 0.8.2 o superior por el soporte de qwen4_moe; versiones anteriores pueden fallar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Vídeo de la prueba comparativa: https://youtu.be/1SsXcPZ0HgQ
- Artículo completo del autor: https://nicedreamzwholesale.com/2026/12/10/best-local-llm-128gb-mac-qwen4-vs-inkling-2-mini-vs-daisyrose/
- Código de las pruebas: https://github.com/nicedreamzapp/agent12/tree/main/suites/business
