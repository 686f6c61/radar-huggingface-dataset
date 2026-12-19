# leogaudin/seedvr2-7b-4bit-mlx

## Resumen

SeedVR2-7B-4bit-MLX es una conversión cuantizada a 4 bits en formato MLX del modelo SeedVR2-7B de ByteDance Seed, orientada a superresolución y restauración de imágenes y vídeo en macOS. El repositorio, publicado por el usuario leogaudin, empaqueta los pesos en el layout de `mlx-gen` para ser consumidos por MLX Swift desde una aplicación nativa de Mac llamada OpenRestore, que restaura y amplía fotografías localmente. La relevancia de esta ficha radica en que documenta un caso de cuantización de un transformer de 7.000 millones de parámetros para inferencia en Apple Silicon, con el objetivo de ejecutar tareas de image-to-image sin depender de servicios en la nube.

El modelo base es un transformer de difusión para restauración de vídeo e imagen (SeedVR2-7B), acompañado de un autoencoder de vídeo (VAE) cuyas capas de atención también se cuantizan a 4 bits. El repositorio ocupa 5,1 GB e incluye tres ficheros safetensors para el transformer, un fichero para el VAE y un embedding de prompt fijo de dimensiones 58 × 5120. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para restauracion de imagen/video (SeedVR2) con VAE de video |
| Parametros totales | 7B (segun nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (group size 64) en transformer y capas de atencion del VAE |
| Idiomas soportados | No disponible (modelo de imagen, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en layout MLX (`transformer/0.safetensors`, `1.safetensors`, `2.safetensors`, `vae/0.safetensors`, `pos_emb.safetensors`) |

## Arquitectura y entrenamiento

SeedVR2-7B es un modelo de difusión basado en transformer para restauración y superresolución de vídeo e imagen, desarrollado por ByteDance Seed. La conversión aquí presentada mantiene la arquitectura del modelo base, pero cuantiza el transformer principal a 4 bits con tamaño de grupo 64 y aplica la misma cuantización a las capas de atención del autoencoder de vídeo (VAE). Los pesos no han sido modificados respecto a la conversión previa de AbstractFramework (`AbstractFramework/seedvr2-7b-4bit`), y el embedding de prompt fijo (58 × 5120) proviene de `mlx-gen`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta ficha es la propia cuantización a 4 bits con group size 64 para MLX, que reduce el peso del transformer de 7B a un tamaño manejable en memoria unificada de Apple Silicon, permitiendo inferencia local en macOS mediante MLX Swift.

## Capacidades

- Superresolución de imágenes: ampliación de fotografías con restauración de detalle.
- Restauración de fotos: corrección de artefactos, ruido y degradaciones en imágenes.
- Procesamiento image-to-image: pipeline declarado en la model card (`image-to-image`).
- Procesamiento de vídeo: el VAE incluido es un autoencoder de vídeo, lo que sugiere soporte para restauración de fotogramas o clips.
- Inferencia local en macOS: integración con MLX Swift para ejecución en Apple Silicon.
- Uso de prompt fijo: el modelo emplea un embedding de prompt fijo entrenado (58 × 5120), no texto libre.
- No disponible: tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües o modos de pensamiento (no aplican a un modelo de imagen).

## Casos de uso

- Restauración de fotografías antiguas en local: la app OpenRestore usa el modelo para reparar y ampliar fotos escaneadas sin enviar imágenes a la nube, aprovechando la cuantización 4-bit para caber en memoria unificada de Mac.
- Ampliación de imágenes para impresión: superresolución de fotografías de baja resolución antes de imprimirlas en formatos grandes, con el transformer de 7B aportando detalle reconstruido.
- Limpieza de archivos fotográficos personales: procesamiento por lotes de imágenes con ruido, compresión JPEG o artefactos de escaneo, ejecutado íntegramente en el equipo del usuario.
- Restauración de fotogramas de vídeo: uso del VAE de vídeo incluido para mejorar fotogramas individuales o clips cortos en flujos de postproducción doméstica.
- Integración en aplicaciones macOS nativas: desarrolladores que usan MLX Swift pueden empaquetar el modelo en apps de escritorio para tareas de image-to-image sin servidor.
- Prototipado de pipelines de restauración: investigadores que necesitan evaluar SeedVR2-7B en Apple Silicon sin descargar los pesos completos en precisión original, gracias a la reducción a 4 bits.
- Privacidad en tratamiento de imágenes médicas o documentales: al ejecutarse en local, evita la exposición de material sensible a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 5,1 GB en disco; en inferencia se requiere memoria adicional para activaciones y el VAE, por lo que se estima un mínimo práctico de 8-12 GB de memoria unificada, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (series M1/M2/M3/M4); no se especifican modelos concretos en la información disponible.
- Cabe en GPU consumer: sí, en equipos Apple Silicon con al menos 8-16 GB de memoria unificada; no está pensado para GPUs NVIDIA (formato MLX).
- Opciones de despliegue: MLX y MLX Swift (librería declarada `mlx`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeedVR2-7B-4bit-MLX (este) | 7B (4-bit) | No disponible | MLX safetensors | Apache-2.0 | Hugging Face (leogaudin) |
| ByteDance-Seed/SeedVR2-7B | 7B | No disponible | safetensors (original) | Apache-2.0 | Hugging Face |
| AbstractFramework/seedvr2-7b-4bit | 7B (4-bit) | No disponible | MLX safetensors | Apache-2.0 (heredada) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de imagen, no de texto: no soporta generación de texto, código ni razonamiento; las etiquetas de idioma no aplican.
- Dependencia de MLX: los pesos están en formato MLX y no son directamente utilizables en ecosistemas CUDA/PyTorch sin reconversión.
- Prompt fijo: el modelo usa un embedding de prompt fijo (58 × 5120), lo que limita el control mediante texto libre.
- Cuantización 4-bit: puede introducir pérdida de calidad frente al modelo base en precisión completa; no se documentan métricas de degradación.
- Repositorio de terceros: los pesos son una réplica de la conversión de AbstractFramework mantenida a una revisión fija; la autoría original corresponde a ByteDance Seed.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de la conversión original.
- Sin datos de sesgos: no se documentan sesgos conocidos para este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/leogaudin/seedvr2-7b-4bit-mlx
- Modelo base: https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- Conversión 4-bit original: https://huggingface.co/AbstractFramework/seedvr2-7b-4bit
- Repositorio mlx-gen: https://github.com/lpalbou/mlx-gen
