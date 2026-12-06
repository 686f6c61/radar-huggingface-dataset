# asdfljku/ddcolor-tiny-onnx

## Resumen

DDColor-tiny (ONNX) es una exportación a formato ONNX del modelo DDColor-T, un sistema de colorización automática de imágenes en escala de grises desarrollado originalmente por Xiaoyang Kang (Piddnad) y publicado bajo licencia Apache-2.0. Esta versión concreta, alojada por el usuario asdfljku, convierte los pesos oficiales a ONNX con el objetivo declarado de permitir la inferencia en navegador mediante ONNX Runtime Web. El repositorio ocupa 0,4 GB e incluye dos variantes de precisión: fp32 y fp16.

El modelo resuelve la tarea de image-to-image de añadir color plausible a fotografías monocromas. No reconstruye los colores originales de la escena, sino que estima una distribución de croma (componentes a y b del espacio CIE Lab) condicionada por la luminancia de entrada. Es relevante para desarrolladores que necesiten integrar colorización ligera en aplicaciones web o pipelines sin depender de infraestructura GPU pesada, dado que la variante fp16 ocupa unos 117 MB.

La arquitectura subyacente es la de DDColor, un transformer de colorización con un decoder basado en consultas de color, en su variante "tiny" de aproximadamente 55,05 millones de parámetros. La entrada es fija a 512×512 píxeles y la salida son los canales a y b de Lab, que deben combinarse con la luminancia original para reconstruir la imagen final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDColor (transformer de colorizacion con decoder de consultas de color), variante tiny |
| Parametros totales | 55,05 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 512×512) |
| Tipos de cuantizacion | float32 y float16 (pesos fp16 con E/S float32) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, sin ejes dinamicos) |

## Arquitectura y entrenamiento

DDColor es un modelo de colorización de imágenes basado en transformer. La variante tiny emplea un backbone y un decoder que genera los componentes de croma a y b del espacio CIE Lab a partir de la luminancia. La exportación a ONNX se realizó con torch 2.15 en CPU mediante el exportador TorchScript (`dynamo=False`), opset 17, tamaño de lote 1 y resolución fija de 512×512, seguida de un paso de inferencia de formas y simplificación con onnxsim. La conversión a fp16 se hizo con `onnxconverter_common.float16.convert_float_to_float16` manteniendo los tipos de entrada y salida en float32.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. El pipeline de preprocesado replica el de DDColor: la imagen se convierte a Lab, se conserva el canal L y se fijan a=b=0, se recodifica como gris sRGB (R=G=B) y se normaliza con media y desviación típica de ImageNet dentro del grafo. La salida son los canales a y b en unidades Lab sin escalado adicional.

## Capacidades

- Colorización automática de imágenes en escala de grises a 512×512 píxeles.
- Salida en espacio CIE Lab (canales a y b) combinable con la luminancia original para reconstruir la imagen a color.
- Inferencia en navegador mediante ONNX Runtime Web, gracias al formato ONNX y al tamaño reducido de la variante fp16.
- Ejecución en CPU con onnxruntime (verificado con la versión 1.32).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades más allá de la colorización.

## Casos de uso

- Restauración de fotografías históricas en aplicaciones web: el modelo puede integrarse en un visor de imágenes que coloree fotos antiguas en el cliente mediante ONNX Runtime Web, sin enviar datos a un servidor, gracias a los 117 MB de la variante fp16.
- Previsualización de color en herramientas de edición: un editor gráfico podría ofrecer una capa de colorización automática como sugerencia inicial sobre una imagen en blanco y negro, usando la salida Lab para mezclar con la luminancia original.
- Digitalización de archivos fotográficos: pipelines de digitalización pueden aplicar colorización por lotes en CPU con onnxruntime, ya que el modelo cabe en memoria y no requiere GPU.
- Aplicaciones móviles o de escritorio offline: al ser un modelo ONNX de tamaño contenido, puede empaquetarse en aplicaciones Electron o similares para colorizar imágenes sin conexión.
- Generación de contenido para redes sociales: usuarios que suben fotos monocromas pueden obtener una versión coloreada automática como borrador, con la posibilidad de ajustar la saturación posteriormente.
- Investigación y docencia en visión por computador: sirve como ejemplo práctico de exportación ONNX, comparación fp32/fp16 y despliegue en navegador para cursos sobre modelos de image-to-image.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta verificaciones de fidelidad de la exportación:

| Comprobacion | Resultado |
|---|---|
| PyTorch vs ONNX fp32, diferencia media en canales ab | 5,7e-5 |
| fp16 vs fp32, diferencia media en canales ab | 0,020 (maximo 0,106) |

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, la variante fp32 ocupa unos 242 MB y la fp16 unos 123 MB de pesos, más activaciones para una entrada de 1×3×512×512.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: onnxruntime (CPU/GPU), ONNX Runtime Web para navegador, y cualquier runtime compatible con ONNX opset 17.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DDColor-tiny (este) | 55,05 M | 512×512 fijo | Apache-2.0 | ONNX | Hugging Face |
| DDColor (variantes mayores) | no disponible | no disponible | Apache-2.0 | PyTorch | Hugging Face / GitHub |
| Otros modelos de colorizacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los colores generados son una estimación del modelo, no los colores reales de la fotografía original; pueden ser plausibles pero incorrectos.
- La entrada está fija a 512×512 píxeles y sin ejes dinámicos, por lo que es necesario redimensionar antes y después de la inferencia.
- El modelo solo produce los canales a y b; el usuario debe combinar la salida con la luminancia original para obtener la imagen final.
- No hay información sobre sesgos demográficos o culturales en la colorización; es probable que el modelo refleje los sesgos del dataset de entrenamiento original.
- Riesgo de alucinación de color en regiones ambiguas o de baja textura.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar la atribución a Piddnad y a nickdegs.com según la model card.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- No se especifican idiomas ni capacidades textuales, por lo que no es adecuado para tareas de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asdfljku/ddcolor-tiny-onnx
- Modelo base: https://huggingface.co/piddnad/ddcolor_paper_tiny
- Código original: https://github.com/piddnad/DDColor
