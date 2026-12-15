# HikariDawn/CodecOPSD-H3-Image

## Resumen

CodecOPSD-H3-Image es un adaptador LoRA de poda de tokens condicionales desarrollado por HikariDawn sobre el modelo base MiniMaxAI/MiniMax-H3-Image, orientado a generación de imagen por referencia (reference-to-image). Su objetivo es reducir el coste computacional que introduce la concatenación de imágenes de referencia en la secuencia de tokens de entrada: en lugar de procesar todos los tokens de condición, aplica un códec de vídeo para podar los redundantes y entrena un LoRA pequeño sobre los tokens conservados mediante destilación on-policy.

La relevancia del adaptador radica en la eficiencia: según la model card, elimina aproximadamente el 65 % de los tokens de referencia en MiniMax-H3-Image y acelera el denoising unas 2 veces, manteniendo una calidad prácticamente sin cambios. El repositorio ocupa 3,3 GB e incluye un fichero LoRA en FP32 con rank y alpha de 128 (2,6 GB), además de la configuración y las licencias requeridas.

El adaptador se publica bajo la MiniMax-H3-Image Community License Agreement, por lo que hereda las restricciones de uso del modelo base. Está etiquetado únicamente en inglés y su pipeline es image-to-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 128, alpha 128) sobre el transformer de MiniMax-H3-Image; poda de tokens de condición mediante códec de vídeo y destilación on-policy |
| Parametros totales | No disponible (el adaptador LoRA pesa 2,6 GB en FP32; los parámetros del modelo base no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en FP32; el text encoder del pipeline puede cargarse en FP8 (parámetro `text_encoder_fp8="fp8"`) |
| Idiomas soportados | Inglés (en) |
| Licencia | MiniMax-H3-Image Community License Agreement (license: other) |
| Formato de pesos | safetensors (`codecopsd_minimax_h3_image.safetensors`) |

## Arquitectura y entrenamiento

El adaptador no modifica la arquitectura del transformer de MiniMax-H3-Image, sino que actúa en la fase de preprocesado de condiciones: un códec de vídeo identifica y elimina los tokens de referencia redundantes antes de que entren en el transformer. Sobre los tokens conservados se entrena un LoRA de rank y alpha 128 mediante destilación on-policy, de modo que el modelo adaptado aprende a reproducir el comportamiento del modelo base con una secuencia de condición mucho más corta.

La model card indica que el pipeline completo es un `DiffusionPipeline` de diffusers construido sobre los módulos propios de MiniMax-H3, con la poda del códec delante del transformer. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es precisamente el esquema CodecOPSD (On-Policy Codec Distillation), que combina poda basada en códec con destilación on-policy para mantener la calidad tras reducir la condición.

## Capacidades

- Generación de imagen condicionada por referencias (reference-to-image): el pipeline acepta varias imágenes de referencia y un prompt que las referencia mediante marcadores del tipo `<Picture 1>`, `<Picture 2>`.
- Poda de tokens de condición: reduce aproximadamente el 65 % de los tokens de referencia en MiniMax-H3-Image.
- Aceleración del denoising: alrededor de 2 veces más rápido que el modelo base en esta variante de imagen (hasta 8,4 veces en la variante de vídeo con más condiciones).
- Integración con diffusers: se carga como LoRA sobre el transformer mediante `load_condition_lora` y soporta `enable_model_cpu_offload`.
- Soporte de text encoder en FP8 para reducir el consumo de memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni audio; el modelo está especializado en generación de imagen.

## Casos de uso

- Generación de imagen por referencia en producción: el adaptador permite componer escenas a partir de varias imágenes de referencia (por ejemplo, colocar un objeto de una foto en el escritorio de otra) con un coste de tokens de condición mucho menor, lo que reduce el tiempo de denoising en pipelines de generación por lotes.
- Prototipado rápido de composiciones visuales: con una aceleración de unas 2 veces en el denoising, es adecuado para iterar prompts y referencias en un entorno de diseño o demo interactiva (la model card incluye una demo Gradio y un HF Space).
- Servicios de generación de imagen con múltiples referencias: al podar el 65 % de los tokens de referencia, el coste por petición baja en escenarios donde el usuario aporta varias imágenes de entrada.
- Integración en pipelines de diffusers: al ser un LoRA cargable sobre el transformer de MiniMax-H3-Image, se puede incorporar en aplicaciones existentes basadas en diffusers sin cambiar el modelo base.
- Demos y espacios de Hugging Face: el repositorio incluye un Space de demostración (`HikariDawn/CodecOPSD-H3-Image`), útil para evaluar la calidad antes de desplegar.
- Investigación en eficiencia de modelos generativos: el esquema CodecOPSD es un caso de estudio reproducible para medir el impacto de la poda de tokens de condición con destilación on-policy.
- Generación de imagen en entornos con memoria limitada: el uso de `enable_model_cpu_offload` y text encoder en FP8 facilita ejecutar el pipeline en GPUs con VRAM moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de eficiencia: aproximadamente un 65 % de tokens de referencia eliminados y unas 2 veces de aceleración en el denoising para MiniMax-H3-Image (frente a un 70 % de tokens eliminados y 1,87 veces de aceleración en la variante de vídeo Ref2VA, con hasta 8,4 veces en configuraciones con más condiciones).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador LoRA ocupa 2,6 GB en FP32 y el repositorio completo 3,3 GB; el modelo base MiniMax-H3-Image no se detalla en la información disponible.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible; el pipeline ofrece `enable_model_cpu_offload` y text encoder en FP8, lo que sugiere que puede ejecutarse con offloading en GPUs de VRAM limitada, pero no se confirma en la información disponible.
- Opciones de despliegue: pipeline de diffusers (`MiniMaxH3ImageCodecOPSDPipeline`), demo Gradio (`python app.py ref2image`) y HF Space. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de imagen).
- Latencia y throughput estimados: no disponible; solo se indica una aceleración aproximada de 2 veces en el denoising respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Poda de tokens | Aceleración denoising | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CodecOPSD-H3-Image | LoRA sobre MiniMax-H3-Image | Reference-to-image | ~65 % de tokens de referencia | ~2x | MiniMax-H3-Image Community License | Hugging Face (este repo) |
| CodecOPSD-H3-Ref2VA | LoRA sobre MiniMax-H3 Ref2VA | Reference-to-video | ~70 % de tokens de condición | 1,87x (hasta 8,4x) | MiniMax-H3 Community License | Hugging Face |
| MiniMax-H3-Image (base) | Modelo base | Reference-to-image | Sin poda | 1x (referencia) | MiniMax-H3-Image Community License | Hugging Face |

La model card menciona además adaptadores CodecOPSD en preparación para Cosmos 3 Nano, Qwen-Image 2.1 y FLUX 3 Image Klein, pero no están publicados en la información disponible. No se dispone de datos de benchmarks de calidad para comparar numéricamente con alternativas.

## Limitaciones y advertencias

- El adaptador está etiquetado solo en inglés; no se documenta soporte multilingüe.
- La licencia es la MiniMax-H3-Image Community License Agreement, no una licencia permisiva estándar; conviene revisar sus restricciones antes de uso comercial, ya que los pesos son derivados del modelo base.
- No se han publicado benchmarks de calidad (FID, CLIP, etc.) en la información disponible; la afirmación de "calidad casi sin cambios" proviene de la model card y no está respaldada por métricas detalladas en el repositorio.
- La poda de tokens puede afectar a escenas con muchas referencias o referencias de alta resolución; la model card no detalla el comportamiento en esos casos para la variante de imagen.
- El adaptador requiere el modelo base MiniMax-H3-Image y el código CodecOPSD; no es autónomo.
- El repositorio se actualizó por última vez en diciembre de 2026 y algunas variantes (Cosmos 3 Nano, Qwen-Image 2.1, FLUX 3 Image Klein) están marcadas como "coming soon", por lo que su disponibilidad no está garantizada.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HikariDawn/CodecOPSD-H3-Image
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/492fd8c4eca666f1085f57e30738c1e0d86b3439/LICENSE
- Repositorio GitHub: https://github.com/Kiteretsu77/CodecOPSD
- Página del proyecto: https://kiteretsu77.github.io/CodecOPSD_website/
- Paper (arXiv): https://arxiv.org/abs/2611.31184
- Demo HF Space (imagen): https://huggingface.co/spaces/HikariDawn/CodecOPSD-H3-Image
- Demo HF Space (Ref2VA): https://huggingface.co/spaces/HikariDawn/CodecOPSD-H3-Ref2VA
- Colección de modelos: https://huggingface.co/collections/HikariDawn/codecopsdopsd-6b04b49f98f5b4b68c5f7f9a
- Variante Ref2VA: https://huggingface.co/HikariDawn/CodecOPSD-H3-Ref2VA
- Modelo base Ref2VA: https://huggingface.co/MiniMaxAI/MiniMax-H3
