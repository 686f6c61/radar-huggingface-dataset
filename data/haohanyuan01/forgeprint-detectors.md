# HaohanYuan01/ForgePrint-detectors

## Resumen

ForgePrint-detectors es un conjunto de cuatro clasificadores de autoria entrenados para predecir que modelo de lenguaje genero un texto dado, distinguiendo entre Gemini, Claude, Grok y GPT. Lo desarrolla HaohanYuan01 (Yuan, Chen, Niu, Guo, Xu y Zhang) como parte del trabajo "Forging LLM Authorship Fingerprints with Targeted Rewriting", y se publica como material de auditoria y linea base para investigacion en procedencia de texto generado por IA.

El repositorio agrupa cuatro detectores independientes: un RoBERTa-base afinado (476 MB), un DeBERTa-v3-base afinado (704 MB), un GPT-2 con cabeza de clasificacion (475 MB) y un clasificador TF-IDF con SVM lineal (14 MB). La suite alcanza un 85,9% de acierto al nombrar el modelo fuente sobre resumenes sin modificar del split CNN/DailyMail. No es un modelo generativo: es una herramienta de clasificacion de texto en ingles.

Su relevancia actual es metodologica: el articulo demuestra que esa precision no sobrevive a una reescritura deliberada, de modo que estos detectores sirven precisamente para medir si una reescritura transfiere o no. El modelo reescritor estudiado contra ellos, ForgePrint-4B, se distribuye por separado y bajo peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro clasificadores: RoBERTa-base, DeBERTa-v3-base, GPT-2 con cabeza de clasificacion y TF-IDF + SVM lineal |
| Parametros totales | No disponible (RoBERTa-base y DeBERTa-v3-base son ~0,1-0,2 B; GPT-2 ~0,1 B; SVM sin parametros neuronales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors y joblib; los transformers se pueden cuantizar de forma estandar) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) y joblib (TF-IDF + SVM) |
| Etiquetas de salida | Gemini, Claude, Grok, Gpt (en ese orden) |
| Tamano del repo | 1,8 GB |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El conjunto no es un unico modelo, sino un ensemble de cuatro clasificadores heterogeneos. Tres son transformers afinados para clasificacion de secuencias (RoBERTa-base, DeBERTa-v3-base y GPT-2 con cabeza de clasificacion), y el cuarto es un pipeline clasico de TF-IDF alimentado a una SVM lineal. Las predicciones se agregan como `mean4`, la media no ponderada de los cuatro. DeBERTa-v3 se entreno con el tokenizer lento, y el cargador lo tiene en cuenta porque usar el rapido cambia los input ids.

El entrenamiento se realizo sobre un split de CNN/DailyMail disjunto del conjunto de test reportado, con textos atribuidos a los cuatro modelos objetivo. Un detalle metodologico clave: el ataque de reescritura descrito en el articulo nunca consulta estos detectores, lo que los convierte en una prueba justa de si una reescritura transfiere de verdad. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO (no procede en clasificadores).

## Capacidades

- Clasificacion de autoria: dado un texto, predice cual de los cuatro modelos (Gemini, Claude, Grok, GPT) lo genero.
- Ensemble multi-modelo: cuatro clasificadores independientes cuyas predicciones se pueden comparar o promediar.
- Baseline de procedencia: proporciona una referencia medible para investigacion en deteccion de texto generado por IA.
- Evaluacion de robustez: permite cuantificar si una reescritura (por ejemplo, con ForgePrint-4B) evade la atribucion.
- Detector ligero: la variante TF-IDF + SVM (14 MB) permite despliegue de bajo coste.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; es exclusivamente un clasificador de texto.

## Casos de uso

- Auditoria de atribucion en investigacion: usar los cuatro detectores sobre un corpus de textos generados para medir la precision de cada arquitectura y comparar con el `mean4` reportado del 85,9%.
- Evaluacion de ataques de reescritura: pasar textos originales y reescritos por ForgePrint-4B y comprobar la caida de acierto, validando si la reescritura transfiere entre modelos.
- Linea base para nuevos detectores de procedencia: emplear la suite como referencia contra la que comparar propuestas mas robustas, tal como propone el articulo.
- Analisis forense de documentos: en un entorno controlado en ingles, estimar que familia de modelo pudo generar un fragmento, tratando la prediccion como indicio y no como prueba.
- Filtrado y moderacion de contenido generado: clasificar lotes de resumenes o textos para separar por modelo de origen en pipelines de curacion de datos.
- Experimentacion docente y reproduccion: cargar los checkpoints con la libreria `forgeprint` y reproducir los resultados del paper sobre CNN/DailyMail.
- Despliegue ligero en CPU: usar la variante TF-IDF + SVM para clasificacion de alto volumen sin GPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de la suite (`mean4`) sobre resumenes sin modificar | 85,9% |
| Precision tras reescritura deliberada | No sobrevive (segun el articulo) |
| Desglose por detector individual | No disponible |
| Comparacion con MMLU, HumanEval, GSM8K | No aplica (es un clasificador, no un LLM generativo) |

No se han publicado en la informacion disponible resultados desglosados por cada uno de los cuatro clasificadores ni comparativas numericas con otros detectores de autoria.

## Requisitos de hardware

- VRAM estimada: los tres transformers suman aproximadamente 1,6 GB de pesos; en fp32 caben en menos de 4 GB de VRAM, y en fp16 en torno a 1 GB. La variante TF-IDF + SVM corre en CPU sin GPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien A100 o H100 si se procesan lotes grandes.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de gama baja o en CPU para la variante TF-IDF.
- Opciones de despliegue: transformers con la libreria `forgeprint`, o inferencia directa por modelo; el SVM requiere joblib/scikit-learn. No se documenta soporte especifico para vLLM, TGI o Ollama (son clasificadores, no generadores).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ForgePrint-detectors | Ensemble de 4 clasificadores | ~0,1-0,2 B por transformer | No disponible | 85,9% (`mean4`) | MIT | Hugging Face |
| Detectores de autoria monomodelo (RoBERTa-base afinado) | Clasificador unico | ~0,1 B | No disponible | No disponible | Segun autor | Variable |
| Clasificadores TF-IDF + SVM de procedencia | Clasico | Sin parametros neuronales | No aplica | No disponible | Variable | Variable |

No se dispone en la informacion proporcionada de comparativas numericas con otros detectores de autoria publicados; la tabla recoge solo categorias de referencia.

## Limitaciones y advertencias

- La precision del 85,9% no sobrevive a una reescritura deliberada; tratar una prediccion confiada como prueba de origen es exactamente el error que documenta el articulo.
- Solo cubre cuatro modelos objetivo (Gemini, Claude, Grok, GPT) y solo en ingles; textos de otros modelos o idiomas quedan fuera del espacio de etiquetas.
- Es un clasificador, no un generador: no produce texto ni razona; no admite tool calling ni agentes.
- Riesgo de falsos positivos y de sobreconfianza en textos cortos o atipicos; el entrenamiento se limita a un split de CNN/DailyMail, lo que puede limitar la generalizacion a otros dominios.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera del escenario del paper.
- Licencia MIT permite uso comercial, pero el uso previsto declarado es auditoria e investigacion; no se garantiza idoneidad forense.
- DeBERTa-v3 requiere el tokenizer lento; usar el rapido altera los input ids y puede degradar las predicciones.
- El modelo reescritor ForgePrint-4B se distribuye por separado y bajo peticion, no incluido en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/HaohanYuan01/ForgePrint-detectors
- Paper: https://arxiv.org/abs/2609.38831
- Pagina del proyecto: https://haohanyuan01.github.io/ForgePrint/
- Codigo: https://github.com/HaohanYuan01/ForgePrint
- Demo: https://huggingface.co/spaces/HaohanYuan01/ForgePrint
- Modelo reescritor (bajo peticion): https://huggingface.co/HaohanYuan01/ForgePrint-4B
