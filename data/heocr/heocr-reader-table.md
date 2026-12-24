# HeOCR/heocr-reader-table

## Resumen

HeOCR table cell reader v1.2 es un modelo OCR de linea especializado en celdas de tablas impresas en hebreo. Lo desarrolla HeOCR y se publica bajo licencia Apache-2.0 con pesos en formato ONNX cuantizado a 16 bits. Resuelve un subproblema concreto: leer una linea de texto impresa dentro de una celda, mientras el pipeline HeOCR se encarga de localizar la tabla, segmentar las lineas y filtrar las lecturas con un umbral de confianza de 0,944.

El modelo tiene 8.435.147 parametros y esta pensado para ejecutarse en CPU. No detecta tablas ni reconstruye su estructura por si solo. La version v1.2 no es una mejora de calidad sobre v1.0: se reentreno desde cero con un banco de entrenamiento que excluye lineas de fuentes cuyas condiciones prohiben el uso comercial o la copia. Los resultados en los conjuntos held-out son practicamente identicos a v1.0, con intervalos de confianza que incluyen el cero en todas las metricas.

Su relevancia actual es la de un componente ligero y de bajo coste para pipelines de digitalizacion de documentos hebreos modernos, con trazabilidad de licencias en los datos de entrenamiento y verificado frente a memorizacion de forma parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN sobre grafo ONNX con pesos en 16 bits |
| Parametros totales | 8.435.147 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de lectura de linea, no de secuencia larga) |
| Tipos de cuantizacion | pesos en 16 bits dentro del grafo ONNX |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un CRNN (red convolucional recurrente) empaquetado en ONNX, con los pesos almacenados en 16 bits. El cargador CRNN de HeOCR lee el alfabeto, la altura de imagen y el umbral de confianza desde los metadatos del modelo, y maneja texto bidireccional. El archivo pesa 16.933.302 bytes, con SHA-256 `86a1fa32c2577c47ef88a48432130165a488af6215089cd29b9843c80f5c1622`. No se describe ninguna innovacion especial como decodificacion especulativa o atencion lineal; el modelo se presenta como un lector de una sola linea.

El entrenamiento uso 14 millones de ejemplos muestreados con aumento de datos, lineas generadas y un banco de 704.759 lineas. Ese banco incluia 89.279 lineas de tablas TT1 elegibles, ademas de escaneos modernos, fotografias, formularios, impresion historica y con puntos, y material sintetico. En total, de las 756.052 imagenes de entrenamiento listadas para esta build, 683.629 provienen de fuentes que permiten reutilizacion comercial o de capturas propias, 72.290 de fuentes sin licencia o solo con aviso general de derechos, y 133 (0,018%) de un sitio que solicita uso no comercial. No se indica uso de RLHF o DPO.

## Capacidades

- Lectura OCR de una linea impresa dentro de una celda de tabla en hebreo.
- Manejo de texto bidireccional (hebreo y numeros o caracteres latinos).
- Rechazo automatico de lecturas de baja confianza mediante umbral de 0,944.
- Funcionamiento en CPU, sin necesidad de GPU.
- Integracion con el pipeline HeOCR, que aporta localizacion de tabla, segmentacion de lineas y decision de conservar cada lectura.
- Soporte de tablas impresas modernas, incluidas rejillas numericas.
- No soporta deteccion de tablas ni recuperacion de estructura por si solo.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales de otro tipo.

## Casos de uso

- Digitalizacion de tabulaciones financieras en hebreo: el pipeline HeOCR segmenta cada celda y pasa la linea al lector, que devuelve el texto con una confianza medible; las celdas con confianza inferior a 0,944 se marcan para revision manual.
- Extraccion de cifras de rejillas numericas en informes: el modelo lee lineas cortas con numeros y texto hebreo, y la verificacion de figuras importantes se hace contra el documento original.
- Procesamiento offline de archivos: el modelo puede descargarse con `heocr --download-model heocr-reader-table-v1.2` y ejecutarse con `HF_HUB_OFFLINE=1` en maquinas sin conexion, lo que encaja en entornos con requisitos de confidencialidad.
- Digitalizacion masiva en servidores sin GPU: al ejecutarse en CPU con 8,4 millones de parametros, permite procesar lotes grandes de formularios y tablas en infraestructura commodity.
- Revision de formularios historicos y con puntos: el banco de entrenamiento incluye impresion historica y con puntos, por lo que el lector puede aplicarse a documentos de archivo con esas caracteristicas, siempre que la tabla haya sido segmentada por el pipeline.
- Integracion en un flujo de OCR de pagina completa: HeOCR usa este lector solo para las celdas y mantiene el lector de pagina habitual para la prosa circundante, lo que evita sustituir el pipeline general.
- Auditoria de calidad de datos: las metricas de valor y precision permiten fijar umbrales operativos y decidir que celdas requieren doble comprobacion.

## Benchmarks y rendimiento

Resultados de desarrollo, 9 escaneos, build HeOCR 0.4.22, diferencias v1.2 menos v1.0 con intervalo del 95% por bootstrap por pagina (n = 9):

| Medida | v1.0 | v1.2 | Diferencia [95%] |
|---|---:|---:|---|
| Page value recall (4.058 valores) | 0.945 | 0.945 | −0.0009 [−0.0057, +0.0038] |
| Value precision | 0.945 | 0.945 | −0.0001 [−0.0050, +0.0045] |
| Table structure (GriTS-Con) | 0.776 | 0.775 | −0.0008 [−0.0023, +0.0002] |
| Row-count exact match | 0.111 | 0.111 | 0 |

Resultados held-out, table-scans v1 (40 paginas impresas y escaneadas, 10.088 celdas de valor) y DocAtlas-Bench Hebrew (66 paginas):

| Conjunto y medida | v1.0 | v1.2 | Diferencia [95%] |
|---|---:|---:|---|
| table-scans v1, value recall | 0.9303 | 0.9287 | −0.0016 [−0.0042, +0.0007] |
| table-scans v1, TEDS | no disponible | no disponible | −0.0002 [−0.0008, +0.0003] |
| table-scans v1, TEDS-s | no disponible | no disponible | −0.00002 [−0.0003, +0.0002] |
| table-scans v1, errores de caracter por celda | no disponible | no disponible | +0.0004 [−0.0005, +0.0013] |
| table-scans v1, 8 paginas de escaneo simulado | value recall 0.9807, TEDS 0.4372, TEDS-s 0.4915, CER de celda 0.5802 | identico | 0 |
| DocAtlas-Bench Hebrew, Table TEDS y Overall | no disponible | no disponible | identico (salida content-equal en todas las paginas) |

Todos los intervalos incluyen el cero. Los estimadores puntuales en las 40 paginas impresas y escaneadas son marginalmente peores en todas las medidas (16 aciertos de valor menos de 10.088). La comparacion es frente a v1.0, no frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: no aplica sobre GPU; el modelo funciona en CPU. El archivo ONNX ocupa 16,9 MB con pesos en 16 bits.
- GPU recomendadas: no disponibles; no se requiere GPU.
- Cabe sin dificultad en cualquier equipo, incluido portatil de gama baja o edge.
- Despliegue mediante el runtime de HeOCR (build 0.4.22 o posterior); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR table cell reader v1.2 | 8.435.147 | no aplica (linea) | hebreo | Apache-2.0 | ONNX en Hugging Face |
| HeOCR table cell reader v1.0 | no disponible | no aplica (linea) | hebreo | no disponible | version anterior citada por el autor |
| Otros lectores OCR de tablas en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

Las unicas referencias comparables en la informacion disponible son v1.0 y los modelos de pagina de HeOCR, que se usan en paralelo para la prosa. No se dispone de datos de otros modelos de la misma categoria para comparar.

## Limitaciones y advertencias

- El modelo lee una sola linea dentro de una celda; no localiza tablas ni reconstruye su estructura, por lo que debe integrarse en HeOCR u otro pipeline que haga esa parte.
- Solo soporta hebreo impreso moderno, incluido bidireccional; no esta entrenado para manuscritos ni para tablas manuscritas, segun advierte el autor.
- Los resultados no establecen rendimiento sobre otros escaneos, tablas manuscritas ni disenos arbitrarios de pagina.
- El umbral de confianza es 0,944; las figuras importantes deben verificarse contra el documento original.
- Riesgo de memorizacion: la comprobacion del autor sobre 300 lineas largas de documentos publicos y 300 de documentos de oficina no encontró palabras mas alla del fragmento visible, pero el propio autor indica que no puede descartar memorizacion.
- La version v1.2 no mejora la calidad respecto a v1.0; su razon de ser es la trazabilidad de licencias en los datos de entrenamiento.
- Restriccion de licencia: los datos de entrenamiento no se distribuyen, y el 0,018% de las imagenes proviene de un sitio con uso no comercial; las condiciones de uso comercial del modelo son Apache-2.0, pero conviene revisar NOTICE y los creditos.
- Los intervalos de confianza del conjunto de desarrollo tienen n = 9 y solo muestran dispersion, no un limite calibrado.
- Para correcciones de fuentes o solicitudes de opt-out, el autor pide contactar via GitHub sin publicar documentos privados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-reader-table
- Repositorio e incidencias de HeOCR: https://github.com/HeOCR/heocr/issues
- No se han proporcionado mas enlaces a papers, blogs o demos en la informacion disponible.
