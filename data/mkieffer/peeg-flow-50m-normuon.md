# mkieffer/pEEG-Flow-50M-NorMuon

## Resumen

pEEG-Flow-50M-NorMuon es un modelo fundacional de electroencefalografía (EEG) de forma de onda continua desarrollado por el usuario mkieffer. Con 51,1 millones de parámetros, una dimensión de modelo de 512 y 8 capas, está diseñado para extraer representaciones (embeddings) de señales EEG en bruto y servir como base para tareas clínicas y de neurociencia, como la detección de crisis epilépticas o la estadificación del sueño.

El modelo se entrenó durante 20.000 pasos con el optimizador NorMuon, combinando Flow Matching condicional de transporte óptimo (OT-CFM), alineación Flow→Flow REPA y una pérdida multi-escala log-espectral sobre el objetivo x0. El entrenamiento se realizó sobre ventanas EEG de 20 segundos procedentes de múltiples corpus, con solapamiento cero de sujetos respecto a los benchmarks de evaluación, lo que reduce el riesgo de fuga de datos en las métricas publicadas.

Su relevancia radica en que admite de forma nativa montajes EEG arbitrarios mediante coordenadas continuas de electrodos en 6D, algo poco habitual en modelos fundacionales de EEG, y en que se distribuye como checkpoint FP16 de 102,4 MB, lo que facilita su despliegue incluso en hardware modesto. Se posiciona explícitamente como el checkpoint más fuerte por debajo de 1.000 millones de parámetros para patrones de lesión ictal-interictal en UCI (HMS6) y localización de crisis por canal (Siena).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching condicional (OT-CFM) sobre encoder de forma de onda continua; d=512, L=8 capas |
| Parametros totales | 51,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 20 s de EEG; tokens espaciotemporales a 25 Hz |
| Tipos de cuantizacion | FP16 (matrices de pesos) con normas y sesgos en FP32; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de senal, no de texto) |
| Licencia | other (licencia personalizada, ver limitaciones) |
| Formato de pesos | PyTorch `.pt` (checkpoint FP16/FP32) |

## Arquitectura y entrenamiento

El modelo es un encoder de forma de onda continua de EEG con dimensión oculta de 512 y 8 capas, entrenado mediante Flow Matching condicional de transporte óptimo (OT-CFM). La formulación Flow→Flow REPA alinea las representaciones intermedias con un objetivo auxiliar, y la función de pérdida combina una componente multi-escala log-espectral con el objetivo x0, lo que orienta el aprendizaje hacia la estructura frecuencial de la señal EEG. La salida incluye un embedding agrupado por ventana (`pooled`, 512 dimensiones), embeddings por electrodo (`per_channel`, C×512) y tokens espaciotemporales a 25 Hz (`tokens`, C×T_25Hz×512).

El entrenamiento se realizó durante 20.000 pasos con el optimizador NorMuon sobre ventanas EEG de 20 segundos procedentes de múltiples corpus, garantizando solapamiento cero de sujetos con los benchmarks de evaluación. El preprocesado es fijo: muestreo a 200 Hz, filtro paso banda de 0,3–75 Hz, notch de red de 50/60 Hz, escalado dividiendo microvoltios por 100 y recorte a [-20, +20]. La innovación principal es el soporte nativo de montajes arbitrarios mediante coordenadas continuas de electrodos en 6D, que permite alimentar cualquier montaje 10-20, 10-10 o bipolar sin reentrenamiento.

## Capacidades

- Extracción de representaciones de EEG en bruto: embeddings por ventana, por electrodo y tokens espaciotemporales a 25 Hz.
- Detección de crisis epilépticas en adultos (Siena) y en población pediátrica (CHB-MIT).
- Clasificación de patrones de lesión ictal-interictal en UCI (HMS6): crisis, LPD, GPD, LRDA, GRDA y otros.
- Estadificación del sueño en 5 clases (HMC).
- Regresión de edad cerebral clínica y clasificación de sexo sobre TUEG.
- Clasificación de demencia en 3 clases (AD, FTD, control sano) sobre ADFTD.
- Soporte nativo de montajes EEG arbitrarios mediante coordenadas continuas de electrodos en 6D.
- No se documentan capacidades de tool calling, agentes, generación de texto ni multimodalidad audio/visión.

## Casos de uso

- Detección de crisis epilépticas en monitorización de UCI: el modelo extrae embeddings por ventana de 20 s que alimentan un clasificador lineal para distinguir crisis y patrones ictal-interictales (HMS6), con AUROC de 0,8968 en la sonda lineal congelada.
- Localización de crisis por canal: gracias a los embeddings por electrodo (`per_channel`), se puede identificar qué electrodos muestran actividad ictal, con BAcc por canal del 91,36% en Siena.
- Monitorización pediátrica: la detección de crisis en CHB-MIT (BAcc 98,20%, AUROC 0,99957) lo hace adecuado para cribado en unidades de epilepsia infantil.
- Estadificación automática del sueño: los embeddings agrupados por ventana alimentan un clasificador de 5 clases (HMC, BAcc 77,17%) para estudios de polisomnografía.
- Investigación en envejecimiento cerebral: la regresión de edad cerebral sobre TUEG (R² 0,6574, MAE 8,65 años) permite estudiar desviaciones de edad cerebral en cohortes clínicas.
- Cribado de demencia: la clasificación AD/FTD/control sobre ADFTD (BAcc 54,12%) sirve como señal auxiliar en estudios de deterioro cognitivo, siempre como apoyo y no como diagnóstico.
- Extracción de características para pipelines de investigación: al ser un modelo de `feature-extraction`, se integra como extractor congelado en flujos de aprendizaje supervisado con pocos datos etiquetados.

## Benchmarks y rendimiento

Resultados de sondas lineales congeladas con selección estricta en validación, según la model card:

| Benchmark | Tarea | Metrica | Resultado |
|---|---|---|---|
| HMS6 (ICU) | 6 clases de actividad cerebral lesiva | BAcc / KL / AUROC | 63,45% / 0,7480 / 0,8968 |
| Siena | Deteccion de crisis en adultos | BAcc / AUROC por canal | 91,36% / 0,9632 (agrupado 89,39% / 0,9611) |
| CHB-MIT | Deteccion de crisis pediatrica | BAcc / AUROC | 98,20% / 0,99957 |
| HMC | Estadificacion del sueno (5 clases) | BAcc | 77,17% |
| TUEG Brain Age | Regresion de edad clinica | R² / MAE | 0,6574 / 8,65 anos |
| TUEG Sex | Clasificacion de sexo | AUROC | 0,8320 |
| ADFTD | Demencia (3 clases) | BAcc | 54,12% |

No se han publicado resultados comparativos frente a otros modelos fundacionales de EEG en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint FP16 ocupa 102,4 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el ejemplo oficial usa autocast bfloat16 en CUDA. Funciona también en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo mediante `eegfm.eval.run.load_encoder`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de señal).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos fundacionales de EEG en la informacion proporcionada para establecer una comparativa rigurosa de parámetros, contexto, rendimiento y licencia. La model card solo indica que es el checkpoint más fuerte por debajo de 1.000 millones de parámetros para HMS6 y Siena según sus propias evaluaciones, sin citar alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pEEG-Flow-50M-NorMuon | 51,1 M | ventanas de 20 s | other | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un dispositivo médico: no debe usarse como única base para diagnóstico, triaje o decisiones clínicas.
- Licencia "other": es una licencia personalizada; es imprescindible revisar los términos antes de cualquier uso comercial.
- El preprocesado es obligatorio y fijo (200 Hz, 0,3–75 Hz, notch 50/60 Hz, µV/100, recorte a [-20, +20]); desviarse de él degrada las representaciones.
- Las métricas publicadas provienen de sondas lineales congeladas y selección estricta en validación; no reflejan necesariamente el rendimiento en datos de otras cohortes o centros.
- El rendimiento en demencia (ADFTD, BAcc 54,12%) es bajo y próximo al azar en un problema de 3 clases, por lo que no es fiable para cribado clínico.
- No se documentan sesgos demográficos ni de adquisición; al entrenarse con corpus clínicos, puede heredar sesgos de esos datasets.
- Riesgo de alucinación no aplicable en el sentido de generación de texto, pero sí de falsos positivos/negativos en clasificación; requiere validación externa.
- No se documentan idiomas ni capacidades de texto, tool calling o agentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mkieffer/pEEG-Flow-50M-NorMuon
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
