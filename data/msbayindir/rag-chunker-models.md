# msbayindir/rag-chunker-models

## Resumen

`msbayindir/rag-chunker-models` no es un modelo de lenguaje, sino un repositorio de artefactos ONNX que la herramienta de código abierto [rag-chunker](https://github.com/msbayindir/rag-chunker) descarga en el primer uso para realizar análisis de maquetación de páginas, OCR y reconocimiento de estructura de tablas en local. El autor, msbayindir, mantiene este repositorio como espejo estable con sumas de verificación sha256, de modo que la herramienta siga funcionando aunque los espejos originales de PaddleOCR cambien o desaparezcan.

Los artefactos son exportaciones sin modificar de modelos de PaddleOCR y PP-Structure (PP-DocLayoutV3, PP-OCRv5, SLANet_plus, PP-LCNet_x1_0_doc_ori) bajo licencia Apache-2.0, más un conjunto de ficheros de configuración, tokenizer y pesos ONNX cuantizados a 8 bits del modelo de reconocimiento de fórmulas texify2 (vikp/texify2), bajo licencia CC-BY-SA-4.0. El repositorio ocupa 0,7 GB y no contiene pesos de un transformer generativo de texto: es un paquete de utilidades de visión por computador para pipelines de RAG documental.

Su relevancia práctica radica en que agrupa en una única dirección estable todos los modelos auxiliares que un pipeline de extracción documental necesita (detección de texto, reconocimiento, orientación de página, layout con orden de lectura, estructura de tablas y conversión de fórmulas a LaTeX), con verificación criptográfica de integridad en cada descarga. No hay parámetros totales ni ventana de contexto en el sentido habitual de un LLM, por lo que las filas correspondientes de la tabla de especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Varios modelos ONNX independientes: DBNet (detección OCR), CRNN/rec (reconocimiento OCR), PP-DocLayoutV3 (layout), SLANet_plus (estructura de tablas), PP-LCNet_x1_0 (orientación), texify2 encoder-decoder (fórmulas) |
| Parametros totales | no disponible (no se publica el recuento por submodelo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un LLM; la longitud de secuencia depende de cada submodelo y de la imagen de entrada) |
| Tipos de cuantizacion | ONNX float32 en la mayoría de submodelos; texify2 encoder y decoder en 8 bits (`*_quantized.onnx`) |
| Idiomas soportados | Reconocimiento Latin móvil: turco, inglés, alemán, francés, español, etc.; reconocimiento server: chino, japonés, inglés y la mayoría de acentos latinos (sin Ğ/İ); layout, tablas y orientación son independientes del idioma |
| Licencia | Apache-2.0 para los modelos PaddleOCR/PP-Structure; CC-BY-SA-4.0 para los ficheros texify2 |
| Formato de pesos | ONNX (`.onnx`), más ficheros de diccionario `.txt`, `config.json`, `tokenizer.json` y `preprocessor_config.json` |

## Arquitectura y entrenamiento

El repositorio agrupa submodelos con arquitecturas distintas, todos exportados a ONNX para ejecución local con `onnxruntime`. La detección de texto usa DBNet en dos variantes: `PP-OCRv5_mobile_det_infer.onnx` (4,5 MB, backbone ligero) y `PP-OCRv5_server_det_infer.onnx` (83,7 MB, backbone mayor, detecta más texto pequeño). El reconocimiento usa modelos rec de PP-OCRv5: `latin_PP-OCRv5_mobile_rec_infer.onnx` (7,7 MB) para escrituras latinas y `PP-OCRv5_server_rec_infer.onnx` (80,3 MB) para chino, japonés, inglés y acentos latinos, con diccionarios de 18.383 caracteres en el caso server.

El análisis de maquetación lo realiza `PP-DocLayoutV3.onnx` (123,9 MB), que clasifica 25 clases de bloque y produce orden de lectura. La estructura de tablas la resuelve `SLANet_plus.onnx` (7,4 MB), que devuelve filas, columnas, celdas combinadas y cajas de celda a partir de la imagen de la tabla. La orientación de página la determina `PP-LCNet_x1_0_doc_ori.onnx` (6,5 MB), con cuatro clases (0, 90, 180 y 270 grados). El reconocimiento de fórmulas usa texify2, un encoder-decoder con encoder de imagen y decoder de LaTeX, ambos cuantizados a 8 bits (75,6 MB y 228,8 MB respectivamente).

No se documentan en la información disponible los volúmenes de entrenamiento, la composición de los datasets ni si hubo ajuste por RLHF o DPO; al tratarse de exportaciones de modelos PaddleOCR y texify2, dichos detalles corresponden a sus proyectos originales y no se reproducen aquí. La innovación destacable del repositorio no es arquitectónica sino operativa: cada artefacto se publica con su sha256 y rag-chunker lo verifica contra el catálogo de `src/local/models.ts`, rechazando cualquier fichero alterado.

## Capacidades

- Detección de regiones de texto en imágenes de documentos, con variante móvil y variante server para texto de menor tamaño.
- Reconocimiento óptico de caracteres en escrituras latinas (turco, inglés, alemán, francés, español y otras) y, en la variante server, chino, japonés e inglés.
- Análisis de maquetación de página con 25 clases de bloque y orden de lectura, útil para segmentar documentos complejos.
- Reconocimiento de estructura de tablas: filas, columnas, celdas combinadas y cajas de celda.
- Detección de orientación de página entre cuatro rotaciones (0, 90, 180 y 270 grados).
- Reconocimiento de fórmulas matemáticas y conversión a LaTeX mediante texify2.
- Ejecución totalmente local con `onnxruntime`, sin llamadas a servicios externos.
- Verificación de integridad sha256 de cada descarga contra el catálogo del proyecto.
- No incluye generación de texto libre, razonamiento, tool calling ni capacidades de agente: es un conjunto de utilidades de percepción documental.

## Casos de uso

- Construcción de pipelines de RAG sobre PDFs escaneados: el conjunto permite detectar texto, reconocerlo y ordenar los bloques por orden de lectura antes de trocear el documento, de modo que los fragmentos enviados al modelo generativo conserven coherencia estructural.
- Digitalización de facturas y albaranes con tablas: `SLANet_plus.onnx` extrae filas, columnas y celdas combinadas, lo que permite reconstruir la tabla como datos estructurados en lugar de texto plano.
- Procesamiento de documentación técnica con fórmulas: texify2 convierte las expresiones matemáticas a LaTeX, evitando que se degraden a caracteres sueltos durante el OCR y facilitando su renderizado posterior.
- Normalización de lotes de escaneos con orientaciones mixtas: `PP-LCNet_x1_0_doc_ori.onnx` detecta páginas giradas 90, 180 o 270 grados y permite rotarlas antes del OCR, reduciendo errores de reconocimiento.
- Extracción de texto en corpus multilingües europeos: el modelo Latin móvil cubre turco, inglés, alemán, francés y español, adecuado para archivos administrativos con mezcla de idiomas latinos.
- Despliegue en entornos sin conectividad o con requisitos de privacidad: al ejecutarse con `onnxruntime` en local y verificarse por sha256, el conjunto es apto para procesar documentos sensibles sin salir de la infraestructura propia.
- Preprocesado de corpus para entrenamiento o evaluación: el layout con orden de lectura y la detección de tablas permiten generar datasets estructurados a partir de documentos heterogéneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 0,7 GB, pero rag-chunker descarga solo los submodelos necesarios; el conjunto mínimo para OCR latino (detección móvil + reconocimiento móvil + diccionario) ronda los 12 MB.
- El submodelo de mayor peso es el decoder de texify2 cuantizado (228,8 MB), seguido de `PP-DocLayoutV3.onnx` (123,9 MB) y del detector y reconocedor server (83,7 MB y 80,3 MB).
- VRAM estimada: no disponible de forma oficial; por el tamaño de los artefactos, la inferencia cabe holgadamente en GPUs de consumo e incluso en CPU, aunque no se publican cifras de memoria.
- GPU recomendadas: no se especifican; al ser modelos pequeños en ONNX, cualquier GPU con soporte de `onnxruntime` (por ejemplo, RTX 3060 o superior) es suficiente, y la ejecución en CPU es viable.
- Cabe en GPU de consumo: sí, por el tamaño de los ficheros; no se detallan modelos concretos ni umbrales de VRAM.
- Opciones de despliegue: `onnxruntime` (librería declarada del repositorio) y la propia herramienta rag-chunker; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| msbayindir/rag-chunker-models | Paquete ONNX de layout, OCR, tablas y fórmulas | 0,7 GB (repo completo) | Latin, chino, japonés, inglés | Apache-2.0 y CC-BY-SA-4.0 (texify2) | Hugging Face, verificado por sha256 |
| PaddleOCR / PP-StructureV3 (original) | Modelos fuente de PaddlePaddle | Similar por submodelo | Latin, chino, japonés, inglés | Apache-2.0 | Repositorios originales de PaddlePaddle |
| vikp/texify2 | Reconocimiento de fórmulas a LaTeX | No disponible | Fórmulas matemáticas | CC-BY-SA-4.0 | Hugging Face |
| Tesseract OCR | OCR clásico | No disponible | Múltiples | Apache-2.0 | Repositorio del proyecto |

La comparación con Tesseract es solo orientativa: Tesseract cubre OCR de texto pero no ofrece layout con orden de lectura, estructura de tablas ni conversión de fórmulas a LaTeX en un único paquete. Frente a los modelos originales de PaddleOCR, la diferencia es la agregación en una dirección estable con verificación de integridad, no el rendimiento de los submodelos, que son exportaciones sin modificar.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, razonamiento, código ni respuestas conversacionales; cualquier expectativa de ese tipo es un error de categoría.
- El reconocimiento server no cubre los caracteres turcos Ğ/İ; para turco conviene usar el modelo Latin móvil, con menor capacidad que el server.
- La licencia CC-BY-SA-4.0 de los ficheros texify2 impone atribución y compartir igual para obras derivadas; es distinta de la Apache-2.0 del resto del repositorio y debe revisarse antes de uso comercial de la parte de fórmulas.
- La calidad del OCR depende de la resolución y calidad del escaneo; no se publican métricas de precisión en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La verificación sha256 protege contra alteraciones de los ficheros, pero si el catálogo de rag-chunker cambia, las versiones antiguas pueden quedar rechazadas.
- No se documentan sesgos específicos ni tasas de alucinación porque no hay generación de lenguaje; los errores se manifiestan como fallos de detección o reconocimiento.
- No se especifican requisitos mínimos de hardware ni latencias, lo que dificulta planificar capacidad sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/msbayindir/rag-chunker-models
- Proyecto rag-chunker: https://github.com/msbayindir/rag-chunker
- Modelo original texify2: https://huggingface.co/vikp/texify2
- PP-DocLayoutV3 (PaddlePaddle): https://huggingface.co/msbayindir/rag-chunker-models/resolve/main/PP-DocLayoutV3.onnx
- PP-OCRv5 detección móvil: https://huggingface.co/msbayindir/rag-chunker-models/resolve/main/PP-OCRv5_mobile_det_infer.onnx
- PP-OCRv5 detección server: https://huggingface.co/msbayindir/rag-chunker-models/resolve/main/PP-OCRv5_server_det_infer.onnx
- PP-OCRv5 reconocimiento Latin móvil: https://huggingface.co/msbayindir/rag-chunker-models/resolve/main/latin_PP-OCRv5_mobile_rec_infer.onnx
- PP-OCRv5 reconocimiento server: https://huggingface.co/msbayindir/rag-chunker-models/resolve/main/PP-OCRv5_server_rec_infer.onnx
- SLANet_plus (estructura de tablas): https://huggingface.co/msbayindir/rag-chunker-models/resolve/main/SLANet_plus.onnx
- PP-LCNet_x1_0_doc_ori (orientación): https://huggingface.co/msbayindir/rag-chunker-models/resolve/main/PP-LCNet_x1_0_doc_ori.onnx
