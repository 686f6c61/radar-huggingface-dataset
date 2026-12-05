# Danielmm78/RMBG-1.4

## Resumen

RMBG-1.4 es un modelo de segmentación de imagen especializado en la eliminación de fondos (background removal). Lo desarrolla BRIA AI y está construido sobre la arquitectura IS-Net (un encoder-decoder para segmentación de saliencia), reentrenado con un esquema de entrenamiento propio y un dataset profesional. El repositorio analizado (Danielmm78/RMBG-1.4) es una réplica del modelo original de BRIA AI, con 44.075.590 parámetros y un tamaño de 0,8 GB.

El modelo resuelve el problema de separar el primer plano del fondo en imágenes de muy diversas categorías: fotografía de stock, comercio electrónico, videojuegos y publicidad. Es relevante porque combina precisión, eficiencia y un dataset íntegramente licenciado, lo que lo hace atractivo para flujos de creación de contenido a escala empresarial donde importan la seguridad del contenido y la mitigación de sesgos.

La licencia es de tipo source-available únicamente para uso no comercial; el uso comercial requiere un acuerdo con BRIA. El modelo se distribuye en formatos PyTorch, ONNX y safetensors, e incluye soporte para transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IS-Net (encoder-decoder para segmentación de saliencia) |
| Parametros totales | 44.075.590 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de visión, independiente del idioma) |
| Licencia | bria-rmbg-1.4 (source-available, solo uso no comercial; comercial bajo acuerdo) |
| Formato de pesos | safetensors, PyTorch, ONNX |

## Arquitectura y entrenamiento

RMBG-1.4 se basa en IS-Net (Highly Accurate Dichotomous Image Segmentation), una arquitectura encoder-decoder diseñada para segmentación de saliencia de alta precisión. BRIA AI la ha modificado con un esquema de entrenamiento propio y un dataset propietario que, según la model card, mejora de forma significativa la precisión y la eficacia en escenarios variados de procesamiento de imagen.

El entrenamiento se realizó con más de 12.000 imágenes de alta resolución, etiquetadas manualmente a nivel de píxel y totalmente licenciadas. La distribución del dataset es: 45,11% solo objetos, 25,24% personas con objetos o animales, 17,35% solo personas, 8,52% personas/objetos/animales con texto, 2,52% solo texto y 1,89% solo animales. Por realismo, el 87,70% son fotorrealistas y el 12,30% no fotorrealistas. El benchmark de entrenamiento incluyó equilibrio de género, etnia y personas con distintos tipos de discapacidad. No se detalla en la información disponible el número de tokens ni el uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Segmentación de saliencia y eliminación de fondo en imágenes, generando una máscara a nivel de píxel.
- Separación de primer plano y fondo en categorías diversas: objetos, personas, animales, texto y combinaciones.
- Funciona tanto con fondos sólidos como no sólidos y con uno o varios objetos en primer plano.
- Salida como máscara (Pillow) o como imagen con el fondo aplicado/eliminado.
- Integración con el pipeline `image-segmentation` de transformers y con `AutoModelForImageSegmentation` (requiere `trust_remote_code=True`).
- Compatibilidad con transformers.js para ejecución en el navegador.
- Exportación a ONNX para despliegue en entornos sin PyTorch.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto: es un modelo puramente visual.

## Casos de uso

- Comercio electrónico: eliminar el fondo de fotografías de producto para generar imágenes de catálogo con fondo blanco o transparente de forma automatizada, aprovechando que el dataset incluye contenido de e-commerce.
- Creación de contenido publicitario: aislar sujetos u objetos para componer piezas gráficas en herramientas de diseño, gracias a la cobertura del dataset en publicidad y stock.
- Edición fotográfica automatizada: generar máscaras de primer plano para pipelines de retoque, cambio de fondo o composición en lote.
- Procesamiento en el navegador: usar la variante transformers.js para eliminar fondos en aplicaciones web del lado del cliente sin enviar imágenes a un servidor.
- Moderación y análisis de contenido: extraer la región de interés para tareas posteriores de clasificación o detección sobre el sujeto principal.
- Generación de assets para videojuegos: aislar sprites o elementos gráficos a partir de capturas o ilustraciones, dado el 12,30% de contenido no fotorrealista del entrenamiento.
- Automatización de flujos de diseño gráfico: integrar el modelo en pipelines de CI/CD o servicios batch que procesen grandes volúmenes de imágenes con una única GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente evaluaciones cualitativas mediante imágenes de ejemplo, sin métricas numéricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 44 millones de parámetros (aproximadamente 176 MB en fp32), la huella de pesos es reducida; la VRAM efectiva dependerá de la resolución de entrada y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090, así como en A100 y H100 para despliegues de alto throughput.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas.
- Opciones de despliegue: pipeline de transformers, `AutoModelForImageSegmentation`, ONNX Runtime y transformers.js para navegador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| RMBG-1.4 (este repo) | 44.075.590 | Segmentación de saliencia (IS-Net) | Source-available, solo no comercial | Hugging Face, ONNX, transformers.js |
| RMBG-3.0 (BRIA AI) | No disponible | Eliminación de fondo (FIBO 2.0) | No disponible | Hugging Face (referenciado en la model card) |
| IS-Net (original) | No disponible | Segmentación dicotómica | No disponible | GitHub (xuebinqin/DIS) |

La model card indica que RMBG-1.4 rivaliza con los principales modelos source-available en precisión, eficiencia y versatilidad, y remite a RMBG-3.0 como versión más reciente. No se dispone de datos numéricos de benchmarks para una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia restrictiva: el modelo es source-available solo para uso no comercial; cualquier uso comercial requiere un acuerdo de licencia con BRIA AI.
- El repositorio analizado es una réplica de un tercero (Danielmm78), no el repositorio oficial de BRIA AI; conviene verificar la integridad de los pesos antes de usarlo en producción.
- Riesgo de segmentación imperfecta en imágenes fuera de la distribución de entrenamiento (categorías poco representadas como solo animales, 1,89%, o solo texto, 2,52%).
- Posible sesgo residual pese al equilibrio declarado de género, etnia y discapacidad en el dataset de entrenamiento.
- No es un modelo generativo de texto: no admite tool calling, razonamiento multi-paso ni conversación; su uso está acotado a segmentación de imagen.
- El uso del pipeline requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del repositorio; debe revisarse en entornos sensibles.
- No se especifican límites de resolución de entrada ni comportamiento con imágenes de muy alta resolución más allá de lo que permita el redimensionado a la entrada del modelo.

## Enlaces

- Repositorio analizado: https://huggingface.co/Danielmm78/RMBG-1.4
- Modelo original de BRIA AI: https://huggingface.co/briaai/RMBG-1.4
- RMBG-3.0: https://huggingface.co/briaai/RMBG-3.0
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/briaai/BRIA-RMBG-1.4
- Licencia del modelo: https://bria.ai/bria-huggingface-model-license-agreement/
- Compra de licencia comercial: https://go.bria.ai/3D5EGp0
- BRIA AI: https://bria.ai/
- Repositorio IS-Net: https://github.com/xuebinqin/DIS
- Comunidad Discord de BRIA: https://discord.gg/Nxe9YW9zHS
