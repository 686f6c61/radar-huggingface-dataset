# beycanai/video-models

## Resumen

`beycanai/video-models` es un repositorio de agregación de pesos para generación, edición, escalado y sonorización de vídeo, empaquetados como archivos `safetensors` de un solo fichero (single-file) para su uso en ComfyUI. Lo publica el usuario de Hugging Face beycanai y no contiene un modelo entrenado por el autor, sino una recopilación de checkpoints de terceros copiados sin modificar (salvo las filas marcadas como *modified*) y organizados según la estructura de carpetas `models/` de ComfyUI.

El repositorio agrupa las familias Wan 2.2 (texto a vídeo, imagen a vídeo, animate, speech-to-video y edición), Wan 2.1 (SCAIL-2 y LoRAs de destilación), LTX-2.3 y otros módulos auxiliares: codificadores de texto, codificadores de audio (wav2vec2), VAEs, CLIP Vision, LoRAs y checkpoints complementarios. El conjunto de piezas permite construir flujos completos de vídeo en ComfyUI con el nodo personalizado ComfyUI-BCVideoNodes.

Es relevante ahora porque las familias Wan 2.2 y LTX son de las más utilizadas para generación de vídeo open source, pero su despliegue requiere combinar checkpoints base, LoRAs de destilación, codificadores y VAEs cuyos formatos y cuantizaciones (INT8 ConvRot, bf16, fp16) están dispersos entre múltiples repositorios. Este repositorio unifica esas piezas y aporta 295,6 GB de pesos listos para descargar, con unas 3.941 descargas registradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de modelos de difusión (familias Wan 2.2, Wan 2.1 y LTX-2.3) y codificadores auxiliares (UMT5-XXL, CLIP Vision ViT-H, wav2vec2, VAE) |
| Parámetros totales | No disponible como cifra única: el repositorio contiene múltiples checkpoints, principalmente de 14B (Wan 2.2 t2v/i2v/s2v/animate) y un transformer de 22B (LTX-2.3) |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica (modelos de difusión para vídeo); no disponible |
| Tipos de cuantización | INT8 ConvRot, bf16, fp16, fp32 |
| Idiomas soportados | No disponibles en la metadata; los codificadores de audio incluidos cubren inglés (`wav2vec2_large_english`) y chino `zh-cn` (`wav2vec2_large_xlsr53_zh_cn`) |
| Licencia | `other` en el repositorio; cada archivo mantiene la licencia de su origen (Apache-2.0, MIT, LTX-2 Community License) según la tabla de la model card; los textos están en `licenses/` |
| Formato de pesos | safetensors (single-file para ComfyUI); el repo incluye además LoRAs en fp16/bf16, módulos S2V en bf16 e INT8 ConvRot |

## Arquitectura y entrenamiento

El repositorio no entrena ni define arquitecturas propias: reempaqueta checkpoints de difusión para vídeo. La familia Wan 2.2 es un modelo de difusión en dos etapas con un transformer de ruido alto y otro de ruido bajo (high noise / low noise) de 14B cada uno, disponible en variantes T2V, I2V, Animate (con versión distill) y S2V (speech-to-video, que añade un módulo adicional y usa codificadores de audio wav2vec2 para condicionar la generación por voz). La variante Wan 2.2 edit incluye los modelos Bernini-R de ByteDance. Wan 2.1 aparece en la variante SCAIL-2 (MIT, zai-org) con LoRAs de DPO y relight. LTX-2.3 aporta un transformer de 22B en versión dev, más una proyección de texto.

Los pesos se ofrecen mayoritariamente en cuantización INT8 ConvRot (rotación de canales para INT8) para reducir memoria, junto con LoRAs de destilación de pasos (lightx2v, rank 64, 4 pasos) que permiten inferencia en pocos pasos en lugar del muestreo completo, y LoRAs Stable-Video-Infinity v2 (rank 128, MIT) para I2V de Wan 2.2. Algunos archivos están modificados respecto al origen (conversión a safetensors de checkpoints `.ckpt`, conversión a fp16 y eliminación de la cabeza CTC de wav2vec2). No se dispone de datos sobre volumen de entrenamiento, composición del dataset ni uso de RLHF/DPO en los modelos base.

## Capacidades

- Generación de vídeo texto a vídeo (Wan 2.2 T2V 14B high/low noise, con LoRAs de destilación a 4 pasos).
- Generación de vídeo imagen a vídeo (Wan 2.2 I2V 14B, con LoRAs lightx2v y Stable-Video-Infinity v2).
- Animación de personajes: Wan 2.2 Animate 14B y versión distill.
- Speech-to-video: Wan 2.2 S2V 14B con módulo S2V y codificadores de audio en inglés y chino.
- Edición de vídeo mediante los modelos Bernini-R (Wan 2.2 edit).
- Edición y reiluminación con Wan 2.1 SCAIL-2 y sus LoRAs DPO y relight.
- Generación de vídeo con LTX-2.3 (transformer 22B dev y proyección de texto).
- Escalado de vídeo (VSR): la model card menciona Kandinsky 6.0 VSR 2.0 y FlashVSR+ con el VAE de Wan 2.1.
- Sonorización vídeo a audio: HunyuanVideo-Foley.
- Control de identidad y pose: Stand-In (Wan 2.2 T2V con checkpoints fp32 converted) y CoInteract (checkpoint y checkpoint_pose, con codificador de audio `zh-cn`).
- Uso de LoRAs de pasos reducidos (lightx2v 4-step) para acelerar la inferencia.
- Integración en ComfyUI mediante ComfyUI-BCVideoNodes, con descarga automática de ciertos módulos (Kandinsky 6.0 VSR 2.0, FlashVSR+, HunyuanVideo-Foley, Stand-In, CoInteract y el módulo S2V de Wan 2.2).

## Casos de uso

- Generación de vídeo publicitario corto: con Wan 2.2 T2V 14B en INT8 ConvRot y las LoRAs lightx2v de 4 pasos se pueden producir clips en few-step sampling sobre una GPU de 24-32 GB, útil para prototipos de anuncios y contenido para redes.
- Animación de retratos o personajes a partir de una imagen: Wan 2.2 I2V y Animate permiten animar retratos con movimiento controlado; las LoRAs Stable-Video-Infinity v2 añaden coherencia temporal en I2V.
- Doblaje o locución animada: Wan 2.2 S2V 14B, junto con los codificadores wav2vec2 en inglés y chino, genera vídeo de un hablante sincronizado con audio; adecuado para vídeo educativo o explicativo con locución.
- Escalado y mejora de material antiguo: VSR (Kandinsky 6.0 VSR 2.0, FlashVSR+) permite aumentar la resolución de vídeo generado o de archivo; requiere el VAE de Wan 2.1.
- Sonorización de vídeo mudo: HunyuanVideo-Foley añade efectos de sonido y ambiente a vídeo existente sin pista de audio, útil en postproducción ligera y edición de contenido.
- Edición y reiluminación de planos: SCAIL-2 (Wan 2.1) con LoRAs relight y DPO permite modificar iluminación y ajustar cambios de plano; Bernini-R (Wan 2.2 edit) cubre edición sobre secuencias de 14B.
- Integración en pipelines de producción con ComfyUI: al estar todo en formato single-file y con la estructura `models/`, `hf download beycanai/video-models --local-dir ComfyUI/models` deja el entorno listo para flujos reproducibles vía API de ComfyUI.
- Prototipado de agentes creativos: Stand-In (T2V con control de identidad) y CoInteract (pose e interacción) permiten generar vídeo con personajes consistentes en múltiples tomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como orientación estructural, un transformer de 14B en INT8 ConvRot ocupa en torno a 14-16 GB de pesos por componente, y Wan 2.2 usa dos componentes de ruido (high y low noise) por separado; LTX-2.3 22B en INT8 requiere en torno a 22-24 GB solo para el transformer. La generación de vídeo añade memoria de activaciones y KV del VAE, por lo que la VRAM total es mayor que el tamaño de los pesos.
- GPU recomendadas: no disponibles en el repositorio. Por tamaño, encajan GPU con 24 GB o más (RTX 3090/4090) para variantes INT8 con resolución y duración limitadas; para las variantes sin cuantizar de 14B o LTX-2.3 22B se necesitan GPUs de 48-80 GB (A100, H100) o descarga secuencial de módulos en ComfyUI.
- Cabe en consumer GPU: sí, en GPU de 24 GB con cuantización INT8 ConvRot y con gestión de offload de ComfyUI, siempre que se ajusten resolución, número de fotogramas y pasos.
- Opciones de despliegue: ComfyUI con ComfyUI-BCVideoNodes (vía principal documentada); al ser safetensors single-file, también son consumibles por cargadores de difusión compatibles con ese formato. No se documentan integraciones en vLLM, Ollama o TGI (no aplican a modelos de difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | beycanai/video-models | Wan-AI/Wan2.2-T2V-A14B | Kijai/LTX2.3_comfy | Comfy-Org/Wan_2.2_ComfyUI_Repackaged |
|---|---|---|---|---|
| Naturaleza | Repositorio agregador de pesos de terceros | Modelo base T2V 14B | Pesos LTX-2.3 para ComfyUI | Repackaging oficial para ComfyUI |
| Parámetros | Múltiples checkpoints (14B, 22B, codificadores) | 14B (dos componentes de ruido) | Transformer 22B | Varios checkpoints Wan 2.2 |
| Contexto | No aplica | No aplica | No aplica | No aplica |
| Cuantización | INT8 ConvRot, bf16, fp16, fp32 | Principalmente fp16/bf16 | INT8 ConvRot, bf16 | bf16/fp16 y versiones cuantizadas |
| Licencia | `other` por repo; por archivo Apache-2.0, MIT o LTX-2 Community License | Apache-2.0 | LTX-2 Community License | Apache-2.0 en las familias Wan |
| Disponibilidad | Repo único con estructura ComfyUI | Modelo oficial | Repo de Kijai | Repo oficial de Comfy-Org |
| Aportación | Unifica Wan 2.2/2.1, LTX-2.3, VSR, Foley, Stand-In y CoInteract en un solo árbol de directorios | Fuente de pesos | Fuente de LTX-2.3 | Fuente de checkpoints Wan 2.2 |

No se dispone de comparativas de rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo propio: cada archivo mantiene la licencia de su fuente; antes de usarlo comercialmente hay que revisar `licenses/` y la licencia de cada pieza. El campo de licencia del repo es `other`, no una licencia abierta única.
- Algunos archivos están modificados respecto al original (INT8 ConvRot, conversión de `.ckpt` a safetensors, fp16, eliminación de cabeza CTC en wav2vec2); no se garantiza equivalencia numérica exacta con la fuente.
- No hay ficha técnica unificada: parámetros, contexto, idiomas y benchmarks no están documentados para el conjunto; hay que consultar la fuente de cada checkpoint.
- Los codificadores de audio incluidos están limitados a inglés (`wav2vec2_large_english`) y chino `zh-cn` (`wav2vec2_large_xlsr53_zh_cn`); no hay codificadores para castellano.
- Los modelos de difusión de vídeo pueden generar artefactos, incoherencias temporales y contenido no deseado; el riesgo de alucinación visual y de sesgos heredados del dataset base no está cuantificado en el repositorio.
- Tamaño total de 295,6 GB: la descarga completa es costosa y requiere planificar qué módulos se necesitan; la model card indica que varios componentes (Kandinsky 6.0 VSR 2.0, FlashVSR+, HunyuanVideo-Foley, Stand-In, CoInteract y el módulo S2V de Wan 2.2) se descargan automáticamente en el primer uso.
- Dependencia de ComfyUI y del nodo ComfyUI-BCVideoNodes; no se documenta compatibilidad con otros frameworks de inferencia.
- Fichero README incompleto en la información disponible: la sección de LTX-2.3 aparece cortada (entrada `text_encoders/gemm` sin completar), por lo que no constan todos los archivos presentes en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beycanai/video-models
- Nodo de ComfyUI: https://github.com/0xBeycan/ComfyUI-BCVideoNodes
- Fuentes citadas en la model card: https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged
- https://huggingface.co/Comfy-Org/Wan-Animate-2
- https://huggingface.co/Comfy-Org/Bernini-R
- https://huggingface.co/Comfy-Org/SCAIL-2
- https://huggingface.co/Kijai/LTX2.3_comfy
- https://huggingface.co/Kijai/WanVideo_comfy
- https://huggingface.co/lightx2v/Wan2.2-Distill-Loras
- https://huggingface.co/Winnougan/Wan2.2-INT8-Convrot
- https://huggingface.co/FartingBackwards/wan2.2-t2v-14B-int8-convrot
- https://huggingface.co/drozbay/Wan2.2-S2V-14B-module
- https://huggingface.co/BowenXue/Stand-In
- https://huggingface.co/georgexin/cointeract
- https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn
- https://huggingface.co/laion/CLIP-ViT-H-14-laion2B-s32B-b79K
