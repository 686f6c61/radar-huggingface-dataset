# exalandru/VOSR-2.0-Quantum-MLX

## Resumen

VOSR 2.0 — Quantum MLX es una conversión no oficial del modelo de superresolución generativa VOSR 2.0 al formato nativo de MLX para Apple Silicon. El modelo original, desarrollado por Wu, Sun, Zhang y colaboradores (publicado en CVPR 2026, arXiv 2604.03225), es un modelo de superresolución de imagen puramente visual basado en un Diffusion Transformer (DiT) de 1.400 millones de parámetros que opera en un solo paso. Este repositorio, mantenido por el usuario exalandru, empaqueta el DiT junto con los dos componentes auxiliares que necesita (el codificador visual DINOv2 ViT-L/14 y el VAE 2-D de Qwen-Image) en float16 para su ejecución en hardware de Apple.

La relevancia de esta ficha es doble: por un lado, documenta un caso de conversión de pesos de PyTorch a MLX con verificación de integridad (SHA-256 por fichero y conversión determinista); por otro, ilustra las limitaciones de las cuantizaciones agresivas en tareas de restauración de imagen, ya que el autor descarta explícitamente 8/6 bits y bf16 por deriva en texturas finas. El repositorio ocupa 3,49 GB y está pensado para consumirse a través de la aplicación Quantum Image Upscaler mediante el motor `qiu-engine`, no como código Python de VOSR.

No se trata de un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y su licencia Apache 2.0 permite uso comercial con las atribuciones indicadas en el fichero NOTICE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de un solo paso, con codificador DINOv2 ViT-L/14 y VAE 2-D de Qwen-Image |
| Parametros totales | 1,4 B (solo el DiT); el repositorio incluye además DINOv2 ViT-L/14 y el VAE |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | solo float16; el autor descarta 8 bits, 6 bits y bf16 por deriva en texturas finas (LPIPS 0,045-0,048 frente a 0,011 en float16) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float16), con manifiesto JSON propio de Quantum Suite |

## Arquitectura y entrenamiento

El componente principal es un DiT de 1.400 millones de parámetros que genera la imagen de alta resolución en un único paso de difusión, en lugar de los múltiples pasos de muestreo típicos de los modelos de difusión estándar. El pipeline completo consta de tres piezas: el codificador visual DINOv2 ViT-L/14 (608,8 MB en float16) extrae características de la imagen de entrada, el DiT (2.788,2 MB) sintetiza la representación latente de alta resolución y el VAE 2-D de Qwen-Image (89,2 MB) decodifica esa representación al espacio de píxeles. El repositorio incluye además `args.json` y `vae-config.json`, idénticos byte a byte a los del repositorio original.

La conversión aplicada por el autor es puramente de tipo: todos los tensores se han casteado de float32 a float16 sin reentrenamiento, fine-tuning ni fusión de pesos, y los nombres de los tensores se conservan. Los pesos de DINOv2 se convirtieron primero del `.pth` oficial a safetensors de forma sin pérdida. La conversión es determinista: repetirla produce ficheros idénticos byte a byte. No se documentan en la información disponible los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en el paper de VOSR.

## Capacidades

- Superresolución de imagen: amplía imágenes de baja resolución a alta resolución en un solo paso de difusión.
- Restauración de imagen: el pipeline está etiquetado como image-to-image y orientado a restauración además de escalado.
- Escalado ×4: la validación publicada usa un recorte de 256×256 que se amplía a 1024×1024.
- Generación de detalle texturizado: al ser un modelo generativo, sintetiza texturas finas en lugar de interpolar píxeles (la salida no coincide con un redimensionado bicúbico).
- Ejecución en Apple Silicon mediante MLX, con un pico de memoria medido de aproximadamente 6 GB para una salida de 1024×1024.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo exclusivamente visual.

## Casos de uso

- Restauración de fotografías antiguas o de baja calidad: el modelo reconstruye texturas y detalles finos en un solo paso, lo que lo hace adecuado para lotes de digitalización donde el coste por imagen importa.
- Ampliación de material gráfico para impresión: un recorte de 256×256 se convierte en 1024×1024, suficiente para pruebas de impresión o maquetas en las que no se dispone del original en alta resolución.
- Mejora de miniaturas y capturas de pantalla en aplicaciones macOS: al ejecutarse sobre MLX con unos 6 GB de pico de memoria, cabe en un Mac con 8 GB de memoria unificada y puede integrarse en flujos locales sin GPU dedicada.
- Preprocesado para pipelines de visión por computador: aumentar la resolución de imágenes de entrada antes de tareas de detección o segmentación, aprovechando que el modelo genera detalle plausible en lugar de interpolar.
- Restauración de fotogramas en vídeo de baja resolución: procesar fotograma a fotograma con el motor `qiu-engine` para mejorar material de archivo, teniendo en cuenta que no hay consistencia temporal explícita entre fotogramas.
- Prototipado e investigación en superresolución generativa: el repositorio sirve como referencia reproducible (hashes SHA-256 y conversión determinista) para comparar implementaciones MLX frente a PyTorch en tareas de restauración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación documentada es funcional: un recorte de 256×256 ampliado ×4 a 1024×1024 a través de `qiu-engine`, con salida finita y distinta de un redimensionado bicúbico. El autor indica explícitamente que no publica ninguna evaluación de calidad. El dato de LPIPS 0,045-0,048 para 8/6 bits y bf16 frente a 0,011 para float16 proviene de la documentación de Quantum Image Upscaler y se refiere a la deriva de las cuantizaciones, no a una comparación con otros modelos.

## Requisitos de hardware

- Memoria unificada recomendada: 8 GB; pico medido de aproximadamente 6 GB para una salida de 1024×1024.
- Hardware objetivo: Apple Silicon (MLX). No se documenta soporte para GPU NVIDIA, AMD ni CPU x86 en esta conversión.
- Cabe en equipos consumer de Apple con 8 GB o más de memoria unificada (MacBook Air, MacBook Pro, Mac mini con chip M-series).
- Despliegue: a través de la aplicación Quantum Image Upscaler y su motor `qiu-engine`, que espera los ficheros de los cuatro componentes en una misma carpeta. No es un reemplazo directo del código PyTorch de VOSR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| VOSR 2.0 — Quantum MLX (esta ficha) | 1,4 B (DiT) | DiT de un solo paso, MLX float16 | Apache 2.0 | Hugging Face, requiere Quantum Image Upscaler |
| VOSR 2.0 original (CSWRY/VOSR) | 1,4 B (DiT) | DiT de un solo paso, PyTorch | Apache 2.0 | Hugging Face, código PyTorch en GitHub |
| Real-ESRGAN | no disponible en la información | GAN de superresolución | no disponible en la información | no disponible en la información |
| Stable Diffusion + upscaler | no disponible en la información | Difusión de múltiples pasos | no disponible en la información | no disponible en la información |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos; la comparativa se limita a parámetros, enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- No es una versión oficial de los autores de VOSR: es una conversión de pesos realizada por un tercero, sin reentrenamiento ni validación de calidad publicada.
- Solo se ofrece float16: las cuantizaciones de 8 y 6 bits y bf16 degradan las texturas finas según la documentación del motor, lo que limita el ahorro de memoria.
- Dependencia de una aplicación concreta: el modelo no funciona con el código PyTorch de VOSR ni con herramientas estándar de difusión; requiere `qiu-engine` y la disposición exacta de carpetas que este espera.
- Sin consistencia temporal: al procesar vídeo fotograma a fotograma pueden aparecer parpadeos o inconsistencias entre fotogramas.
- Riesgo de alucinación visual: al ser generativo, puede inventar detalles plausibles que no estaban en la imagen original, lo que es inaceptable en contextos forenses o médicos sin revisión humana.
- Idiomas y sesgos: no aplica soporte multilingüe; no se documentan sesgos específicos, pero al ser un modelo visual puede heredar sesgos de los datos de entrenamiento del modelo original.
- Licencia Apache 2.0 permite uso comercial, pero los componentes de terceros (DINOv2, Qwen-Image VAE, Wan2.1) conservan sus propios términos, también Apache 2.0, según el fichero NOTICE; conviene revisarlo antes de redistribuir.
- El repositorio no incluye otros checkpoints de VOSR, los ficheros de Stable Diffusion 2.1, las métricas LPIPS/MUSIQ/AlexNet ni el código fuente de DINOv2.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/exalandru/VOSR-2.0-Quantum-MLX
- Modelo base en Hugging Face: https://huggingface.co/CSWRY/VOSR/tree/f24b3061b7f350b81e1907bdcfc27f71fb4ff3f3
- Repositorio de código de VOSR: https://github.com/cswry/VOSR
- Paper de VOSR (arXiv 2604.03225): https://arxiv.org/abs/2604.03225
