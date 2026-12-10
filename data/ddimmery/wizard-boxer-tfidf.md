# ddimmery/wizard-boxer-tfidf

## Resumen

Wizard Boxer v3 TF-IDF es un detector de texto generado por IA basado en un pipeline clasico de scikit-learn: representacion bag-of-words mediante TF-IDF (n-gramas de palabra de orden 1-2 y n-gramas de caracter `char_wb` de orden 3-5) seguida de una regresion logistica con regularizacion L2. No es una red neuronal ni un transformer: es un modelo estadistico ligero que se ejecuta en CPU y ocupa practicamente nada en disco. El modelo original lo desarrolla Benjamin Recht y este repositorio es un espejo no oficial publicado por el usuario ddimmery que reproduce sin cambios los artefactos de la release v0.3.1.

Su relevancia es practica: frente a los detectores basados en transformers, un clasificador TF-IDF ofrece inferencia casi instantanea, requisitos de hardware minimos y un comportamiento determinista y auditable, lo que lo hace atractivo para filtros de primera linea en pipelines de moderacion o para experimentacion academica sobre deteccion de texto sintetico.

La ficha describe un artefacto de clasificacion de texto en ingles, con licencia MIT, distribuido como fichero `joblib` (pickle de scikit-learn) y con un conjunto de umbrales calibrados publicados aparte en un fichero JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TF-IDF (palabra 1-2-gramas + caracter `char_wb` 3-5-gramas) + regresion logistica L2 |
| Parametros totales | no disponible (modelo lineal; el numero de coeficientes depende del vocabulario TF-IDF y no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el scoring se realiza por ventanas de 300 palabras con stride de 250 |
| Tipos de cuantizacion | no disponible (no aplica; modelo lineal en coma flotante) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `joblib` (pickle de scikit-learn); fichero `v3_r1_bow.joblib` con SHA-256 `85ad46cb66fbc3cfad0ab6621d52c327cf7075da9c0e3b154835efaa19306ee0` |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal sobre caracteristicas TF-IDF. La representacion combina n-gramas de palabra de orden 1 y 2 con n-gramas de caracter de tipo `char_wb` de orden 3 a 5, lo que captura tanto patrones lexicos como morfologicos y de puntuacion caracteristicos del texto generado por modelos de lenguaje. Sobre esa matriz dispersa se ajusta una regresion logistica con penalizacion L2, cuyo resultado se interpreta como P(AI) mediante `predict_proba(texts)[:, 1]`.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el origen de las muestras humanas y sinteticas, ni sobre si se aplicaron tecnicas de calibracion mas alla de los umbrales publicados en `v3_r1_bow_meta.json`. El pipeline de inferencia incluye una normalizacion de texto (`normalize_text` con `mask_digits=True` y `collapse_whitespace=True`) que debe replicarse para obtener puntuaciones comparables a las del autor original. Para textos largos, el modelo puntua ventanas de 300 palabras con solapamiento de 250 y toma la segunda ventana con mayor puntuacion, un heuristico pensado para reducir falsos negativos por promediado.

## Capacidades

- Clasificacion binaria de texto en ingles como generado por IA o escrito por humanos, devolviendo una probabilidad calibrada P(AI).
- Deteccion sobre textos largos mediante segmentacion en ventanas de 300 palabras con stride de 250 y agregacion por segunda puntuacion mas alta.
- Ejecucion en CPU sin GPU, con latencia muy baja y huella de memoria reducida al tratarse de un modelo lineal sobre matriz dispersa.
- Determinismo: misma entrada y misma normalizacion producen siempre la misma puntuacion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No es un modelo generativo: no produce texto, solo puntuaciones de clasificacion.
- Solo ingles; no se documenta soporte multilingue.

## Casos de uso

- Filtrado de primera linea en plataformas de contenido: puntuar envios de usuarios con un coste de CPU minimo antes de enviarlos a un detector basado en transformer, reduciendo el gasto computacional del pipeline de moderacion.
- Investigacion academica sobre deteccion de texto sintetico: usar el modelo como baseline reproducible y barato frente a detectores neuronales, con umbrales calibrados publicados para comparaciones justas.
- Auditoria de trabajos academicos o submissions: precribar textos largos en ingles con el esquema de ventanas de 300 palabras para senalar secciones sospechosas y revisarlas manualmente.
- Deteccion en corpus de gran volumen: procesar millones de documentos en CPU en paralelo sin necesidad de GPUs, algo inviable con detectores basados en transformers a esa escala.
- Sistemas de bajo consumo o entornos embebidos: desplegar el clasificador en servidores sin acelerador o en dispositivos con recursos limitados, ya que el artefacto es un fichero `joblib` de tamano despreciable.
- Pruebas de regresion en pipelines de datos: verificar que las muestras sinteticas generadas por un LLM interno son detectables por un clasificador independiente y barato antes de publicarlas.
- Educacion y divulgacion: demostrar como funcionan los detectores de texto IA basados en caracteristicas clasicas, con un modelo auditable y de codigo abierto bajo licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- Memoria RAM: muy baja, coherente con un clasificador lineal sobre matriz TF-IDF dispersa; el repositorio ocupa 0.0 GB.
- GPU recomendadas: ninguna; no requiere acelerador.
- Cabe en cualquier equipo consumer, incluidos portatiles modestos y entornos sin GPU.
- Opciones de despliegue: carga directa con `joblib` en Python y scikit-learn; no es compatible con vLLM, llama.cpp, Ollama ni TGI, y segun la model card no puede ejecutarse en Loupette porque esta solo soporta modelos ONNX.
- Latencia y throughput: no disponibles de forma numerica; por la naturaleza del modelo se espera latencia de milisegundos por documento y throughput alto en CPU, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wizard Boxer v3 TF-IDF | TF-IDF + regresion logistica | no disponible | ventanas de 300 palabras | MIT | Hugging Face (espejo no oficial) y GitHub del autor |
| Detectores neuronales de texto IA basados en transformers | Transformer fine-tuneado | no disponible | segun modelo base | variable | Hugging Face |
| Clasificadores clasicos alternativos (p. ej. naive Bayes o SVM sobre TF-IDF) | Modelos lineales / probabilisticos | no disponible | no aplica | variable | Hugging Face y librerias |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Solo detecta texto en ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Es un espejo no oficial: no esta afiliado ni respaldado por el autor original, y la integridad debe verificarse contra el SHA-256 publicado.
- Los ficheros `joblib` son pickles: cargarlos ejecuta codigo, por lo que solo deben cargarse desde fuentes de confianza y comprobando el hash.
- No es compatible con Loupette (solo ONNX) ni con motores de inferencia de LLM como vLLM, llama.cpp, Ollama o TGI.
- Riesgo de alucinacion no aplica por no ser generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion; los umbrales calibrados deben consultarse en `v3_r1_bow_meta.json`.
- El heuristico de ventanas de 300 palabras con stride de 250 y segunda puntuacion mas alta puede comportarse de forma distinta en documentos muy cortos o muy largos.
- Requiere replicar la normalizacion exacta (`mask_digits=True`, `collapse_whitespace=True`) para obtener puntuaciones comparables a las del autor.
- No se documentan sesgos especificos ni composicion del dataset de entrenamiento, lo que dificulta evaluar su robustez en dominios concretos.
- La licencia MIT permite uso comercial, pero al ser un espejo conviene revisar tambien la licencia y el NOTICE del repositorio original.

## Enlaces

- Hugging Face: https://huggingface.co/ddimmery/wizard-boxer-tfidf
- Repositorio original: https://github.com/benjamin-recht/wizard-boxer
- Release v0.3.1: https://github.com/benjamin-recht/wizard-boxer/releases/tag/v0.3.1
