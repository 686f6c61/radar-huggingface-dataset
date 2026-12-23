# knoveleng/ICAD

## Resumen

ICAD (In-Context Anomaly Detector) es un modelo transformer de 2,7 millones de parámetros desarrollado por knoveleng (Quy-Anh Dang y Chris Ngo) para detección de anomalías en series temporales. Su propuesta central es tratar la detección de anomalías como una comparación en contexto: el modelo recibe una ventana de consulta junto con ventanas de referencia de datos normales de la misma serie y devuelve, para cada punto, la probabilidad de que sea anómalo.

La innovación clave es que se entrena una sola vez exclusivamente con series sintéticas, mediante un prior que modela tanto las anomalías como la forma en que los benchmarks las etiquetan. En inferencia no se ajusta nada al sistema objetivo: las ventanas de referencia provienen del prefijo libre de anomalías de la propia serie, lo que permite un funcionamiento zero-shot sin reentrenamiento por dominio.

El repositorio contiene los cuatro modelos cuya media constituye ICAD, la entrada principal del artículo "Normal Is Relative: Time-Series Anomaly Detection as In-Context Comparison" (arXiv:2612.20787). Es relevante porque demuestra que un modelo muy pequeño, entrenado solo con datos sintéticos, supera a métodos especializados en varios benchmarks estándar de detección de anomalías en series temporales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (patch 8, anchura 192, 6 capas, 6 cabezas) |
| Parametros totales | 2.687.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de consulta más ventanas de referencia; tamaños concretos no especificados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico para series temporales, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`ckpt.pt`) con configuración resuelta |

## Arquitectura y entrenamiento

ICAD es un transformer de 2.687.048 parámetros con tamaño de patch 8, anchura 192, 6 capas y 6 cabezas de atención. Opera sobre series temporales numéricas: recibe una ventana de consulta y ventanas de referencia de datos normales de la misma serie, y produce una probabilidad de anomalía por punto. El repositorio incluye cuatro ejecuciones de entrenamiento (`p9c`, `p9c_s1`, `p9c_s2`, `p12a`), cada una con su `ckpt.pt`, `run_config.json`, `final.json` y `log.jsonl`. La media de los cuatro modelos es ICAD; `p9c` corresponde a ICAD-1. El prior de `p9c` modela márgenes de etiqueta de 1 a 128 puntos y valores atípicos puntuales frecuentes; `p12a` añade actividad intermitente.

El entrenamiento es completamente sintético: las muestras se generan al vuelo desde el prior, sin usar datos reales. Cada modelo se entrenó durante 64.000 pasos con batch 256, lo que supone entre 0,33 y 0,37 GPU-horas en una única RTX 4090. No se menciona RLHF ni DPO. La innovación técnica destacable es el planteamiento de comparación en contexto (in-context comparison): el detector no se ajusta al sistema objetivo en tiempo de prueba, sino que compara la consulta contra el prefijo libre de anomalías de la propia serie. El artículo añade además dos reglas de inferencia join-aware (ICAD-J) que se aplican a posteriori.

## Capacidades

- Detección de anomalías en series temporales univariantes y multivariantes (canal a canal).
- Aprendizaje en contexto zero-shot: no requiere ajuste ni reentrenamiento sobre la serie objetivo.
- Salida por punto: probabilidad de que cada punto sea anómalo.
- Funcionamiento con múltiples resoluciones y calibración por canal en el pipeline de inferencia.
- Combinación de puntuaciones por canal para capturar estructura entre canales.
- Entrenamiento exclusivamente con datos sintéticos, lo que evita dependencia de datasets reales.
- No dispone de generación de texto, visión, audio, tool calling ni capacidades de agente.

## Casos de uso

- Monitorización de infraestructura: detectar picos o caídas anómalas en métricas de servidores (CPU, latencia, tráfico) usando como referencia un prefijo histórico limpio de la misma métrica, sin entrenar un modelo por servicio.
- Mantenimiento predictivo industrial: aplicar el detector a sensores de maquinaria (vibración, temperatura, presión) comparando la ventana actual contra el comportamiento normal registrado al inicio de la operación.
- Detección de fraude en transacciones: puntuar secuencias de importes o frecuencias de operación por usuario, usando el histórico normal como ventana de referencia.
- Monitorización de redes y ciberseguridad: identificar patrones de tráfico anómalos en series de flujos o intentos de acceso comparando contra el prefijo de comportamiento habitual.
- Control de calidad en fabricación: detectar desviaciones en curvas de sensores de línea de producción con un modelo único compartido entre líneas, gracias a que no requiere ajuste por dominio.
- Evaluación rápida de nuevos dominios: al ser zero-shot y pesar 2,7 M de parámetros, permite desplegar un detector base en series nuevas antes de decidir si conviene un método específico.
- Investigación en benchmarks de TSAD: reproducir los resultados del artículo sobre TSB-AD, mTSBench, TAB y PATH con los checkpoints publicados.

## Benchmarks y rendimiento

Media de VUS-PR por serie. Cada entrada usa una configuración congelada antes de la evaluación. ICAD-J aplica las dos reglas join-aware del artículo a posteriori.

| Modelo | TSB-AD-U (350) | TSB-AD-M (180) | mTSBench (344) | TAB-U (184) | TAB-M (47) |
|---|---|---|---|---|---|
| ICAD-1 | 0,694 | 0,582 | 0,490 | 0,707 | 0,377 |
| ICAD | 0,718 | 0,598 | 0,508 | 0,718 | 0,361 |
| ICAD-J (post-hoc) | 0,722 | 0,602 | 0,522 | 0,719 | 0,506 |
| Mejor otra entrada de la tabla principal | 0,678 (CHARM) | 0,539 (CHARM) | 0,423 (AxonAD) | 0,571 (Syntropic) | 0,526 (AxonAD) |

En PATH (track PA, `knoveleng/path-tsad`), un dataset no usado durante el desarrollo, las reglas join-aware elevan la media de VUS-PR de 0,463 (ICAD) a 0,632 (ICAD-J). Los intervalos, tests pareados y todos los baselines están en el artículo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,7 M de parámetros el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el entrenamiento se realizó en una RTX 4090 (0,33–0,37 GPU-horas por modelo); para inferencia basta una GPU consumer o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna; el tamaño de pesos es de unos pocos MB.
- Opciones de despliegue: el repositorio proporciona el código de inferencia en github.com/knoveleng/icad (CLI `python -m tsad.cli run`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VUS-PR TSB-AD-U | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ICAD | 2,7 M | no disponible | 0,718 | MIT | Hugging Face + código |
| CHARM | no disponible | no disponible | 0,678 | no disponible | baseline del artículo |
| AxonAD | no disponible | no disponible | no disponible (0,423 en mTSBench) | no disponible | baseline del artículo |
| Syntropic | no disponible | no disponible | 0,571 | no disponible | baseline del artículo |

Los parámetros y licencias de los baselines no se detallan en la información disponible; las cifras provienen de la tabla de resultados del artículo.

## Limitaciones y advertencias

- ICAD asume que el prefijo libre de anomalías y los datos posteriores forman una grabación continua. Cuando el prefijo es una grabación separada y la prueba es corta (TAB-M, PATH), las ventanas que cruzan la unión generan falsas alarmas; las dos reglas de ICAD-J mitigan este problema.
- El modelo puntúa un canal cada vez; la estructura entre canales solo entra a través de cómo se combinan las puntuaciones por canal.
- Entrenado solo con datos sintéticos: el rendimiento depende de que el prior sintético cubra el tipo de anomalía y de etiquetado del dominio objetivo.
- No se han publicado datos sobre sesgos, riesgo de alucinación (no aplica a generación de texto) ni cuantizaciones disponibles.
- Licencia MIT, permisiva para uso comercial, sin restricciones declaradas adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/knoveleng/ICAD
- Modelo destilado ICAD-D: https://huggingface.co/knoveleng/ICAD-D
- Artículo: https://arxiv.org/abs/2612.20787
- Código: https://github.com/knoveleng/icad
- Dataset PATH: https://huggingface.co/datasets/knoveleng/path-tsad
- Dataset CARE-to-Compare: https://huggingface.co/datasets/knoveleng/care-to-compare-tsad
- Dataset MetroPT: https://huggingface.co/datasets/knoveleng/metropt-tsad
- Dataset HAI: https://huggingface.co/datasets/knoveleng/hai-tsad
- Dataset TEP: https://huggingface.co/datasets/knoveleng/tep-tsad
