# bshepp/umwelt-trek-dawn_hue_C0.03

## Resumen

`umwelt-trek` línea `dawn_hue_C0.03` es un modelo de regresión logística entrenado con scikit-learn que forma parte del proyecto de investigación en sensado personal Silicon Dreaming, desarrollado por el usuario bshepp. El modelo puntúa cada minuto de un día local con una probabilidad calibrada de que ese minuto pertenezca al amanecer (definido a partir de un sensor de luz), combinando 384 características estandarizadas derivadas de los sensores de un portátil: espectros de micrófono, recuentos y conjuntos con hash de Bluetooth y WiFi, barridos de radio, calidad de GPS, una caja IMU y una placa de luz.

Es relevante no por su rendimiento aislado, sino por el enfoque metodológico: evaluación leave-one-local-day-out sobre 13 días retenidos (13 094 minutos), calibración post-hoc con temperature scaling y publicación de las puntuaciones honestas, incluida la advertencia explícita de que el modelo no supera al predictor constante en log-loss calibrado. Con una AUC de 0,820 y 590 positivos, funciona mejor como ranker que como estimador de probabilidad absoluta.

Los datos de entrenamiento son privados y no se publican; el paquete de pesos solo es utilizable junto con el extractor de características del proyecto, que se distribuye por separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión logística (scikit-learn) sobre 384 características estandarizadas |
| Parámetros totales | 384 coeficientes + 1 intercepto (+ mapa de calibración con temperatura T ≈ 2,0); número exacto no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de vector de 384 dimensiones por minuto, sin ventana secuencial) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `model.json` y `calib.json` (parámetros en JSON, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal binario (regresión logística con penalización L2, `C = 0.03`) entrenado sobre 384 columnas estandarizadas (`mu` y `sd` se aplican antes del producto con los coeficientes). Las características provienen de sensores del propio portátil: espectros de micrófono, recuentos y estadísticas de señal de Bluetooth y WiFi (nunca identificadores, solo conteos y hashes con sal), barridos de radio, calidad de GPS, medidas de una caja IMU y una placa de luz. Se excluyeron los prefijos `sys_`, `usb_`, `light_` y `opt_`, y se descartaron los indicadores de presencia (presence dropout 0,0).

El etiquetado se construye a partir de un sensor de luz: el amanecer se define como el primer minuto del día local en el que la mediana de cinco minutos cruza 10 lux, con una tolerancia de ±30 minutos. El entrenamiento y la evaluación usan validación leave-one-local-day-out (13 días retenidos, 13 094 minutos puntuados, 590 positivos y 10 episodios). La calibración se ajusta post-hoc con temperature scaling (`T` ≈ 2,0) mediante leave-one-day-out sobre las creencias retenidas. La inferencia es una única operación `p = sigmoid(((x - mu) / sd) @ coef.T + intercept)` seguida del mapa de calibración, donde una entrada ausente cuenta como 0 tras el escalado.

## Capacidades

- Puntuación por minuto de la probabilidad de estar en el amanecer local (detección de eventos).
- Fusión de sensores heterogéneos: audio espectral, radio (Bluetooth/WiFi), GPS, IMU y luz en un único vector de 384 características.
- Ranking de minutos por orden de probabilidad (el modelo funciona como ranker).
- Manejo robusto de grupos de sensores ausentes (se rellenan con 0 tras el escalado, sin descartar el minuto).
- Salida calibrada mediante temperature scaling con tabla de fiabilidad publicada.
- No dispone de capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Detección de la hora local de amanecer en estudios de ritmos circadianos: el modelo puntúa cada minuto con una probabilidad calibrada y permite estimar el inicio de la luz natural sin depender exclusivamente de un sensor de luz en todos los días.
- Segmentación de jornadas a partir de datos de sensado pasivo: útil para etiquetar automáticamente minutos como "amanecer" o "no amanecer" en tablas recolectadas por un portátil con múltiples sensores.
- Validación metodológica de pipelines de fusión de sensores: sirve como línea base lineal interpretable frente a modelos más complejos (redes neuronales, árboles) sobre las mismas características.
- Análisis de cobertura y calidad de datos de sensores: el modelo permite cuantificar cómo afectan los huecos de sensores (por ejemplo, barridos de radio incompletos) al rendimiento, gracias a su política de relleno con ceros.
- Reproducción de la evaluación leave-one-day-out: al ser un modelo lineal con parámetros en JSON, se puede replicar exactamente el cálculo de AUC, Brier y log-loss sobre nuevos días retenidos.
- Estudio de calibración de probabilidades en eventos raros (positivos = 590 de 13 094, ~4,5 %): los datos de calibración publicados sirven de ejemplo de cómo se comporta el log-loss frente a un predictor constante.
- Integración en un pipeline de investigación reproducible: el comando `python -m umwelt_trek.predict` acepta tabla de minutos, `model.json` y `calib.json` y produce las probabilidades, lo que facilita la ejecución por lotes desde scripts o cuadernos.

## Benchmarks y rendimiento

| Métrica | Valor | Referencia (predictor constante) |
|---|---|---|
| AUC (held-out) | 0,820 | No disponible |
| Log-loss (held-out) | 0,334 | 0,184 |
| Brier (held-out) | 0,0712 | 0,0430 |
| Log-loss calibrado (held-out) | 0,309 → 0,248 | 0,184 |
| Positivos | 590 | — |
| Episodios | 10 | — |
| Minutos puntuados | 13 094 | — |
| Días retenidos | 13 | — |

La model card advierte explícitamente: "Ranker: does not beat the constant predictor; use the ranking, not the number". Es decir, el modelo ordena bien los minutos (AUC 0,820) pero sus probabilidades calibradas no superan al predictor constante en log-loss.

## Requisitos de hardware

- Inferencia en CPU: el modelo es una regresión logística sobre 384 características; se ejecuta en cualquier CPU sin GPU.
- Memoria: los parámetros caben en unos pocos kilobytes (384 coeficientes + intercepto + parámetros de calibración en JSON).
- GPU: no requiere GPU; no se han publicado recomendaciones de GPU.
- Despliegue: la librería es scikit-learn; el proyecto distribuye el comando `python -m umwelt_trek.predict` para ejecutar la inferencia por lotes sobre una tabla de minutos.
- Latencia y throughput: no disponibles en la información proporcionada (dependen del coste del extractor de características, no del modelo lineal).
- El modelo solo es utilizable con el extractor de características del proyecto `umwelt-trek`, no de forma autónoma.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (regresión logística sobre características de sensores de portátil para detección de eventos) en la información disponible.

## Limitaciones y advertencias

- Entrenado sobre un único portátil, un único conjunto de sensores y los días de una sola persona; no es un detector general para otro hardware.
- El log-loss calibrado (0,248) no supera al predictor constante (0,184); las probabilidades absolutas no deben interpretarse como fiables. Utilizar la salida como ranking.
- Solo puede evaluarse en días con sensor de luz disponible: 13 de 36 días locales, 13 094 de 45 770 minutos, 10 amaneceres.
- El etiquetado de amanecer depende de un sensor de luz (TSL2591, AS7341, LTR390) y de una definición concreta (cruce de 10 lux en mediana de 5 minutos, ±30 minutos).
- Los datos de entrenamiento, la tabla por minuto y las creencias son privados y no se publican.
- El paquete de pesos solo es utilizable con el extractor de características del proyecto, que se distribuye por separado.
- Entradas ausentes se rellenan con 0 tras el escalado; huecos en barridos de radio pueden introducir sesgo.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el entrenamiento y los datos subyacentes no se publican, lo que limita la reproducibilidad completa.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni agentes, ni capacidades multilingües.
- Sesgos: al estar entrenado sobre los días de una persona concreta y sus sensores, puede heredar sesgos específicos de ese entorno (ubicación, hábitos, equipamiento).

## Enlaces

- Hugging Face: https://huggingface.co/bshepp/umwelt-trek-dawn_hue_C0.03
- Repositorio umwelt-trek: https://github.com/bshepp/umwelt-trek
- Documentación CODE.md: https://github.com/bshepp/umwelt-trek/blob/main/CODE.md
- Artículo del blog umwelt-trek-models: https://huggingface.co/blog/bshepp/umwelt-trek-models
- Perfil del colaborador Twu31: https://huggingface.co/Twu31
