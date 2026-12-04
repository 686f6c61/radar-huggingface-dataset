# Corvo007/citemine-models

## Resumen

CiteMine local models es un repositorio de modelos ONNX que el proyecto CiteMine utiliza para el analisis de documentos cientificos en local. No se trata de un unico modelo generativo, sino de un conjunto de cuatro artefactos especializados que cubren el pipeline completo de lectura de PDFs: deteccion de layout de pagina, reconocimiento de estructura de tablas, reconocimiento de glifos sin mapeo de caracteres util y clasificacion de la funcion discursiva de cada oracion (background, gap, method, result, limitation, future work, entre otras).

El repositorio lo mantiene el autor Corvo007 y su funcion es servir como origen de descarga para la aplicacion CiteMine, que verifica cada fichero contra un SHA-256 registrado en su arbol de codigo fuente. Cada version nueva es un commit distinto y el historial no se reescribe, de modo que las revisiones referenciadas por versiones antiguas de CiteMine siguen disponibles.

La relevancia actual radica en que empaqueta en formato ONNX (inferencia local, sin dependencia de servicios en la nube) modelos de referencia para analisis documental: PP-DocLayoutV3 para layout, Table Transformer para tablas y BiomedBERT para clasificacion de oraciones cientificas. El repositorio ocupa 0.3 GB y se distribuye con licencia por fichero (per-file), combinando Apache-2.0 para los pesos propios con las licencias upstream correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de modelos: detector de layout (PP-DocLayoutV3), Table Transformer (TATR v1.1-all), CNN de glifos desde cero y encoder BiomedBERT cuantizado INT8 |
| Parametros totales | No disponible (repo compuesto por 4 artefactos; no se publica el recuento agregado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el encoder de discurso usa el tokenizer de BiomedBERT base, sin contexto declarado en la model card) |
| Tipos de cuantizacion | INT8 para el modelo de discurso (`discourse.int8.onnx`); fp16 para pesos mayores de 1024 elementos en `tatr_structure.onnx` (reconvertidos a fp32 en carga); resto en fp32 |
| Idiomas soportados | No disponible (el modelo de discurso se entrena sobre literatura biomedica en ingles; el resto son modelos visuales independientes del idioma) |
| Licencia | Per-file: Apache-2.0 para pesos propios y adaptados; upstream mantiene MIT (TATR, BiomedBERT) y CDLA-Permissive 2.0 (PubTables-v2) |
| Formato de pesos | ONNX (ficheros `.onnx`; `glyph_classes.json`, `manifest.json`, `tokenizer.json`, `tokenizer_config.json` como auxiliares) |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro componentes con arquitecturas distintas. `pp_doclayoutv3.onnx` (130.5 MB) es un detector de layout derivado de PaddlePaddle/PP-DocLayoutV3 con 25 clases de region; el export ONNX fija la entrada a 1x3x800x800, elimina `ceil_mode` del unico MaxPool y recorta la salida de mascara no utilizada, manteniendo las detecciones. `tatr_structure.onnx` (60.9 MB) es un Table Transformer v1.1-all afinado sobre tablas seleccionadas de PubTables-v2 y exportado con entrada estatica 1x3x800x800; los pesos de mas de 1024 elementos se almacenan en fp16 y se convierten a fp32 en carga, mientras el computo permanece en fp32.

`glyph_cnn.onnx` y `glyph_classes.json` (5.1 MB) es una CNN entrenada desde cero sobre contornos de glifos del subconjunto Open Access de PMC para reconocer glifos de PDF sin mapeo de caracteres util. Por ultimo, `discourse/discourse.int8.onnx` (111.4 MB) es un BiomedBERT base uncased (abstract + fulltext) afinado para clasificar la funcion de cada oracion en articulos cientificos y cuantizado a INT8; el `manifest.json` registra el orden de etiquetas, los umbrales por etiqueta y las comprobaciones de precision superadas. No se documentan en la model card volumenes de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Deteccion de layout de pagina con 25 clases de region (titulos, parrafos, figuras, tablas, etc.).
- Reconocimiento de estructura de tablas: filas, columnas y cabeceras.
- Reconocimiento de glifos de PDF sin mapeo Unicode fiable mediante CNN sobre contornos.
- Clasificacion de la funcion discursiva de oraciones en articulos cientificos: background, gap, method, result, limitation, future work y otras etiquetas definidas en `manifest.json`.
- Inferencia 100% local en ONNX, sin llamadas a servicios externos.
- Verificacion de integridad por SHA-256 contra el arbol de codigo de CiteMine.
- Versionado por commits inmutables para compatibilidad con releases antiguas.
- No soporta tool calling, function calling, agentes ni generacion de texto libre: son modelos discriminativos y visuales, no generativos conversacionales.
- Capacidades multilingues: no disponibles de forma declarada.

## Casos de uso

- Extraccion de estructura de PDFs cientificos: CiteMine ejecuta `pp_doclayoutv3.onnx` para segmentar cada pagina en regiones y alimentar etapas posteriores de extraccion de texto y figuras.
- Conversion de tablas a datos estructurados: `tatr_structure.onnx` identifica filas, columnas y cabeceras para reconstruir tablas de articulos como matrices o CSV, util en revisiones sistematicas y meta-analisis.
- Recuperacion de texto en PDFs con fuentes problematicas: `glyph_cnn.onnx` reconoce glifos sin mapeo de caracteres, permitiendo rescatar contenido que los extractores convencionales pierden.
- Analisis de estructura argumentativa de literatura biomedica: el modelo `discourse` etiqueta cada oracion como background, gap, method, result o limitation, habilitando busquedas por funcion discursiva y resumenes estructurados.
- Construccion de bases de conocimiento cientifico: combinando layout, tablas y discurso se puede poblar un indice con relaciones entre hallazgos, metodos y limitaciones para revisiones de literatura asistidas.
- Procesamiento por lotes en estaciones de trabajo sin GPU: al ser ONNX y con pesos ligeros (0.3 GB en total), el pipeline cabe en portatiles y entornos de escritorio, lo que facilita el cumplimiento de requisitos de privacidad al no enviar PDFs a terceros.
- Integracion en herramientas de gestion bibliografica: el pipeline puede enriquecer fichas de referencias con secciones detectadas, tablas extraidas y funciones discursivas de cada parrafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona que `manifest.json` recoge comprobaciones de precision por etiqueta para el modelo de discurso, pero no se aportan cifras concretas (F1, precision, recall) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de ficheros, el conjunto completo (0.3 GB) cabe holgadamente en GPUs consumer, y la inferencia puede ejecutarse en CPU.
- GPU recomendadas: no especificadas; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 en adelante) es suficiente para los cuatro modelos, y tambien es viable en CPU.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano reducido de los pesos.
- Opciones de despliegue: ONNX Runtime (formato nativo), integracion dentro de la aplicacion CiteMine; no se documentan despliegues via vLLM, llama.cpp, Ollama o TGI (no aplicables a estos modelos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CiteMine local models (este repo) | No disponible (4 artefactos, 0.3 GB) | No disponible | Layout, tablas, glifos, discurso cientifico | Per-file (Apache-2.0 + upstream) | Hugging Face (ONNX) |
| PaddlePaddle/PP-DocLayoutV3 | No disponible | No disponible | Deteccion de layout de pagina | Apache-2.0 | Hugging Face |
| microsoft/table-transformer-structure-recognition-v1.1-all | No disponible | No disponible | Estructura de tablas | MIT | Hugging Face |
| microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext | Base (no disponible en la ficha) | No disponible | Modelo de lenguaje biomedico (base para clasificacion) | MIT | Hugging Face |

La comparativa directa es limitada porque CiteMine no es un modelo unico sino un paquete de artefactos derivados de los tres modelos upstream citados, adaptados a ONNX y, en el caso de TATR y BiomedBERT, afinados o cuantizados.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta conversacion ni tool calling; su uso esta acotado a tareas discriminativas y de vision documental.
- El modelo de discurso esta entrenado sobre literatura biomedica en ingles; su comportamiento en otros dominios o idiomas no esta documentado.
- La licencia es per-file y conviene revisar `LICENSE.md`: los pesos propios son Apache-2.0, pero los upstream conservan MIT (TATR, BiomedBERT) y CDLA-Permissive 2.0 (PubTables-v2), con obligaciones de atribucion.
- CiteMine esta licenciado bajo AGPL-3.0, lo que afecta a su codigo fuente pero no a estos ficheros; integrar el pipeline en productos propietarios requiere revisar la licencia del codigo de la aplicacion.
- La entrada de los modelos de layout y tablas esta fija a 1x3x800x800, lo que limita el tratamiento de paginas de resolucion o relacion de aspecto muy distintas sin preprocesado adicional.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos o negativos en la deteccion de regiones, tablas y funciones discursivas; los umbrales por etiqueta estan calibrados en `manifest.json` y deben respetarse.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera del dominio cientifico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Corvo007/citemine-models
- Proyecto CiteMine: https://github.com/corvo007/citemine
- PP-DocLayoutV3 (upstream): https://huggingface.co/PaddlePaddle/PP-DocLayoutV3
- Export ONNX de PP-DocLayoutV3: https://huggingface.co/alex-dinh/PP-DocLayoutV3-ONNX
- Table Transformer structure recognition v1.1-all: https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-all
- Dataset PubTables-v2: https://huggingface.co/datasets/kensho/pubtables-v2
- BiomedBERT base: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
