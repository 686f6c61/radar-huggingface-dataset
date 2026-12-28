# chenguanqiao55/TydFlow-1.0

## Resumen

TydFlow 1.0 es una familia de modelos fundacionales preentrenados para predicción probabilística y multivariante de series temporales, publicada por Guanqiao Chen (usuario `chenguanqiao55` en Hugging Face) el 27 de diciembre de 2026. La familia cubre cuatro escalas de parámetros —Tiny (18,9 M), Mini (52,8 M), Small (135,1 M) y Base (315,7 M)— con una arquitectura de red neuronal basada en parches multi-resolución que procesa historiales de hasta 16.384 pasos hacia atrás y emite deciles probabilísticos (0,1 a 0,9) sin cruces entre cuantiles.

El modelo resuelve el problema de la predicción de series temporales sin entrenamiento específico por dataset: cada tamaño es un único modelo preentrenado, sin ensamblados ni ajuste por conjunto de datos, evaluado sobre las 97 configuraciones del benchmark GIFT-Eval con la categoría `pretrained`. Según la model card, los cuatro tamaños se sitúan en la parte alta de la clasificación de GIFT-Eval, con un rango declarado de puesto 4 (envío pendiente de aprobación) y valores de MASE entre 0,6489 (Base) y 0,6666 (Tiny).

Es relevante ahora porque demuestra una curva de escalado limpia y monotónica en una tarea de predicción probabilística multivariante: la ganancia de ir de 18,9 M a 315,7 M parámetros es de solo 0,0177 puntos de MASE, lo que permite desplegar la variante Tiny o Mini en hardware modesto con una degradación de precisión acotada. Todo se distribuye bajo licencia Apache 2.0 en formato safetensors con verificación SHA-256 por shard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de parches multi-resolución (parches de 8, 16 y 32 pasos) con mecanismos de copia desde el historial y predicción conjunta de series relacionadas; el detalle interno de capas (atención, capas recurrentes, etc.) no está disponible |
| Parametros totales | Tiny: 18.862.609 · Mini: 52.750.961 · Small: 135.101.521 · Base: 315.711.374 |
| Parametros activos | No aplicable (no es un modelo MoE) |
| Longitud de contexto | Hasta 16.384 pasos hacia atrás (historial), con tres resoluciones de parche (8, 16 y 32) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con verificación SHA-256 por shard en `weights/<size>/index.json`) |
| Tamaño del repositorio | 3,4 GB |
| Tarea principal (pipeline) | `time-series-forecasting` |
| Salida | Deciles 0,1 a 0,9 de forma `[series, 9, horizon, variates]` |
| Frecuencias de muestreo reconocidas | Inferior a hora, horaria y superiores, con detección automática desde los valores y la tasa de muestreo |
| Manejo de valores ausentes | Sí, sin imputación previa (NaN = missing) |

## Arquitectura y entrenamiento

La model card describe el funcionamiento a alto nivel: la red lee cada historial en parches de 8, 16 y 32 pasos hasta un máximo de 16.384 pasos y combina las tres predicciones, ponderando cada resolución por su grado de certeza. Junto a su propia predicción, la red puede copiar información del historial (el último ciclo, medias sobre varios ciclos —solo en Tiny, Mini y Small— y la misma posición de calendario en semanas y años anteriores) y aprende cuánto confiar en cada fuente. Las series de un mismo grupo se predicen conjuntamente y se informan entre sí. La salida son deciles 0,1 a 0,9 que nunca se cruzan.

Las reglas de preprocesado se aplican de forma uniforme: series con tendencia, subhorarias, no negativas y de valores enteros se reconocen a partir de los valores y de la tasa de muestreo, nunca a partir del nombre del dataset. El protocolo de evaluación declarado es la categoría `pretrained` del leaderboard de GIFT-Eval, con las ventanas de test excluidas del entrenamiento; todos los tamaños y configuraciones usan el mismo código y ajustes de inferencia. No se especifican en la información disponible el número de tokens o pasos de entrenamiento, la composición del dataset de preentrenamiento ni si hubo etapas de ajuste alineado tipo RLHF o DPO (conceptos propios de modelos de lenguaje que no se aplican aquí).

## Capacidades

- Predicción probabilística multivariante de series temporales: devuelve deciles 0,1 a 0,9 garantizados sin cruce.
- Predicción multi-resolución: combina pronósticos desde parches de 8, 16 y 32 pasos con ponderación por certeza.
- Historial largo: hasta 16.384 pasos de contexto hacia atrás.
- Detección automática de periodicidades: último ciclo, medias de varios ciclos (Tiny, Mini, Small) y posición de calendario en semanas y años anteriores.
- Manejo nativo de valores ausentes: las entradas con NaN no requieren imputación.
- Predicción conjunta de series relacionadas: las series de un grupo se informan mutuamente.
- Reconocimiento automático de series con tendencia, subhorarias, no negativas y enteras a partir de los datos.
- Frecuencias soportadas: inferiores a hora, horarias y superiores.
- Ajuste de horizonte explícito (`horizon`) y de frecuencia (`freq`).
- No es un modelo de lenguaje: no hay capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Planificación de demanda energética: `forecast(model, [history], horizon=48, freq="h")` sobre consumos horarios con hasta 16.384 pasos de historial permite obtener deciles por variante y usar el decil 0,9 para dimensionar capacidad de respaldo, aprovechando la detección de ciclos diarios y semanales.
- Previsión de tráfico y aforo: el reconocimiento automático de patrones de calendario (misma posición en semanas y años anteriores) y la predicción conjunta de variantes relacionadas permiten modelar varios sensores de una vía o de un mismo corredor sin entrenamiento específico.
- Gestión de inventario y reposición: la salida probabilística de deciles permite fijar niveles de servicio (por ejemplo, usar el decil 0,8 como stock de seguridad) en lugar de una predicción puntual, para series de demanda por SKU.
- Monitorización industrial y sensórica IoT: la entrada nativa de NaN sin imputación y la predicción conjunta de series relacionadas encajan con sensores que generan huecos por caídas de red, permitiendo umbrales de alarma basados en los deciles extremos.
- Previsión de series financieras y de facturación: el modelo reconoce automáticamente series no negativas y con tendencia, y la evaluación sobre GIFT-Eval cubre horizontes cortos, medios y largos; los deciles facilitan el cálculo de escenarios pesimista/optimista.
- Evaluación comparativa reproducible: el script `evaluate.py` reproduce las 97 configuraciones de GIFT-Eval con 11 métricas y salida `metrics.csv`, reanudando ejecuciones interrumpidas y con `--verify` para comprobar checksums y comparar contra los resultados publicados.
- Elaboración de presupuestos y previsiones de ventas por producto: el modelo Mini (52,8 M) cabe en GPU de consumo y permite reentrenar o recalibrar solo el ajuste de salida, no el preentrenamiento, en flujos de planificación mensual.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre GIFT-Eval (97 configuraciones, categoría `pretrained`; MASE y CRPS son medias geométricas relativas a Seasonal Naive; Mean rank es el rango medio de MASE calculado con el código del leaderboard el 28 de diciembre de 2026, entrando cada tamaño por separado):

| Modelo | Parametros | MASE ↓ | CRPS ↓ | Mean rank ↓ |
|---|---:|---:|---:|---:|
| TydFlow-1.0-Base | 315.711.374 | 0,6489 | 0,4415 | 46,96 |
| TydFlow-1.0-Small | 135.101.521 | 0,6565 | 0,4472 | 53,34 |
| TydFlow-1.0-Mini | 52.750.961 | 0,6597 | 0,4492 | 55,09 |
| TydFlow-1.0-Tiny | 18.862.609 | 0,6666 | 0,4526 | 63,60 |

Notas de la model card: las entradas aún no están en el leaderboard; la insignia indica "rank 4 (submission pending)"; los resultados son de un modelo por tamaño, sin ensamblado ni ajuste por dataset. Como referencia de contexto, el footer de la figura de escalado señala que 17 modelos del leaderboard tienen MASE superior a 0,712. No se han publicado resultados de benchmarks de terceros ni comparativas adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño y formato safetensors, las necesidades mínimas se sitúan aproximadamente en 0,1 GB (Tiny, 18,9 M), 0,2-0,4 GB (Mini), 0,5-1 GB (Small) y 1,3-2,5 GB (Base) para los pesos en fp16/fp32, más el coste de activaciones, que la model card advierte que puede ser elevado.
- La model card recomienda explícitamente usar "un GPU de centro de datos" para la reproducción completa, porque el pipeline lee juntas hasta 128 series con historiales largos.
- GPU recomendadas: cualquier GPU de consumo modesta basta para Tiny y Mini (p. ej. RTX 3060/4060 Ti o superiores por el coste de activaciones), y Small/Base encajan en RTX 4090 o tarjetas de centro de datos (A100, H100) según el número de series simultáneas.
- La verificación (`--verify`) funciona con `--device cpu`, por lo que la inferencia en CPU es viable para comprobaciones, aunque no se documenta su rendimiento.
- Opciones de despliegue: paquete `tydflow` (`load`, `forecast`), PyTorch 2.11; los ejemplos usan `device="cuda"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Carga de pesos: descarga automática desde Hugging Face en el primer uso, con respaldo en GitHub Releases; cada shard se valida contra el SHA-256 de `weights/<size>/index.json` y se descarta si no coincide.
- Latencia y throughput: no disponibles (no se publican cifras de latencia ni de series por segundo).
- Restricción operativa: todas las series de una misma llamada se leen juntas, por lo que deben terminar en el mismo instante.

## Comparativa con modelos similares

No se han publicado en la información disponible datos de modelos comparables individuales (parámetros, contexto, licencia y disponibilidad). El único dato comparativo es agregado: en la figura de escalado de la model card se muestran "modelos individuales de la vista por defecto del leaderboard de GIFT-Eval con recuento de parámetros publicado" a 28 de diciembre de 2026, de los cuales 17 tienen MASE superior a 0,712 y quedan fuera del gráfico. La model card también declara un puesto 4 (envío pendiente) en GIFT-Eval. No se dispone de más información para construir una tabla de comparación.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entradas no aprobadas todavía en el leaderboard de GIFT-Eval ("submission pending"): las métricas publicadas son autoinformadas y el autoinforme incluye el protocolo de exclusión de ventanas de test, pero no han sido auditadas por el leaderboard.
- Los prompts se procesan por lotes que comparten instante final: no se pueden mezclar series con distinto punto de corte temporal en una misma llamada.
- El coste de memoria de activaciones con el máximo (128 series con historiales de hasta 16.384 pasos) exige GPU de centro de datos según el propio autor; en hardware de consumo hay que reducir lote o ventana.
- No hay documentación de sesgos: no se detalla la composición del dataset de preentrenamiento, por lo que se desconoce si el modelo está sesgado hacia determinadas frecuencias, dominios o regiones.
- Riesgo de alucinación en el sentido de patrones espurios: al inferir periodicidades de calendario (semanal, anual) y reconocer tendencias de forma automática, el modelo puede proyectar estacionalidades inexistentes en series cortas o ruidosas; la salida en deciles mitiga pero no elimina este riesgo.
- Dependencia de la regla de calendario: las copias de posiciones de calendario en semanas y años anteriores solo están disponibles en Tiny, Mini y Small según la model card; en Base se dispone del último ciclo y de las medias multciclo indicadas.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no impone restricciones de uso más allá de las estándar.
- Repositorio con 0 descargas y 0 "likes" en el momento de la consulta y creado el día anterior: no hay tracción de la comunidad ni informes independientes de terceros.
- Los pesos se descargan automáticamente en el primer uso (de Hugging Face o GitHub Releases): en entornos con red restringida hay que prever el aprovisionamiento y la verificación de checksums.
- No se documentan cuantizaciones: no hay GGUF ni versiones reducidas publicadas para inferencia en CPU de forma nativa.

## Enlaces

- Hugging Face: https://huggingface.co/chenguanqiao55/TydFlow-1.0
- Pesos por tamaño: https://huggingface.co/chenguanqiao55/TydFlow-1.0/tree/main/base , /small , /mini , /tiny
- Repositorio GitHub: https://github.com/GuanqiaoChen/TydFlow
- Release v1.0: https://github.com/GuanqiaoChen/TydFlow/releases/tag/v1.0
- Licencia: https://github.com/GuanqiaoChen/TydFlow/blob/main/LICENSE
- Métricas por configuración: https://github.com/GuanqiaoChen/TydFlow/tree/main/reference/
- Espacio GIFT-Eval en Hugging Face: https://huggingface.co/spaces/Salesforce/GIFT-Eval
