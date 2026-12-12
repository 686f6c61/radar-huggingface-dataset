# bshepp/umwelt-trek-dawn_hue_C0.03

## Resumen

`bshepp/umwelt-trek-dawn_hue_C0.03` es un clasificador binario de regresión logística publicado por el investigador bshepp dentro del proyecto Silicon Dreaming / umwelt-trek. No es un modelo de lenguaje: es un modelo de escena ("scene model") que estima, minuto a minuto, la probabilidad de que se haya producido el amanecer a partir de los sensores integrados de un portátil (micrófonos convertidos en espectros, recuentos de Bluetooth y WiFi, barridos de radio, calidad de GPS, una caja IMU y una placa de luz). El modelo se entrenó con datos privados de un único portátil y una única persona, y se evalúa con validación leave-one-local-day-out.

La relevancia del artefacto es metodológica más que de rendimiento: publica la semilla exacta del "project zoo" junto con sus puntuaciones honestas en días no vistos, incluida una calibración post-hoc y una tabla de fiabilidad por bins de probabilidad. El autor advierte explícitamente de que la línea no supera al predictor constante en log-loss calibrado y de que debe usarse como ranking, no como probabilidad. El paquete solo es utilizable con el extractor de características del proyecto, que se publica por separado.

Se trata de un modelo de 384 columnas de entrada estandarizadas sobre el que se aplica una sigmoide con coeficientes e intercepto, seguida de un escalado de temperatura. No hay arquitectura neuronal, ni contexto, ni generación de texto: cualquier uso requiere reproducir el pipeline de sensores del repositorio umwelt-trek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística (clasificador lineal binario) con calibración post-hoc por escalado de temperatura |
| Parametros totales | 384 coeficientes + intercepto (385 parametros entrenables); no disponible el recuento exacto en el fichero |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 384 columnas, una fila por minuto) |
| Tipos de cuantizacion | no disponible (no se documentan; el formato es JSON con coeficientes en coma flotante) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `model.json` (coeficientes, nombres de columnas, media y desviación) y `calib.json` (parámetro T); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una regresión logística sobre 384 columnas estandarizadas. La inferencia se define en la model card como `p = sigmoid(((x - mu) / sd) @ coef.T + intercept)` seguida de un mapa de calibración; una entrada ausente cuenta como 0 tras el escalado. Se excluyeron los prefijos `sys_`, `usb_`, `light_` y `opt_`, se descartaron las banderas de presencia y se fijó el hiperparámetro de regularización C en 0.03. La calibración usa escalado de temperatura con T = 2.0, ajustado leave-one-day-out sobre las creencias del conjunto de retención.

Los datos de entrenamiento son privados y no se publican. La evaluación cubre 13.094 minutos puntuados sobre 13 días locales retenidos (de 36 días en la tabla, entre el 24 de septiembre de 2026 y el 5 de noviembre de 2026), con 590 positivos y 10 episodios de amanecer. La etiqueta de amanecer se construye a partir de un sensor de luz: el primer minuto del día local cuya mediana de cinco minutos cruza los 10 lux, con una tolerancia de ±30 minutos. Solo los días con sensor de luz adjunto pueden puntuarse, y solo aquellos cuyo registro de luz cubre el inicio contribuyen un amanecer. El sensing es de solo recepción: Bluetooth y WiFi entran como recuentos, estadísticas de señal y hashes con sal, nunca como identificadores; no se almacenan audio ni imágenes, solo espectros y resúmenes de color.

## Capacidades

- Clasificación binaria por minuto de la ocurrencia del amanecer a partir de señales de sensores de un portátil.
- Fusión de sensores heterogéneos: espectros de micrófono, recuentos y conjuntos hasheados de Bluetooth y WiFi, barridos de radio, calidad de GPS, caja IMU y placa de luz.
- Manejo de entradas ausentes: un minuto con un sensor caído se puntúa igualmente con ese grupo en blanco (valor 0 tras el escalado).
- Puntuación con calibración de temperatura ajustada fuera de muestra por día.
- Salida de ranking: las probabilidades ordenan los minutos razonablemente, aunque el valor absoluto no es fiable.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación metodológica sobre evaluación honesta: sirve como ejemplo reproducible de cómo reportar cobertura, calibración y tablas de fiabilidad por bins en un modelo de sensores con datos privados; el repositorio incluye un conjunto de datos inventado para ejecutar el pipeline.
- Reproducción del pipeline de sensores: permite validar el extractor de características de umwelt-trek sobre registros propios, comparando las 384 columnas generadas con las esperadas por el modelo.
- Estudio de fusión de sensores de bajo coste: útil para analizar qué grupos de señales (radio, IMU, espectros) aportan información sobre eventos ambientales en un portátil convencional, sin hardware dedicado más allá de la placa de luz.
- Docencia sobre calibración y métricas: la comparación entre log-loss bruto (0.334), calibrado (0.248) y del predictor constante (0.184) es un caso práctico de por qué la calibración post-hoc no arregla un mal ranking.
- Referencia para diseño de etiquetado con hardware propio: el esquema de etiqueta de amanecer (cruce de 10 lux en mediana de cinco minutos, ±30 minutos) y la construcción de nodos de luz con TSL2591, AS7341 y LTR390 sirven de plantilla para experimentos similares.
- Auditoría de privacidad en sensing pasivo: el modelo documenta un esquema receive-only con hashes con sal y sin identificadores, útil como referencia para diseñar capturas de sensores que no almacenen datos personales.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia (predictor constante) |
|---|---|---|
| AUC | 0.820 | no disponible |
| Log-loss (bruto) | 0.334 | 0.184 |
| Log-loss (calibrado) | 0.248 | 0.184 |
| Brier | 0.0712 | 0.0430 |
| Positivos | 590 | no aplica |
| Episodios | 10 | no aplica |
| Minutos puntuados | 13.094 | no aplica |
| Días retenidos | 13 de 36 | no aplica |

Tabla de fiabilidad por bins de probabilidad (fracción de positivos observada):

| Bin de p | n | Fraccion positiva |
|---|---|---|
| 0.0-0.1 | 8627 | 0.01 |
| 0.1-0.2 | 1669 | 0.07 |
| 0.2-0.3 | 851 | 0.06 |
| 0.3-0.4 | 501 | 0.07 |
| 0.4-0.5 | 384 | 0.13 |
| 0.5-0.6 | 328 | 0.15 |
| 0.6-0.7 | 223 | 0.12 |
| 0.7-0.8 | 174 | 0.22 |
| 0.8-0.9 | 109 | 0.31 |
| 0.9-1.0 | 228 | 0.37 |

El autor indica que, como ranker, el modelo no supera al predictor constante; debe usarse el orden de las puntuaciones, no el valor numérico.

## Requisitos de hardware

- VRAM: no aplica; el modelo es una regresión logística de 385 parámetros que se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere acelerador.
- Cabe en cualquier equipo consumer: basta con ejecutar Python y la librería sklearn (o una implementación equivalente de la fórmula de la model card).
- Opciones de despliegue: script del repositorio umwelt-trek (`python -m umwelt_trek.predict --table out/scene_minutes.csv --model model.json --calib calib.json --out p.csv`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo (producto matricial de 384 dimensiones por fila) se espera un coste despreciable por minuto, pero no se publica ninguna medición.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de la misma categoría (clasificadores de escena sobre sensores de portátil con etiquetado de amanecer) con los que comparar parámetros, contexto, rendimiento o licencia. El propio autor enmarca el artefacto como una semilla del "project zoo" de Silicon Dreaming y no como un detector para hardware ajeno.

## Limitaciones y advertencias

- El modelo se entrenó con un único portátil, un único conjunto de sensores y los días de una sola persona; no es un detector generalizable a otro hardware.
- La calibración no arregla el ranking: el log-loss calibrado (0.248) sigue por encima del predictor constante (0.184); el autor recomienda usar la puntuación como orden, no como probabilidad.
- Solo se puntúan días con sensor de luz adjunto y cuyo registro cubra el inicio del amanecer; 23 de los 36 días de la tabla quedan fuera por falta de ese sensor.
- El barrido de radio presenta huecos en algunos días; los minutos con sensores ausentes se puntúan con el grupo en blanco, lo que puede degradar la estimación sin aviso.
- El paquete solo es utilizable con el extractor de características del proyecto, que no se incluye en la model card y debe obtenerse del repositorio.
- Los datos de entrenamiento, la tabla por minuto y las creencias son privados y no se publican, lo que impide una replicación completa de las puntuaciones.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el propio modelo no está pensado como componente de producción; no hay garantías de rendimiento fuera del contexto descrito.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de falsos positivos y negativos en la clasificación, especialmente en los bins intermedios de probabilidad, donde la fracción positiva observada se aleja del valor nominal.
- No hay validación independiente por terceros: el feedback de @Twu31 citado en la model card se refiere a cómo se reportan los resultados, no a una validación de los modelos o los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bshepp/umwelt-trek-dawn_hue_C0.03
- Repositorio umwelt-trek (MIT): https://github.com/bshepp/umwelt-trek
- Documentación del código: https://github.com/bshepp/umwelt-trek/blob/main/CODE.md
- Artículo del proyecto en el blog de Hugging Face: https://huggingface.co/blog/bshepp/umwelt-trek-models
- Discusión bajo el artículo (feedback de @Twu31): https://huggingface.co/Twu31
