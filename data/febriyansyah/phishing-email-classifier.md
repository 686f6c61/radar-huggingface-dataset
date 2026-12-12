# Febriyansyah/phishing-email-classifier

## Resumen

El phishing email classifier de Febriyansyah es un clasificador binario de texto disenado para distinguir correos de phishing de correos benignos en indonesio e ingles. A diferencia de los modelos basados en transformers, este artefacto emplea un pipeline clasico de procesamiento de lenguaje natural: extraccion de caracteristicas mediante TF-IDF de n-gramas de caracteres y un clasificador de regresion logistica lineal. El autor es un consultor de TI especializado en ciberseguridad e infraestructura y estudiante de master en ingenieria informatica en la Universitas Pamulang.

El modelo resuelve un problema concreto de seguridad defensiva: la deteccion rapida y ligera de correos fraudulentos sin necesidad de infraestructura de GPU ni dependencias pesadas como PyTorch o Transformers. Su relevancia actual radica en la eficiencia: segun la model card, la latencia de inferencia en CPU es inferior a 50 ms, lo que lo hace apto para entornos con recursos limitados o para su uso como primera capa de filtrado en pipelines de correo.

El repositorio tiene un tamano de 0.0 GB, no registra descargas ni likes en el momento de la consulta, y se distribuye bajo licencia MIT. El entrenamiento se realizo sobre un corpus sintetico de 600 correos balanceados, por lo que sus metricas deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (char_wb, n-gramas 2-4) + regresion logistica lineal (solver liblinear, L2) |
| Parametros totales | no disponible (modelo lineal; vocabulario efectivo de aproximadamente 3.9k n-gramas de caracteres) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador a nivel de documento, sin ventana de contexto definida) |
| Tipos de cuantizacion | no aplica (artefacto joblib de scikit-learn; no se publican pesos en formatos cuantizables) |
| Idiomas soportados | indonesio (id) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | joblib (`model.joblib`), con metadatos en `metadata.json` |

## Arquitectura y entrenamiento

El modelo no es una red neuronal. Se trata de un pipeline de dos etapas implementado con scikit-learn. La primera etapa es un `TfidfVectorizer` configurado con `analyzer='char_wb'`, rango de n-gramas de 2 a 4, `max_features=39000`, `min_df=2`, `max_df=0.976` y `sublinear_tf=True`; tras el ajuste, el vocabulario efectivo queda en aproximadamente 3.9k n-gramas de caracteres. La segunda etapa es una `LogisticRegression` con `C=1.04`, `solver='liblinear'` y `max_iter=1700`. La regla de decision clasifica como phishing cuando la probabilidad es mayor o igual a 0.488, un umbral ligeramente inferior al convencional 0.5.

El artefacto `model.joblib` almacena un diccionario con las claves `featurizer`, `learner`, `gateway` (el umbral de decision), `decode` (mapeo de etiquetas) y `manifest`. No se emplearon tecnicas de RLHF, DPO ni ajuste por refuerzo; el aprendizaje es puramente supervisado sobre etiquetas binarias. Los datos de entrenamiento provienen del dataset `Febriyansyah/phishing-emails-multilingual`: 600 correos sinteticos balanceados (300 phishing, 300 benignos) en indonesio e ingles, divididos en 398 muestras de entrenamiento y 202 de validacion (aproximadamente 34% reservado) con semilla aleatoria 424242. No se documenta el numero de tokens de entrenamiento ni la composicion detallada del corpus mas alla de la citada.

## Capacidades

- Clasificacion binaria de texto: distingue entre correo de phishing y correo benigno a partir del contenido textual.
- Deteccion basada en patrones de caracteres: los n-gramas de caracteres capturan variaciones morfologicas y errores tipicos de dominios y URLs fraudulentas.
- Soporte bilingue: indonesio e ingles, segun la model card.
- Inferencia en CPU: no requiere GPU ni dependencias de deep learning.
- Integracion sencilla: el artefacto joblib puede cargarse con `joblib.load` y usarse con `predict_proba` de scikit-learn.
- Modo interactivo y linea de comandos: el repositorio incluye `predict.py` con modo CLI e interactivo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; es exclusivamente un clasificador de texto.

## Casos de uso

- Filtrado previo en pasarelas de correo: el modelo puede actuar como primera capa de cribado en un gateway SMTP, clasificando cada mensaje entrante con una latencia inferior a 50 ms en CPU y derivando los positivos a analisis mas profundo.
- Educacion y demostracion de ciberseguridad: util para talleres y cursos que expliquen tecnicas de deteccion de phishing con un pipeline reproducible y sin necesidad de infraestructura de GPU.
- Baseline para investigacion: sirve como referencia de comparacion para modelos mas complejos (transformers, fine-tuning de BERT) en estudios sobre deteccion de phishing bilingue.
- Prototipado rapido en entornos con recursos limitados: al no depender de PyTorch ni Transformers, puede desplegarse en contenedores ligeros, dispositivos de borde o funciones serverless.
- Analisis de corpus historicos: permite etiquetar grandes volumenes de correos almacenados en indonesio e ingles para auditorias de seguridad retrospectivas.
- Integracion en sistemas de ticketing: clasificacion automatica de correos de soporte reportados por usuarios como sospechosos, priorizando los que el modelo marca como phishing.
- Filtro complementario en clientes de correo: como capa adicional de heuristica local en aplicaciones de escritorio o moviles con recursos acotados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de validacion reservado (n = 202):

| Metrica | Valor |
|---|---|
| Accuracy | 1.0000 |
| Macro-F1 | 1.0000 |

Matriz de confusion (filas: etiqueta real; columnas: etiqueta predicha):

| | Predicho benigno | Predicho phishing |
|---|---|---|
| **Real benigno** | 92 | 0 |
| **Real phishing** | 0 | 110 |

El autor advierte explicitamente que estos resultados se obtuvieron sobre datos sinteticos con un conjunto de validacion pequeno y probablemente sobreestiman el rendimiento en trafico real. No se han publicado resultados de benchmarks sobre corpus reales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Compatibilidad con GPU de consumo: no aplica (no usa aceleracion por GPU).
- Memoria RAM: no disponible en la informacion proporcionada; el artefacto es un modelo lineal con un vocabulario de aproximadamente 3.9k n-gramas, por lo que su huella en memoria es reducida.
- Opciones de despliegue: uso directo con scikit-learn y joblib; el repositorio incluye `predict.py` para CLI e inferencia interactiva. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de artefacto.
- Latencia: inferior a 50 ms en CPU segun la model card. No se publica throughput estimado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Febriyansyah/phishing-email-classifier | TF-IDF + regresion logistica | no disponible (lineal) | no disponible | id, en | MIT | Hugging Face |
| Clasificadores de phishing basados en transformers (p. ej. fine-tuning de BERT) | Transformer encoder | cientos de millones | 512 tokens tipico | multilingue segun checkpoint | variable | Hugging Face |
| Filtros heuristicos y basados en reglas (SpamAssassin, etc.) | Reglas y listas | no aplica | no aplica | multilingue | variable (GPL en SpamAssassin) | Ampliamente desplegados |

No se dispone de datos de rendimiento comparativo entre este modelo y las alternativas citadas en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Datos de entrenamiento sinteticos: el corpus de 600 correos generados sinteticamente no refleja la diversidad del phishing real, incluyendo spear-phishing, compromiso de correo empresarial (BEC) y ingenieria social multi-etapa.
- Metricas no representativas: el accuracy y el Macro-F1 de 1.0000 sobre 202 muestras sinteticas no deben interpretarse como evidencia de precision en produccion; se requiere validacion sobre corpus reales etiquetados.
- Cobertura linguistica limitada: el comportamiento solo se ha evaluado en indonesio e ingles; no se caracteriza su rendimiento en otros idiomas ni en texto con mezcla de codigos.
- No es un control de seguridad autonomo: el autor indica explicitamente que no debe ser la unica salvaguarda en un pipeline de seguridad de correo.
- Riesgo de deserializacion: cargar `model.joblib` de fuentes no confiables puede ejecutar codigo arbitrario; solo deben cargarse artefactos de origenes verificados.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir falsos positivos y falsos negativos en trafico real no caracterizados.
- Uso comercial: la licencia MIT permite uso comercial, pero la falta de validacion en datos reales desaconseja su despliegue operativo sin evaluacion adicional.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, lo que limita la evidencia externa sobre su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Febriyansyah/phishing-email-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/Febriyansyah/phishing-emails-multilingual
- GitHub del autor: https://github.com/febriyansyah-id
- Preprints del autor: https://febriyansyah-id.github.io/PREPRINT/
- Contacto: febriyansyah.research@gmail.com
