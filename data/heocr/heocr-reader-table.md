# HeOCR/heocr-reader-table

## Resumen

HeOCR table cell reader v1.0 es un modelo OCR especializado en reconocimiento de una sola línea de texto impreso dentro de una celda de tabla en hebreo. Lo desarrolla HeOCR como componente del lector de tablas de su pipeline OCR: el sistema completo localiza la tabla, segmenta el texto y decide si conserva cada lectura, mientras que este modelo se limita a transcribir la línea de la celda. No puede localizar tablas ni recuperar su estructura por sí solo.

El modelo se distribuye en formato ONNX con pesos almacenados en 16 bits, ocupa 16.933.301 bytes y tiene 8.435.147 parámetros. Está pensado para ejecutarse en CPU y se integra mediante el cargador CRNN de HeOCR, que lee el alfabeto, la altura de imagen y el umbral de confianza (0,94) desde los metadatos del modelo y gestiona texto bidireccional. Su relevancia radica en que aborda un caso concreto y difícil del OCR documental en hebreo: la lectura de tablas impresas modernas, incluidas rejillas numéricas densas, donde los lectores de página genéricos suelen fallar.

La licencia es Apache-2.0 y el modelo está entrenado exclusivamente para hebreo. Se publica con resultados de desarrollo emparejados frente a HeOCR 0.4.16, aunque sin resultados de conjunto de test.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN sobre grafo ONNX (reconocimiento de línea de texto) |
| Parámetros totales | 8.435.147 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de línea, no generativo) |
| Tipos de cuantización | pesos almacenados en 16 bits en el grafo ONNX |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (16 bits), 16.933.301 bytes, SHA-256 `179904567a8c16b993443de443217669d3621c8356bc6e2144593c6936c2c34a` |

## Arquitectura y entrenamiento

El modelo es un lector CRNN (red convolucional recurrente) exportado a ONNX, diseñado para transcribir una única línea impresa de una celda de tabla. El cargador de HeOCR extrae de los metadatos del modelo el alfabeto, la altura de imagen y el umbral de confianza (0,94), y aplica manejo de texto bidireccional, necesario para hebreo. No es un modelo generativo ni un transformer de lenguaje: su salida es la transcripción de la línea.

El entrenamiento utilizó 14 millones de ejemplos muestreados con aumento de datos, líneas generadas y un banco de 704.920 líneas. Ese banco incluía 89.279 líneas elegibles de tablas TT1, además de escaneos modernos, fotografías, formularios, impresión histórica y con puntos vocálicos (niqud) y material sintético. Las imágenes y transcripciones de entrenamiento no se incluyen en la publicación. El autor declara un cribado TRAIN para reservas, retenciones de derechos y solapamiento de páginas, con una comprobación de captura separada, y un cribado de procedencia y uso permitido en fuentes de documentos públicos.

## Capacidades

- Reconocimiento OCR de una línea impresa dentro de una celda de tabla en hebreo.
- Lectura de tablas impresas modernas, incluidas rejillas numéricas densas.
- Gestión de texto bidireccional (hebreo) mediante el cargador CRNN de HeOCR.
- Umbral de confianza configurable (0,94) para decidir si se conserva una lectura.
- Ejecución en CPU, sin necesidad de GPU.
- No localiza tablas ni recupera su estructura: eso lo hace el pipeline HeOCR.
- No es un modelo generativo: no hay tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- Capacidad multilingüe: no disponible; el modelo está entrenado solo para hebreo.

## Casos de uso

- Digitalización de tablas numéricas en documentos escaneados: el modelo transcribe cada línea de celda de rejillas numéricas densas, un escenario donde el lector de página genérico pierde dígitos; el pipeline HeOCR segmenta las celdas y este modelo lee cada línea.
- Extracción de datos de formularios y facturas impresas: al ejecutarse en CPU y con un umbral de confianza de 0,94, permite procesar lotes de documentos en servidores sin GPU y marcar lecturas dudosas para revisión.
- Procesamiento offline en máquinas sin conexión: el modelo se descarga previamente con `heocr --download-model heocr-reader-table-v1.0` y se ejecuta con `HF_HUB_OFFLINE=1`, lo que encaja en entornos aislados con documentos sensibles.
- Integración en pipelines OCR de archivo histórico y prensa: el entrenamiento incluyó impresión histórica y con puntos vocálicos, por lo que puede complementar la lectura de prosa con la de tablas en colecciones digitalizadas.
- Verificación de cifras en documentos financieros o contables: el modelo está orientado a tablas numéricas y el autor recomienda verificar las cifras importantes contra el documento original, lo que lo hace adecuado como primera pasada con revisión humana.
- Sustitución del lector dentro de celdas en una instalación existente de HeOCR: el modelo se integra como reemplazo del lector solo en celdas de tabla y habilita la lectura en rejillas numéricas densas, sin cambiar el resto del pipeline.

## Benchmarks y rendimiento

Resultados de desarrollo emparejados frente a HeOCR 0.4.16, sobre las mismas nueve exploraciones de desarrollo disponibles (de 40 planificadas). La diferencia es candidato menos base, en puntos porcentuales.

| Medida | Base | Lector de tabla | Diferencia |
|---|---:|---:|---:|
| Errores de carácter en celdas fijas, 21.783 caracteres | 502 | 178 | −1,487 pp |
| Recortes fijos exactos, 4.372 recortes | 4.117 | 4.302 | +4,231 pp |
| Errores de carácter enrutados, 24.276 caracteres | 1.574 | 816 | −3,122 pp |
| Errores de dígito enrutados, 14.702 dígitos | 352 | 110 | −1,646 pp |
| Valores de celda recuperados, 4.560 valores | 3.753 | 4.249 | +10,877 pp |

Los recortes fijos aíslan la transcripción; las puntuaciones enrutadas reflejan además la habilitación del lector en rejillas densas. No se publican resultados de conjunto de test. El autor advierte de que estos datos no establecen el rendimiento en otras exploraciones, tablas manuscritas ni maquetas arbitrarias.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en GPU de consumo: no aplica (ejecución en CPU).
- Opciones de despliegue: runtime ONNX en CPU a través del pipeline HeOCR y su cargador CRNN; descarga offline con `heocr --download-model heocr-reader-table-v1.0` y `HF_HUB_OFFLINE=1`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño en disco: 16.933.301 bytes (aproximadamente 16,9 MB).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia disponible es la línea base HeOCR 0.4.16, frente a la cual se midieron los resultados de desarrollo de la sección de benchmarks, pero no se ofrecen especificaciones de ese modelo para una comparativa completa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR table cell reader v1.0 | 8.435.147 | no disponible | ver tabla de benchmarks | Apache-2.0 | ONNX en Hugging Face |
| HeOCR 0.4.16 (línea base) | no disponible | no disponible | línea base de la tabla de benchmarks | no disponible | no disponible |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo lee una línea de celda; no localiza tablas ni recupera su estructura, y debe usarse junto al lector de página para la prosa circundante.
- Los resultados publicados son de desarrollo sobre nueve exploraciones y no establecen rendimiento en otras exploraciones, tablas manuscritas ni maquetas arbitrarias; no hay resultados de test.
- El entrenamiento se limita a hebreo; no se declara soporte para otros idiomas.
- Riesgo de memorización: en una comprobación limitada con el 30 % derecho de 739 líneas largas de entrenamiento, una salida compartió una secuencia de 12 letras con el último tercio de su referencia, secuencia que también aparecía en una lectura OCR independiente del fragmento visible; el autor indica que la comprobación no puede descartar memorización.
- El autor recomienda verificar las cifras importantes contra el documento original, dado el uso previsto en rejillas numéricas.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse el NOTICE y los créditos de fuentes incluidos en la publicación.
- Las imágenes y transcripciones de entrenamiento no se publican, lo que limita la reproducibilidad del entrenamiento.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0,0 GB en la ficha de Hugging Face, lo que puede indicar que los artefactos no están disponibles en el repositorio o que la ficha está incompleta; el único artefacto descrito es el archivo ONNX de 16.933.301 bytes.
- Para correcciones de fuentes o solicitudes de exclusión, el autor pide contactar a través de las issues de HeOCR sin publicar documentos privados.

## Enlaces

- [HeOCR/heocr-reader-table en Hugging Face](https://huggingface.co/HeOCR/heocr-reader-table)
- [Repositorio HeOCR en GitHub](https://github.com/HeOCR/heocr)
- [Issues de HeOCR (correcciones de fuentes y solicitudes de exclusión)](https://github.com/HeOCR/heocr/issues)
