# kainat77/talentra-resume-job-fit

## Resumen

Talentra - Resume-Job Fit Model es un sistema de clasificacion de texto desarrollado por el usuario kainat77 que predice el grado de ajuste entre un curriculum vitae y una descripcion de puesto de trabajo. No se trata de un modelo de lenguaje generativo, sino de un ensamblado de caracteristicas de similitud, un clasificador LightGBM con pesos de clase balanceados y un cross-encoder fine-tuneado (`cross-encoder/ms-marco-MiniLM-L-6-v2`) que aporta un peso de 0,2 al resultado final. Devuelve una etiqueta de tres clases (No Fit, Potential Fit, Good Fit) y una puntuacion de ajuste de 0 a 100.

El modelo esta disenado para el ambito de reclutamiento y seleccion de personal, donde resolver automaticamente el emparejamiento entre candidatos y ofertas es una tarea con alto volumen y baja disponibilidad de anotadores expertos. La model card indica que las etiquetas son subjetivas y presentan baja concordancia entre anotadores humanos, por lo que la puntuacion debe interpretarse como una estimacion y no como un juicio definitivo.

La informacion publicada es escasa: el repositorio ocupa 0.0 GB, no tiene descargas ni likes, y no se especifican parametros totales, longitud de contexto ni licencia. Las metricas de test publicadas (accuracy 0,4548, macro-F1 0,3960, ROC-AUC fit-vs-nofit 0,6896) corresponden a 1.759 pares de evaluacion con 71 ofertas de trabajo nunca vistas en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado: caracteristicas de similitud + LightGBM + cross-encoder MiniLM-L-6 (peso 0,2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato joblib, no cuantizable de forma estandar) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | joblib (serializacion de scikit-learn/LightGBM) |

## Arquitectura y entrenamiento

El sistema es un ensamblado en cascada. Por un lado se calculan caracteristicas de similitud entre el curriculum y la descripcion del puesto, que alimentan un clasificador LightGBM entrenado con pesos de clase balanceados para mitigar el desequilibrio entre las tres clases. Por otro lado, un cross-encoder fine-tuneado a partir de `cross-encoder/ms-marco-MiniLM-L-6-v2` (un transformer MiniLM de 6 capas y 22,7 millones de parametros en su version base) aporta una senal de relevancia semantica que se combina con el resultado de LightGBM con un peso de 0,2. El resultado se traduce en una etiqueta de clase y una puntuacion de 0 a 100.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo corresponde a la "improvement round 1", lo que sugiere iteraciones posteriores sobre una version previa, pero no se detalla la metodologia de mejora. Los umbrales de Application Strength se fijan en 43,2 (Medium) y 54,7 (High) sobre la puntuacion de ajuste.

## Capacidades

- Clasificacion de pares (curriculum, oferta) en tres categorias: No Fit, Potential Fit y Good Fit.
- Generacion de una puntuacion de ajuste continua de 0 a 100.
- Clasificacion de la fuerza de la candidatura en tres niveles (Low, Medium, High) mediante umbrales calibrados.
- Deteccion de ajuste frente a no ajuste (fit-vs-nofit), con ROC-AUC de 0,6896 en test.
- Procesamiento de texto en ingles exclusivamente.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Carga mediante `ResumeJobFitModel.from_pretrained(...)` desde el `inference.py` de Talentra.

## Casos de uso

- Triaje de candidaturas en portales de empleo: el modelo permite priorizar cientos de curriculos frente a una oferta concreta, descartando los No Fit y ordenando el resto por puntuacion de ajuste antes de la revision humana.
- Filtrado previo en procesos de seleccion masiva: para posiciones con miles de solicitudes, el clasificador reduce la carga de los reclutadores al agrupar candidaturas en los tres niveles de fuerza (Low, Medium, High) usando los umbrales 43,2 y 54,7.
- Recomendacion de ofertas a candidatos: dado el perfil de un candidato, se puede evaluar su ajuste frente a un catalogo de ofertas y devolver las de mayor puntuacion, siempre como sugerencia y no como decision automatica.
- Analisis de calidad de ofertas de empleo: comparando la puntuacion media de ajuste de una oferta frente a un conjunto de curriculos representativos, se detectan descripciones ambiguas o demasiado restrictivas que reducen el pool de candidatos.
- Investigacion sobre sesgos en seleccion: al ser un modelo abierto y reproducible, permite auditar si las puntuaciones de ajuste correlacionan con atributos protegidos, aunque la ausencia de licencia explicita limita su uso en produccion.
- Prototipado rapido de sistemas de matching: el formato joblib y la API `from_pretrained` permiten integrar el modelo en pipelines de Python con scikit-learn en pocas lineas, util para validar hipotesis antes de invertir en modelos mayores.
- Enriquecimiento de ATS (Applicant Tracking Systems): la puntuacion de 0 a 100 puede anadirse como campo calculado en el ATS para segmentar candidaturas y generar informes de ajuste medio por oferta.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1.759 pares de test con 71 ofertas nunca vistas en entrenamiento:

| Metrica | Valor |
|---|---|
| Accuracy | 0,4548 |
| Macro-F1 | 0,3960 |
| Weighted-F1 | 0,4462 |
| Log-loss | 1,0297 |
| ROC-AUC (fit vs no-fit) | 0,6896 |
| F1 (fit vs no-fit) | 0,6298 |

Distribucion de niveles de fuerza en test (proporcion de etiquetas verdaderas por nivel):

| Nivel | Pares | % No Fit | % Good Fit |
|---|---|---|---|
| Low | 774 | 61,6 % | 19,3 % |
| Medium | 734 | 41,6 % | 30,2 % |
| High | 251 | 29,9 % | 34,7 % |

No se han publicado comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se sirve como artefacto joblib; el componente cross-encoder (MiniLM-L-6, ~22,7 M de parametros) es ligero y cabe holgadamente en cualquier GPU consumer, pero el peso del ensamblado LightGBM se ejecuta en CPU.
- GPU recomendadas: no se especifican. Cualquier GPU con al menos 2-4 GB de VRAM es suficiente para el cross-encoder; el resto del pipeline puede ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) para el componente transformer.
- Opciones de despliegue: el modelo se carga via `ResumeJobFitModel.from_pretrained(...)` desde el `inference.py` de Talentra; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, el componente cross-encoder se basa en `cross-encoder/ms-marco-MiniLM-L-6-v2`, un modelo de re-ranking de 22,7 M de parametros ampliamente usado en busqueda semantica, pero no se han publicado comparaciones directas de rendimiento con alternativas de matching curriculum-oferta.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Talentra Resume-Job Fit | no disponible | no disponible | no disponible | Hugging Face (repo publico) |
| Alternativas de matching | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las etiquetas de entrenamiento son subjetivas y presentan baja concordancia entre anotadores humanos, segun reconoce la propia model card; la puntuacion debe leerse como estimacion.
- El rendimiento es modesto: accuracy de 0,4548 y macro-F1 de 0,3960 sobre tres clases, lo que indica dificultad para separar Potential Fit de las otras dos categorias.
- ROC-AUC fit-vs-nofit de 0,6896 sugiere una capacidad discriminativa limitada; no es adecuado como unico criterio de decision en seleccion.
- Solo soporta ingles; no se ha validado para curriculos u ofertas en castellano ni en otros idiomas.
- No se especifica licencia, lo que impide determinar si el uso comercial esta permitido; debe contactarse con el autor antes de usarlo en produccion.
- Riesgo de sesgo: al entrenarse sobre pares curriculum-oferta, puede reproducir sesgos presentes en los datos de anotacion (genero, edad, origen, tipo de institucion), y no se documentan auditorias de equidad.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos/negativos en la clasificacion, con impacto directo en candidatos descartados.
- El repositorio no tiene descargas ni likes y ocupa 0.0 GB, lo que sugiere que los pesos podrian no estar completamente publicados o que el artefacto es muy pequeno; conviene verificar la integridad antes de integrarlo.
- No hay informacion sobre el proceso de entrenamiento (datos, tokens, validacion cruzada), lo que dificulta evaluar su robustez y reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/kainat77/talentra-resume-job-fit
- Cross-encoder base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
