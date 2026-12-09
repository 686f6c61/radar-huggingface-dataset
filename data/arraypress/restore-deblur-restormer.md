# arraypress/restore-deblur-restormer

## Resumen

Restormer para deblurring de desenfoque de foco es una conversión del modelo Restormer original (swz30/Restormer) al formato Core AI de Apple, publicada por el usuario arraypress. El modelo resuelve una tarea muy concreta de restauración de imagen: eliminar el desenfoque de tipo defocus (desenfoque óptico por falta de foco) en fotografías de hasta 512x512 píxeles por tesela. Se distribuye como un artefacto de inferencia para Apple Silicon, no como un modelo entrenado desde cero.

La relevancia de esta ficha es acotada: se trata de una conversión de pesos con verificación de paridad, pensada para integrarse en la herramienta `img restore` del ecosistema arraypress. No aporta arquitectura nueva ni entrenamiento adicional; su valor está en el empaquetado para Core AI y en las métricas de fidelidad reportadas frente a la implementación PyTorch original.

El repositorio es pequeño (0,1 GB), tiene cero descargas y cero likes en el momento de la consulta, y no incluye información sobre idiomas (es un modelo de imagen, no de texto). La licencia es MIT, heredada del proyecto Restormer original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Restormer (transformer con atención por canales, según el proyecto original swz30/Restormer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada 1x3x512x512) |
| Tipos de cuantizacion | float16 (único formato indicado) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | artefacto Core AI (Core ML / coreai-torch 0.4.4); pesos originales en `.pth` |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint `single_image_defocus_deblurring.pth` del release v1.0 de swz30/Restormer, entrenado originalmente sobre el dataset DPDD (real defocus) para la tarea de deblurring de desenfoque de foco. La arquitectura corresponde a Restormer, un transformer diseñado para restauración de imagen de alta resolución que emplea atención por canales en lugar de atención espacial, lo que reduce el coste computacional en imágenes grandes. No se dispone en la información proporcionada del número de parámetros ni del volumen de tokens o composición exacta del dataset de entrenamiento.

La conversión la realiza `Tools/export_restormer.py` del repositorio arraypress/swift-upscale, usando spandrel para cargar el Restormer y escribiendo explícitamente la varianza de las layer norms (el conversor no dispone de `var.correction`). Se reporta una paridad frente a PyTorch en float32 de 68,6–74,5 dB PSNR en GPU, lo que indica una fidelidad numérica muy alta respecto al modelo original. No hay indicios de RLHF, DPO ni entrenamiento adicional: es una conversión de pesos con verificación.

## Capacidades

- Restauración de imagen: eliminación de desenfoque de foco (defocus deblurring) en imágenes RGB.
- Entrada y salida fijas: tensor `x` de forma [1,3,512,512] en rango 0…1 y salida `output` de la misma forma y rango.
- Procesamiento por teselas: el host divide imágenes mayores en teselas de 512 px con 64 px de solapamiento.
- Punto de entrada único (`main`), pensado para integración directa en pipelines Core AI.
- Ejecución en Apple Silicon mediante Core AI, con pesos en float16.
- No soporta tool calling, agentes, texto, visión general ni audio; su alcance es exclusivamente image-to-image.
- Advertencia de uso indicada por el autor: solo debe aplicarse a imágenes que midan como desenfocadas, ya que también suaviza las que ya están nítidas.

## Casos de uso

- Restauración de fotografías con desenfoque de foco: el modelo recibe una imagen de 512x512 y devuelve una versión con el desenfoque atenuado; es adecuado porque fue entrenado específicamente sobre DPDD real defocus.
- Preprocesado en aplicaciones de edición fotográfica para Apple: al ejecutarse en Core AI sobre Apple Silicon, puede integrarse en apps nativas de macOS/iOS que necesiten corregir foco sin depender de servidores.
- Limpieza de imágenes de archivo o escaneos ligeramente desenfocados: útil cuando el desenfoque es de tipo óptico y la imagen cabe en teselas de 512 px con solapamiento de 64 px.
- Módulo dentro de una cadena de restauración mayor: por ejemplo, aplicar deblurring antes de un paso de upscaling en el ecosistema swift-upscale, ya que comparte herramientas de conversión y formato.
- Procesado por lotes en local: al ser un modelo pequeño (repo de 0,1 GB) y en float16, puede ejecutarse por lotes en un Mac sin infraestructura GPU dedicada.
- Filtro condicional en herramientas de restauración: el propio autor lo plantea como descarga de `img restore` solo para imágenes que midan como desenfocadas, lo que encaja en un pipeline con detección previa de nitidez.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las mediciones del autor:

| Metrica | Valor |
|---|---|
| Paridad frente a PyTorch float32 (PSNR en GPU) | 68,6–74,5 dB |
| PSNR con desenfoque de disco radio 6 (12 imágenes Kodak) | 23,5 → 24,8 dB |
| LPIPS con desenfoque de disco radio 6 (12 imágenes Kodak) | 0,539 → 0,313 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de restauración de imagen. Tampoco se reportan latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repo (0,1 GB) y el uso de float16, la huella es reducida, pero no se confirma una cifra.
- GPU recomendadas: el modelo está empaquetado para Core AI y Apple Silicon; no se indican GPU NVIDIA concretas.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon, que es el destino declarado del artefacto.
- Opciones de despliegue: Core AI (coreai-torch 0.4.4) en Apple Silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| arraypress/restore-deblur-restormer | Defocus deblurring | 512x512 por tesela | MIT | Hugging Face (Core AI) |
| swz30/Restormer (original) | Defocus deblurring y otras restauraciones | no disponible | MIT | GitHub, pesos `.pth` |
| Otros modelos de deblurring | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el Restormer original de swz30, del que este artefacto deriva: misma tarea y licencia, pero empaquetado para Core AI y con paridad verificada frente a PyTorch. No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo corrige desenfoque de foco; no está pensado para desenfoque de movimiento, ruido u otras degradaciones.
- Suaviza imágenes que ya están nítidas, por lo que el autor recomienda aplicarlo únicamente a imágenes que midan como desenfocadas.
- Entrada fija de 512x512 por tesela; imágenes mayores requieren teselado con solapamiento de 64 px, lo que puede introducir costuras si no se gestiona bien.
- No hay información sobre sesgos, pero al ser un modelo de imagen entrenado sobre DPDD, su comportamiento puede degradarse en dominios visuales alejados del dataset original.
- Riesgo de artefactos y de alucinación visual (detalles inventados) en zonas muy desenfocadas, inherente a los modelos de restauración.
- Licencia MIT, que permite uso comercial, pero se hereda del proyecto original; conviene revisar los términos del release de swz30/Restormer.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso en producción ni validación externa.
- No se especifican idiomas ni capacidades de texto; no debe evaluarse como modelo lingüístico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arraypress/restore-deblur-restormer
- Proyecto Restormer original: https://github.com/swz30/Restormer
- Repositorio de conversión swift-upscale: https://github.com/arraypress/swift-upscale
