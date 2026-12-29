# GamesThatTalk/spendopt

## Resumen

spendopt es una herramienta de código abierto publicada por el usuario GamesThatTalk en Hugging Face, diseñada para la asignación óptima de presupuesto publicitario (ROAS-optimal ad spend allocation) en jerarquías de canales, campañas, adsets y anuncios. No es un modelo de lenguaje ni una red neuronal entrenada: se trata de un paquete de Python (versión 0.2.1) etiquetado como "ml-intern" que ajusta curvas de respuesta saturantes (curvas de Hill) a datos históricos diarios de rendimiento publicitario y reparte un presupuesto diario total maximizando el retorno marginal.

El problema que resuelve es la distribución ineficiente del gasto publicitario entre muchos anuncios con rendimientos decrecientes. Para cada entidad del árbol de cuentas ajusta una curva de respuesta ingresos-gasto, y después asigna el presupuesto mediante bisección sobre el retorno marginal común, produciendo un plan de gasto a nivel de hoja (anuncio concreto), agregaciones por canal, campaña y adset, comparación con baselines y una orden `backtest` para evaluar calibración y correlación de ranking en días retenidos.

Es relevante ahora porque la versión 0.2.1 corrige varios fallos metodológicos documentados de la 0.1.0 (días con ingresos cero descartados, hijos dispersos heredando parámetros a escala del padre, techos de gasto no respetados, evaluación sobre las mismas curvas ajustadas) e incorpora calibración global y backtest honesto. Todo el código es de licencia Apache 2.0 y requiere pandas, numpy y scipy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de Python de optimización estadística: curvas de respuesta de Hill por entidad (canal, campaña, adset, anuncio) con regularización por encogimiento hacia el padre y asignación por bisección de retorno marginal común. No es un modelo neuronal ni un LLM |
| Parametros totales | no disponible (no es un modelo entrenado con pesos; los parámetros se ajustan por ejecución sobre los datos del usuario) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el alcance temporal lo define la ventana de datos diarios, con mínimo de `min_fit_days` por defecto 8 días y filtro de actividad `require_active_days` por defecto 7 días) |
| Tipos de cuantizacion | no disponible (no aplica; es código Python, no pesos) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica; distribución como paquete Python instalable con `pip install -e .` (dependencias: pandas >= 2.2, numpy >= 2.0, scipy >= 1.14) |

## Arquitectura y entrenamiento

spendopt no es un modelo entrenado con un corpus de tokens ni con RLHF/DPO. Su "arquitectura" es un pipeline estadístico de tres fases documentado en la model card: (1) ajuste de una curva de Hill `rev(s) = alpha · s^s_exp / (k + s^s_exp)` por entidad, realizado de arriba hacia abajo con encogimiento regularizado de los hijos hacia la curva del padre rescalada a la escala del hijo, más un anclaje de parsimonia; el exponente de Hill se limita a 1 para garantizar concavidad; (2) asignación mediante bisección sobre el retorno marginal común de las curvas cóncavas, con techos por anuncio `max_spend_mult` (por defecto 1,5 veces el máximo diario observado), suelos opcionales `min_spend` por nivel y filtro de actividad `require_active_days` (por defecto 7 días); si la capacidad total queda por debajo del presupuesto, todos los techos se escalan uniformemente con un aviso; (3) informes: plan a nivel de hoja con ingresos predichos y ROAS marginal, agregaciones por nivel recalculando las ratios desde los totales, baselines comparados en igualdad de condiciones y `backtest` sobre días retenidos.

Las innovaciones técnicas destacadas de la versión 0.2.0/0.2.1 respecto a la 0.1.0 son: conservar los días con ingresos cero en cada ajuste; rescatar curvas del padre rescaladas a la escala del hijo para hijos dispersos; aplicar techos exactamente (la 0.1.0 permitía que anuncios pequeños alcanzaran 20,8 veces su máximo observado); exclusión de anuncios detenidos sin gasto en los últimos 7 días con motivos nombrados (`low_history`, `low_revenue_days`, `inactive`, `no_fit`, `parent_unfittable`); factor de calibración común `--calibrate` para que los ingresos predichos al gasto observado coincidan con los reales (factor 0,94 en las cuentas reales); y sustitución de la métrica engañosa de la 0.1.0 (+22%) por puntuación sobre curvas de verdad fundamental, que en la demo de la 0.1.0 mostraba un 14% menos que el reparto uniforme con un presupuesto de 3,1 veces.

## Capacidades

- Ajuste de curvas de respuesta saturantes (Hill) por cada entidad de la jerarquía canales → campañas → adsets → anuncios, con entrada en formato largo diario (`date, channel, campaign, adset, ad, spend, revenue`).
- Asignación óptima de presupuesto diario por bisección sobre retorno marginal común, con asignación continua y sin incrementos discretos.
- Aplicación exacta de techos por anuncio (`max_spend_mult`, por defecto 1,5) y suelos opcionales (`min_spend`), y escalado uniforme de techos con aviso si la capacidad total es inferior al presupuesto.
- Exclusión de anuncios detenidos y de entidades con historial insuficiente, con motivo nombrado para cada exclusión (`low_history`, `low_revenue_days`, `inactive`, `no_fit`, `parent_unfittable`).
- Filtro de actividad `require_active_days` (por defecto 7 días) y mínimo de días de ajuste `min_fit_days` (por defecto 8).
- Calibración global opcional (`--calibrate` / `calibrate=True`) que reescala todas las curvas para que los ingresos totales predichos al gasto observado coincidan con los reales; el factor no cambia la asignación, solo la comparabilidad de los ingresos informados.
- Agregaciones por nivel (canal, campaña, adset), con ratios recomputadas desde los totales y mix actual expresado como media diaria.
- Comparación con baselines (reparto uniforme y mix actual escalado) bajo las mismas restricciones de techos y con el presupuesto íntegro.
- Comando `backtest` con retención (`--holdout`, por defecto 14 días) que informa calibración (predicho/real), correlación de ranking de Spearman, factor de calibración de entrenamiento (`train_scale`) y baseline de ROAS móvil de 14 días.
- Generación de datos sintéticos (`spendopt generate` y `spendopt demo`, con flag `--hard` para formas realistas con anuncios detenidos y días de ingresos cero).
- Captura y reporte de errores de carga con identificación de las filas problemáticas.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Reasignación diaria de presupuesto en cuentas de publicidad de rendimiento: el gestor carga el export diario de rendimiento (una fila por fecha y anuncio) y ejecuta `spendopt optimize --data ads.csv --budget <presupuesto_diario>`; el modelo ajusta una curva de Hill por anuncio y reparte el presupuesto hasta igualar el retorno marginal, respetando techos de 1,5 veces el máximo diario observado.
- Planificación mensual o semanal con presupuesto agresivo: cuando se quiere escalar el gasto hasta 1,6 veces el gasto diario histórico, la asignación continua por bisección evita incrementos discretos y, si la capacidad agregada de techos no cubre el presupuesto, avisa y escala los techos uniformemente en lugar de sobrepasar.
- Validación previa a producción con `backtest`: antes de aplicar un plan nuevo, se ajusta el modelo hasta una fecha de corte y se mide la calibración (predicho/real) y la correlación de ranking de Spearman en los 14 días siguientes frente a un baseline de ROAS móvil de 14 días, lo que permite descartar configuraciones que no batan al baseline.
- Depuración de calidad de datos en cuentas reales: las exclusiones con motivo nombrado (`low_history`, `low_revenue_days`, `inactive`, `no_fit`, `parent_unfittable`) permiten identificar anuncios con historial insuficiente o detenidos, y los errores de carga señalan las filas que incumplen el esquema requerido.
- Corrección del sesgo de datos dispersos con muchos ceros: los días con ingresos cero se conservan en todos los ajustes y la calibración global mide el sesgo observado (factor 0,94 en las cuentas reales documentadas), de modo que los informes de ingresos no sobreestimen el rendimiento.
- Gestión de anuncios dispersos con jerarquía: para anuncios con poco historial, el encogimiento hacia la curva del padre rescalada a la escala del hijo permite generar un plan razonable sin heredar los parámetros del padre a la escala del padre.
- Automatización de informes de asignación por canal y campaña: el plan a nivel de hoja se agrega automáticamente por nivel recalculando las ratios de ROAS desde los totales, lo que facilita la revisión por parte de equipos de marketing o de compra programática.

## Benchmarks y rendimiento

Resultados sintéticos publicados en la model card (semilla 7, 118 anuncios, presupuesto 3000 ≈ 1,6 veces el gasto diario), evaluados sobre curvas ajustadas:

| Estrategia | Gasto | Ingresos predichos (curvas ajustadas) |
|---|---:|---:|
| Reparto uniforme | 3000,00 | 2275,84 |
| Mix actual (escalado) | 3000,00 | 2272,60 |
| Optimizado | 2999,42 | 2495,97 |

Puntuados sobre las curvas de verdad fundamental: optimizado 2458,38 frente a reparto uniforme 2283,99, es decir, +7,6%; el óptimo oráculo es 2521,4 (+10,4%). Los alfas ajustados siguen a los alfas verdaderos con mediana 0,88 veces (IQR 0,59–1,15).

Backtest con 14 días de retención: calibración 1,209, correlación de ranking de Spearman 0,883 frente a 0,729 del baseline.

Cuentas reales (retención de 14 días): factor de entrenamiento 0,94; la calibración en retención mejoró de 1,47 a 1,39 (cuenta A) y de 1,49 a 1,40 (cuenta B). El sesgo fuera de muestra restante de aproximadamente 1,4 veces no es un factor constante. El ranking no cambia por construcción (Spearman 0,901 / 0,736).

## Requisitos de hardware

- No requiere GPU: es un paquete de Python con dependencias pandas >= 2.2, numpy >= 2.0 y scipy >= 1.14 que ejecuta ajustes por entidad y bisección numérica sobre tablas de datos diarios; el coste dominante es CPU y memoria RAM para cargar el export de rendimiento.
- No hay datos publicados de tiempos de ejecución, latencia ni throughput para el modelo; solo hay resultados de calidad (calibración y Spearman) en los escenarios citados.
- Despliegue: instalación local con `pip install -e .` y ejecución mediante el CLI (`spendopt demo`, `spendopt generate`, `spendopt optimize`, `spendopt backtest`); la model card no menciona opciones de despliegue como vLLM, llama.cpp, Ollama o TGI, que no aplican.
- El presupuesto debe estar cerca del gasto diario histórico; el CLI emite un aviso cuando no lo está.

## Comparativa con modelos similares

No se han publicado comparativas con otras herramientas en la información disponible. La model card únicamente compara internamente el plan optimizado con dos baselines (reparto uniforme y mix actual escalado) y con el óptimo oráculo sobre datos sintéticos, además de un baseline de ROAS móvil de 14 días en el backtest. No hay información sobre alternativas comparables (por ejemplo, otras librerías de mezcla de marketing o de asignación presupuestaria) en los datos proporcionados.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de aprendizaje profundo: no debe evaluarse ni desplegarse como tal; las etiquetas `ml-intern` y la licencia Apache 2.0 son los únicos metadatos de modelo presentes.
- La predicción fuera de muestra tiene un sesgo residual de aproximadamente 1,4 veces en las cuentas reales documentadas, que no es un factor constante; el factor de calibración de entrenamiento fue 0,94 y la calibración en retención quedó en 1,39–1,40 tras aplicar `--calibrate`.
- El modelo asume curvas de Hill cóncavas (exponente limitado a 1); no describe efectos de interacción entre anuncios, estacionalidad, cambios de creatividad ni atribución.
- El presupuesto es diario y debe mantenerse cerca del gasto diario histórico; el CLI avisa si no. La ventana temporal necesita al menos `min_fit_days` (por defecto 8) días con gasto y días con ingresos por entidad.
- Los anuncios detenidos (sin gasto en los últimos 7 días) se excluyen por defecto, y entidades sin historial suficiente quedan fuera con motivo nombrado; esto puede excluir anuncios nuevos que sí se querrían lanzar.
- Si la capacidad agregada de los techos (`max_spend_mult`, por defecto 1,5 veces el máximo diario observado) no cubre el presupuesto, los techos se escalan uniformemente con un aviso, lo que puede alejar la asignación de los límites operativos reales.
- No hay información sobre sesgos demográficos ni sobre riesgo de alucinación, conceptos que no aplican a una herramienta estadística; sí existe riesgo de sobreajuste si se usan ventanas cortas y de extrapolación si el presupuesto se aleja mucho del histórico.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantía; el texto completo de la licencia no se reproduce en la model card.
- No hay datos sobre idiomas soportados ni sobre rendimiento en otros mercados o monedas; el formato de entrada exige columnas exactas (`date, channel, campaign, adset, ad, spend, revenue`).
- El paquete tiene 0 descargas y 1 "like" en el momento de la consulta; no hay evidencia externa de uso en producción ni de mantenimiento continuado más allá de la versión 0.2.1 del 26 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GamesThatTalk/spendopt
- Chat de ML Intern: https://hf.co/chat?mode=ml-intern
- Insignia "Built with ML Intern": https://hf.co/datasets/huggingface/badges/resolve/main/built-with-ml-intern-lg.svg
- Enlace de ejecución sobre datos propios: https://hf.co/chat?mode=ml-intern&prompt=Run%20spendopt%200.2.0%20on%20my%20real%20ad%20performance%20export
