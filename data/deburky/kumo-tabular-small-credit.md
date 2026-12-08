# deburky/kumo-tabular-small-credit

## Resumen

Kumo Tabular small credit es un ajuste fino del clasificador tabular Kumo Tabular small de NVIDIA (27,5 millones de parámetros), publicado por el usuario deburky. El modelo resuelve un problema concreto del sector financiero: estimar la probabilidad de impago de nuevos solicitantes de crédito a partir de un conjunto de préstamos etiquetados que se pasan como contexto, sin necesidad de reentrenar sobre la cartera del cliente. Se trata, por tanto, de un modelo de aprendizaje en contexto (in-context learning) para datos tabulares, no de un transformer de lenguaje.

La relevancia del modelo está en su enfoque operativo: en lugar de requerir un pipeline de entrenamiento supervisado por cada cartera, el modelo recibe las filas etiquetadas en el propio prompt tabular y devuelve la probabilidad de impago en una sola pasada hacia delante. Esto permite desplegarlo sobre carteras nuevas sin reentrenamiento, algo poco habitual en scoring crediticio tradicional.

El ajuste fino se realizó durante 500 pasos sobre datos de crédito, destilando parcialmente las predicciones de TabICL v2, y mejora la media de Gini de la base small en +0,019 puntos sobre seis carteras de evaluación. El modelo es pequeño (repo de 0,1 GB), se ejecuta en CPU de portátil y está liberado bajo licencia OpenMDW 1.1.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo tabular de aprendizaje en contexto basado en atención (familia Kumo Tabular); número de capas y cabezas no disponible en detalle |
| Parametros totales | 27,5 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1.024 filas de contexto y hasta 100 columnas numéricas por tarea de entrenamiento; en evaluación se usaron 1.000 filas de contexto |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo sobre datos numéricos; las columnas de texto deben codificarse como enteros) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | No especificado en la información disponible; librería `structured-data-models`, repo de 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un clasificador tabular de la familia Kumo Tabular de NVIDIA, con 27,5 millones de parámetros. Funciona por aprendizaje en contexto: cada capa de contexto permite que cada solicitante de test atienda sobre los préstamos etiquetados del contexto, de modo que la predicción se calcula en una sola pasada hacia delante sin actualizar pesos. El ajuste fino se ejecutó durante 500 pasos con tamaño de lote 128 en una única GPU T4 (aproximadamente dos horas), con tasa de aprendizaje 5e-5, 5 % de warmup y un schedule coseno de 2.000 pasos.

Los lotes de entrenamiento se construyeron a partir de cuatro generadores de tareas: un 40 % de mezclas de carteras de crédito públicas reales (Give Me Some Credit, Taiwan credit card default, FICO HELOC, Petrides et al. 2020, una muestra de PD comportamental, un caso de estudio bancario y un ejemplo de crédito de teoría de la información); un 30 % de un prior sintético con forma de carteras de crédito; un 15 % del prior sintético general de TabICL; y un 15 % del prior sintético propio de Kumo Tabular. Las tareas tenían entre 128 y 1.024 filas y hasta 100 columnas numéricas. Se aplicó destilación desde TabICL v2, con peso 0,8 sobre sus predicciones y 0,2 sobre las etiquetas.

## Capacidades

- Clasificación tabular binaria en contexto: devuelve probabilidad de impago por fila a partir de un contexto etiquetado.
- Aprendizaje en contexto sin reentrenamiento: admite carteras nuevas siempre que se aporten filas etiquetadas.
- Manejo de hasta 100 columnas numéricas y contextos de hasta 1.024 filas en entrenamiento (1.000 en evaluación).
- Caché de contexto: el método `fit` procesa una vez los préstamos de contexto y conserva claves y valores para acelerar predicciones posteriores.
- Trazabilidad por cabezas de atención: la tasa de impago ponderada por atención de una cabeza concreta actúa como un bad rate de vecinos más cercanos aprendido, y muchas cabezas rankean solicitantes de forma comparable al modelo completo.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un modelo estrictamente tabular.
- Capacidades multilingües: no aplica; requiere columnas numéricas y codificación entera de variables categóricas.

## Casos de uso

- Scoring de admisión de crédito al consumo: se cargan los préstamos históricos etiquetados de la cartera como contexto y se puntúan los nuevos solicitantes con `predict_default`, obteniendo la probabilidad de impago sin entrenar un modelo propio.
- Evaluación rápida de carteras nuevas: al no requerir reentrenamiento, permite puntuar una cartera de un socio o una línea de negocio nueva en minutos, útil en pruebas de concepto y due diligence.
- Monitorización de riesgo de crédito en producción: el scorer cacheado procesa en lote unos 2.500 solicitantes por segundo en CPU, adecuado para procesos batch nocturnos de repuntuación.
- Explicabilidad regulatoria: la inspección de cabezas de atención permite trazar cada score a los préstamos del contexto que la cabeza atiende, lo que facilita justificar decisiones ante auditoría o cumplimiento.
- Modelo challenger en validación de scorecards: sirve como referencia no lineal frente a regresiones logísticas tradicionales en ejercicios de validación y backtesting.
- Prototipado en equipos sin infraestructura GPU: al ejecutarse en CPU de portátil (unos 15-19 ms por solicitante con contexto cacheado), permite que analistas de riesgo prueben modelos sin depender de clústeres.
- Scoring de préstamos hipotecarios y tarjetas con muchas variables: el ajuste muestra ganancias en Home Credit 2024 con 208 columnas, escenario de alta dimensionalidad donde los modelos lineales suelen quedarse cortos.

## Benchmarks y rendimiento

Gini sobre carteras no vistas en entrenamiento, con 1.000 filas de contexto y hasta 5.000 filas puntuadas, media de 5 extracciones aleatorias:

| Conjunto | Fine-tuned | Base small | Kumo Tabular large |
|---|---|---|---|
| Home Credit 2024, 48 columnas | 0,512 | 0,498 | 0,495 |
| Home Credit 2024, build completo (208 columnas) | 0,530 | 0,457 | 0,487 |
| Home Credit 2024, 43 columnas muestreadas | 0,469 | 0,431 | 0,448 |
| Fannie Mae acquisitions | 0,482 | 0,477 | 0,487 |
| Lending Club 2007-2012 | 0,279 | 0,280 | 0,279 |
| German credit | 0,467 | 0,480 | 0,496 |
| Media | 0,456 | 0,437 | 0,449 |

La ganancia sobre la base small es de +0,019 (intervalo del 95 % de ±0,012 sobre las cinco extracciones); la diferencia con el modelo large, +0,008 ±0,012, queda dentro del ruido. La mayor parte de la mejora se concentra en los escenarios de Home Credit, mientras que German credit empeora ligeramente.

Rendimiento por cabezas de atención (Gini medio sobre tres repeticiones):

| | German credit | Home Credit 2024, 48 columnas |
|---|---|---|
| Modelo ajustado | 0,482 | 0,533 |
| Mejor cabeza fija (solo su bad rate) | 0,486 (capa 11, cabeza 1) | 0,528 (capa 2, cabeza 3) |
| Cabezas con Gini superior a 0,40 | 44 de 96 | 54 de 96 |

Latencia en CPU de portátil (Apple M4, 4 hilos, 1.000 préstamos de contexto, mediana de 50 llamadas):

| Configuración | German credit | Home Credit 2024, 48 columnas |
|---|---|---|
| Contexto procesado en cada llamada, 4 miembros | 699 ms | 1.940 ms |
| `CreditScorer()`: contexto cacheado, 4 miembros en lote | 15 ms | 19 ms |
| `CreditScorer(n_estimators=1)`: contexto cacheado, 1 miembro | 7 ms | 8 ms |

En lote, el scorer cacheado de un solo miembro procesa unos 2.500 solicitantes por segundo. Puntuar 5.000 solicitantes de Home Credit con 208 columnas tarda aproximadamente un minuto en CPU de portátil con 4 hilos.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para inferencia en CPU. El repo ocupa 0,1 GB.
- GPU recomendadas: el ajuste fino se hizo en una única T4; para inferencia no se documenta requisito de GPU.
- Cabe en cualquier portátil convencional: las pruebas de latencia se hicieron en un Apple M4 con 4 hilos.
- Opciones de despliegue: la librería `structured-data-models` con el wrapper `CreditScorer` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo tabular de este tipo).
- Latencia y throughput: 7-19 ms por solicitante con contexto cacheado en CPU; unos 2.500 solicitantes por segundo en lote.
- Recomendación de servido: un hilo por worker (`CreditScorer(threads=1)`) con varios workers, ya que los hilos extra apenas mejoran una petición individual. Reajustar el contexto solo cuando cambien los préstamos etiquetados.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Gini medio (6 carteras) | Licencia |
|---|---|---|---|---|
| Kumo Tabular small credit (este) | 27,5 M | In-context, ajustado a crédito | 0,456 | OpenMDW 1.1 |
| Kumo Tabular small (base) | 27,5 M | In-context, propósito general | 0,437 | OpenMDW 1.1 |
| Kumo Tabular large | No disponible | In-context, mayor capacidad | 0,449 | OpenMDW 1.1 |
| TabICL v2 | No disponible | In-context, usado como profesor | No disponible | No disponible |

El modelo se sitúa por encima de su base y ligeramente por encima del large en la media de las seis carteras, aunque la diferencia con el large no es estadísticamente significativa. Frente a TabICL v2 solo se dispone de su papel como profesor en la destilación, sin métricas comparativas publicadas en la información disponible.

## Limitaciones y advertencias

- El resultado proviene de una única ejecución de entrenamiento; no hay validación cruzada sobre múltiples semillas de entrenamiento.
- La mejora se concentra en los escenarios de Home Credit; en German credit el modelo ajustado rinde peor que la base (0,467 frente a 0,480) y en Lending Club prácticamente no hay diferencia.
- El mejor resultado por cabeza de atención se eligió sobre las mismas filas en que se evalúa, lo que lo favorece ligeramente.
- Solo admite columnas numéricas; las variables categóricas deben codificarse como enteros antes de puntuar, lo que puede introducir sesgos si la codificación no es ordinal.
- El contexto está limitado en la práctica a unas 1.000-1.024 filas; carteras con más historial requieren submuestreo o estrategias adicionales.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración: las probabilidades dependen de la representatividad del contexto y pueden degradarse con deriva de población.
- Sesgos conocidos: no se documentan análisis de equidad ni de disparidad entre grupos protegidos, algo crítico en un modelo de crédito sujeto a regulación.
- Licencia OpenMDW 1.1: es una modificación de los pesos de NVIDIA y se libera bajo la misma licencia; conviene revisar sus términos antes de uso comercial en producción.
- El modelo no sustituye una validación regulatoria formal de scorecard; su uso en decisiones de crédito reales exige pruebas de estabilidad, calibración y documentación adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deburky/kumo-tabular-small-credit
- Modelo base: https://huggingface.co/nvidia/Kumo-Tabular
- Repositorio de código de atención (EventGPT): https://github.com/deburky/EventGPT
- Licencia OpenMDW 1.1: https://huggingface.co/nvidia/Kumo-Tabular
