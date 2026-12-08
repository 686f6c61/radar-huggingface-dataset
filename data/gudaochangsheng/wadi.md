# gudaochangsheng/WaDi

## Resumen

WaDi (Weight Direction-aware Distillation) es un método de destilación para modelos de difusión de texto a imagen que permite la síntesis de imágenes en un solo paso. Lo desarrolla un equipo del PCA Lab de la Universidad de Nankai y de la Universidad de Nanjing, y se presenta en CVPR 2026. El repositorio de Hugging Face distribuye tres conjuntos de pesos destilados: uno sobre Stable Diffusion 1.5, otro sobre Stable Diffusion 2.1 base y otro sobre PixArt-alpha. Resuelve el problema del coste computacional de la inferencia en difusión, que tradicionalmente requiere decenas de pasos de muestreo, reduciéndolo a una única evaluación del modelo.

A diferencia de un modelo de lenguaje, WaDi no genera texto: es un modelo de difusión para síntesis de imágenes condicionada por prompt textual. La innovación principal es una destilación consciente de la dirección de los pesos, que busca preservar la geometría del espacio de parámetros del modelo profesor durante la compresión a un estudiante de un paso. El repositorio ocupa 8,5 GB e incluye los tres checkpoints en formato safetensors.

La relevancia actual reside en la reducción drástica de latencia en pipelines de generación de imágenes, lo que habilita su uso en aplicaciones interactivas y en producción a gran escala donde el muestreo multi-paso resulta prohibitivo. La licencia MIT facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusión (U-Net para SD1.5 y SD2.1; transformer para PixArt-alpha) destilados a un paso |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (condicionamiento por prompt textual, sin ventana de contexto de tokens definida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (rotated_unet-sdv1-5.safetensors, rotated_unet-sdv2-1.safetensors, rotated_transformer.safetensors) |

## Arquitectura y entrenamiento

WaDi es un método de destilación, no una arquitectura nueva. Los checkpoints publicados son estudiantes destilados a partir de tres profesores: Stable Diffusion 1.5 (U-Net), Stable Diffusion 2.1 base (U-Net) y PixArt-alpha 256x256 (transformer). El objetivo es que el estudiante genere una imagen en un único paso de evaluación, eliminando el bucle iterativo de muestreo del modelo de difusión original.

La contribución técnica central es la destilación consciente de la dirección de los pesos: en lugar de igualar únicamente las salidas, el método preserva la dirección de los vectores de peso del profesor durante la actualización del estudiante, lo que según los autores mejora la fidelidad de la síntesis en un paso. El trabajo se apoya en líneas previas de los mismos grupos, como TiUE (One-Way Ticket) y SwiftBrush, y el autor publica una implementación no oficial de SwiftBrushV2. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o preferencias.

## Capacidades

- Síntesis de imágenes de texto a imagen en un solo paso de inferencia.
- Generación condicionada por prompt textual en inglés.
- Tres variantes de pesos: SD1.5, SD2.1 y PixArt-alpha, lo que permite elegir según el backbone deseado.
- Compatibilidad con el ecosistema Diffusers (el proyecto se basa en esta librería).
- Scripts de inferencia incluidos: `infer_sd_model.py` para los modelos SD y `infer_pixart.py` para PixArt.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de imágenes, no un modelo de lenguaje.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación interactiva de imágenes: al requerir un solo paso, la latencia por imagen se reduce frente al muestreo multi-paso, lo que lo hace adecuado para interfaces donde el usuario itera sobre prompts en tiempo real.
- Prototipado rápido de conceptos visuales: equipos de diseño pueden generar borradores a partir de descripciones textuales sin esperar la inferencia completa de un modelo de difusión estándar.
- Producción a gran escala: el coste por imagen en servicios de generación masiva disminuye al necesitar una única evaluación del U-Net o transformer.
- Aumento de datos sintéticos: generación de imágenes de entrenamiento para pipelines de visión por computador donde el volumen importa más que el refinamiento iterativo.
- Investigación en destilación: sirve como referencia reproducible para comparar métodos de destilación a un paso sobre backbones SD1.5, SD2.1 y PixArt.
- Integración en aplicaciones con recursos limitados: la menor carga computacional por inferencia facilita el despliegue en entornos donde el muestreo multi-paso sería inviable.
- Generación de miniaturas y assets para web: la velocidad de un paso encaja en pipelines de generación automática de imágenes de catálogo o contenido editorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al derivar de SD1.5, SD2.1 y PixArt-alpha, los requisitos son comparables a los de esos backbones, pero la información proporcionada no incluye cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; depende del backbone base elegido.
- Opciones de despliegue: scripts de inferencia incluidos en el repositorio (`infer_sd_model.py`, `infer_pixart.py`) sobre Diffusers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponible; la propuesta del método es reducir la inferencia a un solo paso.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos de inferencia | Backbone | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaDi | Destilación a un paso | 1 | SD1.5, SD2.1, PixArt-alpha | MIT | Hugging Face y ModelScope |
| SwiftBrush / SwiftBrushV2 | Destilación a un paso | 1 | SD | no disponible | Repositorio público |
| TiUE (One-Way Ticket) | Destilación | no disponible | SD | no disponible | Repositorio público |
| SD1.5 / SD2.1 originales | Difusión estándar | decenas | U-Net | CreativeML OpenRAIL-M (según versión) | Hugging Face |

La comparación se limita a la categoría de destilación de difusión a un paso; no se dispone de métricas cuantitativas comparativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta prompts en inglés; no se documenta soporte multilingüe.
- Al ser una destilación a un paso, la fidelidad y el detalle pueden ser inferiores a los de los modelos profesor con muestreo multi-paso; no se aportan métricas que lo cuantifiquen.
- Riesgo de sesgos heredados de los datasets de entrenamiento de SD1.5, SD2.1 y PixArt-alpha, no evaluados en la información disponible.
- Riesgo de alucinación visual y de desviación del prompt en un solo paso, sin mecanismo de refinamiento iterativo.
- No es un modelo de lenguaje: no admite tool calling, agentes ni razonamiento textual.
- La licencia MIT del repositorio no exime de las posibles restricciones de los modelos base subyacentes; conviene verificar las licencias de SD1.5, SD2.1 y PixArt-alpha antes de uso comercial.
- El repositorio tiene un número muy bajo de descargas (14) y ningún like, lo que sugiere poca validación por parte de la comunidad.
- No se documentan requisitos de hardware ni latencias medidas, lo que dificulta la planificación de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gudaochangsheng/WaDi
- Paper (arXiv): https://arxiv.org/abs/2603.08258
- PDF del paper: https://arxiv.org/pdf/2603.08258
- Código en GitHub: https://github.com/gudaochangsheng/WaDi
- Página del proyecto: https://gudaochangsheng.github.io/WaDi-Page/
- Pesos WaDi-SD2.1 (HF): https://huggingface.co/gudaochangsheng/WaDi/blob/main/rotated_unet-sdv2-1.safetensors
- Pesos WaDi-SD1.5 (HF): https://huggingface.co/gudaochangsheng/WaDi/blob/main/rotated_unet-sdv1-5.safetensors
- Pesos WaDi-PixArt (HF): https://huggingface.co/gudaochangsheng/WaDi/blob/main/rotated_transformer.safetensors
- ModelScope WaDi-SD2.1: https://modelscope.cn/models/gudaochangsheng98/WaDi/file/view/master/rotated_unet-sdv2-1.safetensors?status=2
- ModelScope WaDi-SD1.5: https://modelscope.cn/models/gudaochangsheng98/WaDi/file/view/master/rotated_unet-sdv1-5.safetensors?status=2
- ModelScope WaDi-PixArt: https://modelscope.cn/models/gudaochangsheng98/WaDi/file/view/master/rotated_transformer.safetensors?status=2
- Implementación no oficial de SwiftBrushV2: https://github.com/gudaochangsheng/SwiftBrushV2
- TiUE (One-Way Ticket): https://github.com/sen-mao/Loopfree
- SwiftBrush: https://github.com/VinAIResearch/SwiftBrush
- Diffusers: https://github.com/huggingface/diffusers
