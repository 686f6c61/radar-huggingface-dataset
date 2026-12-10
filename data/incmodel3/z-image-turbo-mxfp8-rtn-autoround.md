# INCModel3/Z-Image-Turbo-MXFP8-RTN-AutoRound

## Resumen

Z-Image-Turbo-MXFP8-RTN-AutoRound es una versión cuantizada del modelo de difusión texto-a-imagen Tongyi-MAI/Z-Image-Turbo, publicada por el usuario INCModel3. Se trata de un checkpoint de inferencia en formato MXFP8 (W8A8, group size 32) generado con AutoRound mediante el algoritmo SignRound y 200 iteraciones de optimización, aplicado exclusivamente al transformador de difusión. El codificador de texto y el VAE permanecen en BF16 sin cuantizar.

El modelo base Z-Image-Turbo es un modelo de difusión de la familia Tongyi (Alibaba) orientado a generación de imágenes de alta resolución con pocos pasos de inferencia (8 pasos en la configuración evaluada, guidance scale 0.0). Esta variante cuantizada busca reducir el coste de memoria y aumentar el rendimiento en GPUs modernas con soporte de formatos de coma flotante de 8 bits por bloque, manteniendo la fidelidad visual del modelo original.

La relevancia de esta ficha radica en que permite desplegar un pipeline texto-a-imagen de 1024×1024 con 8 pasos en hardware de datacenter (probado en NVIDIA B200) usando vLLM y vLLM-Omni, con licencia Apache 2.0 heredada del modelo base. No se dispone de información sobre el número de parámetros ni la longitud de contexto textual del modelo base en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (diffusion transformer) texto-a-imagen; pipeline `ZImagePipeline` en diffusers |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP8 W8A8, group size 32 (solo transformador de difusión); BF16 en text encoder y VAE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo diffusers, 29,2 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del transformador de difusión de Z-Image-Turbo. La cuantización se realizó con AutoRound (versión 0.17.0 registrada en la exportación) usando el algoritmo SignRound con 200 iteraciones de optimización de pesos. El formato resultante es MXFP8 W8A8 con tamaño de grupo 32, aplicado únicamente al diffusion transformer; las capas `adaLN_modulation` quedaron excluidas de la cuantización, y tanto el codificador de texto como el VAE se mantienen en BF16.

La calibración se realizó con 128 prompts del dataset OpenS2V, 8 pasos de inferencia y guidance scale 7,5. No se proporciona información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset original, ni si hubo etapas de RLHF/DPO (no aplicables de forma típica a modelos de difusión, pero no confirmadas). La innovación técnica destacable es la aplicación de AutoRound/SignRound a un transformer de difusión para producir pesos MXFP8 con pérdida mínima de calidad, verificada mediante evaluación en DrawBench.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024×1024 con 8 pasos de inferencia y guidance scale 0.0 en la configuración evaluada.
- Pipeline compatible con `diffusers` (`ZImagePipeline`) y con vLLM-Omni 0.32.0.
- Cuantización selectiva: el transformador opera en MXFP8 mientras el text encoder y el VAE permanecen en BF16, lo que preserva la calidad de la codificación textual y la decodificación latente.
- Control de semilla para reproducibilidad (seed `42 + prompt_id` en la evaluación).
- Generación de múltiples imágenes por prompt (`num_outputs_per_prompt`).
- No se documentan capacidades de edición de imagen, inpainting, control de pose, tool calling ni agentes; el modelo es exclusivamente texto-a-imagen.

## Casos de uso

- Generación de ilustraciones para marketing y contenido editorial: el modelo produce imágenes 1024×1024 en 8 pasos, lo que permite iterar rápidamente sobre variaciones de un prompt con semilla fija y seleccionar la mejor salida.
- Prototipado de conceptos visuales en estudios de diseño: la baja latencia de 8 pasos y la compatibilidad con vLLM-Omni permiten generar lotes de conceptos en un solo servicio y revisarlos en paralelo.
- Creación de assets para videojuegos y aplicaciones: la licencia Apache 2.0 permite uso comercial y modificación, adecuado para generar texturas, fondos o ilustraciones de forma integrada en pipelines internos.
- Servicio de generación de imágenes por API: el despliegue con vLLM-Omni sobre GPUs de datacenter (probado en B200) permite exponer un endpoint de texto-a-imagen con control de seed y resolución.
- Generación de material educativo y divulgativo: prompts descriptivos producen ilustraciones consistentes para documentación técnica y presentaciones, con la ventaja de la cuantización MXFP8 para reducir el coste por imagen.
- Investigación en cuantización de modelos de difusión: este checkpoint sirve como referencia reproducible para comparar AutoRound/SignRound frente a BF16 en métricas CLIP, CLIP-IQA e ImageReward sobre DrawBench.
- Generación de imágenes en entornos con memoria limitada: al reducir el peso del transformador a MXFP8, se facilita el despliegue en GPUs con menos VRAM que las necesarias para el checkpoint BF16 completo, siempre que el runtime soporte MXFP8.

## Benchmarks y rendimiento

Evaluación sobre DrawBench (200 prompts, una imagen por prompt, 1024×1024, 8 pasos, guidance scale 0.0, semilla `42 + prompt_id`, generado con vLLM 0.32.0 y vLLM-Omni 0.32.0 en NVIDIA B200):

| Modelo | CLIP ↑ | CLIP-IQA ↑ | ImageReward ↑ |
|---|---:|---:|---:|
| BF16 (base) | 31,7831 | 70,6414 | 1,0073 |
| MXFP8 SignRound, 200 iteraciones | 31,7907 | 70,3976 | 0,9916 |

CLIP se calcula con `openai/clip-vit-base-patch32`; CLIP-IQA promedia tres pares de prompts positivos/negativos; ambas métricas en escala 0–100. ImageReward usa ImageReward-v1.0. Los resultados cubren únicamente esta ejecución de DrawBench; GenEval no ha sido evaluado para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 29,2 GB en safetensors, lo que da una cota inferior orientativa para cargar los pesos, más el overhead del text encoder y el VAE en BF16 y de los latentes de difusión.
- GPU recomendadas: NVIDIA B200 (hardware usado en la evaluación oficial). No se documentan pruebas en otras GPUs.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repo (29,2 GB) y el soporte MXFP8 requerido hacen improbable su ejecución en GPUs de consumo sin cuantizaciones adicionales.
- Opciones de despliegue: vLLM 0.32.0 con vLLM-Omni 0.32.0 (probado); `diffusers` con `ZImagePipeline` (formato del repo). No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración evaluada usa 8 pasos de inferencia, lo que reduce el coste frente a modelos de 20–50 pasos, pero no se publican cifras de tiempo por imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-MXFP8-RTN-AutoRound | no disponible | no disponible | MXFP8 W8A8 (transformer) + BF16 | Apache 2.0 | Hugging Face (15 descargas) |
| Tongyi-MAI/Z-Image-Turbo (BF16) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones MXFP8 de Z-Image-Turbo | no disponible | no disponible | MXFP8 | Apache 2.0 (presumible) | no disponible en la información proporcionada |

No se dispone de datos suficientes para comparar con alternativas de otros autores (por ejemplo, FLUX o SDXL) en parámetros, contexto o rendimiento dentro de la información proporcionada.

## Limitaciones y advertencias

- La evaluación se limita a DrawBench con 200 prompts y una sola imagen por prompt; no se ha evaluado GenEval ni otros benchmarks, por lo que la generalización a otros dominios no está verificada.
- La cuantización MXFP8 puede introducir degradaciones sutiles no capturadas por CLIP, CLIP-IQA o ImageReward (por ejemplo, en texto dentro de la imagen o detalles finos).
- El checkpoint requiere un runtime con soporte de MXFP8 (vLLM 0.32.0 + vLLM-Omni 0.32.0 probado); no se garantiza su funcionamiento en otras versiones o backends.
- No se debe aplicar un override global de MXFP8 a todo el pipeline: el text encoder y el VAE deben permanecer en BF16, tal como indica el autor.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantización; al ser un modelo texto-a-imagen, hereda los sesgos de sus datos de entrenamiento originales, no detallados aquí.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir contenido incoherente o inexacto respecto al prompt, especialmente con prompts complejos o con texto.
- Idiomas soportados no documentados; no se confirma el rendimiento con prompts en castellano.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datasets de calibración (OpenS2V) para usos sensibles.
- El número de descargas (15) y de likes (0) indica una adopción muy temprana; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/INCModel3/Z-Image-Turbo-MXFP8-RTN-AutoRound
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Repositorio AutoRound: https://github.com/intel/auto-round
- CLIP usado en evaluación: https://huggingface.co/openai/clip-vit-base-patch32
- No se han encontrado en la información proporcionada enlaces a papers, blogs, demos o repositorios adicionales.
