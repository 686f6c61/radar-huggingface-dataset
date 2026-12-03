# maigo999/Unlimited-SVG-MLX-bf16

## Resumen

Unlimited-SVG-MLX-bf16 es la conversión a MLX en precisión bf16 del modelo baidu/Unlimited-SVG, desarrollado por el equipo multimodal ERNIE de Baidu. El modelo original resuelve una tarea muy concreta: redibujar cualquier imagen de entrada como un SVG estructurado y editable, es decir, vectorización semántica de imágenes a gráficos vectoriales. Esta conversión la firma el usuario maigo999 y está pensada para ejecutarse en Apple Silicon mediante la librería MLX.

La arquitectura sigue el diseño DeepSeek-OCR, un transformer multimodal con mezcla de expertos (MoE) en el que solo una fracción reducida de parámetros está activa por token. El recuento real de pesos safetensors asciende a 3.336.106.240 parámetros totales, con aproximadamente 0,5B de parámetros activos según la model card. El modelo combina un encoder de visión (SAM ViT-B más CLIP-L) con un decodificador de lenguaje que genera directamente el marcado SVG.

La relevancia de esta ficha radica en dos aspectos. Por un lado, documenta una tarea poco cubierta en el ecosistema abierto: la vectorización de imágenes a SVG con fidelidad estructural y de texto. Por otro, incluye un estudio empírico de cuantización que establece un umbral de calidad claro: 8 bits es el mínimo viable para los expertos enrutados y el encoder de visión debe permanecer en bf16. El repositorio ocupa 6,7 GB y acumula 47 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (diseño DeepSeek-OCR); encoder de visión SAM ViT-B + CLIP-L y decodificador de lenguaje con expertos enrutados |
| Parametros totales | 3.336.106.240 |
| Parametros activos | Aproximadamente 0,5B (MoE) |
| Longitud de contexto | No disponible de forma explícita; la generación por defecto admite hasta 30.000 tokens de salida y el encoder procesa imágenes de 2048x2048 |
| Tipos de cuantizacion | Pesos en bf16 (referencia); cuantización 8-bit validada para expertos; KV cache 8-bit recomendado y 4-bit desaconsejado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), bfloat16 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos sobre un backbone tipo transformer, siguiendo el diseño DeepSeek-OCR. La parte de visión la componen un encoder SAM ViT-B y un encoder CLIP-L que procesan la imagen de entrada; la imagen se rellena sobre un lienzo gris de 2048x2048 sin teselado y con composición alfa sobre blanco. El decodificador genera el SVG de forma autorregresiva y codiciosa a partir del prompt `<image> SVG:`. La conversión incluye un parche sanitizador que apila los pesos oficiales `experts.E.{gate,up,down}_proj` en los expertos fusionados `switch_mlp` de MLX.

Un detalle técnico relevante es el módulo `sam_chunked_attention.py`, que calcula la atención global del encoder SAM a 2048px por fragmentos de consultas. Sin este parche, el sesgo de posición relativa de 16384x16384 requeriría más de 6 GB por capa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

## Capacidades

- Conversión de imágenes a SVG estructurado y editable, incluyendo formas, trazados y texto.
- Vectorización de fotografías, escenas naturales, diagramas, gráficos, planos CAD y esquemas.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text).
- Generación de salidas largas: hasta 30.000 tokens por defecto, con validación XML del bloque `...` extraído.
- Control de temperatura para equilibrar fidelidad geométrica y naturalidad: 0 para CAD, diagramas y gráficos; 0,5-0,8 para fotos.
- Cuantización del KV cache a 8 bits en tiempo de ejecución para reducir memoria en generaciones largas.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explícito.

## Casos de uso

- Vectorización de logotipos y marcas: el modelo redibuja una imagen raster como SVG editable, lo que permite a un equipo de diseño recuperar trazados y recolorear sin redibujar a mano. La fidelidad de texto y estructura es el criterio de calidad principal.
- Digitalización de planos y diagramas técnicos: con temperatura 0 y contexto de salida amplio, el modelo reproduce geometría exacta y etiquetas, adecuado para CAD y esquemas eléctricos.
- Conversión de gráficos y charts a SVG: útil en pipelines de publicación donde se necesita un gráfico vectorial escalable a partir de una captura; conviene validar el XML y detectar bucles de repetición.
- Preparación de ilustraciones para impresión a gran formato: la salida SVG escala sin pérdida, y la ejecución local en Apple Silicon evita enviar material sensible a servicios en la nube.
- Integración en herramientas de diseño sobre macOS: al ejecutarse con MLX en un Mac de 32 GB, se puede incrustar en un plugin o script de escritorio que convierta activos por lotes.
- Reproducción de material didáctico y esquemas: a partir de una foto de pizarra o apunte, el modelo genera un SVG limpio y editable para documentación o presentaciones.
- Investigación en vectorización: el repositorio sirve como referencia bf16 para re-convertir y comparar variantes cuantizadas con métricas SSIM/PSNR y coincidencia exacta de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí aporta una puerta de calidad empírica sobre una suite de 7 imágenes comparando variantes cuantizadas contra esta referencia bf16:

| Variante | Tamano | Resultado |
|---|---|---|
| 4-bit affine g64 completa | 1.9 GB | Falla: colapso de texto en todas las imágenes estructuradas; bucle de 30k tokens en foto |
| Expertos 4-bit + resto 8-bit | 2.35 GB | Falla: bucles en CAD, XML roto en diagrama, colapso de texto |
| Expertos 4-bit g32 | 2.5 GB | Falla: bucle de 13x tokens en chart, colapso de texto |
| Expertos 6-bit + resto 8-bit | 2.95 GB | Falla: bucle en CAD, SSIM 0.27 en chart |
| Expertos 8-bit + visión 8-bit | 3.56 GB | Falla: la cuantización de visión por sí sola colapsa salidas estructuradas |
| Expertos 8-bit + visión bf16 | 3.9 GB | Pasa (repositorio dennny123/Unlimited-SVG-mlx-8bit) |

En Apple M5 con 32 GB se midieron aproximadamente 69 tokens/s en salidas estructuradas, con un pico de memoria de 7,75 GB en bf16. Con KV cache de 8 bits, una foto de 17k tokens redujo el pico de 5,55 GB a 5,08 GB manteniendo la fidelidad de entrada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de 7,75 GB en bf16 sobre Apple M5 de 32 GB; el repo completo pesa 6,7 GB en disco.
- GPU recomendadas: Apple Silicon (M-series) con MLX; el pico de 7,75 GB sugiere que 16 GB de memoria unificada podrían ser ajustados y 32 GB es el escenario probado.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada suficiente; no se documenta ejecución en GPUs NVIDIA con este formato MLX.
- Opciones de despliegue: MLX con mlx-vlm 0.8.1 y mlx 0.32.5, más el script `run_svg.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: aproximadamente 69 tokens/s en M5 de 32 GB; el script aplica automáticamente atención fragmentada en el encoder SAM para evitar más de 6 GB por capa.
- Ajustes de memoria: `--kv-bits 8` recomendado para generaciones largas en Macs pequeños; `--kv-bits 4` desaconsejado por simplificación de formas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-MLX-bf16 (esta ficha) | 3,34B totales, ~0,5B activos | Hasta 30k tokens de salida | Imagen a SVG | MIT | Hugging Face, MLX |
| baidu/Unlimited-SVG | No disponible | No disponible | Imagen a SVG | MIT | Hugging Face, safetensors oficiales |
| dennny123/Unlimited-SVG-mlx-8bit | No disponible | No disponible | Imagen a SVG | MIT | Hugging Face, MLX 8-bit |

No se dispone de información sobre otros modelos comparables de vectorización a SVG en la documentación consultada.

## Limitaciones y advertencias

- La cuantización por debajo de 8 bits en los expertos enrutados provoca bucles de repetición y colapso de texto y estructura en generaciones largas.
- El encoder de visión (SAM ViT-B + CLIP-L) debe permanecer en bf16; cuantizarlo a 8 bits degrada la calidad de salida estructurada.
- Las vectorizaciones de fotos muestran gran varianza entre ejecuciones incluso con temperatura 0: se observaron 14.241 frente a 19.708 tokens con ajustes idénticos; conviene evaluar por fidelidad a la entrada, no por métricas entre ejecuciones.
- Riesgo de bucles y truncamiento en salidas largas; el script valida el XML, pero es necesario detectar bucles de repetición en producción.
- El KV cache de 4 bits simplifica formas y no se recomienda.
- No hay información sobre idiomas soportados, sesgos ni datos de entrenamiento del modelo original.
- La licencia MIT permite uso comercial, pero se hereda de baidu/Unlimited-SVG y conviene revisar el LICENSE del repositorio original.
- Esta conversión está orientada a Apple Silicon con MLX; no se documenta soporte para GPUs NVIDIA ni otros runtimes.
- El modelo tiene pocas descargas (47) y cero likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/maigo999/Unlimited-SVG-MLX-bf16
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Conversión 8-bit validada: https://huggingface.co/dennny123/Unlimited-SVG-mlx-8bit
- Página del proyecto original: https://unlimited-svg.github.io/
