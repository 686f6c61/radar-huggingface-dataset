# Denoche/ComfyUI-TaoMate-RefVSR

## Resumen

TaoMate-RefVSR para ComfyUI es un adaptador LoRA de superresolucion de video construido sobre el modelo MiniMax H3 (variante Ref2VA), publicado por el usuario Denoche como conversion comunitaria del lanzamiento original de TaoLiveAIGC. Resuelve un problema concreto: escalar video de baja resolucion a alta resolucion en dos pasos de muestreo, usando opcionalmente fotos de referencia o un fotograma inicial en alta definicion para guiar la restauracion de detalle.

El paquete incluye dos LoRA alternativos (uno PCA r16 de 155 MB en BF16 y uno original de rango 128 en FP32 de 2,48 GB) y un upsampler latente compartido de 1,38 GB en FP32. El repositorio ocupa 4,0 GB en total y la pipeline declarada es video-to-video. Es relevante para flujos de postproduccion y restauracion de video dentro de ComfyUI, siempre que el usuario cumpla con las restricciones territoriales y de uso de la licencia MiniMax H3 Community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base MiniMax H3 Ref2VA; incluye upsampler latente con capa residual espacial adicional |
| Parametros totales | No disponible (el LoRA original contiene 416 matrices entrenadas en FP32; el PCA r16 comprime 208 actualizaciones a rango 16) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (PCA r16) y FP32 (LoRA original y upsampler); el checkpoint base recomendado para PCA r16 es INT8 ConvRot |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community (uso solo para investigacion academica y demostracion; excluye Union Europea, Reino Unido, Republica de Corea y Estados Unidos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Es un adaptador LoRA para el modelo de difusion MiniMax H3 en su variante Ref2VA, orientado a video-to-video con restauracion guiada por referencias. El LoRA original conserva 416 matrices aprendidas en FP32 con nombres de tensor de ComfyUI y valores alpha explicitos. La variante PCA r16 es un derivado separado que aplica una correccion de calibracion basada en 32 direcciones principales de activacion y una SVD truncada sobre cada una de las 208 actualizaciones, calibrada para el merge BF16 y la recuantizacion INT8 del checkpoint `minimax_h3_ref2va_pruned_int8_convrot.safetensors`.

El upsampler latente compartido es el archivo original renombrado y anade una capa residual espacial extra que el nodo nativo de MiniMax H3 no gestiona por si solo; por eso requiere el nodo especifico `TaoMate · Load H3 Latent Upscale Model`. No se han publicado datos sobre el dataset de entrenamiento, numero de tokens ni si hubo etapas de RLHF o DPO.

## Capacidades

- Superresolucion de video en dos pasos de muestreo, con factor de escala configurable (el ejemplo duplica ancho y alto a 24 fps).
- Restauracion guiada por imagen de referencia unica, por segunda referencia opcional o por fotograma inicial en alta definicion.
- Preservacion del audio de origen durante el proceso de escalado.
- Flujo video-to-video con soporte de video solo (sin referencia) mediante bypass del nodo de carga de imagen.
- Integracion nativa con ComfyUI mediante nodos de carga de LoRA (estandar o Bypass) y nodo de upscale latente.
- No se documentan capacidades de generacion de texto, razonamiento, codigo ni tool calling; el modelo es exclusivamente de video.

## Casos de uso

- Restauracion de archivo audiovisual: escalar metraje de 854 x 480 a 2560 x 1440 con `scale` a 3, manteniendo el audio original, para recuperar material historico o de baja calidad.
- Postproduccion de video vertical para redes: duplicar resolucion de clips rodados en movil con un fotograma inicial en HD como guia de detalle.
- Mejora de material de vigilancia o camaras de baja resolucion: aplicar el LoRA en modo video solo (bypass de la imagen de referencia) para recuperar detalle sin necesidad de fotos adicionales.
- Flujos de upscaling por lotes en ComfyUI: automatizar el pipeline con el workflow JSON de ejemplo y el nodo de upscale latente para procesar colecciones completas.
- Restauracion guiada por referencia: usar una foto de alta calidad del mismo sujeto o escena para dirigir la reconstruccion de detalle en planos concretos.
- Prototipado academico de tecnicas de superresolucion con difusion: el LoRA PCA r16 permite experimentar con un checkpoint INT8 mucho mas ligero que el original, siempre dentro del territorio permitido por la licencia.
- Integracion en pipelines de edicion con ComfyUI: encadenar el nodo de upscale latente con otros nodos nativos de MiniMax H3 para flujos de video-to-video mas complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 4,0 GB y el checkpoint base recomendado es INT8 ConvRot, lo que sugiere que la carga completa depende del modelo MiniMax H3 subyacente y de los VAE de video y audio.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el uso de un checkpoint INT8 pruned sugiere que el autor busca reducir huella de memoria, pero no se confirma que quepa en GPUs consumer.
- Opciones de despliegue: ComfyUI con el plugin ComfyUI-TaoMate-RefVSR; requiere los archivos base de MiniMax H3 (checkpoint Ref2VA, text encoder Qwen3-VL y VAE de video y audio) en las carpetas correspondientes de `ComfyUI/models/`.
- Latencia y throughput: no disponibles. El modo Bypass puede ralentizar el muestreo segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TaoMate-RefVSR (este) | LoRA r16 BF16 (155 MB) o r128 FP32 (2,48 GB) + upsampler 1,38 GB | No disponible | No disponible | minimax-h3-community (restringida por territorio) | Hugging Face, ComfyUI |
| TaoLiveAIGC/TaoMate-RefVSR (original) | LoRA 1550-raw FP32 | No disponible | No disponible | Prohibe uso comercial | Hugging Face |
| MiniMaxAI/MiniMax-H3 (base) | No disponible | No disponible | No disponible | MiniMax H3 Community | Hugging Face |

## Limitaciones y advertencias

- La licencia minimax-h3-community restringe el uso a investigacion academica y demostracion, y excluye expresamente la Union Europea, el Reino Unido, la Republica de Corea y Estados Unidos; descargar o usar fuera de ese territorio no esta permitido.
- El lanzamiento original de TaoLiveAIGC prohibe el uso comercial; el adaptador hereda esa restriccion.
- La variante PCA r16 esta calibrada especificamente para el checkpoint INT8 ConvRot con merge BF16; otros formatos de cuantizacion, fuerzas distintas de 1.0 o cargadores diferentes pueden dar resultados distintos.
- El modo Bypass no puede usar PCA r16 porque omite el merge para el que fue calibrado; hay que emplear el LoRA original y el nodo Load LoRA (Bypass, Model Only), lo que puede ralentizar el muestreo.
- Solo se puede usar un LoRA a la vez.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma porque el modelo no procesa texto.
- La informacion sobre requisitos de hardware y rendimiento es muy escasa; conviene validar el flujo en el entorno concreto antes de llevarlo a produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Denoche/ComfyUI-TaoMate-RefVSR
- Plugin de ComfyUI en GitHub: https://github.com/1Kynx/ComfyUI-TaoMate-RefVSR
- Workflow de ejemplo 2x: https://huggingface.co/Denoche/ComfyUI-TaoMate-RefVSR/resolve/main/example_workflows/TaoMate-H3-2x-Auto.json
- LoRA PCA r16 BF16: https://huggingface.co/Denoche/ComfyUI-TaoMate-RefVSR/resolve/main/TaoMate-RefVSR-1550-raw-PCA-r16.safetensors
- LoRA original FP32: https://huggingface.co/Denoche/ComfyUI-TaoMate-RefVSR/resolve/main/TaoMate-RefVSR-1550-raw-ComfyUI.safetensors
- Upsampler latente: https://huggingface.co/Denoche/ComfyUI-TaoMate-RefVSR/resolve/main/TaoMate-RefVSR-upsampler.safetensors
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax H3 Community: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Archivos base para ComfyUI: https://huggingface.co/Comfy-Org/MiniMax-H3/tree/main
- Checkpoint Ref2VA INT8 ConvRot: https://huggingface.co/Comfy-Org/MiniMax-H3/blob/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors
- Lanzamiento original TaoMate-RefVSR: https://huggingface.co/TaoLiveAIGC/TaoMate-RefVSR
