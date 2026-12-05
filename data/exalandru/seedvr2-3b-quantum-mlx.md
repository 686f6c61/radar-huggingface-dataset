# exalandru/SeedVR2-3B-Quantum-MLX

## Resumen

SeedVR2-3B-Quantum-MLX es una conversión no oficial del modelo de restauración de vídeo SeedVR2-3B de ByteDance Seed al formato MLX, cuantizado en tres precisiones (8, 6 y 4 bits) para su ejecución en Apple Silicon. SeedVR2 es un modelo de difusión de un solo paso para restauración y superresolución de vídeo, presentado en el artículo arXiv 2506.05301, que combina un transformer de difusión (DiT) de 3B parámetros con un VAE de 0,50 GB. Este repositorio no entrena ni ajusta el modelo: únicamente convierte los pesos oficiales en fp32 a bf16 safetensors y aplica cuantización afín de MLX a las capas lineales de los bloques transformer.

La relevancia de esta ficha radica en que permite ejecutar un modelo de restauración de vídeo de 3B parámetros en memoria unificada de 16 GB, algo imposible con el checkpoint original en fp32. Las tres variantes (q8, q6, q4) comparten el mismo VAE en fp16 y se distribuyen a través del almacén de modelos de las aplicaciones Quantum Suite (Quantum Video Upscaler y Quantum Image Upscaler). No es un reemplazo directo para PyTorch ni diffusers.

El modelo base es propiedad de ByteDance Seed y se distribuye bajo licencia Apache 2.0. Esta conversión mantiene la misma licencia y añade un aviso de atribución y cambios en el archivo NOTICE. El repositorio tiene 9,0 GB de tamaño total y, en el momento de la consulta, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) de un solo paso con VAE asociado; restauración de vídeo |
| Parametros totales | 3B (modelo base SeedVR2-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (q8), 6 bits (q6), 4 bits (q4); cuantización afín MLX con group size 64 |
| Idiomas soportados | No disponible (modelo de vídeo, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 para el DiT no cuantizado; uint32 empaquetado + bfloat16 para escalas y sesgos en las capas cuantizadas; VAE en fp16) |

## Arquitectura y entrenamiento

El modelo base SeedVR2-3B es un transformer de difusión (DiT) de 3B parámetros diseñado para restauración de vídeo en un solo paso, según el artículo "SeedVR2: One-Step Video Restoration via Diffusion Adversarial Post-Training" (arXiv 2506.05301). La arquitectura combina el DiT con un VAE de 0,50 GB que codifica y decodifica el vídeo. El entrenamiento original incluye post-entrenamiento adversarial sobre difusión, según el título del paper, aunque esta conversión no aporta detalles adicionales sobre el dataset, el número de tokens o las técnicas de RLHF/DPO.

Esta conversión concreta no realiza entrenamiento, fine-tuning ni merging. El checkpoint oficial en fp32 (`seedvr2_ema_3b.pth`) se convierte a bf16 safetensors, y las capas lineales de los bloques transformer (`attn.proj_qkv`, `attn.proj_out`, `mlp.*`) se cuantizan con cuantización afín de MLX a 8, 6 o 4 bits con group size 64, empaquetando los pesos en uint32 y manteniendo escalas y sesgos en bfloat16. El resto de tensores del DiT permanecen en bfloat16. El VAE se re-guarda en float16. Los nombres de los tensores son los oficiales.

## Capacidades

- Restauración y superresolución de vídeo en un solo paso mediante difusión.
- Procesamiento de vídeo a vídeo (pipeline `video-to-video`).
- Ejecución en Apple Silicon mediante MLX, con memoria unificada.
- Tres niveles de cuantización para ajustar el uso de memoria (q8, q6, q4).
- Integración con las aplicaciones Quantum Suite (Quantum Video Upscaler, Quantum Image Upscaler) a través de su almacén de modelos compartido.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües ni de texto; es un modelo específico de vídeo.
- No se documentan modos especiales como thinking mode, visión o audio más allá del procesamiento de vídeo.

## Casos de uso

- Restauración de vídeo doméstico antiguo: el modelo puede eliminar ruido, artefactos de compresión y desenfoque en grabaciones VHS digitalizadas, ejecutándose en un Mac con 16 GB de memoria unificada gracias a la variante q4 (2,50 GB de descarga total).
- Superresolución de vídeo para archivo: permite aumentar la resolución de material de archivo histórico o de bajo bitrate, con la variante q8 (4,16 GB) para máxima fidelidad cuando la memoria lo permite.
- Postproducción en portátiles Apple: editores que trabajan en MacBook Pro pueden aplicar restauración de vídeo local sin GPU dedicada, usando q6 (3,33 GB) como equilibrio entre calidad y consumo de memoria.
- Mejora de vídeo para redes sociales: creadores que necesitan limpiar clips de baja calidad antes de publicarlos, con procesamiento local y sin subir material a servicios en la nube.
- Restauración de vídeo de vigilancia o cámaras de baja resolución: el modelo puede mejorar la legibilidad de grabaciones con ruido y artefactos, ejecutándose en un Mac mini o Mac Studio con memoria unificada de 16 GB.
- Prototipado e investigación en restauración de vídeo: investigadores que quieren evaluar SeedVR2 en hardware Apple sin acceso a GPU NVIDIA, usando las variantes cuantizadas para pruebas rápidas y comparar con el checkpoint original.
- Integración en flujos de trabajo de Quantum Suite: usuarios de las aplicaciones Quantum Video Upscaler e Image Upscaler pueden instalar estas variantes desde el almacén de modelos compartido para restaurar vídeo e imagen en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que cada variante se cargó y ejecutó de extremo a extremo en un clip corto de prueba (smoke test), sin evaluación de calidad publicada.

## Requisitos de hardware

- VRAM estimada: memoria unificada recomendada de 16 GB para las tres variantes (q8, q6, q4).
- Tamaño de descarga total por variante: q8 4,16 GB (DiT 3,66 GB + VAE 0,50 GB); q6 3,33 GB (DiT 2,83 GB + VAE 0,50 GB); q4 2,50 GB (DiT 2,00 GB + VAE 0,50 GB).
- GPU recomendadas: Apple Silicon con memoria unificada de 16 GB o superior (MacBook Pro, Mac mini, Mac Studio con chips de la familia M). No se documentan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 16 GB de memoria unificada; no se indica compatibilidad con GPU de consumo NVIDIA.
- Opciones de despliegue: exclusivamente mediante las aplicaciones Quantum Suite (Quantum Video Upscaler, Quantum Image Upscaler) y su almacén de modelos; no es compatible con vLLM, llama.cpp, Ollama, TGI ni diffusers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeedVR2-3B-Quantum-MLX (esta ficha) | 3B | No disponible | MLX safetensors cuantizado (8/6/4 bits) | Apache 2.0 | Hugging Face, solo Quantum Suite |
| ByteDance-Seed/SeedVR2-3B (original) | 3B | No disponible | PyTorch fp32 (.pth) | Apache 2.0 | Hugging Face, PyTorch |
| Otros modelos de restauracion de video | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada, por lo que la comparación se limita a parámetros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Conversión no oficial: no es una release de ByteDance Seed; los pesos se convierten desde el checkpoint oficial, pero la calidad tras la cuantización no está evaluada.
- Sin evaluación de calidad publicada: solo se realizó un smoke test en un clip corto; no hay métricas de PSNR, SSIM ni comparaciones con el modelo original.
- Cuantización agresiva: las variantes q6 y q4 pueden degradar la calidad de restauración frente al checkpoint fp32; no se documenta el impacto real.
- Dependencia de Quantum Suite: los archivos no son un reemplazo directo para PyTorch ni diffusers; solo se cargan mediante las aplicaciones Quantum Suite y su almacén de modelos.
- Limitación de hardware: diseñado exclusivamente para Apple Silicon con MLX; no funciona en GPU NVIDIA, AMD ni en CPU convencional.
- Memoria: requiere 16 GB de memoria unificada recomendada, lo que excluye equipos Apple con menos memoria.
- Idiomas: no aplica, al ser un modelo de vídeo; no se documentan sesgos lingüísticos.
- Riesgo de alucinación: no aplica en el sentido textual, pero la difusión puede generar detalles inexistentes en la restauración de vídeo.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con la atribución upstream y la declaración de cambios.
- Fecha de creación del repositorio: 2026-12-05, según los metadatos; verificar la vigencia y posibles actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/SeedVR2-3B-Quantum-MLX
- Modelo base: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Repositorio GitHub de SeedVR2: https://github.com/ByteDance-Seed/SeedVR
- Artículo arXiv: https://arxiv.org/abs/2506.05301
- Conversor Quantum Video Upscaler: https://github.com/exalandru/Quantum-Video-Upscaler
