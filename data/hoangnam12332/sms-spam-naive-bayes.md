# hoangnam12332/sms-spam-naive-bayes

## Resumen
`hoangnam12332/sms-spam-naive-bayes` es un clasificador binario de mensajes SMS en ingles que distingue entre `ham` (legitimo) y `spam`. No es una red neuronal ni un modelo de lenguaje: es un pipeline de scikit-learn formado por un `CountVectorizer` (n-gramas de 1 a 2, `min_df=2`, `max_df=0.9`) y un estimador `MultinomialNB` con `alpha=0.1`, serializado en un unico artefacto `nb_pipeline.joblib` que incluye el umbral de decision de spam (0,995788).

El modelo lo publica el usuario hoangnam12332 y esta pensado como linea base educativa de clasificacion de texto. Su relevancia practica radica en el coste computacional: con 0,1936 ms de latencia media por mensaje en un solo nucleo, puede ejecutarse en CPU sin GPU y con una huella de memoria minima, lo que lo hace adecuado para filtrado previo o como referencia frente a clasificadores basados en transformers.

El repositorio tiene 0 descargas y 0 likes, un tamano de 0,0 GB (artefacto de pocos kilobytes) y fue creado y actualizado el 29 de diciembre de 2026. La licencia se declara como `other`, sin texto adicional en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: CountVectorizer (ngram_range 1-2) + Multinomial Naive Bayes |
| Parametros totales | No disponible (modelo estadistico; el numero de parametros equivale al vocabulario por clases, no se reporta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (bolsa de palabras; sin ventana de contexto) |
| Tipos de cuantizacion | No aplica (no hay pesos en coma flotante de red neuronal; el artefacto es joblib) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | other |
| Formato de pesos | joblib (`nb_pipeline.joblib`) |

## Arquitectura y entrenamiento
El modelo es un clasificador probabilistico de bolsa de palabras. El `CountVectorizer` aplica `lowercase=True`, `ngram_range=(1, 2)`, `min_df=2` y `max_df=0.9`, y se ajusta dentro del pipeline para evitar fuga de datos entre particiones. El estimador es `MultinomialNB(alpha=0.1)`, con suavizado de Laplace/Lidstone; la model card indica que se evita `alpha=0` porque un token no visto podria producir una verosimilitud nula y anular el producto completo.

La seleccion de hiperparametros se hizo con `GridSearchCV` y validacion cruzada `StratifiedKFold` de 5 pliegues sobre el espacio `alpha ∈ {0.01, 0.1, 0.5, 1}` y `ngram_range ∈ {(1,1), (1,2)}`, con un F1 de spam de 0,9438 en la busqueda. El umbral de decision (0,995788) se eligio en una particion de validacion separada para alcanzar al menos 0,99 de precision, y despues se evaluo en el conjunto de test estratificado de 1.035 mensajes. El tiempo total de grid search mas refit fue de 2,0095 s. No se emplean tecnicas de RLHF, DPO ni ajuste por refuerzo.

## Capacidades
- Clasificacion binaria de texto corto en ingles (`ham` frente a `spam`) con probabilidad de spam via `predict_proba`.
- Extraccion de caracteristicas mediante n-gramas de palabras (1 y 2) con normalizacion a minusculas.
- Umbral de decision configurable dentro del propio artefacto (`model.spam_threshold_`).
- Inferencia en CPU con latencia muy baja (0,1936 ms por mensaje de media).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Multilingue: no; unicamente esta entrenado y evaluado en ingles.

## Casos de uso
- Filtrado previo de SMS en pasarelas de mensajeria: el modelo clasifica cada mensaje entrante en menos de 0,2 ms y permite descartar spam antes de enviarlo a un clasificador mas costoso o a un modelo de lenguaje.
- Moderacion de campanas de notificaciones: al exigir un umbral de 0,995788, se reduce el riesgo de bloquear mensajes legitimos, algo util cuando los falsos positivos implican perder avisos transaccionales.
- Linea base en investigacion: sirve como referencia reproducible (con split estratificado de 1.035 mensajes) frente a clasificadores basados en transformers en tareas de spam SMS.
- Deteccion de mensajes fraudulentos en entornos con recursos limitados: al no requerir GPU ni framework de deep learning, puede desplegarse en dispositivos embebidos o funciones serverless.
- Enrutado de colas de atencion al cliente: los mensajes marcados como `spam` con alta probabilidad se derivan a una cola de revision, mientras que los `ham` siguen el flujo normal.
- Analisis retrospectivo de corpus historicos: el pipeline permite reentrenar y recalibrar el umbral sobre datos propios de una organizacion sin infraestructura de entrenamiento profundo.

## Benchmarks y rendimiento
Resultados reportados por el autor en el conjunto de test estratificado de 1.035 mensajes:

| Metrica | Valor |
|---|---:|
| Precision de spam | 0,9915 |
| Recall de spam | 0,8931 |
| F1 de spam | 0,9398 |
| ROC-AUC | 0,9784 |
| Falsos positivos (ham bloqueado) | 1 |
| Falsos negativos (spam no detectado) | 14 |
| Umbral de probabilidad | 0,995788 |
| Tiempo de grid search + refit | 2,0095 s |
| Latencia media de inferencia por mensaje | 0,1936 ms |

No se proporcionan comparaciones con otros modelos en la informacion disponible. El autor advierte que estos resultados son especificos de esa particion y no constituyen una garantia en produccion.

## Requisitos de hardware
- VRAM: no aplica; el modelo se ejecuta en CPU y el artefacto joblib ocupa practicamente 0 GB.
- GPU recomendadas: ninguna; no se requiere aceleracion por hardware.
- Cabe en cualquier equipo consumer, incluidos portatiles y dispositivos de un solo nucleo.
- Opciones de despliegue: carga directa con `joblib.load` en Python con una version de scikit-learn compatible; no hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de pesos de red neuronal.
- Latencia y throughput: 0,1936 ms de media por mensaje en la medicion del autor, lo que equivale a varios miles de mensajes por segundo por nucleo en condiciones ideales (estimacion no reportada por el autor).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `hoangnam12332/sms-spam-naive-bayes` | CountVectorizer + MultinomialNB | No disponible | No aplica | F1 spam 0,9398; ROC-AUC 0,9784 | other | Hugging Face |
| Clasificadores de spam basados en transformers (p. ej. BERT afinado) | Red neuronal transformer | No disponible en esta ficha | 512 tokens tipicos | No disponible | Variable | Hugging Face |
| Regresion logistica con TF-IDF sobre SMS Spam Collection | Modelo lineal | No disponible | No aplica | No disponible | Variable | Repositorios publicos |

No se dispone de datos verificados de los modelos alternativos en la informacion proporcionada; la comparativa es cualitativa y no debe interpretarse como una evaluacion empirica.

## Limitaciones y advertencias
- Entrenado unicamente en ingles; no debe usarse con SMS en castellano u otros idiomas.
- Los falsos positivos pueden bloquear mensajes legitimos, incluidos codigos OTP; el autor lo senala de forma explicita.
- El umbral de 0,995788 prioriza precision sobre recall, lo que implica 14 falsos negativos (spam no detectado) en 1.035 mensajes de test.
- Los resultados dependen de la particion de test concreta y no garantizan el comportamiento en datos de produccion.
- Es un modelo de bolsa de palabras: no captura orden sintactico ni contexto semantico, por lo que puede ser evadido con ofuscacion de texto o vocabulario no visto.
- La licencia `other` no detalla condiciones de uso comercial; debe consultarse con el autor antes de un despliegue comercial.
- Al cargar artefactos joblib se ejecuta codigo serializado: solo deben cargarse desde fuentes de confianza y con versiones de scikit-learn compatibles.
- No es una red neuronal: no dispone de cuantizacion, ventana de contexto ni capacidades generativas.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/hoangnam12332/sms-spam-naive-bayes)
- [Repositorio de codigo fuente](https://github.com/NamNguyenHoangVn/sms-spam-naive-bayes-classification)
- [Dataset en Hugging Face](https://huggingface.co/datasets/hoangnam12332/sms-spam-collection)
- [Dataset original UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)
