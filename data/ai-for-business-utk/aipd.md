# AI-For-Business-UTK/aipd

## Resumen

`AI-For-Business-UTK/aipd` es un paquete de ocho clasificadores entrenados para etiquetar documentos de patentes estadounidenses segun las 8 categorias de tecnologia de componentes de inteligencia artificial definidas por la metodologia del USPTO Artificial Intelligence Patent Dataset (AIPD): machine learning, computacion evolutiva, procesamiento de lenguaje natural, voz, vision por computador, planificacion y control, procesamiento de conocimiento y hardware de IA. Lo publica la organizacion AI-For-Business-UTK, no es un producto del USPTO ni de Google, y se distribuye bajo licencia Apache 2.0.

El repositorio (1,4 GB) contiene el modelo de embeddings BERT for Patents de Google (2020), un BERT-large entrenado sobre texto de patentes, y los ocho clasificadores finales entrenados en febrero de 2024 con Keras 2.12 (formato TensorFlow SavedModel). Cada clasificador tiene 637.753 parametros y consume la salida de la capa `encoder_layer` del BERT (512 × 1024) por separado para el resumen y las reivindicaciones, truncados a 510 word pieces. La entrada es exclusivamente texto en ingles de resumen y reivindicaciones; no se usa el titulo, la descripcion, las clases CPC ni las citas.

Es relevante porque ofrece una implementacion empaquetada y reproducible de la metodologia AIPD para investigacion sobre patentamiento en IA: el equipo reporta que el pipeline reproduce las salidas del codigo original con una diferencia maxima de 1,26e-5 en la puntuacion y 0 cambios de etiqueta sobre 800 etiquetas. No incluye textos de patentes, datos de entrenamiento, etiquetas ni predicciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-large (BERT for Patents) como codificador + clasificador Keras con dos ramas LSTM/Dense y cabecera sigmoide por categoria |
| Parametros totales | No disponible para el conjunto completo; 637.753 parametros por cada uno de los ocho clasificadores, mas los del BERT for Patents |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens WordPiece (truncado a 510 word pieces mas `[CLS]`/`[SEP]`) |
| Tipos de cuantizacion | No disponible (se distribuye en formato TensorFlow SavedModel sin cuantizar) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | TensorFlow SavedModel (BERT) y Keras 2.12 SavedModel empaquetado en `.tar.gz` (clasificadores) |

## Arquitectura y entrenamiento

El componente de embeddings es BERT for Patents (Google, 2020), un BERT-large entrenado sobre texto de patentes que se redistribuye sin modificar en `embedding/saved_model_BERT_patents/` (1,39 GB, SavedModel de TensorFlow mas `vocab.txt` WordPiece). A partir de la capa `encoder_layer` se obtiene un vector de 512 × 1024 para el resumen y otro para las reivindicaciones, que se generan por separado. Las reivindicaciones se limpian una a una, se ordenan por numero de reivindicacion y se concatenan; el resumen se limpia dos veces, igual que en el codigo de investigacion original.

Cada uno de los ocho clasificadores (uno por categoria) toma las dos ramas de embeddings: por cada rama hay LSTM de 64 unidades, Dense de 300, Dropout 0.4, BatchNorm y ELU; las dos ramas se concatenan (600 dimensiones) y pasan por Dense 64, Dropout 0.4, BatchNorm, ELU y una capa final Dense 1 con sigmoide. La salida es una puntuacion en [0, 1] por categoria y se predice la categoria cuando la puntuacion es ≥ 0,5 (umbral unico para todas las categorias). El dropout se desactiva en inferencia. Los modelos finales se entrenaron en febrero de 2024 sobre la particion fold 1, con un numero fijo de epocas por categoria (25 a 32: 29 para `ml`, 27 para `evo`, 30 para `nlp`, 31 para `speech`, 32 para `vision`, 30 para `planning`, 28 para `kr` y 25 para `hardware`), y los nombres registran la seleccion de datos como "fulldata" y "2019plus" (todos los datos de entrenamiento, documentos desde 2019). Los datos de entrenamiento y las etiquetas no se distribuyen; la metodologia se describe en los articulos del AIPD. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion multi-etiqueta de documentos de patentes en las 8 categorias de tecnologia de componentes de IA del AIPD.
- Generacion de una puntuacion continua en [0, 1] por categoria, util para ranking y umbralizado ajustable.
- Procesamiento de texto en ingles especifico de patentes estadounidenses (redaccion de la USPTO).
- Uso combinado de resumen y reivindicaciones como dos senales independientes.
- Integracion como paquete Python (`aipd`) con funciones de preprocesado y extraccion de embeddings incluidas.
- Identificacion del paquete con `manifest.json` y `SHA256SUMS` (SHA-256 de cada archivo, incluidos los contenidos de cada archivo comprimido).
- No soporta tool calling, agentes, razonamiento multi-paso ni vision; no es un modelo generativo.

## Casos de uso

- Investigacion economica sobre patentamiento en IA: clasificar corpus historicos de patentes USPTO por cada componente de IA para estudiar tendencias, distribucion geografica o sectorial, replicando la metodologia AIPD con una implementacion empaquetada.
- Priorizacion de carteras de patentes: puntuar grandes lotes de patentes y ordenarlas por probabilidad de pertenecer a una categoria, para que un equipo de analistas revise solo los casos mas dudosos (por ejemplo, los que quedan cerca del umbral 0,5).
- Estudios de libertad de operacion y vigilancia competitiva: ejecutar los ocho clasificadores sobre las patentes recientes de un competidor para detectar actividad en areas concretas como hardware de IA o vision por computador.
- Construccion de conjuntos de datos etiquetados: usar las puntuaciones como preetiquetado debil para entrenar o validar clasificadores propios, sabiendo que la umbralizacion a 0,5 es la recomendada por el autor.
- Analisis de politica publica y estudios de innovacion: agregar las predicciones a nivel de clase CPC o de anos para medir intensidad de IA en un sector, dado que el modelo solo requiere resumen y reivindicaciones.
- Reproducibilidad y auditoria metodologica: verificar implementaciones propias de la metodologia AIPD, ya que el repositorio permite comprobar coincidencia bit a bit de embeddings y puntuaciones en CPU con TensorFlow 2.12.1.
- Filtrado de ruido en pipelines de busqueda de patentes: descartar documentos que no superan el umbral en ninguna categoria antes de pasar a etapas mas costosas de analisis.

## Benchmarks y rendimiento

Las estadisticas de fold 1 que se incluyen en el repositorio (`*_stats.csv` dentro de cada archivo) se reportan sin cambios:

| Categoria | Accuracy | Precision | Recall | F-measure |
|---|---|---|---|---|
| `ml` (Machine learning) | 0,987 | 0,831 | 0,973 | 0,884 |
| `evo` (Evolutionary computation) | 0,976 | 0,267 | 0,406 | 0,306 |
| `nlp` (Natural language processing) | 0,991 | 0,877 | 0,977 | 0,912 |
| `speech` (Speech) | 0,998 | 0,940 | 0,963 | 0,947 |
| `vision` (Computer vision) | 0,992 | 0,870 | 0,976 | 0,908 |
| `planning` (Planning and control) | 0,962 | 0,741 | 0,986 | 0,832 |
| `kr` (Knowledge processing) | 0,975 | 0,668 | 0,945 | 0,755 |
| `hardware` (AI hardware) | 0,968 | 0,848 | 0,954 | 0,890 |

La accuracy es alta en todas las categorias en parte porque los positivos son raros; precision, recall y F-measure son las columnas mas informativas. Son estadisticas del propio entrenamiento, no un benchmark independiente; la particion sobre la que se calcularon no esta documentada y, al haberse entrenado los modelos finales con "fulldata", las cifras pueden incluir datos vistos en entrenamiento y sobreestimar el rendimiento en patentes nuevas. Comprobacion de reproducibilidad reportada: 100 patentes × 8 categorias (800 etiquetas, 45 positivas), coincidencia en CPU (TensorFlow 2.12.1) con el codigo original en GPU (TensorFlow 2.12, NVIDIA V100S) con diferencia maxima de 1,26e-5 y 0 de 800 cambios de etiqueta.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita. El BERT for Patents (BERT-large) ocupa 1,39 GB en SavedModel, por lo que una ejecucion en CPU con TensorFlow 2.12.1 es viable y esta validada por el autor (100 patentes × 8 categorias).
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor referencia NVIDIA V100S para la ejecucion del codigo original.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del BERT-large y los clasificadores (unos 7,3 MB cada uno), aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: paquete Python `aipd` sobre TensorFlow 2.12.1 / Keras 2.12 (SavedModel). No hay pesos en GGUF, no hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La ejecucion en CPU esta verificada para lotes pequenos (100 patentes).

## Comparativa con modelos similares

No se ha publicado una comparativa con modelos alternativos en la informacion disponible. Diferencias clave frente a un clasificador generico de texto: entrada restringida a resumen y reivindicaciones en ingles, contexto de 512 tokens, salida multi-etiqueta con 8 categorias especificas del AIPD y umbral fijo 0,5. Para el modelo base, BERT for Patents (Google, 2020), no se incluyen datos de rendimiento en este repositorio.

| Aspecto | AI-For-Business-UTK/aipd | Clasificador generico basado en BERT | Modelo base BERT for Patents |
|---|---|---|---|
| Parametros | 637.753 por clasificador + BERT-large | Variable | BERT-large |
| Contexto | 512 tokens | Variable | 512 tokens |
| Tareas | 8 categorias AIPD | Definidas por el usuario | Representacion de texto de patentes |
| Licencia | Apache 2.0 | Variable | Redistribuido sin modificar bajo Apache 2.0 (segun el autor) |
| Disponibilidad | Hugging Face, 0 descargas, 0 likes | N/A | Incluido en el repositorio |

## Limitaciones y advertencias

- Solo se lee el principio de las reivindicaciones: se trunca a 510 word pieces (unos 400 palabras); la mediana de patente tiene unas 947 palabras de reivindicaciones, por lo que las ultimas reivindicaciones normalmente no influyen en la prediccion.
- Dominio y idioma: entrenado con documentos de patentes estadounidenses en ingles. Otros idiomas, estilos de redaccion de otras oficinas y texto no de patente quedan fuera de lo validado.
- Las puntuaciones no estan calibradas como probabilidades (la model card interrumpe la frase "Scores are not calibr...").
- Las estadisticas de accuracy, precision, recall y F-measure proceden del entrenamiento y, al haberse entrenado con "fulldata", pueden sobreestimar el rendimiento en patentes nuevas.
- La categoria `evo` muestra precision 0,267 y F-measure 0,306, con muchas falsas alarmas; conviene tratarla con cautela.
- No se incluyen datos de entrenamiento, etiquetas ni textos de patentes, lo que limita reproducir el entrenamiento o auditar sesgos.
- No es un producto del USPTO ni de Google; no hay aval institucional.
- Recomendado revisar `manifest.json` y `SHA256SUMS` antes de desplegar, y usar `aipd` para el preprocesado (limpieza y truncado) para mantener la compatibilidad con las salidas validadas.
- Para uso en produccion, aplicar el umbral 0,5 recomendado o ajustarlo segun el caso, revisando la salida en las categorias de menor precision.

## Enlaces

- Hugging Face: https://huggingface.co/AI-For-Business-UTK/aipd
- USPTO Artificial Intelligence Patent Dataset (AIPD): https://www.uspto.gov/ip-policy/economic-research/research-datasets/artificial-intelligence-patent-dataset
- Articulos del AIPD: referenciados en la model card ("ver los articulos del AIPD"); URL concreta no disponible en la informacion proporcionada.
