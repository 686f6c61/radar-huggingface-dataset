# JJ-773/roman-urdu-sentiment

## Resumen

Roman Urdu Sentiment es un clasificador de sentimiento ligero (TF-IDF de n-gramas de caracteres y palabras + regresión logística) desarrollado por JJ-773 para *roman urdu*, es decir, urdu escrito con alfabeto latino tal y como se usa habitualmente en WhatsApp, YouTube y Facebook en Pakistán. Resuelve un problema concreto: los modelos multilingües preentrenados han visto poco urdu romanizado y fallan ante la gran variabilidad ortográfica del idioma ("nahi", "nhi", "nahin"), mientras que un modelo de n-gramas de caracteres entrenado específicamente sobre este dominio lo supera con una fracción del tamaño.

El repositorio incluye dos variantes: `uci20k.joblib` (clasificación en 3 clases: positivo, neutro, negativo, unos 4 MB) y `rusad.joblib` (2 clases: positivo y negativo, unos 2 MB), además de métricas de test, matrices de confusión y una exportación a JSON comprimido para su uso en navegador. No es un modelo neuronal ni un LLM: es un pipeline clásico de scikit-learn pensado para investigación y prototipado rápido, con entrenamiento en 42 segundos y predicción en torno a 5 ms en CPU de portátil.

Su relevancia actual es de nicho pero clara: cubre un idioma y una variante ortográfica escasamente atendidos por los modelos generalistas, con licencia MIT, tamaño mínimo y despliegue trivial, lo que lo hace útil como línea base y para análisis de opiniones en redes sociales en roman urdu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clásico de scikit-learn: TF-IDF (n-gramas de caracteres 2-5 con conciencia de límites de palabra + unigramas y bigramas de palabras, TF sublineal, normalización L2 por separado) + regresión logística multinomial (solver lbfgs) |
| Parametros totales | No aplica en sentido neuronal; el artefacto `uci20k.joblib` ocupa unos 4 MB y `rusad.joblib` unos 2 MB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de bolsa de n-gramas, sin ventana de contexto definida) |
| Tipos de cuantizacion | No aplica (serialización joblib/pickle; no hay cuantización) |
| Idiomas soportados | Urdu romanizado (etiqueta `ur`); el entrenamiento es sobre texto social en roman urdu |
| Licencia | MIT |
| Formato de pesos | `joblib` (pickle de scikit-learn) y `model.json.gz` (exportación JSON del modelo `uci20k` para implementación JavaScript en navegador) |

## Arquitectura y entrenamiento

El modelo no emplea una red neuronal sino un pipeline de procesamiento de lenguaje natural clásico. Las características son TF-IDF sobre n-gramas de caracteres de longitud 2 a 5 con conciencia de límites de palabra, combinadas con unigramas y bigramas de palabras; el TF es sublineal y cada bloque se normaliza L2 por separado. El clasificador es `LogisticRegression` de scikit-learn con solver `lbfgs` y configuración multinomial. El preprocesado aplica minúsculas, elimina URL y menciones (@), colapsa espacios en blanco, deduplica textos y descarta ejemplos con etiquetas contradictorias.

El entrenamiento se realizó sobre dos conjuntos públicos: el UCI Roman Urdu Data Set (unos 20 000 textos, 3 clases) y el Roman Urdu Sentiment Analysis Dataset (RUSAD, unos 11 000 textos, 2 clases), ambos con licencia CC BY 4.0. La evaluación se hizo sobre un 20 % estratificado de test (`random_state=42`) tras la limpieza. La innovación técnica destacable es precisamente la elección de n-gramas de caracteres: absorben la variación ortográfica del roman urdu mejor que embeddings de transformers multilingües congelados, que han visto poco urdu romanizado. El entrenamiento completo lleva 42 segundos y una predicción ronda los 5 ms en CPU de portátil.

## Capacidades

- Clasificación de sentimiento en texto de redes sociales en roman urdu.
- Modo de 3 clases (positivo, neutro, negativo) con `uci20k.joblib`.
- Modo de 2 clases (positivo, negativo) con `rusad.joblib`.
- Salida de probabilidades por clase mediante `predict_proba`, útil para umbrales personalizados.
- Robustez ante variaciones ortográficas del roman urdu ("nahi", "nhi", "nahin") gracias a los n-gramas de caracteres.
- Exportación a JSON (`model.json.gz`) para inferencia en navegador con JavaScript.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; no es un modelo generativo.

## Casos de uso

- Análisis de comentarios en redes sociales: clasificar automáticamente comentarios de YouTube, Facebook o WhatsApp en roman urdu para medir la polaridad de la conversación; el modelo está entrenado exactamente sobre ese tipo de texto y se ejecuta en milisegundos por predicción.
- Monitorización de opiniones de producto: procesar reseñas y feedback de clientes escritos en roman urdu y agregar porcentajes de positivo, neutro y negativo por producto o periodo.
- Prototipado rápido de pipelines de NLP: servir como línea base antes de invertir en un transformer ajustado, con un coste de entrenamiento de 42 segundos y un artefacto de 4 MB.
- Clasificación en el navegador: usar la exportación `model.json.gz` para inferencia local en una web o extensión sin enviar texto del usuario a un servidor.
- Enrutado y triaje de quejas: detectar mensajes negativos en un canal de atención al cliente en roman urdu para priorizarlos o escalarlos a un agente humano.
- Investigación académica sobre roman urdu: reproducir experimentos y comparar contra modelos multilingües congelados usando las métricas y matrices de confusión publicadas.
- Filtrado de contenido ofensivo como señal auxiliar: el modelo está entrenado con texto social que incluye lenguaje ofensivo, por lo que puede usarse como señal complementaria, nunca como decisión única.

## Benchmarks y rendimiento

Evaluación sobre el 20 % estratificado de test (`random_state=42`), tras eliminar duplicados y textos con etiquetas contradictorias:

| Dataset | Clases | Accuracy | Macro F1 | F1 macro en validación cruzada de 5 folds |
|---|---|---|---|---|
| UCI Roman Urdu Data Set (20k) | 3 | 0.683 | 0.673 | 0.662 ± 0.009 |
| RUSAD (11k) | 2 | 0.821 | 0.821 | 0.831 ± 0.007 |

Comparación con embeddings multilingües congelados + regresión logística sobre el mismo split:

| Modelo | Macro F1 UCI 20k | Macro F1 RUSAD |
|---|---|---|
| Este modelo (unos 4 MB) | 0.673 | 0.821 |
| multilingual-e5-small, congelado (118M parámetros) | 0.563 | 0.749 |
| paraphrase-multilingual-MiniLM-L12-v2, congelado (118M parámetros) | 0.532 | 0.703 |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo, incluidos portátiles de gama baja y navegadores (vía la exportación JSON).
- Opciones de despliegue: Python con `joblib` y scikit-learn 1.10.0 (versión usada al guardar los ficheros), el paquete `roman-urdu-sentiment` del repositorio de GitHub que aplica el preprocesado, o implementación JavaScript en navegador con `model.json.gz`. No aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de pesos neuronales.
- Latencia y throughput: aproximadamente 5 ms por predicción en CPU de portátil; el entrenamiento completo lleva 42 segundos.
- Almacenamiento: unos 4 MB para `uci20k.joblib` y unos 2 MB para `rusad.joblib`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Macro F1 UCI 20k | Macro F1 RUSAD | Licencia |
|---|---|---|---|---|---|
| Este modelo | TF-IDF + regresión logística | ~4 MB | 0.673 | 0.821 | MIT |
| multilingual-e5-small (congelado + regresión logística) | Transformer multilingüe | 118M parámetros | 0.563 | 0.749 | No disponible en la información proporcionada |
| paraphrase-multilingual-MiniLM-L12-v2 (congelado + regresión logística) | Transformer multilingüe | 118M parámetros | 0.532 | 0.703 | No disponible en la información proporcionada |

No se dispone de comparativas con otros clasificadores específicos de roman urdu en la información proporcionada.

## Limitaciones y advertencias

- Las frases mixtas se clasifican mal: el ejemplo de la model card "khana theek tha magar delivery bohat late thi" (comida bien pero entrega muy tarde) sale positivo con probabilidad 0.52.
- La mayoría de errores se producen entre la clase neutra y una clase polar.
- El modelo está pensado para investigación y prototipado; no debe usarse para tomar decisiones sobre personas.
- Los datos de entrenamiento son texto de redes sociales e incluyen lenguaje ofensivo, lo que puede sesgar las predicciones en contextos formales.
- Requiere scikit-learn 1.10.0 para cargar los ficheros `joblib`; versiones distintas pueden fallar.
- Los ficheros `joblib` son pickle: solo deben cargarse desde fuentes de confianza.
- El preprocesado debe replicarse exactamente (minúsculas, eliminar URL y menciones, colapsar espacios) para obtener resultados comparables a los publicados.
- Licencia MIT: permite uso comercial, pero la responsabilidad sobre el uso recae en el integrador.
- No es un modelo generativo ni tiene ventana de contexto: procesa textos individuales como bolsa de n-gramas.

## Enlaces

- Hugging Face: https://huggingface.co/JJ-773/roman-urdu-sentiment
- Demo en navegador (Space): https://huggingface.co/spaces/JJ-773/roman-urdu-sentiment
- Código, entrenamiento y benchmarks: https://github.com/Junaidjameel773/roman-urdu-sentiment
- UCI Roman Urdu Data Set: https://archive.ics.uci.edu/dataset/458/roman+urdu+data+set
- UCI Roman Urdu Sentiment Analysis Dataset (RUSAD): https://archive.ics.uci.edu/dataset/854/roman+urdu+sentiment+analysis+dataset+rusad
