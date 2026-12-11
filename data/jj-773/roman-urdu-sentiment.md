# JJ-773/roman-urdu-sentiment

## Resumen

Roman Urdu Sentiment es un clasificador de sentimiento binario y tricategorico para roman urdu, es decir, urdu escrito con alfabeto latino tal y como se emplea en WhatsApp, YouTube o Facebook en Pakistan. Lo desarrolla el usuario JJ-773 (Junaid Jameel) y se publica bajo licencia MIT en Hugging Face. No es un modelo neuronal: es un pipeline clasico de scikit-learn que combina TF-IDF de n-gramas de caracteres y palabras con una regresion logistica multinomial.

El modelo resuelve un problema concreto: los transformers multilingues preentrenados han visto muy poco urdu romanizado, por lo que rinden mal en esta variante. El autor demuestra que un clasificador ligero de unos 4 MB supera a embeddings congelados de modelos de 118 millones de parametros en macro F1 (0,673 frente a 0,563 en UCI 20k; 0,821 frente a 0,749 en RUSAD). La clave esta en los n-gramas de caracteres, que absorben la enorme variacion ortografica del roman urdu ("nahi", "nhi", "nahin").

Se distribuye en dos artefactos joblib: uno de tres clases (positivo, neutro, negativo) entrenado sobre UCI Roman Urdu Data Set (20k) y otro binario entrenado sobre RUSAD (11k). Es relevante para prototipado rapido y analisis de opiniones en redes sociales en un idioma con escasa cobertura de herramientas NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (n-gramas de caracteres 2-5 y palabras 1-2) + regresion logistica multinomial (scikit-learn, solver lbfgs) |
| Parametros totales | No aplica (modelo lineal; tamano de artefacto ~4 MB para 3 clases y ~2 MB para 2 clases) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; clasifica un texto por inferencia) |
| Tipos de cuantizacion | No disponible (no aplica; pesos en joblib y exportacion JSON comprimida) |
| Idiomas soportados | Urdu romanizado (ur) |
| Licencia | MIT |
| Formato de pesos | joblib (pickle de scikit-learn), model.json.gz para implementacion JavaScript |

## Arquitectura y entrenamiento

El pipeline extrae dos representaciones TF-IDF normalizadas por separado con L2: n-gramas de caracteres de longitud 2 a 5 con conciencia de limites de palabra, y unigramas y bigramas de palabras, ambos con TF sublineal. Sobre esas caracteristicas se ajusta una regresion logistica multinomial (lbfgs) de scikit-learn. El preprocesado consiste en pasar a minusculas, colapsar espacios en blanco, eliminar duplicados y descartar textos con etiquetas contradictorias.

Los datos de entrenamiento son dos conjuntos publicos de UCI con licencia CC BY 4.0: UCI Roman Urdu Data Set (20.000 textos, 3 clases) y RUSAD (11.000 textos, 2 clases). La evaluacion se hace sobre un 20 % estratificado reservado (random_state=42) y con validacion cruzada de 5 pliegues. El autor reporta 42 segundos de entrenamiento y unos 5 ms por prediccion en CPU de portatil. No se menciona uso de RLHF, DPO ni ajuste fino neuronal; la innovacion es el uso de n-gramas de caracteres para tolerar la variabilidad ortografica del roman urdu.

## Capacidades

- Clasificacion de sentimiento en tres clases (positivo, neutro, negativo) con el modelo uci20k.
- Clasificacion de sentimiento binaria (positivo, negativo) con el modelo rusad.
- Salida de probabilidades por clase mediante `predict_proba`, util para umbrales y analisis de confianza.
- Tolerancia a variantes ortograficas del roman urdu gracias a los n-gramas de caracteres.
- Ejecucion en CPU con latencia muy baja (~5 ms por prediccion).
- Exportacion a JavaScript mediante model.json.gz para inferencia en navegador.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Analisis de sentimiento en comentarios de redes sociales: el modelo clasifica texto roman urdu de YouTube, Facebook o WhatsApp en positivo, neutro o negativo, con un coste computacional minimo y sin GPU.
- Monitorizacion de opiniones de producto: procesar resenas y feedback de clientes pakistanies escritos en roman urdu para agregar sentimiento por producto o campana.
- Moderacion y triaje de contenido: prefiltrar grandes volumenes de comentarios para detectar polaridad negativa y priorizar la revision humana.
- Enriquecimiento de pipelines de analytics: etiquetar en lote miles de textos en CPU en pocos segundos, integrándose en un ETL o en un job programado.
- Prototipado rapido de aplicaciones NLP: validar una idea de producto de analisis de sentimiento para urdu romanizado antes de invertir en un modelo neuronal mayor.
- Inferencia en navegador o en el borde: usar la exportacion JSON con la implementacion JavaScript para clasificar texto en el cliente sin enviar datos a un servidor.
- Investigacion linguistica: estudiar la variacion ortografica del roman urdu y la distribucion de sentimiento en corpus de redes sociales.

## Benchmarks y rendimiento

Resultados sobre el 20 % de test estratificado reservado, tras eliminar duplicados y textos con etiquetas contradictorias.

| Dataset | Clases | Accuracy | Macro F1 | Macro F1 en CV de 5 pliegues |
|---|---|---|---|---|
| UCI Roman Urdu Data Set (20k) | 3 | 0,683 | 0,673 | 0,663 ± 0,004 |
| RUSAD (11k) | 2 | 0,821 | 0,821 | 0,831 ± 0,007 |

Comparativa con embeddings multilingues congelados mas regresion logistica sobre el mismo split:

| Modelo | Macro F1 UCI 20k | Macro F1 RUSAD |
|---|---|---|
| Este modelo (~4 MB) | 0,673 | 0,821 |
| multilingual-e5-small, congelado (118M parametros) | 0,563 | 0,749 |
| paraphrase-multilingual-MiniLM-L12-v2, congelado (118M parametros) | 0,532 | 0,703 |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: el artefacto ocupa ~4 MB (3 clases) o ~2 MB (2 clases) en disco y una fraccion minima en memoria.
- Despliegue: carga directa con `joblib` en Python (scikit-learn 1.10.0), exportacion JSON para JavaScript en navegador, o integracion en cualquier servicio que ejecute Python.
- Latencia y throughput: ~5 ms por prediccion en CPU de portatil y ~42 s de entrenamiento segun el autor; el throughput en lote es alto al ser un modelo lineal.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Macro F1 UCI 20k | Macro F1 RUSAD | Licencia |
|---|---|---|---|---|---|---|
| Roman Urdu Sentiment (este modelo) | TF-IDF + regresion logistica | No aplica (~4 MB) | No aplica | 0,673 | 0,821 | MIT |
| multilingual-e5-small (congelado) | Transformer + regresion logistica | 118M | No disponible | 0,563 | 0,749 | No disponible |
| paraphrase-multilingual-MiniLM-L12-v2 (congelado) | Transformer + regresion logistica | 118M | No disponible | 0,532 | 0,703 | No disponible |

No se dispone de datos de otros clasificadores especificos de roman urdu en la informacion proporcionada.

## Limitaciones y advertencias

- Las frases mixtas se clasifican mal: el ejemplo de la model card "khana theek tha magar delivery bohat late thi" sale positivo con 0,52 de probabilidad.
- La mayoria de los errores se producen entre la clase neutra y una clase polar.
- El modelo solo cubre urdu romanizado; no procesa urdu en escritura arabe ni otros idiomas.
- Los datos de entrenamiento son texto de redes sociales y contienen lenguaje ofensivo.
- No debe usarse para tomar decisiones sobre personas individuales.
- Esta pensado para investigacion y prototipado, no para produccion critica.
- Los archivos joblib son pickles: solo deben cargarse desde fuentes de confianza.
- Requiere scikit-learn 1.10.0 exactamente, la version con la que se guardaron los artefactos.
- Es necesario pasar el texto a minusculas y colapsar espacios antes de predecir, igual que en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JJ-773/roman-urdu-sentiment
- Demo en navegador (Space): https://huggingface.co/spaces/JJ-773/roman-urdu-sentiment
- Codigo, entrenamiento y benchmarks: https://github.com/Junaidjameel773/roman-urdu-sentiment
- UCI Roman Urdu Data Set: https://archive.ics.uci.edu/dataset/458/roman+urdu+data+set
- RUSAD: https://archive.ics.uci.edu/dataset/854/roman+urdu+sentiment+analysis+dataset+rusad
