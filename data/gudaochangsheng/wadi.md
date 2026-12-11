# gudaochangsheng/WaDi

## Resumen

WaDi (Weight Direction-aware Distillation) es un método de destilación para modelos de difusión texto-a-imagen que permite la síntesis de imágenes en un solo paso. Desarrollado por investigadores de la PCA Lab (Universidad de Nankai y Universidad de Nanjing), el trabajo se presentó en CVPR 2026. El repositorio de Hugging Face distribuye los pesos destilados resultantes de aplicar la técnica sobre tres modelos base: Stable Diffusion 1.5, Stable Diffusion 2.1 y PixArt-Alpha.

El problema que resuelve es el coste computacional de la inferencia en modelos de difusión: en lugar de requerir decenas de pasos de denoising, WaDi produce imágenes en un único paso aplicando una rotación consciente de la dirección de los pesos (LoRaD) que se pliega en los pesos base. Esto reduce drásticamente la latencia de generación manteniendo una calidad competitiva frente a los modelos originales de múltiples pasos.

El repositorio contiene tres checkpoints en formato safetensors (UNet rotado para SD1.5 y SD2.1, y transformer rotado para PixArt-Alpha), con un tamaño total de 91,4 GB. La licencia es MIT y el idioma declarado es inglés. Es relevante para desarrolladores que necesitan desplegar generación de imágenes en producción con requisitos estrictos de latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Destilación de modelos de difusión (UNet para SD1.5/SD2.1, transformer para PixArt-Alpha) |
| Parametros totales | no disponible (depende del modelo base: SD1.5 ~860M UNet, SD2.1 ~865M UNet, PixArt-Alpha ~610M transformer) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; resolución nativa 512x512 para SD1.5/SD2.1, 256x256 para PixArt-Alpha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

WaDi aplica una técnica de destilación denominada Weight Direction-aware Distillation, que introduce una rotación (LoRaD) sobre los pesos del modelo base para alinear la dirección del gradiente durante el entrenamiento de un estudiante de un solo paso. La rotación se pliega en los pesos finales, de modo que los checkpoints distribuidos son reemplazos directos (drop-in) de los modelos base sin necesidad de adaptadores externos. El método se apoya en trabajos previos como TiUE (Time-Independent Unified Encoder) y SwiftBrush, y el repositorio incluye una implementación no oficial de SwiftBrushV2 para el entrenamiento.

Los modelos base sobre los que se destila son Stable Diffusion 1.5, Stable Diffusion 2.1 y PixArt-Alpha. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en el contexto de difusión). La innovación principal es la reducción a un solo paso de inferencia, eliminando la necesidad de decodificación especulativa o schedulers multi-paso. La versión de journal extiende el método a generación de vídeo con pocos pasos, con pesos también adapter-free.

## Capacidades

- Generación de imágenes texto-a-imagen en un solo paso de inferencia.
- Compatibilidad con tres arquitecturas base: SD1.5, SD2.1 y PixArt-Alpha.
- Checkpoints drop-in: sustituyen los pesos del modelo base sin adaptadores adicionales.
- Soporte de resolución nativa de 512x512 (SD1.5/SD2.1) y 256x256 (PixArt-Alpha).
- Capacidades multilingües limitadas al inglés (idioma declarado: en).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- Extensión a generación de vídeo con pocos pasos (versión journal) con pesos adapter-free.
- Integración con la librería diffusers de Hugging Face.

## Casos de uso

- Generación de imágenes en producción con latencia crítica: al requerir un solo paso de denoising, WaDi reduce el tiempo de inferencia frente a los 20-50 pasos típicos de los modelos base, lo que lo hace adecuado para APIs de generación de imágenes con acuerdos de nivel de servicio estrictos.
- Prototipado rápido de aplicaciones creativas: los desarrolladores pueden generar borradores de imágenes en tiempo real en interfaces interactivas, ajustando prompts sin esperar la latencia de un pipeline multi-paso.
- Sustitución directa en pipelines existentes de diffusers: al ser checkpoints drop-in, se pueden reemplazar los pesos de SD1.5, SD2.1 o PixArt-Alpha en un pipeline ya desplegado sin cambios de código adicionales.
- Generación de miniaturas y assets para web: la resolución nativa de 512x512 (o 256x256 en PixArt) es suficiente para thumbnails y elementos de interfaz, con coste computacional reducido.
- Investigación en destilación de modelos de difusión: el repositorio incluye código de inferencia y una implementación de SwiftBrushV2, útil para reproducir experimentos y comparar técnicas de destilación de un paso.
- Despliegue en hardware con recursos limitados: al eliminar los pasos múltiples de denoising, el coste por imagen se reduce, lo que permite servir más peticiones por GPU en entornos con presupuesto de cómputo ajustado.
- Generación de vídeo con pocos pasos (versión journal): los pesos de la extensión permiten síntesis de vídeo con inferencia reducida, orientada a aplicaciones de animación o contenido dinámico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, los modelos base (SD1.5/SD2.1 UNet ~860M parámetros, PixArt-Alpha ~610M) suelen requerir entre 4 y 8 GB de VRAM en fp16 para inferencia a resolución nativa, pero no se confirma para los checkpoints WaDi.
- GPU recomendadas: no disponible. Por el tamaño de los modelos base, cabría esperar funcionamiento en GPUs consumer (RTX 3060, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100), pero no se especifica en la información.
- ¿Cabe en GPU consumer? No confirmado en la información disponible; el tamaño de los modelos base sugiere que sí, pero no hay datos oficiales.
- Opciones de despliegue: la model card menciona scripts de inferencia propios (`infer_sd_model.py` e `infer_pixart.py`) y la librería diffusers. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión).
- Latencia y throughput estimados: no disponible. La propuesta del método es la reducción a un solo paso, lo que implicaría menor latencia que los modelos base multi-paso, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos de inferencia | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WaDi (SD2.1) | Destilado de difusión | 1 | ~865M (UNet) | 512x512 | MIT | Hugging Face, ModelScope |
| Stable Diffusion 2.1 (base) | Difusión | 20-50 | ~865M (UNet) | 512x512 | CreativeML Open RAIL++-M | Hugging Face |
| PixArt-Alpha (base) | Difusión transformer | 20-50 | ~610M | 256x256 | CreativeML Open RAIL++-M | Hugging Face |
| SwiftBrush / SwiftBrushV2 | Destilado de difusión | 1-4 | depende del base | depende del base | no disponible | GitHub |

La comparativa se limita a los modelos base citados en la información; no se dispone de datos de rendimiento (FID, CLIP score) para comparar cuantitativamente con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de SD1.5, SD2.1 y PixArt-Alpha, hereda los sesgos de sus datasets de entrenamiento originales.
- Riesgo de alucinación: no aplica en el sentido de texto; en generación de imágenes, puede producir contenido incoherente o no fiel al prompt, especialmente en composiciones complejas.
- Limitaciones de contexto o idioma: solo inglés declarado; resolución nativa limitada a 512x512 (SD1.5/SD2.1) y 256x256 (PixArt-Alpha), sin datos sobre soporte de resoluciones superiores.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero los modelos base subyacentes (SD1.5, SD2.1, PixArt-Alpha) tienen sus propias licencias (CreativeML Open RAIL++-M) con restricciones de uso; es necesario verificar la compatibilidad para uso comercial.
- Caveat para producción: el repositorio tiene 91,4 GB y solo 479 descargas y 1 like, lo que sugiere poca validación comunitaria; la calidad de los checkpoints destilados en un solo paso puede degradarse frente a los modelos base en prompts complejos.
- La implementación de SwiftBrushV2 se etiqueta como no oficial.
- No se proporcionan datos de benchmarks ni métricas de calidad (FID, CLIP) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/gudaochangsheng/WaDi
- Paper (arXiv): https://arxiv.org/abs/2603.08258
- PDF del paper: https://arxiv.org/pdf/2603.08258
- Código (GitHub): https://github.com/gudaochangsheng/WaDi
- Página del proyecto: https://gudaochangsheng.github.io/WaDi-Page/
- Pesos WaDi-SD2.1 (HF): https://huggingface.co/gudaochangsheng/WaDi/blob/main/rotated_unet-sdv2-1.safetensors
- Pesos WaDi-SD1.5 (HF): https://huggingface.co/gudaochangsheng/WaDi/blob/main/rotated_unet-sdv1-5.safetensors
- Pesos WaDi-PixArt (HF): https://huggingface.co/gudaochangsheng/WaDi/blob/main/rotated_transformer.safetensors
- ModelScope WaDi-SD2.1: https://modelscope.cn/models/gudaochangsheng98/WaDi/file/view/master/rotated_unet-sdv2-1.safetensors?status=2
- ModelScope WaDi-SD1.5: https://modelscope.cn/models/gudaochangsheng98/WaDi/file/view/master/rotated_unet-sdv1-5.safetensors?status=2
- ModelScope WaDi-PixArt: https://modelscope.cn/models/gudaochangsheng98/WaDi/file/view/master/rotated_transformer.safetensors?status=2
- Implementación SwiftBrushV2: https://github.com/gudaochangsheng/SwiftBrushV2
- TiUE (trabajo previo): https://github.com/sen-mao/Loopfree
- SwiftBrush (trabajo previo): https://github.com/VinAIResearch/SwiftBrush
- Diffusers: https://github.com/huggingface/diffusers
