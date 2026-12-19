# chartreuse-verte/myna-ocr-min

## Resumen

`myna-ocr-min` es un paquete de distribución en formato ONNX del modelo de OCR Myna OCR 1.0.0, publicado por el usuario `chartreuse-verte` y derivado del modelo base `greasebird/myna-ocr`. No se trata de un modelo entrenado desde cero, sino de una conversión y empaquetado de los pesos originales en cuatro ficheros ONNX sin modificar, orientados a la inferencia en CPU.

La tarjeta del modelo es mínima: indica que incluye el detector de líneas, la red de refinado y el lector latino del Myna OCR original, y remite a la tarjeta del modelo base para cualquier otro detalle. El repositorio ocupa 0.0 GB y no registra descargas ni "likes" en el momento de la consulta.

Su relevancia es limitada y de nicho: sirve como alternativa ligera para ejecutar OCR en entornos sin GPU mediante ONNX Runtime, siempre que el usuario consulte la documentación del modelo base para conocer la arquitectura, el entrenamiento y el rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la tarjeta solo indica la existencia de un detector de líneas, una red de refinado y un lector latino, sin detallar la arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en formato ONNX; no se especifica si los pesos están cuantizados) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuatro ficheros) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. La tarjeta indica únicamente que el paquete contiene cuatro ficheros ONNX correspondientes a tres componentes del Myna OCR 1.0.0 (revisión `cb972d4`): un detector de líneas, una red de refinado y un lector latino. No se especifica si se trata de una arquitectura transformer, CNN o híbrida, ni el número de parámetros de cada componente.

Tampoco se documentan los datos de entrenamiento: no hay información sobre el número de tokens, la composición del dataset, el uso de técnicas de ajuste como RLHF o DPO, ni innovaciones técnicas concretas. Todos estos detalles quedan remitidos a la tarjeta del modelo base `greasebird/myna-ocr`, que no forma parte de la información proporcionada.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes, con salida en formato texto (`image-to-text`).
- Detección de líneas de texto mediante un componente específico.
- Refinado de la detección mediante una red dedicada.
- Lectura de texto en alfabeto latino a través del componente "Latin reader".
- Ejecución en CPU mediante ONNX Runtime, según las etiquetas del repositorio (`onnx`, `cpu`).
- Soporte multilingüe: limitado al inglés según el campo `language`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general (más allá del OCR) ni modos de pensamiento.

## Casos de uso

- Digitalización de documentos en servidores sin GPU: al distribuirse en ONNX y estar etiquetado para CPU, el modelo puede ejecutarse con ONNX Runtime en máquinas modestas para extraer texto de facturas, formularios o escaneos en inglés.
- Procesamiento por lotes de archivo histórico: el bajo requisito de hardware permite desplegar el OCR en contenedores ligeros y procesar grandes volúmenes de imágenes de forma asíncrona.
- Integración en pipelines de extracción de datos: los cuatro ficheros ONNX (detector, refinado y lector) pueden encadenarse en un flujo propio para obtener texto estructurado a partir de imágenes.
- Aplicaciones de escritorio o edge: al no requerir GPU, encaja en herramientas locales de digitalización de notas o capturas en inglés.
- Validación de calidad de digitalización: el detector de líneas y la red de refinado permiten comprobar la segmentación de texto antes de aplicar el lector latino.
- Prototipado rápido de OCR en inglés: útil para equipos que quieren evaluar un pipeline OCR sin depender de infraestructura GPU, aunque el rendimiento real debe consultarse en la tarjeta del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está etiquetado para ejecución en CPU, por lo que no requiere GPU.
- GPU recomendadas: no aplica; puede ejecutarse en CPU con ONNX Runtime.
- Compatibilidad con GPU de consumo: no disponible (no se documenta si existe soporte CUDA o DirectML en los ficheros ONNX).
- Opciones de despliegue: ONNX Runtime (CPU), integrable en aplicaciones Python, C++ u otras con bindings de ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni rendimiento de `myna-ocr-min` ni de sus alternativas en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| myna-ocr-min | No disponible | No disponible | No disponible | Apache 2.0 | ONNX, CPU |
| greasebird/myna-ocr (base) | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face |
| Alternativas OCR open source | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La tarjeta del modelo es mínima y remite al modelo base; no hay información sobre sesgos, precisión ni comportamiento en dominios concretos.
- Riesgo de alucinación en OCR: no se documenta la tasa de error ni el comportamiento ante imágenes de baja calidad o texto no latino.
- Idioma: solo se declara soporte para inglés; el "Latin reader" sugiere alfabeto latino, pero no se garantiza el rendimiento en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base `greasebird/myna-ocr`, que no se detalla en la información disponible.
- El repositorio no registra descargas ni "likes", lo que dificulta validar su mantenimiento o adopción.
- Al ser una conversión no modificada de otro modelo, cualquier limitación del modelo base se hereda íntegramente.

## Enlaces

- Hugging Face: https://huggingface.co/chartreuse-verte/myna-ocr-min
- Modelo base: https://huggingface.co/greasebird/myna-ocr
