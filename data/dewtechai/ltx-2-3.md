# DewTechAI/LTX-2.3

## Resumen

LTX-2.3 es un modelo fundacional de generación conjunta de audio y vídeo desarrollado por Lightricks, presentado como una actualización significativa de LTX-2 con mejoras en calidad audiovisual y adherencia al prompt. Se trata de un modelo de difusión basado en arquitectura DiT (Diffusion Transformer) capaz de generar vídeo y audio sincronizados dentro de un único modelo, algo poco habitual en la familia de modelos open weights.

La versión principal cuenta con 22.000 millones de parámetros (22B) y se distribuye en varios checkpoints: completo (dev, entrenable en bf16), destilado (8 pasos, CFG=1), variantes LoRA y upscalers espaciales y temporales. El repositorio pesa 156 GB. Soporta múltiples modalidades de entrada y salida: texto a vídeo, imagen a vídeo, vídeo a vídeo, texto a audio, vídeo a audio y combinaciones audiovisuales.

Su relevancia radica en la generación nativa y sincronizada de audio y vídeo con pesos abiertos, orientada a ejecución local práctica, y en una licencia comunitaria que permite uso directo tanto del modelo completo como de sus derivados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de audio-vídeo conjunto |
| Parámetros totales | 22B (checkpoints ltx-2.3-22b-*) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (dev); destilado y LoRA; no se detallan otras cuantizaciones |
| Idiomas soportados | en, de, es, fr, ja, ko, zh, it, pt (la model card indica inglés como idioma principal) |
| Licencia | ltx-2-community-license-agreement (license: other) |
| Formato de pesos | Directorio de diffusers (safetensors según convención de diffusers; no especificado en la card) |

## Arquitectura y entrenamiento

LTX-2.3 es un modelo de difusión basado en DiT diseñado para generar vídeo y audio sincronizados dentro de un mismo modelo. Combina los bloques constructivos habituales de la generación de vídeo moderna con un enfoque de ejecución local y pesos abiertos. El modelo se publica en cuatro variantes de pesos: el modelo completo entrenable (dev), una versión destilada de 8 pasos con CFG=1, una versión destilada 1.1 con mejor audio y estética distinta, y LoRAs aplicables al modelo completo, además de upscalers espaciales (x1.5, x2) y temporal (x2) para pipelines multietapa.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la model card. El modelo base (dev) es totalmente entrenable y se documenta un pipeline de entrenamiento (ltx-trainer) que permite reproducir LoRAs e IC-LoRAs en menos de una hora en muchos casos. El código está validado con Python >= 3.12, CUDA >12.7 y PyTorch ~= 2.7.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) e imagen (image-to-video).
- Transformación de vídeo a vídeo (video-to-video).
- Generación de audio a partir de texto (text-to-audio) y de vídeo (video-to-audio).
- Conversión de audio a audio (audio-to-audio) y de audio a vídeo (audio-to-video).
- Generación audiovisual conjunta: texto a audio-vídeo, imagen a audio-vídeo, texto+imagen a audio-vídeo.
- Síntesis sincronizada de audio y vídeo dentro de un mismo modelo.
- Soporte multilingüe de prompts en 9 idiomas (en, de, es, fr, ja, ko, zh, it, pt).
- Pipelines multietapa con upscalers espaciales y temporales para mayor resolución y FPS.
- Modo destilado de 8 pasos con CFG=1 para inferencia acelerada.

## Casos de uso

- Creación de vídeos publicitarios con audio nativo: el modelo genera vídeo y sonido sincronizados a partir de texto, evitando la necesidad de componer pistas de audio por separado en la producción.
- Doblaje y localización audiovisual: mediante video-to-audio y audio-to-audio se puede regenerar o adaptar la banda sonora de un clip manteniendo la sincronización con la imagen.
- Generación de clips para redes sociales a partir de una imagen fija: image-to-video permite animar fotos o ilustraciones con sonido, útil para creadores que parten de material estático.
- Prototipado de escenas para previsualización cinematográfica: text-to-video y video-to-video permiten explorar variaciones de una escena o plano sin rodaje.
- Posproducción con upscaling multietapa: los upscalers espaciales (x2, x1.5) y temporal (x2) permiten escalar latentes para entregar mayor resolución y mayor tasa de fotogramas en flujos profesionales.
- Personalización de estilo o apariencia con LoRAs: el modelo base entrenable y la herramienta ltx-trainer facilitan ajustes de movimiento, estilo o semejanza en menos de una hora en muchos casos.
- Integración en pipelines de difusión con Diffusers y ComfyUI: disponible como pipeline image-to-video y con nodos LTXVideo integrados en ComfyUI para flujos de trabajo locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por tamaño (22B parámetros en bf16) se requiere hardware de gama alta; el repositorio completo ocupa 156 GB, aunque la inferencia con el checkpoint destilado y cuantizaciones reduzca el requisito.
- GPUs recomendadas: no especificadas en la información disponible; por el tamaño del modelo, se espera hardware tipo A100/H100 o GPUs con VRAM elevada.
- ¿Cabe en consumer GPU?: no disponible; no se indica compatibilidad con GPUs de consumo.
- Opciones de despliegue: PyTorch (repositorio LTX-2 con ltx-pipelines), ComfyUI (nodos LTXVideo), soporte de Diffusers anunciado como "coming soon".
- Latencia y throughput: no disponibles. El checkpoint destilado ejecuta 8 pasos con CFG=1, lo que reduce el coste de inferencia respecto al modelo completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Audio sincronizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.3 (DewTechAI) | 22B | No disponible | Sí (modelo conjunto) | ltx-2-community-license-agreement | Hugging Face, demo web, código en GitHub |
| LTX-2 (Lightricks) | No disponible | No disponible | Sí | Licencia propia | Hugging Face (Lightricks/LTX-2) |
| Otros modelos de vídeo open weights | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos de benchmarks publicados que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo no está destinado ni es capaz de proporcionar información factual.
- Como modelo estadístico puede amplificar sesgos sociales existentes.
- Puede fallar al generar vídeos que coincidan perfectamente con los prompts; el seguimiento del prompt depende en gran medida del estilo de redacción.
- Puede generar contenido inapropiado u ofensivo.
- Cuando genera audio sin habla, la calidad del audio puede ser inferior.
- Las dimensiones de ancho y alto deben ser divisibles por 32 y el número de fotogramas por 8 + 1; en caso contrario hay que rellenar con -1 y recortar.
- El modelo declara inglés como idioma principal, aunque acepta prompts en 9 idiomas; la calidad multilingüe no está garantizada.
- Uso comercial sujeto a la ltx-2-community-license-agreement; conviene revisar las condiciones antes de desplegar en producción.
- El soporte en Diffusers está anunciado pero aún no disponible, lo que puede limitar la integración.
- El repo pertenece a DewTechAI y es una réplica/derivado; se recomienda verificar la procedencia frente al repositorio oficial de Lightricks.

## Enlaces

- Hugging Face (DewTechAI/LTX-2.3): https://huggingface.co/DewTechAI/LTX-2.3
- Hugging Face (LTX-2 original): https://huggingface.co/Lightricks/LTX-2
- Paper LTX-2: https://huggingface.co/papers/2601.03233
- Repositorio GitHub LTX-2: https://github.com/Lightricks/LTX-2
- Licencia: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2
- Pipeline ltx-pipelines: https://github.com/Lightricks/LTX-2/blob/main/packages/ltx-pipelines/README.md
- Entrenador ltx-trainer: https://github.com/Lightricks/LTX-2/blob/main/packages/ltx-trainer/README.md
- Demo (app): https://app.ltx.studio/ltx-2-playground/i2v
- API Playground: https://console.ltx.video/playground/
- Documentación ComfyUI: https://docs.ltx.video/open-source-model/integration-tools/comfy-ui
- Guía de prompting: https://ltx.video/blog/how-to-prompt-for-ltx-2
- Vídeo de presentación: https://youtu.be/o-7us-BR_gQ
