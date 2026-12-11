# BurnyCoder/neurogeom-shape-fitter-main-s0

## Resumen

El modelo `neurogeom-shape-fitter-main-s0` es un Set Transformer desarrollado por Libor "Burny" Burian (usuario BurnyCoder) en el contexto de investigación sobre interpretabilidad mecanicista de modelos de lenguaje. Su función es clasificar nubes de puntos tridimensionales (las tres coordenadas PCA principales de un conjunto de activaciones de un LLM) en una de 13 familias geométricas y estimar los parámetros que definen la forma de manera única. Las familias cubiertas son: blob, clusters, polytope, line, arc/circle, ellipse, helix, PCA-ringing curve, disc, sphere, paraboloid, cone/frustum y torus.

El modelo es extremadamente compacto (1.712.093 parámetros) y se ha entrenado exclusivamente con formas sintéticas, sin datos reales de activaciones. Su relevancia reside en que proporciona una herramienta automatizada para caracterizar la geometría de representaciones internas de LLMs, sustituyendo el análisis visual manual por una clasificación cuantitativa con intervalos de confianza y validación estadística preregistrada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy restringido a la investigación del propio autor.

La arquitectura es un Set Transformer que opera sobre nubes de puntos de dimensión 3 (coordenadas PCA top-3), con una cabeza de clasificación sobre 13 familias y una cabeza de regresión de parámetros geométricos. El entrenamiento se realizó en 22.643 pasos (110 minutos) con una precisión de validación del 90,19% y una distancia Chamfer de validación de 0,2107.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Set Transformer |
| Parametros totales | 1.712.093 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre nubes de puntos de tamano variable) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`final.pt`) |

## Arquitectura y entrenamiento

El modelo es un Set Transformer, una arquitectura de atención diseñada para procesar conjuntos de elementos sin orden inherente, adecuada para nubes de puntos. La entrada es una nube de puntos en 3D (coordenadas PCA top-3 de un conjunto de activaciones de un LLM) y la salida consta de dos componentes: una distribución sobre 13 familias geométricas y los parámetros que especifican la forma seleccionada. El entrenamiento se realizó exclusivamente sobre formas sintéticas generadas proceduralmente, con 39.000 nubes en el conjunto de test sintético. El resumen de entrenamiento indica 22.643 pasos completados en 110 minutos, con reanudación desde el paso 10.000, alcanzando una precisión de validación del 90,19% y una distancia Chamfer de validación (teacher) de 0,2107.

El modelo incorpora un paso de refinamiento de parámetros (H5b) que reduce la distancia Chamfer mediana en -0,0033 respecto a la versión sin refinamiento, con significación estadística (Holm p < 1e-16). También se aplicó calibración de temperatura (T = 0,772) ajustada sobre el flujo de validación, que reduce el ECE de 0,044 a 0,022 y la NLL de 0,397 a 0,373. El diseño experimental incluye preregistro de hipótesis (H1–H5b) y análisis de potencias estadísticas con bootstrap por conglomerados (chunks de 25 nubes).

## Capacidades

- Clasificación de nubes de puntos 3D en 13 familias geométricas: blob, clusters, polytope, line, arc/circle, ellipse, helix, PCA-ringing curve, disc, sphere, paraboloid, cone/frustum y torus.
- Regresión de parámetros geométricos que especifican la forma de manera única dentro de cada familia.
- Refinamiento de parámetros geométricos tras la clasificación (mejora la distancia Chamfer mediana).
- Calibración probabilística de las predicciones (temperatura ajustada, ECE = 0,022).
- Procesamiento de conjuntos de tamano variable (propiedad de los Set Transformers).
- No soporta tool calling, function calling, agentes ni generación de texto: es un modelo puramente geométrico, no lingüístico.
- No tiene capacidades multilingües ni de visión en el sentido convencional; opera sobre coordenadas numéricas.

## Casos de uso

- Análisis de interpretabilidad mecanicista: dado un conjunto de activaciones extraídas de una capa de un LLM, el modelo clasifica la geometría de su proyección PCA top-3 y devuelve parámetros concretos (por ejemplo, radio de una esfera o paso de una hélice), lo que permite caracterizar cuantitativamente la estructura de las representaciones internas.
- Detección de estructuras tipo helix en representaciones: el modelo permite contrastar hipótesis sobre representaciones circulares o helicoidales (por ejemplo, en tareas de conteo o días de la semana), con una regla de dos partes preregistrada que rechaza o acepta la hipótesis de hélice.
- Auditoría de experimentos de interpretabilidad: al proporcionar intervalos de confianza bootstrap y calibración, el modelo sirve para validar afirmaciones geométricas en estudios de mecanismos internos de LLMs con rigor estadístico.
- Comparación de familias geométricas entre capas o modelos: al ser determinista y rápido (1,7M de parámetros, inferencia en CPU), permite barrer sistemáticamente cientos de conjuntos de activaciones y comparar sus geometrías.
- Generación de figuras y exploración interactiva: el modelo alimenta el explorador interactivo publicado por el autor, donde se pueden comparar ajustes reales y sintéticos.
- Validación de pipelines de extracción de activaciones: al clasificar nubes de puntos de control (gaussianas de covarianza emparejada, procesos ordinales, paseos aleatorios), el modelo permite verificar que el pipeline de extracción produce geometrías esperadas antes de analizar datos reales.
- Investigación metodológica sobre selección de modelos geométricos: el modelo sirve como referencia frente a líneas base clásicas (ajuste geométrico + AIC, boosting sobre features B2), permitiendo estudiar cuándo el aprendizaje supera a los métodos clásicos.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Precisión de familia en test sintético (39.000 nubes, 13 familias) | 87,9% [86,9; 88,9] |
| Distancia Chamfer mediana en test sintético | 0,156 (unidades RMS-radio) |
| Precisión en subconjunto común de 3.120 nubes (método) | 87,4% [83,7; 90,9] |
| Precisión en mismo subconjunto (B2 features + boosting) | 64,5% [59,0; 70,3] |
| Precisión en mismo subconjunto (B1 clásico + AIC geométrico) | 52,2% [47,2; 57,5] |
| Precisión en mismo subconjunto (B1-fixed, post hoc) | 54,0% [49,0; 58,7] |
| Precisión de líneas base triviales | 7,7–7,9% |
| H1 (macro-F1 método − B1) | 0,3741 [0,3410; 0,4095], Holm p < 1e-16 (soportada) |
| H2 (Chamfer mediana método − B1) | -0,0554 [-0,0766; -0,0412], Holm p < 1e-16 (soportada) |
| H5b (Chamfer mediana con refinamiento − sin refinamiento) | -0,0033 [-0,0055; -0,0011], Holm p < 1e-16 (soportada) |
| Regla de selección por AIC geométrico (en lugar del clasificador) | 64,6% [63,0; 66,0] |
| Nubes no-blob: método vs A5 (G-AIC) | 88,1% vs 70,0% |
| H3 (activaciones reales, clase gruesa, 12 datasets) | 7/12 coincidencias, IC 95% exacto 28–85%, p = 0,125 (no soportada) |
| H4 (controles, gaussianas emparejadas etiquetadas blob) | 86% de las veces |
| Calibración (T = 0,772) | ECE 0,044 → 0,022; NLL 0,397 → 0,373 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (1,7M de parámetros en fp32 ≈ 6,8 MB de pesos, más buffers de activación para la nube de puntos).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) o incluso CPU; no requiere GPU de datacenter.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: PyTorch nativo (el código de carga es `neurogeom.train.loop.load_model` y la inferencia `neurogeom.infer.predict.fit_cloud`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput estimados: no disponibles en la información proporcionada, pero dado el tamano (1,7M de parámetros) se espera inferencia en milisegundos por nube de puntos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Precisión (test sintético) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neurogeom-shape-fitter-main-s0 | 1.712.093 | Set Transformer | 87,9% | MIT | Hugging Face |
| B1 clásico + AIC geométrico | no aplica (método analítico) | Ajuste geométrico | 52,2% | no disponible | Línea base del paper |
| B2 features + boosting | no disponible | Boosting sobre features | 64,5% | no disponible | Línea base del paper |
| B1-fixed (post hoc) | no aplica (método analítico) | Ajuste geométrico con reparaciones | 54,0% | no disponible | Línea base del paper |

No se conocen otros modelos públicos de clasificación de nubes de puntos en 13 familias geométricas para interpretabilidad de LLMs con los que comparar directamente; las alternativas disponibles en la información son las líneas base del propio paper.

## Limitaciones y advertencias

- El modelo se entrenó exclusivamente con formas sintéticas; su generalización a activaciones reales de LLMs no está confirmada (H3 no soportada: 7/12 datasets coinciden con la literatura, p = 0,125).
- Los resultados describen la forma de la proyección PCA top-3, no la variedad intrínseca de las activaciones; esta es una limitación conceptual importante para interpretar los resultados.
- El AIC geométrico no puede seleccionar la familia blob (0% de acierto en nubes blob), una propiedad estructural de la estimación de ruido; esto afecta a las líneas base, no al modelo, pero condiciona las comparaciones.
- La regla de hélice preregistrada es necesaria pero no suficiente: acepta la hélice en formas que no lo son (`R2_grokking_WE`, `R5a_llama_weekdays`, `R5b_llama_months`, `R5b_llama_months_means`).
- La métrica Chamfer tiene un suelo de rejilla: hasta 0,010 para curvas y 0,090–0,101 para superficies, y dos parametrizaciones equivalentes de cono, esfera o toro pueden puntuar hasta 0,081.
- El refinamiento empeora la distancia Chamfer en blobs (+0,0331 [0,0252; 0,0434]).
- Los intervalos de confianza publicados son conservadores (bootstrap por conglomerados); el análisis post hoc con estratificación da intervalos más estrechos.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; cualquier uso fuera del análisis geométrico de nubes de puntos es inadecuado.
- Sin datos de sesgo, alucinación o multilingüismo aplicables, al no ser un modelo lingüístico.
- Licencia MIT permite uso comercial, pero el modelo depende del paquete `neurogeom` y de los datos de entrenamiento sintéticos del autor; verificar la licencia del código asociado en el repositorio de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/neurogeom-shape-fitter-main-s0
- Repositorio GitHub (código, preregistro, informes): https://github.com/BurnyCoder/shape-fitting-in-neural-geometry-in-llm-mechanistic-interpretability
- Paper (`paper.pdf` en el repositorio de Hugging Face): https://huggingface.co/BurnyCoder/neurogeom-shape-fitter-main-s0/blob/main/paper.pdf
- Explorador interactivo: https://burnycoder.github.io/shape-fitting-in-neural-geometry-in-llm-mechanistic-interpretability/
- Licencia MIT: https://github.com/BurnyCoder/shape-fitting-in-neural-geometry-in-llm-mechanistic-interpretability/blob/main/LICENSE
