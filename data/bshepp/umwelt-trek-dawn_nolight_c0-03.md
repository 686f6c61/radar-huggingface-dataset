# bshepp/umwelt-trek-dawn_nolight_C0.03

## Resumen

`umwelt-trek-dawn_nolight_C0.03` es una línea de clasificación por minuto del proyecto `umwelt-trek` de Silicon Dreaming: un modelo de regresión logística con balanceo de clases que estima la probabilidad de que un minuto concreto corresponda al amanecer (onset dawn) a partir de sensores de un portátil (espectros de micrófono, conteos y conjuntos de hash de Bluetooth y WiFi, barridos de radio, calidad de GPS, caja IMU y placa de luz). No es un modelo de lenguaje: es un clasificador tabular entrenado con `scikit-learn` sobre 357 columnas estandarizadas.

El modelo se publica como paquete de semilla exacto del zoo del proyecto: los datos de entrenamiento son privados y no se publican, y el paquete solo es utilizable junto con el extractor de características del proyecto, que se libera cuando se sanean los datos. La evaluación es *leave-one-local-day-out* sobre 13 días retenidos (13 094 minutos puntuados, 590 positivos y 10 episodios de amanecer).

Su interés es metodológico más que de rendimiento bruto: documenta de forma explícita cobertura, calibración y limitaciones de etiquetado (el amanecer se define con un sensor de luz físico construido por el autor), y publica puntuaciones honestas en lugar de un detector generalizable para otro hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión logística (`sklearn`, `LogisticRegression`) sobre 357 columnas estandarizadas |
| Parámetros totales | 357 coeficientes más intercept (no se especifica el formato numérico de los pesos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: inferencia tabular por minuto, sin ventana de contexto secuencial |
| Tipos de cuantización | No disponible (no es un modelo de pesos en el sentido de LLM) |
| Idiomas soportados | No disponibles (no hay salida lingüística; etiquetas binarias) |
| Licencia | cc-by-4.0 |
| Formato de pesos | `model.json` (coeficientes, media `mu` y desviación `sd` por columna) más `calib.json` (temperatura) |

Otros datos técnicos de la línea:

- Generación: `2026-11-06T0808Z`.
- Entradas: 357 columnas estandarizadas (`names` en `model.json`).
- Prefijos excluidos: `sys_`, `usb_`, `hue_`, `light_`, `opt_`; grupos descartados: ninguno.
- Banderas de presencia: descartadas; `presence dropout` 0.0; hiperparámetro `C` = 0.03.
- Minutos puntuados: 13 094; días retenidos: 13.
- Calibración posterior: escalado de temperatura `T` = 2.2440369086039267, ajustado *leave-one-day-out* sobre las creencias retenidas.
- Formula de uso: `p = sigmoid(((x - mu) / sd) @ coef.T + intercept)` seguida del mapa de calibración; una entrada ausente cuenta como 0 tras el escalado.

## Arquitectura y entrenamiento

El modelo es una regresión logística con balanceo de clases sobre 357 columnas obtenidas de sensores del propio portátil del autor. Las modalidades de entrada son heterogéneas: micrófonos representados como espectros, Bluetooth y WiFi como conteos, estadísticas de señal y conjuntos con hash salado, barridos de radio, calidad de GPS, una caja IMU y una placa de luz. Los canales de luz (`light_`, `hue_`, `opt_`) y los del sistema (`sys_`, `usb_`) se excluyen del vector de entrada, de modo que la etiqueta de amanecer no se filtra por los propios sensores de luz usados para etiquetar.

El entrenamiento se valida con *leave-one-local-day-out*: se deja fuera un día local completo por pliegue para evitar fuga temporal entre minutos adyacentes. La regularización se fija con `C` = 0.03 y se descartan las banderas de presencia sin *dropout* de presencia. Tras el entrenamiento se aplica un escalado de temperatura ajustado también *leave-one-day-out* sobre las creencias retenidas, con `T` = 2.244. La etiqueta de amanecer se deriva de un sensor de luz físico: el primer minuto del día local cuyo mediano de cinco minutos cruza 10 lux, con una tolerancia de más o menos 30 minutos.

## Capacidades

- Clasificación binaria por minuto: probabilidad calibrada de que el minuto pertenezca a la ventana de amanecer.
- Fusión de sensores heterogéneos: espectros de audio, conteos y hashes de radio, estadísticas de señal, GPS, IMU y luz como vector tabular.
- Operación con entradas ausentes: un sensor que falta se rellena con 0 tras el escalado, de modo que ningún día se descarta por falta de entradas.
- Puntuación reproducible: solo requiere `model.json`, `calib.json` y la tabla de minutos generada por el extractor del proyecto.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües ni modo de razonamiento extendido: no es un modelo de lenguaje.

## Casos de uso

- Investigación en informática ubicua: puntuar minutos de un portátil con sensores ambientales para estudiar patrones de inicio de luz natural; el modelo sirve como referencia metodológica con métricas de calibración publicadas.
- Reproducción de experimentos de *scene modelling*: usar el paquete semilla junto al extractor del repositorio para replicar la línea `dawn_nolight_C0.03` sobre el conjunto inventado que incluye el proyecto.
- Estudio de calibración probabilística: analizar el efecto del escalado de temperatura (`T` = 2.244) sobre un clasificador desbalanceado con 590 positivos de 13 094 minutos.
- Auditoría de cobertura y etiquetado: comparar los 13 días puntuados frente a los 36 días locales disponibles para ilustrar cómo la falta del sensor de etiquetado reduce el denominador evaluable.
- Docencia en aprendizaje automático aplicado a datos tabulares: ejemplo reproducible de `sklearn` con validación *leave-one-day-out* y umbral de decisión basado en ranking, no en probabilidad absoluta.
- Diseño de pipelines de privacidad por construcción: referencia para sistemas de sensado *receive-only* donde Bluetooth y WiFi solo entran como conteos, estadísticas de señal y hashes salados.
- No es adecuado como detector de amanecer en producción sobre otro hardware: el autor lo declara explícitamente como método y puntuación honesta, no como detector transferible.

## Benchmarks y rendimiento

Métricas sobre días retenidos (13 días, 13 094 minutos, 590 positivos, 10 episodios):

| Métrica | Valor | Predictor constante |
|---|---|---|
| AUC | 0.714 | No disponible |
| Log-loss | 0.472 | 0.184 |
| Brier | 0.0957 | 0.0430 |
| Log-loss tras calibración | 0.425 -> 0.330 | 0.184 |

Distribución de calibración por intervalo de probabilidad:

| Bin de p | n | Fracción de positivos |
|---|---|---|
| 0.0-0.1 | 6947 | 0.02 |
| 0.1-0.2 | 1760 | 0.03 |
| 0.2-0.3 | 1065 | 0.05 |
| 0.3-0.4 | 962 | 0.06 |
| 0.4-0.5 | 867 | 0.07 |
| 0.5-0.6 | 579 | 0.06 |
| 0.6-0.7 | 323 | 0.12 |
| 0.7-0.8 | 240 | 0.36 |
| 0.8-0.9 | 148 | 0.20 |
| 0.9-1.0 | 203 | 0.16 |

No se han publicado resultados de benchmarks de referencia (MMLU, HumanEval, GSM8K y similares) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en CPU: el modelo tiene 357 coeficientes; el cuello de botella es el extractor de características de sensores, no la regresión logística.
- VRAM: no aplica de forma significativa; el paquete `model.json` y `calib.json` ocupa kilobytes.
- GPU: no se requiere ninguna; no hay recomendación de A100, H100 ni RTX 4090 en la información disponible.
- Despliegue: ejecución con Python y `scikit-learn` mediante el comando del repositorio `python -m umwelt_trek.predict --table out/scene_minutes.csv --model model.json --calib calib.json --out p.csv`.
- Compatibilidad con `vLLM`, `llama.cpp`, `Ollama` o `TGI`: no aplica.
- Latencia y throughput: no disponibles de forma explícita; el coste dominante es la construcción de la tabla `scene_minutes.csv` a partir de los registros de sensores.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (líneas de *scene modelling* por minuto del proyecto `umwelt-trek`) ni particiones de otras generaciones del zoo con métricas publicadas junto a esta ficha. Como única referencia interna, el propio autor menciona que las líneas se publican con su genealogía y que el plan de evaluación incluye puntuar la línea congelada en días nuevos, separado de cualquier reentrenamiento.

## Limitaciones y advertencias

- El modelo se entrenó con un portátil, un conjunto de sensores y los días de una sola persona: no es un detector generalizable para otro hardware ni para otras personas.
- Los datos de entrenamiento, la tabla por minuto y las creencias son privados y no se publican.
- El paquete solo es utilizable con el extractor de características del proyecto; la inferencia directa sobre `model.json` sin ese extractor no es fiable.
- Como *ranker* no supera al predictor constante: el propio autor indica que debe usarse el ranking, no el número; el log-loss calibrado (0.330) empeora frente al constante (0.184).
- Problema de desbalance severo: 590 positivos frente a 13 094 minutos puntuados, con solo 10 episodios de amanecer; las métricas tienen varianza alta.
- Cobertura incompleta: 13 de 36 días locales puntuados; los 23 días restantes carecen del sensor de etiquetado (nodos de luz construidos durante el proyecto). Las grabaciones de luz de tres días puntuados empiezan después del primer amanecer y no aportan episodios.
- Huecos en la entrada: el barrido de radio presenta huecos; cuando falta un sensor se rellena con 0 tras el escalado, lo que puede introducir deriva.
- La etiqueta de amanecer tiene una tolerancia de más o menos 30 minutos y depende de un mediano de cinco minutos que cruza 10 lux, por lo que el ruido de etiquetado es estructural.
- Licencia `cc-by-4.0`: permite uso comercial con atribución, pero el modelo no está pensado para producción; no hay avisos de sesgos externos en la documentación disponible.
- Alcance: no es un modelo de lenguaje, no soporta idiomas, ni tool calling, ni agentes; cualquier evaluación con métricas de LLM carece de sentido.
- La sección de cobertura, el recuento de eventos y el plan de evaluación en días nuevos provienen de comentarios de `@Twu31` en el blog del proyecto; esos comentarios no constituyen una validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/bshepp/umwelt-trek-dawn_nolight_C0.03
- Repositorio del proyecto (Apache-2.0): https://github.com/bshepp/umwelt-trek
- Descripción técnica del código: https://github.com/bshepp/umwelt-trek/blob/main/CODE.md
- Artículo del blog asociado: https://huggingface.co/blog/bshepp/umwelt-trek-models
- Perfil del comentarista citado en cobertura: https://huggingface.co/Twu31
