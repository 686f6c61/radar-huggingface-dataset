# AryanSudhirDev/Mindspan

## Resumen

Mindspan V3 es un modelo estadístico tabular de regresión, no una red neuronal ni un modelo de lenguaje, publicado por el autor AryanSudhirDev dentro del proyecto Cognitive Decline Trajectory. Su objetivo es predecir puntuaciones futuras del Mini-Mental State Examination (MMSE), una prueba de cribado cognitivo con rango 0-30, a partir de evaluaciones longitudinales previas de personas mayores de 65 años. El repositorio incluye dos modelos JSON ajustados, un cargador en Python de biblioteca estándar y los resultados agregados del estudio.

La relevancia del proyecto es metodológica: compara modelos estadísticos transparentes frente a una línea base de persistencia (arrastrar la última puntuación conocida) y documenta cada configuración probada. En validación cruzada de desarrollo sobre 694 adultos, el modelo reduce el error absoluto medio entre un 27,2 % y un 27,4 % respecto a la línea base de no cambio, con un horizonte de predicción de uno a tres años.

El autor advierte explícitamente de que se trata de una evaluación de desarrollo sobre datos ya evaluados, que los modelos seleccionados predicen en gran medida una puntuación alta típica y que los resultados no establecen predicción individualizada de deterioro cognitivo, detección de Alzheimer ni utilidad clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo estadístico tabular serializado en JSON; no es una red neuronal ni un transformer |
| Parametros totales | No disponible (no aplica; el repositorio ocupa 0,0 GB) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (entrada tabular estructurada, no secuencias de texto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | GPL-2.0-or-later |
| Formato de pesos | JSON (`v3_final_S7.json`, `v3_final_AMAX.json`) con cargador Python (`mindspan.py`) |

## Arquitectura y entrenamiento

Mindspan V3 no emplea una arquitectura de deep learning. Se compone de dos artefactos JSON ajustados que corresponden a dos convenciones de puntuación de la prueba de atención: `v3_final_S7.json` para la convención de sietes en serie y `v3_final_AMAX.json` para atención definida como el máximo entre sietes en serie y deletreo de WORLD al revés. El cargador `mindspan.py` (Python 3.10+, solo biblioteca estándar) verifica la configuración y los hashes SHA-256 de los artefactos antes de cargarlos, y ofrece descarga explícita por HTTPS.

El estudio V3 evaluó un procedimiento de selección de modelos sobre 694 adultos de 65 años o más, pronosticando puntuaciones con uno a tres años de antelación. El resultado principal es una reducción de aproximadamente el 27 % en error absoluto medio frente a la línea base de persistencia en ambas convenciones de puntuación evaluadas. El repositorio incluye además `aggregate_results_v3.json` con los resultados agregados originales, `release_manifest.json` con hashes y procedencia, y `example.json` con entradas inventadas sin datos de participantes.

La model card describe también un estudio posterior, Mindspan-Next, con código local separado, que evalúa baterías cognitivas multidominio, modelos fundacionales tabulares (TabICL v2) y modelos multimodales con DoRA + LoReFT (Qwen3-4B y Gemma-2-9B-it) bajo validación cruzada de 5 pliegues agrupada por sujeto. Los pesos de Mindspan-Next están retenidos localmente a la espera de revisión de redistribución de la cohorte PAQUID y de los términos de Gemma; el repositorio solo publica los resultados agregados y las gráficas en `mindspan_next/`.

## Capacidades

- Predicción de puntuaciones MMSE futuras (rango 0-30) a partir de evaluaciones longitudinales previas, con horizonte de uno a tres años.
- Regresión tabular sobre variables cognitivas y demográficas estructuradas.
- Soporte de dos convenciones de puntuación de atención (sietes en serie y máximo entre sietes en serie y WORLD inverso).
- Verificación de integridad de artefactos mediante hashes SHA-256 en el cargador.
- Inferencia con biblioteca estándar de Python, sin dependencias externas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación metodológica en ciencias cognitivas: usar Mindspan V3 como línea base transparente frente a la que comparar modelos más complejos (TabICL v2, DoRA + LoReFT) en estudios de trayectorias de deterioro cognitivo.
- Reproducción de resultados académicos: el repositorio incluye hashes, manifiesto de release y resultados agregados, lo que permite replicar el procedimiento de selección de modelos sobre 694 adultos de 65 años o más.
- Evaluación de convenciones de puntuación: comparar el efecto de las dos convenciones de atención (`S7` y `AMAX`) sobre el error de predicción en un mismo conjunto de datos.
- Docencia y formación en estadística aplicada: el modelo sirve como ejemplo didáctico de regresión tabular con selección de modelos y validación frente a una línea base de persistencia.
- Auditoría de líneas base en proyectos clínicos: cuantificar cuánto mejora un modelo candidato respecto a "predecir la última puntuación" o "predecir 29", como hace el estudio Mindspan-Next con MAE y AUROC.
- Prototipado de pipelines de datos longitudinales: el cargador `mindspan.py` con contrato de entrada en `config.json` sirve para validar esquemas de datos antes de entrenar modelos mayores.

## Benchmarks y rendimiento

| Estudio y conjunto | Modelo | MAE | Otras metricas |
|---|---|---|---|
| V3, validación cruzada de desarrollo (n=694, 65+) | Mindspan V3 | No disponible en cifras absolutas; −27,2 % a −27,4 % frente a persistencia | No disponible |
| PAQUID (n=1.269 episodios / 325 sujetos) | Mindspan V3 (regla "predecir 29") | 3,407 | AUROC 0,449 |
| PAQUID | Persistencia | 1,819 | No disponible |
| PAQUID | TabICL v2 | 1,638 (−51,9 % vs V3, −10,0 % vs persistencia) | RMSE 2,628; r_level 0,837; AUROC 0,690 |
| PAQUID | Super-Ensemble (9B + 4B + TabICL v2 + HGBR-L1-FE + ExtraTrees-FE) | 1,652 | AUROC 0,698 (mejor); IC bootstrap pareado 95 % [−0,221, −0,112] vs persistencia |
| PAQUID (pliegue 0 retenido, n=240) | Mindspan-9B v2 | 1,745 (vs v1 1,872; IC 95 % [−0,208, −0,045]) | AUROC 0,643 vs V3 0,384; cobertura de intervalo 80 %: 78,3 % |
| VCAP (n=3.331-3.646 episodios / 2.162 sujetos, 18-97 años) | TabICL v2 | Reducción de MAE del 13,3 %-18,2 % en los 5 tests | `ss_Recall` 1,746 vs 2,135; `trails_B` 2,292 vs 2,727; `ss_LogMem` 1,828 vs 2,154; `ss_Voc` 1,320 vs 1,531; `ss_DigSym` 1,384 vs 1,597 |
| VCAP | Mindspan-9B Fusion v2 (9,24B) | Supera a Ridge y LightGBM-L1 en los 5 dominios | `ss_DigSym` 1,442; `ss_LogMem` 1,861; `ss_Recall` 1,805; `ss_Voc` 1,367; `trails_B` 2,362 |
| VCAP 65+ (n=695) | Super-Ensemble | No disponible en MAE crudo para esta fila | RMSE 1,683 vs 1,700 (S7) y 1,242 vs 1,300 (AMAX) |
| VCAP 65+ | V3 (regla 29 / max(baseline, 29)) | 1,158 (S7); 0,853 (AMAX), ligeramente inferior a los nuevos modelos | No disponible |

## Requisitos de hardware

- VRAM: no aplica. Los artefactos son dos ficheros JSON de modelos estadísticos; el repositorio completo ocupa 0,0 GB.
- GPU: no se requiere GPU. La inferencia se ejecuta en CPU con Python 3.10+ y biblioteca estándar.
- GPU de consumo: irrelevante para este modelo; cualquier máquina capaz de ejecutar Python puede cargarlo.
- Despliegue: no procede vLLM, llama.cpp, Ollama ni TGI. El despliegue es mediante `mindspan.py`, que verifica hashes y expone inferencia y descarga HTTPS.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un modelo estadístico tabular, la latencia esperada es de milisegundos por petición, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento PAQUID (MAE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mindspan V3 | Estadístico tabular (JSON) | No aplica | No aplica | 3,407 (regla "predecir 29") | GPL-2.0-or-later | Público en Hugging Face |
| TabICL v2 | Modelo fundacional tabular | No disponible | No aplica | 1,638 | No disponible | Evaluado en Mindspan-Next |
| Mindspan-9B v2 | DoRA + LoReFT sobre Gemma-2-9B-it | 9,24B | No disponible | 1,745 (pliegue 0) / 1,723 (Fusion v2) | Sujeta a términos de Gemma | Pesos retenidos localmente |
| Qwen3-4B Fusion v2 | DoRA + LoReFT sobre Qwen3-4B | 4,02B | No disponible | 1,719 | No disponible | Evaluado en Mindspan-Next |
| Persistencia (línea base) | Regla trivial | No aplica | No aplica | 1,819 | No aplica | No aplica |

## Limitaciones y advertencias

- Los resultados de V3 son pruebas de desarrollo sobre datos previamente evaluados; no constituyen validación externa.
- Los modelos seleccionados predicen en gran medida una puntuación alta típica ("predecir 29"), lo que falla cuando los participantes realmente declinan (MAE 3,407 y AUROC 0,449 en PAQUID).
- Los resultados no establecen predicción individualizada de deterioro cognitivo, detección de Alzheimer ni utilidad clínica; la model card lo indica de forma explícita.
- En VCAP 65+, la regla simple de V3 mantiene un MAE crudo ligeramente inferior al de los modelos nuevos (1,158 frente a 1,177-1,216 en S7; 0,853 frente a 0,861-0,870 en AMAX).
- Mindspan-9B v2 no supera a TabICL v2 en MAE de PAQUID (1,723 frente a 1,638) y empata con Qwen3-4B (1,719, IC [−0,001, +0,009]).
- La licencia GPL-2.0-or-later impone obligaciones de copyleft para uso comercial y redistribución; conviene revisar la compatibilidad con el producto antes de integrarlo.
- Los pesos de Mindspan-Next no están publicados por restricciones de redistribución de la cohorte PAQUID y de revisión de los términos de Gemma.
- El modelo solo está etiquetado para inglés y su dominio de aplicación es exclusivamente tabular y longitudinal; no debe usarse como modelo de lenguaje.
- Sesgos conocidos: no disponibles en la información proporcionada; el propio autor señala que la muestra de VCAP 65+ es de voluntarios con puntuaciones cercanas al techo.

## Enlaces

- Hugging Face: https://huggingface.co/AryanSudhirDev/Mindspan
