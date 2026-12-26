# GamesThatTalk/spendopt

## Resumen

`spendopt` es una herramienta de optimizacion presupuestaria publicitaria publicada por el usuario GamesThatTalk en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje, sino un paquete de Python que ajusta curvas de respuesta saturantes (tipo Hill) entre gasto diario e ingresos para cada entidad de una jerarquia publicitaria (canal, campana, adset, anuncio) y reparte un presupuesto total maximizando el retorno marginal.

El paquete resuelve un problema concreto de marketing de rendimiento: asignar un presupuesto entre cientos de anuncios sin depender de heuristicas de reparto uniforme. Para ello ajusta curvas concavas de forma jerarquica con regularizacion por contraccion hacia el padre, aplica un asignador voraz de retorno marginal en unos 2000 incrementos y genera un plan a nivel de anuncio con agregados por nivel y comparativas frente a lineas base.

Es relevante ahora por su enfoque estadistico explicito y reproducible: incluye datos sinteticos de demostracion (107 anuncios, 4 canales, 120 dias) y una validacion documentada que reporta una mejora del 22 % de ingresos predichos frente al reparto uniforme. La ficha se publico el 26 de diciembre de 2026 y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal: modelo estadistico de curvas de respuesta Hill ajustadas jerarquicamente (canal, campana, adset, anuncio) con regularizacion por contraccion y asignador voraz de retorno marginal |
| Parametros totales | No disponible (paquete de software; el numero de parametros depende del numero de entidades ajustadas) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; se distribuye como paquete Python instalable con `pip install -e .` y requiere pandas >= 2.2, numpy >= 2.0 y scipy >= 1.14 |

## Arquitectura y entrenamiento

El metodo se compone de tres etapas. Primero, el ajuste de curvas de respuesta: los ingresos diarios de cada entidad se modelan con una curva de Hill `rev(s) = alpha · s^s_exp / (k + s^s_exp)`, concava en gasto, de modo que el ROAS marginal decrece al aumentar la inversion. El ajuste es jerarquico (canal, campana, adset, anuncio) y cada hijo regulariza sus parametros por contraccion hacia el ajuste de su padre; un ancla de parsimonia debil evita extrapolaciones agresivas cuando el rango de gasto observado es estrecho.

Segundo, la asignacion: dado un presupuesto total, un asignador voraz de retorno marginal divide el presupuesto en aproximadamente 2000 incrementos y asigna cada uno a la entidad con mayor ingreso marginal en su gasto actual, lo que resulta exacto para curvas concavas. Se aplican techos por entidad (`max_spend_mult` multiplicado por el gasto maximo observado) y se excluyen las entidades con menos de `min_days` de historial de gasto, informandolas en la salida. Tercero, la generacion del plan a nivel de anuncio con agregados por canal, campana y adset, junto con la comparacion frente a dos lineas base: reparto uniforme y mezcla actual escalada.

La entrada es un CSV en formato largo diario, una fila por (fecha, anuncio), con columnas `date, channel, campaign, adset, ad, spend, revenue` (conversiones, clics e impresiones son opcionales). El paquete no emplea RLHF, DPO ni datos de lenguaje; tampoco incluye modelos preentrenados ni pesos.

## Capacidades

- Ajuste de curvas de respuesta saturantes de tipo Hill para cada entidad de una jerarquia publicitaria de cuatro niveles.
- Estimacion jerarquica con contraccion hacia el padre y control de extrapolacion mediante un ancla de parsimonia.
- Asignacion presupuestaria optima por retorno marginal con unos 2000 incrementos y techos por entidad.
- Exposicion de entidades excluidas por historial insuficiente (`min_days`).
- Salidas tabulares: plan a nivel de anuncio con ingreso predicho y ROAS marginal, agregados por nivel y comparativa con lineas base.
- Generador de datos sinteticos para demostracion y validacion (`spendopt generate`, `spendopt demo`).
- Interfaz de linea de comandos (`optimize`, `demo`, `generate`).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, agentes, capacidades multilingues ni modo de razonamiento, por tratarse de un paquete estadistico y no de un modelo de lenguaje.

## Casos de uso

- Planificacion mensual de presupuesto en cuentas con cientos de anuncios: se exporta el rendimiento diario por anuncio y `spendopt optimize` genera un `allocation.csv` con el gasto asignado a cada anuncio, lo que evita el reparto manual entre nivel de canal, campana y adset.
- Comparacion de escenarios presupuestarios: ejecutar el optimizador para distintos importes de presupuesto permite observar la concavidad de las curvas y localizar el punto donde el ingreso marginal adicional cae por debajo de un umbral de rentabilidad, dado que el ROAS marginal decrece con el gasto.
- Diagnostico de la mezcla actual: `allocation-baselines.csv` compara el plan optimizado frente al reparto uniforme y a la mezcla actual escalada, util para justificar o descartar cambios en la programacion de medios.
- Entorno de evaluacion y formacion de equipos: `spendopt demo` y `spendopt generate` crean un caso sintetico reproducible (107 anuncios, 4 canales, 120 dias) con el que probar el metodo sin exponer datos reales de cliente.
- Integracion en un pipeline de planificacion semanal: el paquete se instala como dependencia Python y la salida CSV puede consumirse en un pipeline automatizado que recalcule asignaciones a partir de las exportaciones diarias de la plataforma de anuncios.
- Deteccion de entidades con historial insuficiente: las entidades con menos de `min_days` de gasto se excluyen del reparto y se reportan, lo que ayuda a identificar anuncios nuevos antes de asignarles presupuesto significativo.
- Analisis de rendimiento por nivel jerarquico: los agregados por canal, campana y adset permiten revisar subidas de gasto concentradas en una jerarquia concreta y contrastarlas con las predicciones del modelo.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card sobre datos sinteticos (semilla 7, presupuesto 6000):

| Estrategia | Ingresos predichos |
|---|---:|
| Reparto uniforme | 3.746,99 |
| Mezcla actual escalada | 3.716,20 |
| Optimizado | 4.568,59 |

Segun la model card, la asignacion optimizada predice un 22 % mas de ingresos que el reparto uniforme y un 23 % mas que la mezcla actual escalada. Sobre las curvas de verdad fundamental del generador sintetico, la asignacion del optimizador supera a una asignacion aleatoria veraz (2939 frente a 2742), y los valores de alpha ajustados siguen a los reales con una correlacion de Spearman de 0,67. La suite de pruebas reporta 7 pruebas superadas (`pytest tests/ -x -q`, 7 passed). No se han publicado resultados sobre datos reales ni comparativas con modelos de terceros.

## Requisitos de hardware

- No requiere GPU: el ajuste de curvas de Hill y el asignador voraz son calculos numericos sobre tablas, ejecutables en CPU.
- Dependencias de software: Python con pandas >= 2.2, numpy >= 2.0 y scipy >= 1.14; las dependencias de desarrollo se instalan con `pip install -e '.[dev]'`.
- Memoria y tiempo de ejecucion: no disponible; la model card no publica cifras de consumo para el caso de 107 anuncios y 120 dias.
- Despliegue: no hay opciones de servido tipo vLLM, llama.cpp, Ollama o TGI; el uso es como libreria Python o mediante su CLI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar `spendopt` con paquetes de atribucion o presupuestacion publicitaria equivalentes; no se dispone de cifras de parametros, contexto ni rendimiento de alternativas comparables. Se indica "no disponible".

## Limitaciones y advertencias

- Ajusta curvas de respuesta de correlacion observada, no de incrementalidad: si se invierte mas donde el rendimiento ya es bueno, la curva absorbe ese sesgo de seleccion. Para medicion de incrementalidad recomienda experimentos geograficos y holdouts.
- Las curvas se ajustan sobre agregados diarios; no se modelan estacionalidad ni efectos de dia de la semana.
- La demostracion sintetica valida la mecanica del metodo, no las predicciones de ingresos en entornos reales; conviene sustituir los datos de demostracion por una exportacion propia y revisar los ajustes de las curvas antes de aplicar el plan.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero existe riesgo de extrapolacion cuando el rango de gasto observado es estrecho; la model card describe un ancla de parsimonia debil y techos por entidad como mitigaciones parciales.
- Sesgos: se desconocen sesgos adicionales fuera del sesgo de seleccion en los datos de correlacion; la model card no documenta otros.
- Idiomas y contexto: no aplica ni se documenta.
- Licencia: Apache 2.0, sin restricciones adicionales conocidas para uso comercial; no consta aviso legal especifico para la aplicacion de las recomendaciones presupuestarias.
- Caveat de produccion: el proyecto tiene 0 descargas y no consta antecedente de uso en produccion; las cifras de mejora proceden exclusivamente de datos sinteticos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GamesThatTalk/spendopt
- Etiqueta de construccion con ML Intern: https://hf.co/chat?mode=ml-intern
- Enlace de ejecucion con datos propios (prompt preconfigurado): https://hf.co/chat?mode=ml-intern&prompt=Run%20spendopt%20on%20my%20real%20ad%20performance%20export
- No se han encontrado en la busqueda papers, blogs, repositorios de codigo externos ni demos adicionales.
