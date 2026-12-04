# Marvinds/fraud-baseline-logreg

## Resumen

`fraud-baseline-logreg` es una regresion logistica deliberadamente simple para deteccion de fraude en transacciones bancarias, publicada por el usuario Marvinds en Hugging Face. No es un modelo de lenguaje ni una red neuronal: es un estimador clasico de scikit-learn serializado con joblib, entrenado sobre el dataset sintetico `Marvinds/synthetic-bank-transactions`. Su proposito explicito no es competir en rendimiento, sino servir como referencia ("baseline") transparente y rapida de reentrenar contra la que medir experimentos posteriores como gradient boosting, modelos de secuencia o features de grafo.

El modelo resuelve un problema de clasificacion tabular binaria con fuerte desbalance de clases (0,6 % de fraude en el conjunto de test). Su valor tecnico esta en la metodologia: evaluacion temporal (entrenar con el pasado, testear con el futuro, nunca split aleatorio) y uso de PR-AUC y recall a precision fija en lugar de accuracy, que resulta inutil a esa tasa de fraude. Los coeficientes del modelo son interpretables y coinciden con el mecanismo de fraude inyectado por el generador sintetico.

Es relevante ahora como ejemplo de buena practica en pipelines de fraude y como punto de partida reproducible: el repositorio incluye script de entrenamiento, hash SHA-256 del artefacto y features documentadas. No debe interpretarse como evidencia de rendimiento en fraude real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn), clasificador lineal sobre features tabulares estandarizadas |
| Parametros totales | no disponible (coeficientes por feature; conjunto reducido de features) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, una fila por transaccion) |
| Tipos de cuantizacion | no aplica; artefacto joblib en precision nativa de scikit-learn |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `model.joblib` (pickle de scikit-learn) + `model.joblib.sha256` |

## Arquitectura y entrenamiento

La arquitectura es una regresion logistica binaria de scikit-learn con `class_weight="balanced"` y estandarizacion previa de las features numericas. Las variables de entrada son `log(amount)`, `amount_vs_avg`, `txn_count_24h`, `is_foreign`, `is_new_device`, `is_night` (franja 00-04) y codificacion one-hot de `merchant_category` y `channel`. El entrenamiento se realizo con scikit-learn 1.9.1 sobre el dataset sintetico `Marvinds/synthetic-bank-transactions`, con un split temporal: el primer 80 % de las transacciones para entrenar y el ultimo 20 % (20.000 filas, 0,6 % de fraude) para test.

No se documenta numero de tokens ni composicion de dataset mas alla de la referencia al generador sintetico, ni se menciona RLHF/DPO (no aplica). La innovacion tecnica destacable no es arquitectonica sino metodologica: evaluacion estrictamente temporal, seleccion de metricas adecuadas al desbalance (PR-AUC y recall a precision fija) y verificacion de integridad del artefacto mediante hash SHA-256 antes de cargarlo. Los coeficientes de mayor magnitud son `txn_count_24h` (+1,66) y `amount_vs_avg` (+1,61), coherentes con el patron de velocidad y pico de importe inyectado por el generador.

## Capacidades

- Clasificacion binaria de transacciones como fraude o no fraude a partir de features tabulares precalculadas.
- Interpretabilidad directa: los coeficientes permiten auditar que senales impulsan cada prediccion.
- Evaluacion con probabilidades calibrables (aunque la calibracion queda como trabajo futuro segun la model card).
- Reentrenamiento rapido y reproducible mediante `uv run train.py --data ... --out model`.
- Verificacion de integridad del artefacto con SHA-256 antes de la carga.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.
- No procesa texto libre ni secuencias: requiere ingenieria de features previa.

## Casos de uso

- Referencia de comparacion en experimentos de fraude: cualquier modelo posterior (HistGradientBoosting, secuencial, grafo) se mide contra este baseline con el mismo split temporal, lo que permite cuantificar la mejora real.
- Deteccion de fraude en tiempo real de baja latencia: al ser un modelo lineal sobre features precalculadas, la inferencia es practicamente instantanea y encaja en un servicio de scoring por transaccion.
- Priorizacion de colas de revision manual: usando recall a precision fija (0,7355 a precision >= 0,5), el equipo puede dimensionar la cola de analistas segun su capacidad operativa.
- Auditoria y explicabilidad regulatoria: los coeficientes permiten justificar ante compliance por que una transaccion fue marcada, algo que modelos opacos no ofrecen directamente.
- Prototipado rapido de pipelines de datos: sirve para validar features (velocidad, desvio de importe, dispositivo nuevo) antes de invertir en modelos mas costosos.
- Deteccion de deriva (concept drift): al ser barato de reentrenar, permite monitorizar de forma continua si la relacion entre features y fraude cambia con el tiempo (linea de trabajo futura declarada por el autor).
- Formacion y docencia: ejemplo completo y reproducible de evaluacion correcta bajo desbalance extremo con split temporal.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre split temporal con 20.000 filas de test y 0,6 % de fraude:

| Metrica | Valor |
|---|---|
| ROC-AUC | 0,9849 |
| PR-AUC | 0,7203 |
| Recall @ precision >= 0,5 | 0,7355 |
| Recall @ precision >= 0,8 | 0,6281 |

El autor advierte explicitamente que estos numeros provienen de datos sinteticos con generador conocido y no constituyen una afirmacion sobre rendimiento en fraude real.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: ninguna necesaria; cualquier CPU moderna es suficiente.
- Cabe en cualquier entorno, incluidos dispositivos de bajos recursos y contenedores ligeros.
- Opciones de despliegue: carga directa con `joblib` en Python, exposicion mediante FastAPI/Flask, o serializacion a ONNX para servir en otros runtimes.
- Latencia y throughput: no publicados; por la naturaleza lineal del modelo se espera latencia de microsegundos a pocos milisegundos por fila en CPU, aunque no hay cifras oficiales.
- Requiere scikit-learn 1.9.1 (version de entrenamiento) para garantizar compatibilidad del pickle.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | PR-AUC (mismo dataset) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fraud-baseline-logreg | Regresion logistica | no disponible | no aplica | 0,7203 | MIT | Hugging Face |
| HistGradientBoosting (propuesto por el autor) | Gradient boosting | no disponible | no aplica | no disponible (pendiente) | no disponible | no disponible |
| Modelos secuenciales (propuestos por el autor) | no especificado | no disponible | no disponible | no disponible (pendiente) | no disponible | no disponible |

No se dispone de resultados publicados de alternativas sobre el mismo dataset en la informacion proporcionada; el autor lista gradient boosting, modelos de secuencia y features de grafo como experimentos futuros sin cifras.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre datos sinteticos con generador conocido: los resultados no son extrapolables a fraude real.
- Modelo lineal: no captura interacciones no lineales ni dependencias temporales entre transacciones sin ingenieria de features adicional.
- Requiere features precalculadas (`txn_count_24h`, `amount_vs_avg`, etc.); no procesa datos crudos.
- El artefacto es un pickle de joblib: cargarlo ejecuta codigo, por lo que solo deben cargarse ficheros de confianza y verificarse el SHA-256.
- Dependencia de la version de scikit-learn 1.9.1; otras versiones pueden romper la compatibilidad del pickle.
- Calibracion de probabilidades pendiente: los umbrales de decision deben ajustarse a la capacidad de la cola de revision.
- Riesgo de deriva de concepto no evaluado (el propio autor lo marca como trabajo futuro con dataset v2).
- No disponible informacion sobre sesgos por segmento de clientes o geografia.
- Licencia MIT permite uso comercial, pero sin garantias implicitas de idoneidad para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marvinds/fraud-baseline-logreg
- Dataset sintetico: https://huggingface.co/datasets/Marvinds/synthetic-bank-transactions
