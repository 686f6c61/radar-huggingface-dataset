# divinetribe/MiMo-V2.6-9B-MLX-4bit

## Resumen

MiMo-V2.6-9B-MLX-4bit es una cuantización a 4 bits en formato MLX del checkpoint XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario divinetribe. Se distribuye como repo de imagenes (`mlx-vlm`) y conserva intacta la torre de visión del modelo original, por lo que procesa entradas de imagen y texto y genera texto, en lugar de ser únicamente texto-aviso.

El modelo base es un derivado de Qwen3.5-9B afinado por supervisión por el equipo MiMo de Xiaomi sobre datos generados por MiMo que cubren código, tareas de agente, "visual coding" y ciberseguridad. La versión que nos ocupa pesa 9,4B parámetros en total y se ha reducido a una media de 5,059 bits por peso (precisión mixta, group size 64), ocupando 5,6 GB.

Su relevancia ahora es práctica: permite ejecutar un modelo multimodal y orientado a agentes en equipos con Apple Silicon de 8 GB de memoria unificada, manteniendo la capacidad de leer imágenes (alt-text, lectura de capturas, QC visual) y de escribir código. Frente al bf16 y al 8-bit del mismo autor, esta build es la más pequeña de las tres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de vision qwen3_5_vision + decodificador qwen3_5_text) |
| Parametros totales | 9,4B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits MLX, precision mixta, group size 64 (5,059 bits por peso de media) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo MLX, 6,0 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.5 multimodal: un modelo condicional `Qwen3_5ForConditionalGeneration` compuesto por una torre de visión (`qwen3_5_vision`) que alimenta a un decodificador de texto (`qwen3_5_text`), con 9,4B parámetros en total. El checkpoint fuente, MiMo-V2.6-Distill-Qwen-9B, se obtuvo por supervisión fina (SFT) de Qwen3.5-9B con datos generados por MiMo sobre cuatro dominios: programación, tareas generales de agente, programación visual y ciberseguridad. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni etapas de RLHF o DPO.

La única intervención realizada en este repo es la cuantización a 4 bits con MLX (group size 64, precisión mixta con capas sensibles conservadas a mayor precisión), manteniendo la torre de visión sin cuantizar de forma agresiva. El autor indica que la build ha superado la misma prueba de lectura de poses aplicada a las variantes bf16 y 8-bit, y que el fallo de interpretación de la posición de los brazos observado es una característica del modelo, no de la cuantización. No se describen innovaciones técnicas adicionales como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y modelado conversacional multirrunda.
- Comprensión de imágenes: descripción de escenas, alt-text para imágenes de producto e interfaz, lectura de capturas y reconstrucción de código a partir de capturas.
- Programación: el modelo base destaca en tareas de agente de código; el autor lo presenta como orientado a "code" y "agentic".
- Tareas de agente y razonamiento en varios pasos, derivadas del afinado SFT del checkpoint original.
- Capacidad multimodal de entrada imagen-texto (pipeline `image-text-to-text`).
- Uso solo texto disponible mediante `num_images=0` y sin argumento `image` en la API de `mlx-vlm`.
- No se documentan en la información disponible capacidades de audio, modo de pensamiento explícito ni idiomas concretos.

## Casos de uso

- Asistente de programación local en Apple Silicon: el modelo combina vocación de código y agente; puede usarse en un flujo tipo "claude-code-local" para revisar repositorios, proponer parches y encadenar pasos, sin salir del Mac.
- Autocompletado de alt-text en catálogos de producto: se envía la imagen al modelo y se obtiene una descripción textual utilizable como atributo `alt`; la conservación de la torre de visión a 4 bits lo hace viable en una build de 8 GB.
- Lectura de capturas a código: para prototipado rápido de interfaces, el modelo puede recibir una captura de pantalla y devolver una aproximación en HTML/CSS o pseudocódigo; encaja en flujos de toma de notas técnicas.
- Control de calidad visual (QC) de superposición de imágenes: el ejemplo del propio autor, comprobar si un avatar/figura translúcida superpuesta a una escena real tiene extremidades correctas; sirve para validar recursos de videojuegos o filtros de cámara.
- Tareas de ciberseguridad asistidas localmente: el checkpoint original se entrenó con datos de seguridad; en local, el modelo puede apoyar revisiones de configuración o explicación de hallazgos, sin enviar código sensible a la nube.
- Prototipado de agentes sobre portátiles: al pesar 5,6 GB en disco, cabe en el disco y la memoria unificada de un MacBook de 8 GB, lo que permite iterar rápidamente sobre prompts de agente sin infraestructura GPU.
- Análisis de la información de diseño en capturas de interfaz (UX): el modelo puede describir componentes, estados y jerarquía visual en una captura, útil para documentación y traspaso entre diseño y desarrollo.

## Benchmarks y rendimiento

El autor cita SWE-bench Verified como el benchmark público aplicable a este checkpoint (issues reales de GitHub con tests ocultos). El dato proviene del informe técnico de MiMo-V2.6 para el SFT, no de una evaluación independiente de esta cuantización:

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B base |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

No se han publicado en la información disponible otras cifras de benchmarks externos (MMLU, HumanEval, GSM8K, etc.). El autor advierte de que las cifras de MiMo Code, MiMo Visual Coding y similares son evaluación interna de los autores, y de que la cuantización a 4 bits reduce ligeramente la precisión frente al bf16.

## Requisitos de hardware

- Memoria para inferencia: el repo pesa 5,6 GB en pesos; en MLX sobre Apple Silicon, la memoria unificada necesaria ronda los 6-8 GB considerando caché y contexto, por lo que está pensado para máquinas de 8 GB.
- GPUs: al ser formato MLX, la ejecución nativa es sobre Apple Silicon (series M). No es un formato para GPU NVIDIA/AMD; para estas se necesitaría el checkpoint original en safetensors y otro runtime.
- Hardware objetivo declarado por el autor: Mac con 8 GB de memoria unificada (configuración mínima). En Mac de 16 GB o más, las builds de 8-bit o bf16 del mismo autor ofrecen mayor calidad.
- Despliegue: `mlx-vlm` (librería oficial para esta build); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-4bit (este) | 9,4B | No disponible | MLX safetensors (5,6 GB) | MIT | HF (divinetribe) |
| MiMo-V2.6-9B-MLX-8bit | No disponible | No disponible | MLX safetensors | MIT | HF (divinetribe) |
| MiMo-V2.6-9B-MLX-bf16 | No disponible | No disponible | MLX safetensors | MIT | HF (divinetribe) |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,4B | No disponible | safetensors | MIT | HF (XiaomiMiMo) |
| Qwen/Qwen3.5-9B (base) | No disponible | No disponible | safetensors | No disponible | HF (Qwen) |

En términos de rendimiento, la única referencia pública es la de SWE-bench Verified: 61,1 para el SFT frente a 60,0 del base Qwen3.5-9B. No se dispone de comparativas externas con otros asistentes de código o modelos multimodales de tamaño equivalente.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de precisión respecto a las variantes bf16 y 8-bit; el autor lo reconoce explícitamente.
- En la prueba de pose citada, el modelo sitúa los brazos en una posición baja en lugar de una guardia alta; ese comportamiento aparece igualmente en bf16 y 8-bit, por lo que es una limitación del modelo base, no de la cuantización.
- Riesgo de alucinación no cuantificado en la documentación disponible; el caso del autor muestra buena adherencia a los píxeles, pero es una única muestra.
- Longitud de contexto e idiomas soportados no están documentados en la información disponible; no se debe asumir cobertura multilingüe amplia.
- Es una build MLX: no es directamente utilizable en GPU NVIDIA o en servidores Linux estándar sin reconvertir, y no se documentan adaptadores a vLLM, llama.cpp o TGI.
- La licencia MIT del repo y del checkpoint fuente permite uso comercial, pero la build procede de un modelo derivado de Qwen3.5-9B; conviene verificar los términos de la licencia del base si el uso es comercial crítico.
- El tamaño del repo (6,0 GB) y las descargas (1.194) son modestos; el soporte comunitario es limitado comparado con modelos mainstream.
- La model card está escrita por el cuantizador, no por el equipo que entrenó el modelo; los benchmarks citados son del informe de MiMo, no re-medidos sobre esta build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Versión bf16: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Versión 8-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Checkpoint fuente (XiaomiMiMo): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización XiaomiMiMo: https://huggingface.co/XiaomiMiMo
- Base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Perfil Hugging Face del autor: https://huggingface.co/divinetribe
- SWE-bench: https://www.swebench.com/
- Cita del informe técnico: "MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement", Xiaomi MiMo Team, 2026 (no disponible URL específica en la información proporcionada).
