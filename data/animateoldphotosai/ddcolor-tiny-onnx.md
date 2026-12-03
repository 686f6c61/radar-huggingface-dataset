# animateoldphotosai/ddcolor-tiny-onnx

## Resumen

DDColor tiny ONNX es una exportación del modelo DDColor en su variante "tiny" al formato ONNX, preparada específicamente para ejecutarse en el navegador mediante ONNX Runtime Web, con soporte para los backends WebGPU y WebAssembly. El modelo original, desarrollado por Kang et al. y publicado en el paper "DDColor: Towards Photo-Realistic Image Colorization via Dual Decoders" (ICCV 2023), resuelve el problema de la colorización automática de fotografías en blanco y negro de forma foto-realista. Esta exportación concreta la mantiene el usuario animateoldphotosai y sirve de motor para el Space "Old Photo Colorizer".

La relevancia de esta versión radica en su empaquetado: al estar exportada a ONNX con los pesos almacenados en float16 y un cast interno a float32, el archivo ocupa la mitad que una exportación float32 equivalente y puede desplegarse íntegramente en cliente, sin necesidad de servidor de inferencia. El repositorio pesa aproximadamente 0,1 GB. La entrada es una imagen de 512x512 reducida a su canal L del espacio Lab y la salida son los canales a y b predichos, que se recombinan con el canal L a resolución completa para obtener la imagen en color.

Se trata, por tanto, de una pieza de infraestructura más que de un modelo de lenguaje: no genera texto ni razona, sino que transforma imágenes en escala de grises en imágenes colorizadas. Su interés para desarrolladores está en el patrón de exportación ONNX para inferencia web y en la licencia Apache-2.0, que facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDColor (dual decoders para colorización, variante tiny) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 512x512) |
| Tipos de cuantizacion | pesos almacenados en float16 con cast a float32 en el grafo; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo subyacente es DDColor en su variante tiny, una arquitectura de colorización de imágenes basada en dos decodificadores (dual decoders) que predicen los canales cromáticos a y b del espacio Lab a partir del canal de luminancia L. La exportación a ONNX se realizó con `torch.onnx.export` sobre PyTorch 2.1.2, con opset 17, cargando los pesos de `piddnad/ddcolor_paper_tiny` y el código del modelo copiado del repositorio oficial de DDColor. Los pesos grandes se almacenan en float16 seguidos de un cast a float32, de modo que el archivo pesa la mitad pero el grafo sigue computando en float32.

No se detallan en la información disponible los datos de entrenamiento del modelo original (número de tokens o imágenes, composición del dataset, uso de RLHF o ajuste fino). La fidelidad de la exportación se validó comparando la salida `ab` con la del modelo PyTorch en tres fotografías de prueba: la diferencia máxima observada fue de 0,26, teniendo en cuenta que los canales ab abarcan aproximadamente ±127. El pipeline de colorización completo (escalado de `ab`, combinación con el canal L a resolución completa y conversión Lab a RGB sRGB D65) se implementa en JavaScript en el Space asociado.

## Capacidades

- Colorización de fotografías en escala de grises: predice los canales a y b del espacio Lab a partir del canal L.
- Entrada de imagen fija de 512x512 píxeles en formato float32 `[1, 3, 512, 512]` (foto reducida a su canal L, expresada como RGB en rango 0..1).
- Salida de canales cromáticos `[1, 2, 512, 512]` que se recombinan con el canal L a resolución completa.
- Inferencia en navegador mediante ONNX Runtime Web, con backends WebGPU y WebAssembly.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades más allá de la colorización.

## Casos de uso

- Restauración de fotografías antiguas en aplicaciones web: el modelo puede ejecutarse íntegramente en el cliente con ONNX Runtime Web, colorizando fotos en blanco y negro sin enviar imágenes a un servidor, lo que preserva la privacidad del usuario.
- Editor de imágenes en el navegador: integración como paso de posprocesado que colorea automáticamente una capa en escala de grises antes de aplicar otros ajustes.
- Digitalización de archivos históricos: colorización por lotes de colecciones fotográficas escaneadas, con el modelo ejecutándose en WebAssembly en entornos sin GPU dedicada.
- Demostraciones interactivas y Spaces de Hugging Face: el modelo ya alimenta el Space "Old Photo Colorizer", por lo que sirve como referencia para construir demos de imagen a imagen.
- Aplicaciones móviles o de escritorio basadas en web: al ser un artefacto ONNX de ~0,1 GB, puede empaquetarse en aplicaciones Electron o PWA con inferencia local.
- Pruebas de concepto de pipelines de colorización: la exportación con pesos float16 y cast a float32 sirve de plantilla para exportar otros modelos de visión a ONNX reduciendo el tamaño del archivo a la mitad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica documentada es la fidelidad de la exportación: diferencia máxima de 0,26 en la salida `ab` respecto al modelo PyTorch en tres fotografías de prueba, sobre un rango de canales de aproximadamente ±127.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo tiny con entrada de 512x512, la huella es reducida, pero no se documentan cifras.
- GPU recomendadas: no se especifican; en navegador puede ejecutarse sobre WebGPU (GPU integradas o dedicadas compatibles) o sobre WebAssembly (CPU).
- Compatibilidad con GPU de consumo: probable en la mayoría de GPU modernas con soporte WebGPU, aunque no se confirma con datos del autor.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WebAssembly); también puede ejecutarse con cualquier runtime compatible con ONNX, como onnxruntime en Python.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Despliegue web |
|---|---|---|---|---|---|
| ddcolor-tiny-onnx (este) | no disponible | 512x512 | ONNX (opset 17) | Apache-2.0 | Sí (ONNX Runtime Web, WebGPU/WASM) |
| piddnad/ddcolor_paper_tiny | no disponible | 512x512 | PyTorch | Apache-2.0 | No documentado |
| DDColor (variante completa, Kang et al.) | no disponible | no disponible | PyTorch | Apache-2.0 | No documentado |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en colorización: no genera texto, no razona y no admite otras tareas de imagen a imagen.
- Entrada fija de 512x512: la imagen debe redimensionarse antes de la inferencia y los canales `ab` deben escalarse de vuelta al tamaño original, lo que puede introducir artefactos en imágenes de alta resolución.
- Riesgo de colorizaciones poco realistas o inconsistentes en fotografías con iluminación compleja, aunque no se documentan sesgos concretos.
- No hay información sobre sesgos demográficos o culturales en la colorización (por ejemplo, tonos de piel o ropa).
- La licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución a los autores de DDColor (Kang et al., ICCV 2023) y el aviso de licencia.
- El código del modelo incluido en el repositorio procede del repositorio oficial de DDColor y está sujeto a su propio aviso (`ddcolor/NOTICE.md`).
- No se documentan límites de idioma porque el modelo no procesa texto.
- Almacenamiento de pesos en float16 con cast a float32: el grafo computa en float32, pero la precisión de los pesos puede diferir ligeramente del modelo original, como refleja la diferencia máxima de 0,26 en la validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/animateoldphotosai/ddcolor-tiny-onnx
- Modelo base: https://huggingface.co/piddnad/ddcolor_paper_tiny
- Repositorio oficial de DDColor: https://github.com/piddnad/DDColor
- Space "Old Photo Colorizer": https://huggingface.co/spaces/animateoldphotosai/old-photo-colorizer
- ONNX Runtime Web: https://onnxruntime.ai/
- Paper DDColor (Kang et al., ICCV 2023): no disponible en la información proporcionada
