# deburky/kumo-tabular-small-credit

## Resumen

Kumo Tabular small, credit fine-tune es un ajuste fino especializado en riesgo de crédito del clasificador tabular small de NVIDIA (Kumo Tabular, 27,5 millones de parámetros), publicado por el usuario deburky en Hugging Face. El modelo base pertenece a la familia de modelos fundacionales tabulares que funcionan por aprendizaje en contexto (in-context learning): en lugar de entrenarse sobre un portafolio concreto, recibe préstamos etiquetados como contexto en la propia entrada y devuelve la probabilidad de impago de nuevos solicitantes en una sola pasada hacia adelante, sin necesidad de entrenamiento adicional sobre ese portafolio.

El ajuste fino se realizó durante 500 pasos (unas dos horas en una GPU T4) sobre una mezcla de portafolios de crédito reales públicos, datos sintéticos con forma de portafolios de crédito y prioris sintéticos generales, usando TabICL v2 como modelo profesor mediante destilación. El resultado es un modelo que mejora el Índice de Gini medio del modelo base en +0,019 en portafolios de prueba no vistos, igualando de facto al modelo large de NVIDIA (la diferencia de +0,008 está dentro del ruido estadístico). Es relevante porque demuestra que una especialización barata y ligera puede igualar a un modelo mucho mayor en un dominio concreto, con la ventaja de poder ejecutarse en CPU de portátil.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo fundacional tabular con aprendizaje en contexto (derivado de Kumo Tabular de NVIDIA) |
| Parámetros totales | 27,5 millones |
| Parametros activos | no disponible (no se indica si es MoE; se asume todos activos) |
| Longitud de contexto | no disponible (en la práctica, hasta 1.000 filas de contexto y hasta 100 columnas numéricas según la configuración de evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no procesa lenguaje natural) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | no disponible (tamaño del repositorio: 0,1 GB) |

## Arquitectura y entrenamiento

El modelo parte del clasificador small de Kumo Tabular de NVIDIA, un modelo fundacional para datos tabulares que opera por aprendizaje en contexto: las filas etiquetadas del portafolio actúan como contexto y el modelo predice probabilidades para filas nuevas sin entrenamiento adicional. El ajuste fino consistió en 500 pasos con tamaño de lote 128 en una única GPU T4 (unas dos horas de cómputo), con tasa de aprendizaje 5e-5, 5 % de calentamiento y una planificación coseno sobre 2.000 pasos.

Cada lote provenía de uno de cuatro generadores de tareas: 40 % mezclas de portafolios de crédito reales públicos (Give Me Some Credit, impago de tarjetas de crédito en Taiwán, FICO HELOC, Petrides et al. 2020, una muestra conductual de PD, un caso de estudio bancario y un ejemplo de crédito basado en teoría de la información), 30 % un prior sintético con forma de portafolios de crédito, 15 % el prior sintético general de TabICL y 15 % el prior sintético propio de Kumo Tabular. TabICL v2 actuó como profesor con un peso de destilación de 0,8 sobre sus predicciones y 0,2 sobre las etiquetas reales. Las tareas tenían entre 128 y 1.024 filas y hasta 100 columnas numéricas.

## Capacidades

- Predicción de probabilidad de impago (default) para solicitantes de crédito en una sola pasada hacia adelante, sin entrenamiento sobre el portafolio concreto.
- Aprendizaje en contexto sobre datos tabulares: admite hasta 1.000 filas de contexto etiquetado en la configuración evaluada.
- Manejo de tablas con hasta 100 columnas numéricas (en la evaluación se usaron configuraciones de 43, 48 y 208 columnas).
- Generalización a portafolios de crédito no vistos durante el entrenamiento (Home Credit, Fannie Mae, Lending Club, German credit).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni agentes, ni procesa lenguaje natural; trabaja exclusivamente con datos estructurados numéricos (las columnas de texto deben codificarse previamente como códigos enteros).

## Casos de uso

- Scoring de riesgo en entidades financieras pequeñas: un banco o fintech sin equipo de machine learning puede pasar su histórico de préstamos como contexto y obtener probabilidades de impago para nuevas solicitudes sin entrenar ni desplegar un pipeline de entrenamiento.
- Prototipado rápido de modelos de crédito: un analista puede evaluar la calidad predictiva de un nuevo portafolio en minutos, comparando contextos y subconjuntos de columnas antes de invertir en un modelo a medida.
- Scoring por lotes en hardware modesto: el modelo puntúa 5.000 solicitantes de Home Credit con 208 columnas en aproximadamente un minuto en una CPU de portátil con 4 hilos, lo que lo hace viable para procesos batch nocturnos sin GPU.
- Comparación de características en origen de datos: al evaluar configuraciones con distinto número de columnas (43, 48, 208), sirve para estimar qué bloques de variables aportan señal antes de construir el modelo definitivo.
- Riesgo hipotecario y de consumo: los resultados de evaluación cubren portafoles de hipotecas (Fannie Mae, Lending Club) y crédito al consumo (Give Me Some Credit, HELOC), por lo que es adecuado como línea base transversal a productos.
- Docencia e investigación en riesgo de crédito: al ser un modelo ligero y con ejemplo de carga incluido (`example.py`), es útil como material de referencia en cursos y experimentos reproducibles sobre aprendizaje en contexto tabular.

## Benchmarks y rendimiento

Índice de Gini en portafolios de prueba no incluidos en el entrenamiento, con 1.000 filas de contexto y hasta 5.000 filas puntuadas (split temporal cuando hay fechas), promediado sobre 5 extracciones aleatorias:

| Portafolio | Fine-tuned | Base small | Kumo Tabular large |
|---|---|---|---|
| Home Credit 2024, 48 columnas | 0,512 | 0,498 | 0,495 |
| Home Credit 2024, build completo (208 columnas) | 0,530 | 0,457 | 0,487 |
| Home Credit 2024, 43 columnas muestreadas | 0,469 | 0,431 | 0,448 |
| Fannie Mae acquisitions | 0,482 | 0,477 | 0,487 |
| Lending Club 2007-2012 | 0,279 | 0,280 | 0,279 |
| German credit | 0,467 | 0,480 | 0,496 |
| Media | 0,456 | 0,437 | 0,449 |

La ganancia media sobre el modelo base es de +0,019 (intervalo del 95 %: ±0,012 sobre las cinco extracciones). La diferencia con el modelo large (+0,008 ±0,012) está dentro del ruido. La mayor parte de la mejora se concentra en las configuraciones de Home Credit; German credit empeora ligeramente. El resultado proviene de un único entrenamiento.

## Requisitos de hardware

- Inferencia en CPU: verificado en un portátil con CPU de 4 hilos; puntuar 5.000 solicitantes de Home Credit con 208 columnas tarda aproximadamente un minuto.
- Entrenamiento del ajuste fino: se realizó en una única GPU T4 (16 GB de VRAM) en unas dos horas, lo que sugiere que el modelo es manejable en GPUs de consumo.
- Consumo: no requiere GPU para inferencia; una GPU de consumo tipo RTX 4090 o incluso una T4 sería sobredimensionada para este modelo de 27,5 millones de parámetros.
- Despliegue: se distribuye como modelo de datos estructurados con librería `structured-data-models` y script de ejemplo `example.py`; no hay menciones a vLLM, llama.cpp, Ollama o TGI (al no ser un modelo de lenguaje, dichos motores no aplican).
- Latencia y throughput exactos: no disponible más allá del dato de CPU indicado arriba.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Gini medio (portafolios de prueba) | Licencia |
|---|---|---|---|---|
| deburky/kumo-tabular-small-credit | 27,5 M | Riesgo de crédito, in-context | 0,456 | OpenMDW 1.1 |
| nvidia/Kumo-Tabular (small) | 27,5 M | Tabular general, in-context | 0,437 (0,442 con tipado por defecto) | OpenMDW 1.1 |
| nvidia/Kumo-Tabular (large) | no disponible | Tabular general, in-context | 0,449 | OpenMDW 1.1 |
| TabICL v2 | no disponible | Tabular general, in-context (profesor del fine-tune) | no disponible | no disponible |

## Limitaciones y advertencias

- La ganancia sobre el modelo base (+0,019 ±0,012) proviene de un único entrenamiento y es modesta; la mayor parte de la mejora se concentra en Home Credit, mientras que German credit empeora ligeramente y Lending Club queda prácticamente igual.
- La diferencia con el modelo large de NVIDIA está dentro del ruido estadístico, por lo que no puede afirmarse una superioridad clara.
- El modelo solo acepta columnas numéricas: las columnas de texto o categóricas deben codificarse previamente como códigos enteros, lo que puede degradar el rendimiento si la codificación no es adecuada.
- Los datos de evaluación usan 1.000 filas de contexto como máximo; el comportamiento con contextos mayores no está documentado.
- No es un modelo de lenguaje: no procesa texto libre ni soporta tool calling; su uso está restringido a clasificación tabular.
- La licencia OpenMDW 1.1 es la misma que la del modelo base de NVIDIA; conviene revisar sus términos concretos antes de un despliegue comercial, ya que los pesos son una modificación de los de NVIDIA.
- Al tratarse de un modelo de riesgo de crédito, su uso en decisiones de concesión de préstamos puede estar sujeto a requisitos regulatorios (explicabilidad, tratamiento de datos personales) que el modelo por sí solo no garantiza.
- Riesgo de alucinación: no aplicable en el sentido de los LLM, pero las probabilidades de impago pueden estar mal calibradas en portafolios muy distintos a los de entrenamiento; se recomienda validación en cada portafolio concreto.

## Enlaces

- Ficha del modelo: https://huggingface.co/deburky/kumo-tabular-small-credit
- Modelo base (NVIDIA Kumo Tabular): https://huggingface.co/nvidia/Kumo-Tabular
