# liminalplanes/axiom-effect

## Resumen

Axiom Effect es un modelo fundacional de estimacion de efectos causales en datos tabulares, desarrollado por liminalplanes. Resuelve un problema concreto: estimar que ocurre con una variable de resultado cuando una intervencion (tratamiento) se fija a un valor determinado en lugar de otro, partiendo de datos observacionales y, opcionalmente, experimentales. Para tratamientos binarios calcula el efecto medio del tratamiento (ATE), el efecto sobre los tratados (ATT), sobre los controles (ATC) y el efecto individual por fila (CATE); para tratamientos continuos estima contrastes por pares, curvas dosis-respuesta no lineales y efectos por fila, cada uno con intervalos de incertidumbre calibrados al 90% y al 50%.

El modelo tiene 21,8 millones de parametros y se distribuye en safetensors fp32 (87 MB), con licencia Apache 2.0. Funciona en modo zero-shot: no requiere reentrenamiento sobre la tabla del usuario. Admite tres modos de identificacion: ajuste por covariables sin grafo causal (asumiendo que las covariables son pre-tratamiento), un DAG exacto proporcionado por el usuario o un grafo descubierto por Axiom Discovery, y fusion de datos observacionales y experimentales en una sola pasada hacia delante.

Su relevancia actual radica en que aborda la fusion de datos observacionales y experimentales de forma nativa: al pasar una mascara de filas aleatorizadas mediante `interventions=`, el modelo elimina el confundimiento no medido y toma prestada fuerza estadistica de la tabla observacional, algo que tradicionalmente requiere pipelines estadisticos ad hoc. Esta pensado para analisis de causalidad en entornos tabulares (marketing, sanidad, politicas publicas) donde el coste de un experimento aleatorizado completo es prohibitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional para datos tabulares; no se detalla la arquitectura interna en la model card) |
| Parametros totales | 21.817.638 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; entrenado con tablas de 128 a 1536 filas y hasta 84 covariables |
| Tipos de cuantizacion | no disponible (pesos en fp32 safetensors; no se documentan variantes GGUF, int8 ni int4) |
| Idiomas soportados | no disponible (modelo no linguistico; opera sobre datos tabulares) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 87 MB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de red, capas, mecanismo de atencion). Se sabe que es un modelo fundacional para datos tabulares con 21,8 millones de parametros, entrenado sobre mecanismos causales sinteticos aplicados a covariables tabulares tanto sinteticas como publicas, y explicitamente sin datos de los benchmarks de evaluacion. El modelo opera sobre tablas de entre 128 y 1536 filas y hasta 84 covariables; las tablas mayores se dividen en subconjuntos disjuntos de hasta 1536 filas que se combinan despues.

El entrenamiento cubre escenarios con y sin grafo causal: sin grafo (asumiendo covariables pre-tratamiento), con DAG exacto (en el que se descartan los descendientes del tratamiento) y con grafos descubiertos. La innovacion tecnica mas destacable es la fusion observacional-experimental en una unica pasada: al recibir una mascara de filas aleatorizadas, el modelo produce una estimacion fusionada mediante Empirical Bayes, eliminando el confundimiento oculto bajo el supuesto de que las filas marcadas son genuinamente aleatorizadas. Los intervalos de incertidumbre son cuantiles empiricos calibrados sobre la distribucion previa de entrenamiento.

## Capacidades

- Estimacion de efectos causales en tablas: ATE, ATT y ATC para tratamientos binarios, con intervalos al 90% y al 50%.
- Estimacion de efectos individuales por fila (CATE) para tratamientos binarios.
- Tratamientos continuos: contrastes por pares (por defecto cuantiles 25%/75%), curvas dosis-respuesta no lineales completas (por defecto cuantiles 10/25/50/75/90%) y efectos por fila, con referencia configurable (por defecto la mediana).
- Funcionamiento zero-shot: no requiere ajuste ni reentrenamiento sobre la tabla del usuario.
- Ajuste por covariables sin grafo causal, con DAG exacto (lista de pares causa-efecto, matriz de adyacencia o DataFrame de adyacencia) o con grafo descubierto por Axiom Discovery, exponiendo las probabilidades de rol de cada covariable (`r.roles`).
- Fusion de datos observacionales y experimentales mediante `interventions=` (mascara booleana 1D, mascara 2D o lista de columnas por fila) para eliminar confundimiento no medido.
- Resultados en las unidades propias de los datos.
- Sin soporte de tool calling, agentes, vision, audio ni capacidades linguisticas: es un modelo estadistico tabular, no un LLM.

## Casos de uso

- Medicion de impacto de descuentos en comercio electronico: estimar con `effect(df, treatment="discount", outcome="spend")` el efecto medio e individual de aplicar un descuento sobre el gasto, usando registros historicos de compra como tabla observacional.
- Analisis de ensayos clinicos con datos de registro: fusionar una cohorte aleatorizada pequena (`interventions=df["is_rct"]`) con historiales observacionales para estimar el efecto de una terapia sobre un biomarcador (por ejemplo, CD4 a 20 semanas), eliminando confundimiento no medido sin renunciar a la potencia estadistica de la cohorte grande.
- Evaluacion de campanas de marketing con A/B tests parciales: combinar los resultados de un test aleatorizado limitado con los logs observacionales de toda la base de clientes para obtener una estimacion fusionada del uplift.
- Politicas publicas y programas sociales: estimar el efecto de participar en un programa (formacion, subsidio) sobre variables de resultado como empleo o ingresos, comparando con datos de encuestas no experimentales.
- Analisis de dosis-respuesta en precios o incentivos: con un tratamiento continuo (por ejemplo, nivel de descuento o tipo de interes), obtener la curva completa de respuesta y el contraste entre dos niveles concretos mediante `contrast=(a, b)`.
- Ajuste causal con conocimiento de dominio: cuando el equipo dispone de un DAG defendible, pasarlo como `graph=` para que el modelo no ajuste por mediadores (por ejemplo, no ajustar por visitas al estimar el efecto del descuento sobre el gasto).
- Analisis exploratorio de causalidad en pipelines de datos: descubrir el grafo con Axiom Discovery y pasarlo directamente a Axiom Effect para obtener estimaciones con probabilidades de rol, integrable en flujos de analitica reproducibles.

## Benchmarks y rendimiento

La model card remite los resultados completos a la pagina del proyecto (liminalplanes.com/axiom-effect), donde se publican comparativas de precision frente a velocidad y de fusion de datos observacionales y experimentales sobre IHDP-100, ACIC 2016, LaLonde NSW + PSID/CPS, ACTG 175, Project STAR y Criteo Uplift. Esos resultados no se incluyen en la informacion proporcionada, por lo que no se reproducen cifras aqui.

| Benchmark | Resultado |
|---|---|
| IHDP-100 | no disponible en la informacion proporcionada |
| ACIC 2016 | no disponible en la informacion proporcionada |
| LaLonde NSW + PSID/CPS | no disponible en la informacion proporcionada |
| ACTG 175 | no disponible en la informacion proporcionada |
| Project STAR | no disponible en la informacion proporcionada |
| Criteo Uplift | no disponible en la informacion proporcionada |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos en fp32 ocupan aproximadamente 87 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer y puede ejecutarse incluso en CPU para tablas de hasta 1536 filas.
- GPU recomendadas: no se especifican en la model card; dada la escala (21,8M de parametros) no requiere A100 ni H100. Cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente, incluidas RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna y en la mayoria de integradas.
- Opciones de despliegue: el paquete oficial se instala con `pip install "git+https://huggingface.co/liminalplanes/axiom-effect"` y se carga con `AxiomEffect.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo tabular.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona graficas de velocidad frente a precision en la pagina del proyecto, pero sin cifras en el texto.

## Comparativa con modelos similares

La informacion proporcionada no incluye modelos comparables de la misma categoria (estimacion de efectos causales tabulares zero-shot). El ecosistema habitual en este nicho son librerias estadisticas y de machine learning causal (EconML, DoWhy, CausalML, causal forests) mas que modelos fundacionales preentrenados, pero no se dispone de datos de comparacion en la informacion recibida.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiom Effect | 21,8M | tablas de 128-1536 filas, hasta 84 covariables | benchmarks en la pagina del proyecto, no disponibles aqui | Apache 2.0 | Hugging Face |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sin `interventions=`, la identificacion se basa unicamente en ajuste por covariables y asume ausencia de confundidores no medidos; si existen, las estimaciones pueden estar sesgadas.
- Con `interventions=`, el confundimiento oculto se elimina solo bajo el supuesto de que las filas marcadas son genuinamente aleatorizadas; si la mascara es incorrecta, la fusion produce estimaciones invalidas.
- Un DAG proporcionado por el usuario se toma como verdadero; un grafo descubierto se interpreta como probabilidades, pero puede ser erroneo de formas que las probabilidades no reflejan.
- Las tablas grandes y anchas se dividen en subconjuntos de filas; la precision es mayor dentro del rango de entrenamiento (128-1536 filas) que en tablas mucho mayores.
- Los intervalos de incertidumbre son cuantiles empiricos calibrados sobre la distribucion previa de entrenamiento; bajo desplazamiento severo fuera de distribucion pueden ser conservadores o ligeramente mal calibrados.
- No admite valores faltantes en las columnas utilizadas.
- Los tratamientos continuos deben tener al menos 10 valores distintos y situarse dentro de sus cuantiles 2-98%.
- Sin grafo, todas las covariables deben ser pre-tratamiento (no causadas por el tratamiento).
- No es un modelo linguistico: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias de calibracion en dominios distintos del de entrenamiento; conviene validar las estimaciones antes de usarlas en decisiones de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liminalplanes/axiom-effect
- Pagina del proyecto: https://www.liminalplanes.com/axiom-effect
- Nota de investigacion sobre fusion de datos zero-shot: https://www.liminalplanes.com/note/zero-shot-data-fusion
- Modelo Axiom Discovery (descubrimiento de grafos): https://huggingface.co/liminalplanes/axiom-discovery
