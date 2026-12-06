# amitportal/india-delimitation-discourse-classifier

## Resumen

El India Delimitation & Federalism Discourse Classifier es un clasificador de texto ligero desarrollado por el usuario amitportal, orientado al analisis de discurso politico sobre la delimitacion de circunscripciones electorales y el federalismo en la India. No es un modelo de lenguaje generativo, sino un pipeline de scikit-learn basado en TF-IDF y regresion Ridge que puntua fragmentos de texto parlamentario y periodistico segun cinco dimensiones analiticas predefinidas.

El modelo se entrena sobre una muestra dorada de 360 documentos del dataset `amitportal/india-delimitation-discourse-dataset`, verificada mediante un proceso de validacion entre modelos (etiquetado ciego). Su objetivo es ofrecer una herramienta de auditoria transparente para investigadores de ciencia politica, periodistas y analistas que necesiten medir el alcance discursivo, la postura sobre la igualdad de sufragio y el grado de imaginacion institucional constitucional (CIIS, escala 0-5) en textos legislativos.

Es relevante por su enfoque de coste cero en inferencia (sin API), su soporte multilingue para ocho idiomas de la India y su publicacion de pesos en formato JSON puro, libre de riesgos de deserializacion. El tamano del repositorio es de 0.0 GB, lo que refleja la naturaleza compacta del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (unigramas y bigramas con sublinear tf) + Ridge regression (CIIS) y clasificadores lineales para etiquetas discretas |
| Parametros totales | no disponible (no se especifica el numero de coeficientes del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de TF-IDF; no se documenta limite explicito) |
| Tipos de cuantizacion | no disponible (no aplica; pesos en JSON y joblib) |
| Idiomas soportados | en, hi, ta, bn, ml, te, kn, mr |
| Licencia | Apache 2.0 |
| Formato de pesos | `classifier_bundle.joblib` (scikit-learn) y `portable_linear_weights.json` (JSON puro, sin pickle) |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal destilado que opera sobre representaciones TF-IDF con unigramas y bigramas, aplicando un esquema de ponderacion sublinear y un preprocesamiento adaptado a escrituras indicas. Para la puntuacion CIIS (0.0-5.0) se emplea una regresion Ridge, mientras que las etiquetas discretas (discourse_scope, stance_on_equality) y las binarias (proposes_long_horizon_remedy, bridges_delimitation_and_language) se resuelven con clasificadores lineales sobre la misma representacion.

El entrenamiento se realizo sobre una muestra dorada de 360 documentos etiquetados mediante un proceso de validacion ciego entre modelos (denominados Hydrogen y Blind Neon en la model card). No se documenta el numero total de tokens de entrenamiento ni la composicion completa del corpus, pero se indica que el vocabulario se construye tanto sobre el corpus completo como sobre la muestra dorada de forma independiente. No se menciona el uso de RLHF ni DPO, dado que no es un modelo generativo.

## Capacidades

- Clasificacion de discurso parlamentario y periodistico en cuatro categorias de alcance discursivo: transactional_parochial, procedural_evasive, regional_defensive y structural_constitutional.
- Clasificacion de postura sobre igualdad de sufragio en cuatro categorias: pro_equal_suffrage, defends_freeze_or_status_quo, conditional_federal_compromise y silent_or_evasive.
- Puntuacion continua CIIS (0.0-5.0) que mide la imaginacion institucional constitucional del texto.
- Prediccion binaria de si el texto propone una reforma institucional o constitucional duradera.
- Prediccion binaria de si el texto conecta sustantivamente la delimitacion con el federalismo linguistico.
- Soporte multilingue para ingles, hindi, tamil, bengali, malayalam, telugu, kannada y marathi.
- Inferencia sin API y sin dependencia de servicios externos, con pesos en JSON puro para evitar riesgos de pickle.
- No soporta tool calling, agentes, vision ni audio.

## Casos de uso

- Auditoria de debates parlamentarios: el clasificador permite procesar transcripciones de preguntas y respuestas legislativas para medir que proporcion del discurso alcanza el nivel structural_constitutional frente al transactional_parochial, facilitando estudios cuantitativos sobre calidad deliberativa.
- Analisis de cobertura periodistica multilingue: dado su soporte para ocho idiomas indicos, se puede aplicar a excerptos de prensa en hindi, tamil o bengali para comparar como se enmarca la delimitacion en distintos ecosistemas mediaticos regionales.
- Monitorizacion de posturas sobre igualdad de sufragio: investigadores pueden etiquetar automaticamente intervenciones y clasificarlas segun defiendan la congelacion de escaños, propongan compromisos federales condicionales o eviten el tema, generando series temporales de posicionamiento.
- Deteccion de propuestas de reforma institucional: la etiqueta binaria proposes_long_horizon_remedy permite filtrar grandes volumenes de texto para identificar intervenciones que plantean soluciones estructurales a largo plazo, utiles para revisiones sistematicas de literatura gris parlamentaria.
- Analisis de la interseccion entre delimitacion y federalismo linguistico: la etiqueta bridges_delimitation_and_language ayuda a aislar aquellos textos que vinculan explicitamente la reasignacion de escaños con cuestiones de representacion linguistica, un eje poco explorado en la literatura.
- Docencia e investigacion en ciencia politica: el modelo sirve como herramienta de anotacion asistida para construir datasets etiquetados de discurso constitucional, reduciendo el coste de codificacion manual en proyectos academicos.
- Verificacion de sesgos en corpus legislativos: al ser un modelo lineal interpretable, permite inspeccionar los coeficientes TF-IDF asociados a cada etiqueta para identificar terminos que empujan las clasificaciones, lo que facilita la auditoria metodologica.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| Fiabilidad docente ciega (n=120, Hydrogen vs. Blind Neon) | Cohen's kappa de discourse_scope | 0.8184 |
| Fiabilidad docente ciega (n=120, Hydrogen vs. Blind Neon) | Kappa cuadratico ponderado de CIIS | 0.8926 |
| Fiabilidad docente ciega (n=120, Hydrogen vs. Blind Neon) | Acuerdo CIIS dentro de ±1 | 100.0% |
| Estudiante destilado (5-fold CV, vocabulario del corpus completo) | Precision / Macro-F1 de discourse_scope | 75.56% / 0.7002 |
| Estudiante destilado (5-fold CV, vocabulario del corpus completo) | MAE / Spearman rho de CIIS | 0.7013 / 0.7030 |
| Estudiante destilado (5-fold CV, vocabulario dorado independiente) | Precision / Macro-F1 de discourse_scope | 76.39% / 0.7140 |
| Estudiante destilado (5-fold CV, vocabulario dorado independiente) | MAE / Spearman rho de CIIS | 0.7081 / 0.6974 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y su huella en memoria es minima (repositorio de 0.0 GB).
- GPU recomendadas: no aplica; no requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en cualquier consumer GPU y en CPU de gama baja; no se necesita aceleracion por hardware.
- Opciones de despliegue: scikit-learn con joblib, o inferencia portable mediante `predict.py` y `portable_linear_weights.json` sin dependencia de pickle.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo lineal sobre TF-IDF, la latencia por documento es del orden de milisegundos en CPU, aunque no se documentan cifras oficiales.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un clasificador especializado de nicho (discurso sobre delimitacion india) sin equivalentes directos identificados en la model card. Como referencia generica, se podria comparar con clasificadores lineales TF-IDF para ciencia politica, pero no se aportan datos concretos de alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| India Delimitation & Federalism Discourse Classifier | no disponible | no disponible | Macro-F1 0.70-0.71 (5-fold CV) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado sobre una muestra dorada de solo 360 documentos, lo que limita su capacidad de generalizacion a dominios o registros no representados en el corpus.
- La precision de discourse_scope (75.56%-76.39%) y el Macro-F1 (0.70-0.71) indican un rendimiento moderado; no es adecuado para decisiones automatizadas de alta precision sin revision humana.
- El MAE de CIIS (0.70-0.71) implica un error medio de casi un punto en una escala de 0 a 5, lo que puede ser significativo para analisis finos.
- No es una herramienta de sentimiento partidista y esta estrictamente excluido del trazado de fronteras electorales; el proyecto india-open-delimitation no consume entradas de discurso politico o textual.
- El soporte multilingue se limita a los ocho idiomas indicados; no cubre otras lenguas de la India ni variantes dialectales no representadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta disenado para auditoria academica y periodistica, no para aplicaciones de produccion de alto riesgo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en textos ambiguos o que mezclan multiples temas.
- No se documentan sesgos especificos, pero al entrenarse sobre discurso parlamentario indio, puede reflejar sesgos presentes en el corpus de origen.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/amitportal/india-delimitation-discourse-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/amitportal/india-delimitation-discourse-dataset
- Repositorio india-open-delimitation: https://github.com/amitportal/india-open-delimitation
