# jalal-morsal/Home-work

## Resumen

`jalal-morsal/Home-work` es un repositorio de Hugging Face asociado a un cuaderno de Google Colab titulado `arabic_reviews_sentiment_camel_nb.ipynb`. No contiene un modelo de lenguaje con pesos neuronales, sino un flujo de trabajo de clasificación de sentimiento en arabe construido con scikit-learn (`TfidfVectorizer` + `MultinomialNB`) y preprocesado linguistico con CAMeL Tools 1.6.0. Se entrena sobre el corpus `ar_reviews_100k.tsv`, con 99.999 resenas y tres clases balanceadas (Positive, Mixed, Negative) de 33.333 ejemplos cada una.

El valor del repositorio es documental y didactico: describe paso a paso la normalizacion Unicode, eliminacion de diacriticos, tokenizacion, lematizacion y etiquetado POS morfologico aplicados a texto arabe, junto con la construccion del pipeline supervisado. El autor admite explicitamente en la model card que faltan la evaluacion sobre el conjunto de test, el `classification_report` y el guardado del modelo entrenado, por lo que el artefacto no es directamente desplegable.

Resulta relevante ahora como ejemplo reproducible de NLP arabe clasico (pre-transformers) y como advertencia sobre repositorios de Hugging Face que no publican pesos ni resultados verificables. La licencia declarada es Apache 2.0, aunque no se especifica que artefacto queda cubierto por ella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clasico de scikit-learn: `TfidfVectorizer` + `MultinomialNB` (no es un transformer ni una red neuronal profunda) |
| Parametros totales | No disponible (no es un modelo parametrico en el sentido habitual; el clasificador Naive Bayes almacena probabilidades por vocabulario) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el modelo opera como bolsa de palabras TF-IDF, sin ventana de contexto definida) |
| Tipos de cuantizacion | No disponible / no aplica |
| Idiomas soportados | Arabe (el corpus `ar_reviews_100k` y los recursos CAMeL Tools estan orientados al arabe moderno estandar) |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible; el autor no publica fichero de modelo (no hay safetensors, GGUF ni checkpoint de scikit-learn) |

Datos adicionales documentados en la model card: Python 3.11.7, CAMeL Tools 1.6.0, scikit-learn 1.9.1, pandas 2.2.3, ejecucion en Google Colab, 258.049 caracteristicas del `TfidfVectorizer` entrenadas sobre `x_train`, y particion 80/20 estratificada con `random_state=42`.

## Arquitectura y entrenamiento

El componente de modelado es un clasificador Multinomial Naive Bayes sobre representacion TF-IDF. El preprocesado combina utilidades de CAMeL Tools (`normalize_unicode`, `dediac_ar`, `normalize_alef_ar`, `normalize_teh_marbuta_ar`, `normalize_alef_maksura_ar`) con funciones propias (`step2_remove_diacritics`, `text_cl`). Sobre el texto limpio se aplican `simple_word_tokenize`, lematizacion mediante `MorphologyDB.builtin_db()` y `Analyzer`, y etiquetado POS con `MLEDisambiguator.pretrained('calima-msa-r13')` y `DefaultTagger(mle, 'pos')`.

Datos de entrenamiento: 99.999 resenas en `ar_reviews_100k.tsv`, separadas por tabulador, sin valores faltantes ni filas duplicadas, con 418.549 tokens unicos antes de la limpieza y un split de 80 % entrenamiento / 20 % test estratificado por etiqueta. No se documenta ningun proceso de RLHF, DPO ni ajuste fino neuronal. La model card senala deficiencias tecnicas del flujo: el entrenamiento usa `df['clean']` en lugar de unificar con la columna `camel_clean`, no se incluyen celdas de prediccion ni de evaluacion y la lematizacion esta limitada a `tokens[:10]` por motivos de velocidad.

## Capacidades

- Clasificacion de sentimiento en tres clases (Positive, Mixed, Negative) sobre resenas en arabe.
- Preprocesado linguistico arabe: normalizacion Unicode, eliminacion de diacriticos, normalizacion de alef, teh marbuta y alef maksura.
- Tokenizacion de palabras y lematizacion con diccionarios morfologicos de CAMeL Tools.
- Etiquetado morfologico (POS tagging) con el modelo `calima-msa-r13`.
- Extraccion de caracteristicas TF-IDF con unigramas y bigramas en el ejemplo de uso rapido (`ngram_range=(1, 2)`).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.
- No es un modelo generativo: no produce texto libre, solo etiquetas de clase.

## Casos de uso

- Analisis de opiniones en comercio electronico arabe: el pipeline asigna una etiqueta de sentimiento a resenas de producto, util para tableros de satisfaccion cuando no se dispone de presupuesto para modelos de lenguaje.
- Monitorizacion de reputacion en redes y foros: procesamiento por lotes de comentarios en arabe con un clasificador ligero que se ejecuta en CPU sin GPU.
- Filtrado previo en pipelines de soporte al cliente: derivar automaticamente las resenas negativas a un equipo humano antes de aplicar modelos mas costosos.
- Docencia y formacion en NLP arabe: el cuaderno sirve como material guiado para ensenar preprocesado morfologico, TF-IDF y Naive Bayes sobre un corpus balanceado.
- Linea base de referencia (baseline) para investigacion: permite comparar rapidamente modelos neuronales o transformers arabes frente a un clasificador clasico con 258.049 caracteristicas.
- Clasificacion en entornos con recursos muy limitados: al no requerir GPU ni pesos de gran tamano, es adecuado para dispositivos de borde o entornos con restricciones de memoria.
- Deteccion de polaridad mixta en encuestas: la clase intermedia "Mixed" permite separar opiniones ambiguas de las claramente positivas o negativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reconoce explicitamente que no se han incluido celdas de evaluacion sobre `x_test`, ni `classification_report` ni `accuracy_score`, por lo que no existe ninguna metrica verificable de precision, recall o F1.

## Requisitos de hardware

- VRAM: no requiere GPU; el pipeline (TF-IDF + MultinomialNB) se ejecuta en CPU y en memoria RAM convencional.
- Memoria RAM estimada: cientos de megas para el vocabulario de 258.049 caracteristicas y el corpus de 99.999 resenas; no disponible una cifra exacta.
- GPU recomendadas: no aplica; no se aprovecha aceleracion por GPU con esta arquitectura.
- Cabe en cualquier equipo consumer, incluidos portatiles basicos y entornos de Google Colab gratuitos.
- Opciones de despliegue: ejecucion directa con Python y scikit-learn; serializacion mediante `pickle` o `joblib` (no incluida en el repositorio). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no existir pesos de red neuronal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jalal-morsal/Home-work` | TF-IDF + MultinomialNB con CAMeL Tools | No aplica (bolsa de palabras) | No disponible | apache-2.0 | Cuaderno sin pesos |
| MARBERT / CAMeLBERT (variantes sentiment) | Transformer BERT para arabe | 512 tokens habituales | No disponible en la informacion proporcionada | Variable segun repositorio | Pesos publicados en Hugging Face |
| Clasificadores clasicos con CAMeL Tools de terceros | TF-IDF o SVM sobre texto arabe normalizado | No aplica | No disponible | Variable | Repositorios de codigo abierto |

La comparativa cuantitativa no es posible con la informacion proporcionada; los modelos comparables de la familia CAMeLBERT se citan como referencia categorica, no como datos verificados en esta ficha.

## Limitaciones y advertencias

- El repositorio no contiene el modelo entrenado ni pesos descargables: es un cuaderno de trabajo, no un artefacto listo para produccion.
- Ausencia de evaluacion: no hay metricas de accuracy, F1 ni matriz de confusion, por lo que el rendimiento real es desconocido.
- Etiquetado POS limitado: `MLEDisambiguator.pretrained('calima-msa-r13')` esta orientado a arabe moderno estandar, con posible degradacion en dialectos.
- Preprocesado inconsistente: se entrena con `df['clean']` en lugar de `camel_clean`, lo que puede introducir ruido y espacios sobrantes.
- Lematizacion truncada a los primeros 10 tokens (`tokens[:10]`), lo que reduce la calidad de las caracteristicas en textos largos.
- Riesgo de sesgo del corpus: `ar_reviews_100k` es un conjunto concreto cuyas fuentes y dominio no se detallan; el modelo puede no generalizar a otros dominios o generos.
- Clasificador probabilistico simple: sensible a palabras frecuentes y sin capacidad de captar negacion compleja ni contexto a largo plazo.
- Licencia Apache 2.0 declarada a nivel de repositorio, pero sin especificacion de que cubre exactamente (codigo, datos o ambos); verificar antes de uso comercial.
- Los enlaces devueltos por la busqueda web (recetas de salsa) no guardan relacion con este modelo y no deben considerarse documentacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jalal-morsal/Home-work
- CAMeL Tools: https://github.com/CAMeL-Lab/camel_tools
- Corpus `ar_reviews_100k` (referencia del dataset citado): https://huggingface.co/datasets/arbml/ar_reviews_100k
- scikit-learn: https://scikit-learn.org/stable/
- Google Colab: https://colab.research.google.com/
