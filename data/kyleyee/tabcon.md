# Kyleyee/TabCon

## Resumen

TabCon es un modelo especializado en regresión tabular que estima intervalos de confianza para la media condicional de una variable de salida numérica a partir de covariables tabulares. Lo desarrolla Kyleyee como un ajuste fino (finetune) sobre el modelo fundacional tabular Prior-Labs/tabpfn_3, y se distribuye acompañado del artículo *Can Tabular Foundation Models Amortize Statistical Inference?* (arXiv:2609.33114). El repositorio contiene las cabezas residuales y los enrutadores (routers) a nivel de tarea empleados en dicho trabajo.

La propuesta es relevante porque traslada al terreno tabular una idea propia de los modelos fundacionales: amortizar la inferencia estadística, es decir, que la estimación de intervalos de confianza no requiera recalcular procedimientos clásicos como bootstrap o métodos asintóticos para cada nuevo conjunto de datos, sino que se aprenda una vez y se reutilice. El modelo hereda la arquitectura y el conocimiento previo de TabPFN-3 y añade componentes específicos para cuantificar incertidumbre sobre la media condicional.

El repositorio es muy pequeño (0,1 GB) y no incluye pesos completos de un transformer de gran tamaño, sino los módulos adicionales que se combinan con el modelo base. La licencia es la TabPFN-3 non-commercial model license, lo que condiciona fuertemente su uso en producción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo fundacional tabular (base Prior-Labs/tabpfn_3) con cabezas residuales y enrutadores a nivel de tarea para intervalos de confianza |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del número de filas y columnas tabulares admitidas por TabPFN-3) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | tabpfn-3-license-v1.0 (non-commercial) |
| Formato de pesos | no disponible (repo de 0,1 GB; probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

TabCon se construye sobre TabPFN-3, un modelo fundacional tabular de Prior Labs que realiza predicciones mediante inferencia en contexto (in-context learning) sobre conjuntos de datos tabulares. Sobre esa base, TabCon añade cabezas residuales y enrutadores a nivel de tarea cuyo objetivo es producir intervalos de confianza para la media condicional de un resultado numérico. El enfoque, descrito en el artículo asociado, plantea si los modelos fundacionales tabulares pueden amortizar la inferencia estadística clásica.

No se dispone de información sobre el número de tokens o datasets de entrenamiento, la composición del corpus tabular, ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables habitualmente en este dominio). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal, ya que el modelo opera sobre datos tabulares y no sobre secuencias de texto. La información técnica disponible se limita a la descripción funcional de las cabezas residuales y los enrutadores incluidos en el release.

## Capacidades

- Estimación de intervalos de confianza para la media condicional de una variable numérica en problemas de regresión tabular.
- Regresión tabular sobre conjuntos de datos con covariables mixtas, heredando las capacidades de TabPFN-3.
- Enrutamiento a nivel de tarea para seleccionar o combinar cabezas residuales según el dataset.
- Inferencia amortizada: produce estimaciones de incertidumbre sin recalcular procedimientos estadísticos clásicos por dataset.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No está orientado a agentes ni a razonamiento multi-paso en lenguaje natural.
- Capacidades multilingües no aplicables.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de riesgo en scoring crediticio: estimar no solo la predicción media de impago sino también su intervalo de confianza, útil para decidir umbrales conservadores en la concesión de crédito.
- Predicción de demanda con incertidumbre: en planificación de inventario, generar intervalos sobre la demanda media esperada por producto y periodo para dimensionar stocks de seguridad.
- Estudios clínicos observacionales: cuantificar la incertidumbre de la media condicional de biomarcadores numéricos ajustando por covariables, como alternativa amortizada a métodos de bootstrap.
- Modelización de precios inmobiliarios: producir estimaciones con intervalos para la valoración media de inmuebles según características tabulares, apoyando decisiones de tasación.
- Control de calidad industrial: estimar la media condicional de variables de proceso (temperatura, presión, defectos) con intervalos que permitan detectar desviaciones significativas.
- Investigación metodológica en estadística: comparar la inferencia amortizada de TabCon frente a procedimientos clásicos en benchmarks tabulares, dado que el código y las cabezas están publicados.
- Análisis de experimentos A/B con covariables: estimar el efecto medio condicional con intervalos de confianza sobre métricas numéricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo es de 0,1 GB, pero requiere cargar el modelo base TabPFN-3, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base TabPFN-3.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser tabular, el despliegue sería vía la librería de TabPFN).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabCon | Regresión tabular con intervalos de confianza | no disponible | no disponible | Non-commercial (tabpfn-3) | Hugging Face |
| Prior-Labs/tabpfn_3 | Modelo fundacional tabular | no disponible | no disponible | Non-commercial | Hugging Face |
| Métodos clásicos (bootstrap, GAM) | Inferencia estadística | no aplica | no aplica | Variable | Estándar |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia non-commercial: la tabpfn-3-license-v1.0 restringe el uso comercial; cualquier despliegue en producción requiere revisar los términos con Prior Labs GmbH.
- El modelo estima intervalos para la media condicional, no para observaciones individuales; un uso incorrecto puede llevar a interpretar mal la incertidumbre.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí de calibración deficiente de los intervalos si el dataset difiere de la distribución de entrenamiento.
- Dependencia del modelo base TabPFN-3: el rendimiento y los requisitos de hardware están condicionados por este.
- Información muy escasa: no hay datos de parámetros, contexto, cuantización ni benchmarks publicados en la ficha.
- Sin soporte multilingüe ni de texto; no es adecuado para tareas de lenguaje natural.
- El repositorio incluye solo cabezas residuales y enrutadores, no un modelo autónomo completo; requiere el modelo base para funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/Kyleyee/TabCon
- Modelo base: https://huggingface.co/Prior-Labs/tabpfn_3
- Artículo: https://arxiv.org/abs/2609.33114
- Código: https://github.com/noncollapse/TabCon
