# AryanSudhirDev/Cognitive-Decline-Trajectory-V3

## Resumen

Mindspan V3 (ID `AryanSudhirDev/Cognitive-Decline-Trajectory-V3`) es un artefacto de investigación publicado por AryanSudhirDev que contiene dos modelos estadísticos pequeños, serializados en JSON, orientados a la predicción longitudinal de puntuaciones MMSE (Mini-Mental State Examination, escala 0-30) en adultos de 65 años o más. No es una red neuronal ni un modelo de lenguaje: el repositorio incluye los dos modelos ajustados, un cargador en Python (`mindspan.py`), un `config.json` con el contrato de entrada y los hashes SHA-256 de los artefactos, y un conjunto de resultados agregados.

El estudio V3 evaluó un procedimiento de selección de modelos sobre 694 adultos, pronosticando puntuaciones con un horizonte de uno a tres años y reportando aproximadamente un 27 % menos de error absoluto medio (MAE) frente a la línea base de "mantener la última puntuación". El autor declara explícitamente que la evidencia corresponde a evaluación de desarrollo sobre datos ya evaluados, que los modelos seleccionados predicen en gran medida una puntuación alta típica y que los resultados no establecen predicción individualizada de deterioro cognitivo, detección de Alzheimer ni utilidad clínica.

La relevancia actual del repositorio radica en su honestidad metodológica y en la documentación de un estudio posterior (Mindspan-Next) que compara modelos tabulares de base (TabICL v2) y modelos fundacionales multimodales con adaptadores DoRA + LoReFT (Qwen3-4B y Gemma-2-9B-it) bajo validación cruzada agrupada por sujeto. Los pesos de Mindspan-Next no están publicados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos estadísticos serializados en JSON (no es una red neuronal ni un transformer) |
| Parametros totales | No disponible (artefactos JSON de pequeño tamaño; el repositorio ocupa 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular con contrato definido en `config.json`) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Inglés (`en`) |
| Licencia | GPL-2.0-or-later |
| Formato de pesos | JSON (`v3_final_S7.json`, `v3_final_AMAX.json`) con cargador Python 3.10+ |

## Arquitectura y entrenamiento

El repositorio no contiene una arquitectura neuronal. Se trata de dos modelos estadísticos ajustados y serializados en JSON que implementan una regla de predicción de cambio lineal en MMSE (`linear-mmse-change`), diferenciados por la convención de puntuación de atención: `v3_final_S7.json` usa la convención de "serial sevens" y `v3_final_AMAX.json` usa atención = max(serial sevens, WORLD al revés). El contrato de entrada, las variantes de puntuación y las rutas y hashes SHA-256 de los artefactos originales se declaran en `config.json`, que el cargador exige para operar.

El procedimiento de selección de modelos se evaluó sobre 694 adultos de 65 años o más con horizonte de predicción de uno a tres años. La documentación indica que el proyecto compara modelos estadísticos transparentes y registra cada configuración probada. El estudio posterior Mindspan-Next emplea validación cruzada de 5 pliegues agrupada por sujeto, sin solapamiento de sujetos, sin fuga de las variables `dem`/`agedem` y excluyendo los 82 sujetos del conjunto de test sellado V1 PAQUID. En ese estudio se evaluaron TabICL v2, un Super-Ensemble (9B + 4B + TabICL v2 + HGBR-L1-FE + ExtraTrees-FE) y modelos fundacionales con DoRA + LoReFT sobre Qwen3-4B (4.02B parámetros) y Gemma-2-9B-it (9.24B parámetros). No se detallan en la información disponible el número de tokens de entrenamiento ni la composición completa de los datasets.

## Capacidades

- Predicción de cambio lineal en puntuaciones MMSE a partir de datos longitudinales tabulares.
- Regresión tabular sobre variables cognitivas y sociodemográficas según el contrato de entrada de `config.json`.
- Dos variantes de inferencia según la convención de puntuación de atención (serial sevens frente a max(serial sevens, WORLD inverso)).
- Verificación de integridad: el cargador `mindspan.py` comprueba configuración y hashes de modelo antes de cargar, y realiza descargas HTTPS explícitas usando solo la biblioteca estándar de Python.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.
- Los resultados agregados del estudio Mindspan-Next (PAQUID, VCAP y detección de declive en 65+) se incluyen como documentación y gráficos, no como pesos descargables.

## Casos de uso

- Investigación metodológica en ciencia cognitiva: usar los artefactos V3 como referencia reproducible para comparar procedimientos de selección de modelos en predicción longitudinal de MMSE, dado que el repositorio incluye hashes, manifiesto de publicación y resultados agregados.
- Reproducción de líneas base: emplear la regla de persistencia y las dos variantes V3 como líneas base cuantitativas (MAE ≈ 27 % inferior a persistencia en el estudio V3) en nuevos experimentos con cohortes longitudinales.
- Auditoría de integridad de artefactos: integrar `mindspan.py` en pipelines de verificación que comprueben hashes SHA-256 y configuración antes de cargar modelos JSON en entornos de investigación.
- Evaluación de sesgo por convención de puntuación: comparar `v3_final_S7.json` y `v3_final_AMAX.json` para cuantificar cómo cambian las predicciones según la convención de atención aplicada, un aspecto relevante en estudios de reproducibilidad.
- Docencia y formación en validación estadística: utilizar el repositorio como caso práctico de validación cruzada agrupada por sujeto, control de fuga de datos y reporte honesto de limitaciones (el autor documenta explícitamente que V3 falla en cohortes con declive real: MAE 3.407 y AUROC 0.449 en PAQUID).
- Punto de partida para estudios de modelos tabulares de base: los resultados agregados de Mindspan-Next (TabICL v2 con MAE 1.638 en PAQUID, reducción del 51.9 % frente a V3) sirven como referencia para diseñar comparativas con modelos fundacionales tabulares.
- No se recomienda su uso en atención clínica, cribado poblacional ni toma de decisiones sanitarias: el propio autor indica que los resultados no establecen utilidad clínica ni detección de Alzheimer.

## Benchmarks y rendimiento

Resultados agregados publicados en la model card (estudio V3 y seguimiento Mindspan-Next):

| Estudio / cohorte | Modelo | MAE | RMSE | AUROC | Notas |
|---|---|---|---|---|---|
| V3, 694 adultos 65+ | Mindspan V3 | ~27 % menor que persistencia | No disponible | No disponible | Bajo ambas convenciones de atención |
| PAQUID (n=1.269 episodios / 325 sujetos) | Mindspan V3 | 3.407 | No disponible | 0.449 | Regla casi constante "predecir 29" |
| PAQUID | Persistencia | 1.819 | No disponible | No disponible | Línea base |
| PAQUID | TabICL v2 | 1.638 | 2.628 | 0.690 | −51.9 % vs V3, −10.0 % vs persistencia; r_level = 0.837 |
| PAQUID | Super-Ensemble (9B + 4B + TabICL v2 + HGBR-L1-FE + ExtraTrees-FE) | 1.652 | No disponible | 0.698 | Mejor AUROC; IC bootstrap pareado vs persistencia [−0.221, −0.112] |
| PAQUID | Mindspan-9B v2 (DoRA+LoReFT, pliegue 0, n=240) | 1.745 | No disponible | 0.643 | Cobertura de intervalo del 80 %: 78.3 % |
| PAQUID (5 pliegues, Fusion v2) | Mindspan-9B v2 | 1.723 | No disponible | No disponible | No supera a TabICL v2 (1.638); empata con Qwen3-4B (1.719) |
| VCAP (5 dominios, reducción MAE vs persistencia) | TabICL v2 | −13.3 % a −18.2 % | No disponible | No disponible | `ss_Recall` 1.746 vs 2.135; `trails_B` 2.292 vs 2.727; `ss_LogMem` 1.828 vs 2.154; `ss_Voc` 1.320 vs 1.531; `ss_DigSym` 1.384 vs 1.597 |
| VCAP | Mindspan-9B Fusion v2 (9.24B) | `ss_DigSym` 1.442; `ss_LogMem` 1.861; `ss_Recall` 1.805; `ss_Voc` 1.367; `trails_B` 2.362 | No disponible | No disponible | Supera a Ridge y LightGBM-L1 en los 5 dominios; supera a Qwen3-4B en 3 de 5 |
| VCAP 65+ (n=695) | Super-Ensemble | No disponible | 1.683 (S7) vs 1.700 V3; 1.242 (AMAX) vs 1.300 V3 | No disponible | Mejora RMSE y AUROC de ranking de declive |
| VCAP 65+ MAE crudo | Mindspan V3 | 1.158 (S7); 0.853 (AMAX) | No disponible | No disponible | Ligeramente inferior a los nuevos modelos (1.177-1.216 S7; 0.861-0.870 AMAX) |

## Requisitos de hardware

- VRAM: no aplica; los artefactos son modelos estadísticos JSON de tamaño despreciable (el repositorio completo ocupa 0.0 GB).
- GPU recomendadas: ninguna; la inferencia se ejecuta en CPU.
- Cabe en cualquier equipo: el cargador `mindspan.py` requiere Python 3.10+ y solo la biblioteca estándar.
- Opciones de despliegue: ejecución directa con `mindspan.py`; no hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza de los artefactos, la inferencia es de coste computacional mínimo.
- Los modelos Mindspan-Next (TabICL v2, Qwen3-4B con DoRA+LoReFT, Gemma-2-9B-it) sí requerirían GPU, pero sus pesos no están publicados en este repositorio y sus requisitos no se detallan en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento PAQUID (MAE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mindspan V3 | Modelos estadísticos JSON | No disponible (muy pequeño) | No aplica | 3.407 | GPL-2.0-or-later | Publicado en Hugging Face |
| TabICL v2 | Modelo tabular de base | No disponible | No disponible | 1.638 | No disponible | Evaluado en Mindspan-Next; pesos no publicados en este repositorio |
| Qwen3-4B + DoRA/LoReFT | Modelo fundacional multimodal adaptado | 4.02B | No disponible | 1.719 (Fusion v2, 5 pliegues) | No disponible | Pesos no publicados en este repositorio |
| Gemma-2-9B-it + DoRA/LoReFT | Modelo fundacional multimodal adaptado | 9.24B | No disponible | No disponible | Sujeta a revisión de términos de Gemma | Pesos retenidos localmente |
| Persistencia (última puntuación) | Línea base | No aplica | No aplica | 1.819 | No aplica | Implementación trivial |

## Limitaciones y advertencias

- Evidencia de desarrollo: los resultados provienen de evaluación sobre datos previamente evaluados; no constituyen validación clínica ni predicción individualizada de deterioro cognitivo.
- Sesgo hacia puntuaciones altas: los modelos V3 seleccionados predicen en gran medida una puntuación alta típica (regla casi constante "predecir 29"), lo que provoca un fallo severo en cohortes con declive real (MAE 3.407, AUROC 0.449 en PAQUID).
- No es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento, tool calling ni capacidades de agente.
- Idioma: solo inglés; la documentación y las variables están orientadas a cohortes en inglés.
- Licencia GPL-2.0-or-later: impone obligaciones de copyleft en obras derivadas; conviene revisar su compatibilidad antes de integrar el código o los artefactos en productos propietarios.
- Los pesos de Mindspan-Next están retenidos localmente a la espera de la redistribución de la cohorte PAQUID y de la revisión de los términos de Gemma; no son descargables.
- Los resultados de Mindspan-Next muestran que, en MAE crudo sobre VCAP 65+ con efecto techo, la regla simple de V3 sigue siendo ligeramente inferior en error a los modelos nuevos, lo que limita las conclusiones sobre mejora general.
- No se han documentado análisis de sesgo por subgrupos demográficos, calibración de intervalos más allá de la cobertura del 80 % (78.3 % en un pliegue) ni evaluación externa en cohortes independientes.
- Uso clínico desaconsejado: el autor declara explícitamente que los resultados no establecen detección de Alzheimer ni utilidad clínica.

## Enlaces

- Hugging Face: https://huggingface.co/AryanSudhirDev/Cognitive-Decline-Trajectory-V3
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
