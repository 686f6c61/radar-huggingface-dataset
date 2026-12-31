# chenguanqiao55/Effyic-Bora-1.0

## Resumen

Effyic-Bora-1.0 es un modelo fundacional preentrenado para predicción probabilística de series temporales multivariantes, publicado por el usuario chenguanqiao55 en Hugging Face el 27 de diciembre de 2026 (última actualización: 28 de diciembre de 2026). El repositorio ocupa 3,4 GB e incluye pesos en formato safetensors. La model card describe internamente el proyecto como TydFlow 1.0 y anuncia cuatro variantes de tamano: Tiny (18,8 M), Mini (52,8 M), Small (135,1 M) y Base (315,7 M) de parámetros.

El modelo resuelve el problema de la previsión de series temporales sin entrenamiento específico por conjunto de datos: una única red preentrenada genera cuantiles (deciles 0,1 a 0,9) a partir del histórico, admitiendo valores ausentes sin imputación y pronosticando series relacionadas de forma conjunta. Su relevancia radica en que compite en el benchmark GIFT-Eval (97 configuraciones) con métricas publicadas frente a la línea base Seasonal Naive, lo que permite evaluar rápidamente su encaje en casos de demanda, energía o tráfico.

No se dispone de información sobre idiomas soportados (el pipeline declarado es `time-series-forecasting`, no generación de texto) ni sobre una descripción arquitectónica formal (tipo de red, capas o mecanismo de atención).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red preentrenada por tamano; procesa parches de 8, 16 y 32 pasos y combina tres horizontes de resolución) |
| Parametros totales | 315.711.374 (Base) / 135.101.521 (Small) / 52.750.961 (Mini) / 18.862.609 (Tiny) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | Hasta 16.384 pasos hacia atrás (histórico de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (verificación SHA-256 por shard) |

## Arquitectura y entrenamiento

La model card no especifica el tipo de red (transformer, SSM, híbrido, etc.). Sí detalla el funcionamiento a alto nivel: el modelo lee cada histórico en parches de 8, 16 y 32 pasos hasta 16.384 pasos atrás y combina los tres pronósticos, ponderando menos las resoluciones con menor certeza. Además, el modelo puede "copiar" del histórico (último ciclo, medias de varios ciclos en Tiny, Mini y Small, y la misma posición de calendario en semanas y anos previos) y aprende cuánto confiar en cada fuente. Las series de un mismo grupo se pronostican de forma conjunta para informarse mutuamente.

La salida son deciles (0,1 a 0,9) que no se cruzan; los valores ausentes se admiten sin imputación. El modelo reconoce automáticamente series con tendencia, sub-horarias, no negativas o enteras a partir de los valores y la frecuencia de muestreo, sin usar el nombre del conjunto de datos. Cada resultado proviene de una única red preentrenada, sin ensamblado ni ajuste por conjunto de datos. La model card indica que las ventanas de test de GIFT-Eval se excluyeron del entrenamiento; no se indica el número de tokens/pasos de entrenamiento, la composición del corpus ni si hubo RLHF/DPO.

## Capacidades

- Generación de pronósticos probabilísticos de series temporales: cuantiles 0,1 a 0,9 para cada paso del horizonte, con el formato `[series, 9, horizon, variates]`.
- Soporte de series multivariantes: las variables de un grupo se pronostican conjuntamente y se informan entre sí.
- Manejo de valores ausentes (`NaN`) sin imputación previa.
- Entrada de series con distintas resoluciones (parches de 8, 16 y 32 pasos) y combinación adaptativa de los tres pronósticos.
- Uso de memoria del histórico: copia del último ciclo, medias de varios ciclos y posiciones de calendario anteriores.
- Reconocimiento automático de series con tendencia, sub-horarias, no negativas o enteras.
- Inferencia sobre CPU y GPU (`device="cuda"` o `"cpu"` en la API de Python).
- Verificación de integridad de pesos mediante SHA-256 por shard.
- No dispone de generación de texto, visión, audio, tool calling ni capacidades de agentes.

## Casos de uso

- Previsión de demanda de producto: se alimenta el histórico de ventas por variante y se obtienen deciles del horizonte, lo que permite planificar stock con bandas de riesgo en lugar de una única predicción puntual. La ventana de hasta 16.384 pasos cubre varios anos de observaciones diarias.
- Gestión de energía y carga: las series de consumo de varias subestaciones o contadores se agrupan y se pronostican conjuntamente, aprovechando que el modelo hace que series relacionadas se informen entre sí.
- Planificación de capacidad en infraestructura: combinando frecuencias horarias (series sub-horarias reconocidas por el modelo) se puede anticipar picos de CPU, red o peticiones para redimensionar recursos con antelación.
- Series con huecos de registro: al admitir `NaN` sin imputación, encaja en sensores que fallan o telemetría intermitente, como clima o tráfico rodado, sin un preprocesado previo de relleno.
- Evaluación y benchmarking interno: el repositorio ofrece `evaluate.py` para reproducir GIFT-Eval (`--verify` ejecuta todas las comprobaciones de integridad, dos configuraciones y compara con los resultados publicados), útil para homologar la introducción de modelos propios.
- Pronóstico de series enteras o no negativas: las series de conteo (ventas unitarias, incidencias, pedidos) y las series con tendencia se detectan automáticamente, lo que reduce el riesgo de previsiones negativas o fraccionarias en dichos escenarios.
- Prototipado rápido con los tamano Tiny y Mini: al ser de 18,8 M y 52,8 M de parámetros, permiten validar una tubería de previsión en iteraciones cortas antes de pasar al modelo Base.

## Benchmarks y rendimiento

| Modelo | Paramentos | MASE ↓ | CRPS ↓ | Mean rank ↓ |
|---|---:|---:|---:|---:|
| TydFlow-1.0-Base | 315.711.374 | 0,6489 | 0,4415 | 46,96 |
| TydFlow-1.0-Small | 135.101.521 | 0,6565 | 0,4472 | 53,34 |
| TydFlow-1.0-Mini | 52.750.961 | 0,6597 | 0,4492 | 55,09 |
| TydFlow-1.0-Tiny | 18.862.609 | 0,6666 | 0,4526 | 63,60 |

Notas de los resultados: GIFT-Eval sobre las 97 configuraciones; MASE y CRPS son medias geométricas relativas a Seasonal Naive; Mean rank es la media del ranking MASE calculado con el código del leaderboard el 28 de diciembre de 2026, con cada tamano introducido por separado. Las métricas por configuración están en el directorio `reference/` del repositorio de GitHub. Las entradas no figuran todavía en el leaderboard; la insignia indica "rank 4 (submission pending)". No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamano de pesos: el repositorio completo ocupa 3,4 GB; las variantes van de 18,8 M (Tiny) a 315,7 M (Base) de parámetros, por lo que el peso en memoria (fp32) oscila aproximadamente entre 75 MB y 1,26 GB, y algo menos en mitad de precisión.
- Cualquiera de las cuatro variantes cabe ampliamente en GPU de consumo (RTX 4090, RTX 4080/4070, incluso GPUs de 8 GB), y Tiny y Mini pueden ejecutarse en CPU.
- La model card recomienda una GPU de centro de datos para evaluar GIFT-Eval completo, ya que el protocolo de inferencia agrupa hasta 128 series con históricos largos en una misma pasada; eso eleva los requisitos de memoria respecto a una predicción aislada.
- Shebang de despliegue disponible: API de Python (`load`, `forecast`) del paquete `tydflow`, instalable con `pip install -r requirements.txt` tras clonar el repositorio; soporte explícito para `device="cuda"` y `device="cpu"`. No se mencionan exportaciones a ONNX, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (esas herramientas no están pensadas para este pipeline).
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo indica que `--verify` funciona en CPU y que la evaluación completa requiere GPU de centro de datos.

## Comparativa con modelos similares

| Caracteristica | Effyic-Bora-1.0 / TydFlow 1.0 | Línea base GIFT-Eval (Seasonal Naive) | Otros modelos del leaderboard GIFT-Eval |
|---|---|---|---|
| Tipo | Fundacional preentrenado de series temporales | Referencia estadística sin entrenamiento | Modelos de series temporales con conteo publicado |
| Parametros | 18,8 M a 315,7 M | No aplica | 17 modelos del leaderboard tienen MASE por encima de 0,712 segun la model card |
| Contexto | Hasta 16.384 pasos | No aplica | No disponible |
| MASE en GIFT-Eval | 0,6489 (Base) a 0,6666 (Tiny) | 1,0 por definición de la métrica | No disponible en detalle |
| Licencia | Apache-2.0 | No aplica | No disponible |
| Disponibilidad | Pesos en Hugging Face y GitHub Releases | No aplica | Leaderboard público de GIFT-Eval |

No se dispone en la información proporcionada de las métricas individuales de modelos comparables concretos (Chronos, TimesFM u otros similares) para elaborar una comparativa nominal. La referencia disponible es que, según la model card, 17 modelos del leaderboard con conteo publicado tienen MASE superior a 0,712 a fecha de 28 de diciembre de 2026, frente al rango 0,6489-0,6666 del modelo.

## Limitaciones y advertencias

- Se trata de un modelo numérico de series temporales, no de un modelo de lenguaje: no genera texto, no soporta instrucciones en lenguaje natural ni tool calling.
- La model card no describe sesgos del entrenamiento, composición del dataset ni dominios de exclusión; no se puede evaluar el sesgo.
- Riesgo de alucinación en el sentido de extrapolaciones irresponsables: como cualquier modelo de previsión, puede producir pronósticos con bandas demasiado estrechas en series con cambios de régimen no observados en el histórico.
- El repositorio es muy reciente (creado el 27 de diciembre de 2026, actualizado el 28 de diciembre de 2026) y registra 0 descargas y 0 likes en el momento de la información; no hay evidencia de uso en producción.
- Los resultados de GIFT-Eval no están aún en el leaderboard oficial ("submission pending"); las cifras proceden de la ejecución del autor con el código del leaderboard.
- Todos los series de una llamada se leen conjuntamente, por lo que deben terminar en el mismo instante; hay que segmentar o alinear los datos antes de invocar el modelo.
- No se documenta la precisión numérica de los pesos ni el comportamiento con cuantización; no hay comparativa de calidad con cuantizaciones de terceros.
- La licencia Apache-2.0 permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se declaran restricciones adicionales en la información disponible.
- No constan los datos de entrenamiento ni la ventana de corte; aunque la model card afirma excluir las ventanas de test de GIFT-Eval, no se detalla cómo se garantizó para corpus relacionados.
- La especificación del formato de salida (deciles por paso) implica que no hay un mecanismo documentado para cambiar el nivel de confianza de los intervalos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenguanqiao55/Effyic-Bora-1.0
- Pesos TydFlow-1.0 en Hugging Face: https://huggingface.co/chenguanqiao55/TydFlow-1.0
- Repositorio GitHub: https://github.com/GuanqiaoChen/TydFlow
- Release v1.0: https://github.com/GuanqiaoChen/TydFlow/releases/tag/v1.0
- Licencia en GitHub: https://github.com/GuanqiaoChen/TydFlow/blob/main/LICENSE
- Métricas por configuración (directorio reference): https://github.com/GuanqiaoChen/TydFlow/tree/main/reference
- Leaderboard GIFT-Eval (Space): https://huggingface.co/spaces/Salesforce/GIFT-Eval
