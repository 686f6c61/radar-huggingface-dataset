# maxpagels/axiom-effect

## Resumen

Axiom Effect es un modelo fundacional de 21,8 millones de parámetros desarrollado por maxpagels (publicado bajo la organización liminalplanes) para la estimación de efectos causales en datos tabulares. Resuelve un problema clásico de la inferencia causal: estimar qué ocurre con una variable de resultado cuando un tratamiento se fija a un valor concreto en lugar de otro. Para tratamientos binarios calcula el efecto medio del tratamiento (ATE), el efecto sobre los tratados (ATT), el efecto sobre los controles (ATC) y el efecto individual de cada fila (CATE); para tratamientos continuos estima contrastes por pares, curvas dosis-respuesta no lineales completas y efectos por fila, todo ello con intervalos de incertidumbre calibrados al 90 % y al 50 %.

El modelo funciona en modo zero-shot: no requiere reentrenamiento sobre la tabla del usuario. Puede operar sin grafo causal (asumiendo que las covariables medidas son pre-tratamiento), con un DAG exacto proporcionado por el usuario o con un grafo descubierto automáticamente mediante Axiom Discovery. Su rasgo más distintivo es la fusión de datos observacionales y experimentales: si se pasa una pequeña muestra aleatorizada mediante el argumento `interventions=`, el modelo combina ambas fuentes en un único forward pass para eliminar el confusor no medido y aprovechar la potencia estadística de la tabla observacional.

Es relevante ahora porque aborda una tarea habitualmente resuelta con métodos estadísticos específicos por problema (propensity score matching, doubly robust estimators, meta-learners) mediante un único modelo preentrenado, con pesos en safetensors fp32 de 87 MB y licencia Apache 2.0, lo que facilita su integración en pipelines de analítica causal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional para datos tabulares; detalles de la red no publicados en la informacion disponible) |
| Parametros totales | 21.817.638 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrenado sobre tablas de 128 a 1536 filas y hasta 84 covariables |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32 safetensors, 87 MB) |
| Idiomas soportados | no disponible (modelo sobre datos tabulares, no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, tipo de bloques, mecanismo de atención o de agregación sobre filas y columnas). Lo que sí se especifica es el dominio de diseño: un modelo fundacional para estimación de efectos causales sobre datos tabulares, con soporte nativo para tratamientos binarios y continuos, covariables (hasta 84 en entrenamiento), grafos causales opcionales y máscaras de aleatorización para fusión de datos.

El entrenamiento se realizó sobre mecanismos causales sintéticos aplicados a covariables tabulares tanto sintéticas como públicas, excluyendo explícitamente los datos de los benchmarks de evaluación. Esto implica que los resultados publicados en IHDP-100, ACIC 2016, LaLonde NSW + PSID/CPS, ACTG 175, Project STAR y Criteo Uplift corresponden a evaluaciones zero-shot sobre datos no vistos. No se especifica en la información proporcionada el número de tokens, el volumen de tablas sintéticas, ni si se emplearon técnicas de RLHF o DPO (poco probables en este dominio). La innovación técnica destacable es la fusión observacional-experimental en un solo forward pass con estimación unificada tipo Empirical-Bayes, que elimina el confusor no medido cuando se dispone de una porción aleatorizada.

## Capacidades

- Estimación de ATE, ATT y ATC para tratamientos binarios, con intervalos de incertidumbre al 90 % y 50 %.
- Estimación de CATE (efecto individual) para cada fila de la tabla.
- Tratamientos continuos: contrastes por pares, curvas dosis-respuesta no lineales y efectos por fila, con cuantiles configurables (por defecto 10/25/50/75/90 %).
- Funcionamiento sin grafo causal, con DAG exacto proporcionado o con grafo descubierto por Axiom Discovery.
- Fusión de datos observacionales y experimentales mediante `interventions=` (máscara booleana 1D, máscara 2D o lista de columnas por fila).
- Ajuste automático de descendientes del tratamiento cuando se proporciona un DAG (excluye mediadores del ajuste).
- Partición automática de tablas grandes en subconjuntos disjuntos de hasta 1536 filas y combinación de resultados.
- Salida en las unidades propias de los datos, sin transformaciones adicionales.
- No soporta valores ausentes en las columnas utilizadas.
- No es un modelo de lenguaje: no genera texto, no hace tool calling ni razonamiento multi-turno.

## Casos de uso

- Evaluación de campañas de descuento: estimar el efecto causal de aplicar un descuento sobre el gasto del cliente (`treatment="discount"`, `outcome="spend"`), con CATE por cliente para segmentar la inversión promocional según el efecto esperado en cada perfil.
- Análisis de ensayos clínicos con fusión de datos: combinar una muestra aleatorizada pequeña (marcada con `interventions=`) con registros observacionales históricos para estimar el efecto de una terapia sobre un biomarcador (por ejemplo, CD4 a 20 semanas), eliminando el confusor no medido y ganando potencia estadística.
- Optimización de precios y dosis continuas: estimar curvas dosis-respuesta no lineales para variables de tratamiento continuas (nivel de descuento, dosis, intensidad de exposición) y elegir el punto de operación con mejor relación efecto-coste.
- Análisis de uplift en marketing: usar los efectos individuales (CATE) para priorizar qué clientes tratar en una campaña, identificando los segmentos con mayor efecto incremental frente a los que no responden.
- Evaluación de políticas públicas: estimar el efecto de un programa (por ejemplo, asignación a una intervención educativa tipo Project STAR) sobre resultados observados, con intervalos calibrados para informar la decisión.
- Investigación observacional con DAG conocido: incorporar un grafo causal validado por el equipo de dominio (`graph=...`) para que el modelo excluya mediadores del ajuste y estime el efecto total correcto, útil en epidemiología y ciencias sociales.
- Auditoría de A/B tests: contrastar el resultado de un experimento aleatorizado con los registros observacionales del mismo producto mediante fusión, detectando discrepancias atribuibles a confusión no medida.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card remite a la página del proyecto (liminalplanes.com/axiom-effect) para los resultados completos, gráficas de velocidad frente a precisión y comparativas de fusión de datos sobre IHDP-100, ACIC 2016, LaLonde NSW + PSID/CPS, ACTG 175, Project STAR y Criteo Uplift, pero no incluye las cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 21,8 M de parámetros en fp32 (87 MB de pesos), el modelo cabe holgadamente en cualquier GPU consumer e incluso puede ejecutarse en CPU para tablas de tamaño moderado.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no requiere A100, H100 ni RTX 4090. Una GPU consumer básica o una GPU integrada moderna bastan.
- Cabe en consumer GPU: sí, en cualquier GPU consumer actual (GTX 1060, RTX 3060, RTX 4090, etc.) y probablemente en CPU con latencias aceptables para tablas de hasta 1536 filas.
- Opciones de despliegue: el paquete oficial se instala vía pip desde el repositorio de Hugging Face (`pip install "git+https://huggingface.co/liminalplanes/axiom-effect"`) y se carga con `AxiomEffect.from_pretrained(...)`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La página del proyecto incluye gráficas de velocidad frente a precisión, pero las cifras no se detallan en la model card.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos fundacionales para estimación de efectos causales en datos tabulares). Las alternativas habituales en este dominio son métodos estadísticos (meta-learners, doubly robust estimators, causal forests) y no modelos fundacionales comparables directamente en parámetros y contexto.

## Limitaciones y advertencias

- Sin `interventions=`, la identificación se basa únicamente en ajuste por covariables y asume ausencia de confusores no medidos; si existen, las estimaciones pueden estar sesgadas.
- Con `interventions=`, la eliminación del confusor oculto asume que las filas marcadas son genuinamente aleatorizadas; si la marca es incorrecta, la fusión introduce sesgo.
- Un DAG proporcionado se toma como verdadero; un grafo descubierto se interpreta como probabilidades, pero puede ser erróneo de formas que las probabilidades no reflejan.
- Las tablas grandes y anchas se dividen en subconjuntos de filas; la precisión es mayor dentro del rango de entrenamiento (128-1536 filas) que en tablas mucho mayores.
- Los intervalos de incertidumbre son cuantiles empíricos calibrados sobre el prior de entrenamiento; bajo desplazamiento severo fuera de distribución pueden ser conservadores o ligeramente mal calibrados.
- No soporta valores ausentes en las columnas utilizadas; es necesario imputar o filtrar antes de la inferencia.
- Las covariables sin grafo deben ser pre-tratamiento (no causadas por el tratamiento); incluir mediadores sin declararlos produce estimaciones incorrectas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las condiciones de atribución y la ausencia de garantías habitual en este tipo de licencias.
- No es un modelo de lenguaje: no procesa texto libre, no soporta tool calling ni agentes, y su evaluación debe hacerse con métricas de inferencia causal, no con benchmarks de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxpagels/axiom-effect
- Página del proyecto: https://www.liminalplanes.com/axiom-effect
- Nota de investigación sobre fusión de datos zero-shot: https://www.liminalplanes.com/note/zero-shot-data-fusion
- Modelo Axiom Discovery (descubrimiento de grafos): https://huggingface.co/liminalplanes/axiom-discovery
