# ming0531/ForceEdit

## Resumen

ForceEdit es un conjunto de adaptadores LoRA de rango 16, publicados por el usuario ming0531, que habilitan edición de imagen multi-turno instruccional a largo plazo (entre 200 y 1.000 turnos consecutivos) sobre 11 backbones de edición de imagen open-weight agrupados en cuatro familias de arquitectura: DiT/MMDiT latente, DiT de doble encoder, MoT unificado sin VAE e híbridos AR + DiT. El problema que resuelve es la deriva de color acumulativa y el colapso visual que sufren los editores de rectified-flow de pocos pasos cuando se encadenan muchas ediciones sucesivas sobre una misma imagen.

La técnica propuesta, Debiased Self-Forcing (DSF), se combina con Blended-Flow Progressive Anchor Blending (PAB), un plug-in que no añade tokens extra, y permite mantener memoria O(1) sin preentrenamiento en vídeo ni crecimiento de las cachés KV. Cada LoRA se entrena sin pares de edición objetivo en menos de 1,5 horas de GPU y, cuando el backbone lo soporta, se fusiona sin sobrecoste en tiempo de ejecución.

El repositorio principal (1,2 GB) actúa como punto de entrada al zoo de modelos, que también se distribuye como repos individuales por backbone dentro de la colección ForceEdit en Hugging Face. Es relevante ahora porque aborda un cuello de botella práctico de los editores de imagen actuales: la degradación acumulada en flujos de trabajo iterativos, con evaluación centrada en métricas perceptivas y semánticas (LPIPS, CLIP-I, DINOv2, CIELAB ΔE y juicio de un VLM) además de PSNR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 sobre backbones de edición de imagen (DiT/MMDiT latente, DiT de doble encoder, MoT unificado sin VAE e híbrido AR + DiT) |
| Parametros totales | No disponible (depende del backbone; el repo principal ocupa 1,2 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (en edición de imagen, el equivalente es el número de turnos: escalado hasta 1.000 turnos consecutivos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el pipeline es image-to-image; las instrucciones textuales dependen del backbone) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos de adaptador LoRA compatibles con la librería diffusers (safetensors presumible, no confirmado en la información disponible) |

## Arquitectura y entrenamiento

ForceEdit no es un modelo único sino una familia de adaptadores LoRA de rango 16 entrenados sobre 11 backbones de edición de imagen: FLUX.2-klein-4B, FLUX.2-klein-9B, FLUX.1-Kontext-dev, flux-3-image-klein, Fibo-2.0-edit-turbo, Qwen-Image-Edit-2511, Qwen-Image-2.1-Turbo, JoyAI-Image-Edit-Diffusers, SenseNova-U1.5-8B-MoT, SenseNova-U1.6-8B-MoT y GLM-Image. Estos backbones cubren cuatro familias arquitectónicas distintas, lo que convierte al método en agnóstico respecto a la arquitectura del editor subyacente.

El entrenamiento emplea Debiased Self-Forcing (DSF), un esquema que, según la model card, no requiere pares de edición objetivo y se completa en menos de 1,5 horas de GPU por LoRA. El componente complementario es Blended-Flow Progressive Anchor Blending (PAB), un plug-in de inferencia que no añade tokens extra y que estabiliza la estructura de la imagen a lo largo de los turnos. El resultado clave es que la edición multi-turno escala a 200-1.000 turnos con memoria O(1), sin preentrenamiento en vídeo y sin que las cachés KV crezcan con el número de turnos. La evaluación se realiza sobre turnos re-codificados en espacio de píxeles (512×512; 1024×1024 nativo para el prior visual AR 32×32 de GLM-Image) con semillas compartidas por turno.

## Capacidades

- Edición de imagen instruccional multi-turno: encadenamiento de hasta 1.000 ediciones activas consecutivas sobre una misma imagen sin colapso visual ni deriva de color acumulativa.
- Edición en espacio latente (latent-only) y edición dispersa (sparse-editing), según las etiquetas del repositorio.
- Compatibilidad con Revelio y con el ecosistema de editores basados en rectified-flow de pocos pasos.
- Edición de vídeo: el repositorio incluye un componente zero-shot Video 3D-PAB y la etiqueta video-editing.
- Adaptación a 11 backbones distintos mediante LoRA de rango 16, con fusión sin sobrecoste en tiempo de ejecución cuando el backbone lo soporta.
- Evaluación asistida por VLM (Qwen3-VL-8B-Instruct) para medir calidad y preservación en escala 1-5.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso textual ni soporte multilingüe explícito.

## Casos de uso

- Edición iterativa de producto en comercio electrónico: un flujo de trabajo que aplica decenas o cientos de retoques sucesivos (color, fondo, iluminación, encuadre) sobre la misma fotografía de producto sin que la imagen se degrade; la memoria O(1) y la estabilidad estructural de PAB lo hacen adecuado para pipelines largos.
- Postproducción fotográfica por lotes: corrección de color y retoque encadenado sobre series de imágenes con instrucciones sucesivas, aprovechando que ForceEdit evita la deriva de color acumulativa que sufren los editores vanilla.
- Creación de contenido para redes sociales: generación de variantes sucesivas de una misma escena (cambios de vestuario, fondo o estilo) manteniendo la geometría de la escena y los detalles finos, como se ilustra en la comparativa de 1.000 turnos.
- Edición de vídeo zero-shot: aplicación del plug-in Video 3D-PAB para mantener coherencia temporal en secuencias editadas sin preentrenamiento específico en vídeo.
- Investigación en edición de imagen multi-turno: uso de los checkpoints y del dataset MagicBrush-80 como referencia reproducible para comparar métodos de edición iterativa con métricas perceptivas y semánticas.
- Integración en pipelines de difusión con diffusers: los LoRA se cargan sobre backbones populares (FLUX, Qwen-Image, GLM-Image, SenseNova) y pueden fusionarse para inferencia sin sobrecoste adicional.
- Prototipado en entornos con GPU limitada: el entrenamiento de cada LoRA en menos de 1,5 horas de GPU y la memoria O(1) en inferencia facilitan la adaptación a backbones concretos sin infraestructura de vídeo.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa parcial en la información proporcionada (la tabla aparece truncada en el fragmento disponible). Los datos visibles son los encabezados de evaluación: LME-15 LPIPS (Vanilla → ForceEdit), LME-15 PSNR (Vanilla → ForceEdit), T200 LPIPS (Vanilla → ForceEdit), T200 CLIP-I (Vanilla → ForceEdit), T200 DINO (Vanilla → ForceEdit), VLM Quality/Preservation (ForceEdit) y latencia exclusiva de GPU (ForceEdit). Los valores numéricos por backbone no están disponibles en el fragmento proporcionado.

La comparativa cualitativa de la model card indica que, en 1.000 ediciones activas consecutivas sobre FLUX.2-klein-9B con re-codificación en espacio de píxeles a 768×768, los métodos Vanilla, Emu Edit (CVPR24), VAE-LFA, FreqEdit (CVPR26) y los editores de tokens dispersos SpotEdit (CVPR26) y Revelio (arXiv 2026.12.07) se degradan, derivan hacia artefactos neón o pierden la geometría de la escena; PAB solo estabiliza la estructura con un ligero cambio de tono, mientras que ForceEdit completo preserva el panelado, las tablas del suelo, la geometría del sombrero y el trazo nítido hasta el turno 1.000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del backbone (los backbones van de 4B a 9B de parámetros según los nombres de modelo). El LoRA de rango 16 añade una sobrecarga mínima y, cuando se fusiona, el coste en tiempo de ejecución es cero.
- GPU recomendadas: no especificadas en la información disponible. El entrenamiento de cada LoRA requiere menos de 1,5 horas de GPU, lo que sugiere que es viable en GPUs de gama alta consumer o profesional.
- Cabe en GPU consumer: no confirmado; los backbones de 4B-9B con cuantización podrían caber en GPUs de 24 GB como la RTX 4090, pero no hay datos oficiales en la información proporcionada.
- Opciones de despliegue: librería diffusers (indicada en los metadatos del repositorio). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que son herramientas orientadas a modelos de lenguaje.
- Latencia y throughput: la model card reporta latencia exclusiva de GPU por backbone en su tabla de benchmarks, pero los valores no están disponibles en el fragmento proporcionado.
- Demo: existe un Space ZeroGPU en Hugging Face para probar el modelo sin hardware local.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / turnos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForceEdit | LoRA sobre 11 backbones de edición de imagen | Depende del backbone (4B-9B) | Hasta 1.000 turnos, memoria O(1) | Apache-2.0 | Hugging Face (repo principal + colección por backbone) |
| Emu Edit (CVPR24) | Editor de imagen instruccional | No disponible | No disponible; se degrada en la comparativa de 1.000 turnos | No disponible | Baseline comparado en la model card |
| FreqEdit (CVPR26) | Editor de imagen | No disponible | No disponible; se degrada en la comparativa de 1.000 turnos | No disponible | Baseline comparado en la model card |
| SpotEdit (CVPR26) | Editor de tokens dispersos | No disponible | No disponible; se degrada en la comparativa de 1.000 turnos | No disponible | Baseline comparado en la model card |
| Revelio (arXiv 2026.12.07) | Editor de tokens dispersos | No disponible | No disponible; se degrada en la comparativa de 1.000 turnos | No disponible | Baseline comparado en la model card; ForceEdit es compatible con Revelio |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se documenta específicamente para edición de imagen; la model card señala que los métodos comparados pierden geometría y derivan hacia artefactos, pero no cuantifica errores semánticos de ForceEdit.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el rendimiento multilingüe de las instrucciones depende del backbone subyacente.
- Restricciones de licencia: el repositorio se publica bajo Apache-2.0, pero los backbones tienen licencias propias (por ejemplo, los modelos FLUX de Black Forest Labs tienen licencias específicas) que deben verificarse antes de uso comercial.
- Caveat para producción: los resultados de la comparativa de 1.000 turnos se obtienen con re-codificación en espacio de píxeles, semillas compartidas por turno y latencia medida en GPU exclusiva; las condiciones de producción pueden diferir.
- La tabla de benchmarks del repositorio principal está truncada en la información disponible, por lo que no se pueden verificar los valores numéricos por backbone.
- El modelo se distribuye como adaptadores LoRA, no como checkpoint completo: requiere cargar el backbone correspondiente y la versión de diffusers compatible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ming0531/ForceEdit
- Paper (arXiv): https://arxiv.org/abs/2612.16323
- Página del paper en Hugging Face: https://huggingface.co/papers/2612.16323
- Página del proyecto: https://ming053l.github.io/ForceEdit/
- Leaderboard interactivo: https://ming053l.github.io/ForceEdit/#leaderboard
- Demo en vivo (Space ZeroGPU): https://huggingface.co/spaces/ming0531/ForceEdit
- Colección ForceEdit: https://huggingface.co/collections/ming0531/forceedit-6b1a75d1be8386b11617dc6f
- Código en GitHub: https://github.com/ming053l/ForceEdit
- Video 3D-PAB: https://huggingface.co/ming0531/ForceEdit-Video-3D-PAB
- Dataset MagicBrush-80: https://huggingface.co/datasets/ming0531/ForceEdit-MagicBrush-80
