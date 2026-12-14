# MhamedRayan/devsecops-random-forest

## Resumen

`MhamedRayan/devsecops-random-forest` es un clasificador tabular binario basado en Random Forest y entrenado con scikit-learn, publicado por el usuario MhamedRayan. Su tarea es estimar el riesgo de defecto de un modulo de software a partir de 21 metricas estaticas de codigo del dataset NASA/PROMISE PC1, a las que el pipeline anade cinco caracteristicas derivadas (densidad de complejidad, esfuerzo por linea, ratio de comentarios, densidad de ramas y reutilizacion de operandos) hasta sumar 26 columnas de entrada.

El modelo forma parte de un auditor DevSecOps de tres agentes (metricas, transformer y gatekeeper) y se presenta como el primer agente, encargado de la senal estructural de riesgo. No es un modelo de lenguaje: no procesa texto libre ni genera contenido, sino vectores numericos. Su relevancia practica esta en que ejemplifica el uso de modelos tabulares ligeros dentro de pipelines de analisis estatico para priorizar revisiones de codigo, aunque el artefacto publicado tiene un alcance muy limitado (0 descargas, 0 likes, licencia sin especificar y un unico snapshot de datos sin versionar).

El artefacto es un unico fichero `model.joblib` que empaqueta el estimador, las columnas crudas, las columnas de caracteristicas y el umbral de decision. El umbral es 0,3183, ajustado mediante validacion cruzada con la metrica F2 sobre el conjunto de entrenamiento. El repositorio ocupa 0,0 GB y no incluye pesos en formatos habituales de IA generativa como safetensors o GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn), clasificacion tabular binaria |
| Parametros totales | no disponible (numero de arboles y profundidad no documentados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (artefacto joblib; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | other (el autor indica que no esta especificada y pide actualizar el campo antes de publicar) |
| Formato de pesos | joblib (`model.joblib`, bundle con `model`, `raw_cols`, `feature_cols`, `threshold`) |
| Version | 1.0.0 (release inicial) |
| Tarea | Clasificacion tabular binaria (defecto / sin defecto) |
| Entrada | 21 metricas numericas crudas + 5 derivadas = 26 columnas en orden fijo |
| Salida | `predict_proba(X)[0, 1]` como puntuacion de riesgo en [0, 1], sin calibrar |
| Umbral de decision | 0,3183 (`high_risk = score >= 0.3183`) |
| Semilla | 42 |
| Datos de entrenamiento | NASA/PROMISE PC1 (`pc1.csv`), snapshot estatico sin hash de revision |

## Arquitectura y entrenamiento

El modelo es un Random Forest de scikit-learn para clasificacion binaria sobre datos tabulares. No hay informacion sobre el numero de arboles, la profundidad maxima, el criterio de division ni otros hiperparametros; el autor menciona que `metadata.json` refleja el dataset, el umbral y los mejores parametros, pero esos valores no aparecen en la informacion disponible. El preprocesado es determinista y explicito: se exigen las 21 metricas numericas sin valores faltantes (no se imputa nada) y se calculan cinco ratios con denominadores incrementados en uno para evitar divisiones por cero:

- `complexity_density = vg / (loc + 1)`
- `effort_per_loc = e / (loc + 1)`
- `comment_ratio = locomment / (loc + 1)`
- `branch_density = branchcount / (loc + 1)`
- `operand_reuse = total_opnd / (uniq_opnd + 1)`

Las 21 metricas de entrada son `loc`, `vg`, `evg`, `ivg`, `n`, `v`, `l`, `d`, `i`, `e`, `b`, `t`, `locode`, `locomment`, `loccodeandcomment`, `loblank`, `uniq_op`, `uniq_opnd`, `total_op`, `total_opnd` y `branchcount`. El orden final de las 26 columnas de `feature_cols` debe coincidir exactamente con el documentado, lo que convierte la consistencia del esquema en un requisito duro de integracion.

El entrenamiento se realizo sobre el conjunto NASA/PROMISE PC1, un corpus historico de metricas de modulos de software con etiquetas de defecto. El autor advierte que las metricas procedentes de otros lenguajes o dominios quedan fuera de distribucion. No se documenta el numero de filas, la particion train/test, el balance de clases, ni si hubo calibracion de probabilidades; de hecho, se indica explicitamente que la salida de `predict_proba` no esta calibrada. El umbral 0,3183 se selecciono optimizando F2 en validacion cruzada sobre entrenamiento, lo que sesga la decision hacia la recuperacion de positivos (defectos) a costa de precisar menos.

## Capacidades

- Clasificacion binaria tabular: estima la probabilidad de defecto de un modulo a partir de metricas estaticas de codigo.
- Ingenieria de caracteristicas integrada en el flujo de inferencia: cinco ratios derivados calculados a partir de las 21 metricas crudas.
- Salida con umbral configurable: devuelve la puntuacion cruda y una etiqueta booleana `high_risk` segun el umbral 0,3183.
- Empaquetado autocontenido: el bundle joblib incluye columnas y umbral, lo que reduce el riesgo de desalineacion si se usa el wrapper de referencia.
- Formato de salida de referencia en JSON con campos `struct_risk_score`, `high_risk`, `threshold`, `status` y `reason`.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: es un clasificador tabular, no un modelo generativo.
- Sin capacidades multilingues: las entradas son numericas y no hay procesamiento de lenguaje natural.

## Casos de uso

- Priorizacion de revisiones de codigo en un pipeline de CI: tras extraer las 21 metricas con una herramienta de analisis estatico, el modelo puntua cada modulo y marca como `high_risk` los que superan 0,3183, de modo que el equipo de revision concentra el esfuerzo en los ficheros con mayor probabilidad de defecto.
- Gatekeeper en un auditor DevSecOps de varios agentes: el modelo actua como primera senal estructural antes de pasar el codigo a un transformer o a un agente de decision, y su salida JSON encaja en un contrato de mensajes entre agentes.
- Analisis de regresiones historicas: aplicar el modelo a snapshots de metricas de versiones antiguas para localizar modulos con riesgo persistente y contrastar con los defectos realmente registrados.
- Screening de candidatos a pruebas unitarias: los modulos con puntuacion alta son buenos candidatos para anadir cobertura antes de un release, dado que el umbral se optimizo con F2 y favorece la recuperacion de defectos.
- Investigacion academica sobre prediccion de defectos: el artefacto sirve como linea base reproducible (semilla 42, umbral documentado) para comparar con otros clasificadores tabulares sobre NASA/PROMISE PC1.
- Integracion en dashboards de calidad: exponer `struct_risk_score` como metrica por modulo y seguir su evolucion entre commits, siempre que las metricas de entrada se extraigan con el mismo esquema de 21 columnas.
- Filtrado previo en pipelines de analisis costoso: descartar o marcar modulos de bajo riesgo antes de ejecutar analisis mas caros (LLM, revision manual, pruebas dinamicas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta que el umbral 0,3183 se ajusto con F2 en validacion cruzada sobre entrenamiento, sin reportar valores de precision, recall, F1, AUC ni matriz de confusion. Tampoco se indica el numero de arboles ni el tiempo de inferencia.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo es un Random Forest de scikit-learn que se ejecuta en CPU. El consumo de memoria depende del numero de arboles y de su profundidad, datos que no se han publicado.
- GPU recomendadas: no aplica; scikit-learn no acelera Random Forest en GPU de forma nativa.
- GPU de consumo: irrelevante para este artefacto; cualquier CPU moderna es suficiente para un modelo de este tipo, aunque no se dispone de mediciones de latencia.
- Opciones de despliegue: carga directa con `joblib.load` en Python, servido mediante un wrapper propio (el autor describe un wrapper de referencia que devuelve JSON), o exposicion como microservicio con FastAPI o similar. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos tabulares de scikit-learn.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MhamedRayan/devsecops-random-forest | Random Forest (scikit-learn) | 26 caracteristicas tabulares | no aplica | other (sin especificar) | Hugging Face, 0 descargas |
| Clasificadores tabulares de scikit-learn (p. ej. GradientBoostingClassifier, LogisticRegression) | Arboles / lineal | Tabular | no aplica | BSD-3-Clause (scikit-learn) | Libreria estandar, ampliamente disponible |
| XGBoost / LightGBM sobre NASA/PROMISE PC1 | Gradient boosting | Tabular | no aplica | Apache-2.0 / MIT | Librerias estandar, ampliamente disponibles |
| Modelos de lenguaje para revision de codigo (p. ej. CodeLlama, Qwen-Coder) | Transformer generativo | Texto de codigo | Miles de tokens | Licencias abiertas variables | Hugging Face |

La comparativa con modelos de lenguaje no es homogenea: este artefacto no lee codigo fuente, solo metricas numericas previamente extraidas. Frente a otros clasificadores tabulares, la diferencia practica es el empaquetado (bundle joblib con columnas y umbral) y el umbral ajustado con F2, no una arquitectura novedosa. No se dispone de datos de rendimiento comparativo con ninguna de las alternativas.

## Limitaciones y advertencias

- Licencia sin especificar: el propio autor indica que el campo `license` debe actualizarse antes de publicar. No hay autorizacion explicita para uso comercial, por lo que no debe desplegarse en produccion sin aclarar la licencia.
- Dominio restringido: entrenado solo con NASA/PROMISE PC1; las metricas de otros lenguajes o dominios quedan fuera de distribucion, segun el propio autor.
- Snapshot de datos sin versionar: el dataset es una copia estatica de `pc1.csv` sin hash de revision, lo que dificulta la reproducibilidad exacta.
- Probabilidades sin calibrar: `predict_proba` no esta calibrada, de modo que el valor 0,3183 no debe interpretarse como una probabilidad real de defecto, sino como un punto de corte operativo.
- Umbral optimizado con F2: favorece el recall sobre la precision; en produccion puede generar falsos positivos y ruido en la revision.
- Esquema de entrada rigido: exige exactamente 26 columnas en un orden concreto y no imputa valores faltantes; cualquier metrica ausente o no numerica provoca fallo.
- Sin informacion sobre hiperparametros ni tamano del bosque: no se puede estimar el coste de memoria ni la latencia a partir de la documentacion.
- Riesgo de alucinacion: no aplica como tal, pero si existe riesgo de extrapolacion silenciosa cuando las metricas de entrada se salen del rango visto en entrenamiento.
- Senales de baja madurez del artefacto: 0 descargas, 0 likes, repositorio de 0,0 GB, version 1.0.0 inicial y ausencia de tests o evaluacion publicada.
- Sin soporte multilingue ni de texto: no debe usarse para analizar codigo fuente directamente ni para tareas de generacion.

## Enlaces

- Hugging Face: https://huggingface.co/MhamedRayan/devsecops-random-forest
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios de codigo o demos.
