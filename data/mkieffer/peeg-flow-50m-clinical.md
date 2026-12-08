# mkieffer/pEEG-Flow-50M-Clinical

## Resumen

pEEG-Flow-50M-Clinical es un modelo fundacional de electroencefalografía (EEG) desarrollado por el usuario mkieffer y publicado en Hugging Face. Se trata de un transformer de 51,1 millones de parámetros (dimensión de modelo d=512, 8 capas) entrenado con flow matching condicional de transporte óptimo (OT-CFM), alineación Flow→Flow REPA y una pérdida multi-escala log-espectral sobre ventanas de EEG clínico y de sueño de 20 segundos. Su propósito es extraer representaciones (embeddings) de señales EEG para alimentar tareas posteriores de clasificación y regresión en neurociencia clínica.

La característica más distintiva es su soporte nativo de montajes de cuero cabelludo arbitrarios: cualquier subconjunto u orden de canales estándar 10-20 o 10-10, referenciales o bipolares, se codifica mediante coordenadas continuas de electrodo en 6 dimensiones. Esto lo diferencia de modelos EEG que exigen un montaje fijo y lo hace utilizable sobre datos heterogéneos de distintos hospitales y dispositivos.

El modelo se distribuye como checkpoint PyTorch en FP16 (matrices de pesos) con normas y sesgos en FP32, con un tamaño de repositorio de 0,1 GB. Está pensado exclusivamente para investigación en aprendizaje de representaciones EEG y benchmarking en neurociencia clínica; el autor declara explícitamente que no es un dispositivo médico. No se han publicado resultados de benchmarks en la información disponible más allá de los incluidos en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (pEEG-Flow, d=512, L=8) con flow matching condicional de transporte óptimo |
| Parámetros totales | 51,1 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 20 s de EEG; tokens espaciotemporales a 25 Hz (T_25hz) |
| Tipos de cuantización | FP16 (pesos) con FP32 (normas y sesgos); no se documentan otras |
| Idiomas soportados | no disponible (modelo de señales, no de texto) |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | PyTorch checkpoint `.pt` (FP16/FP32 mixto) |

## Arquitectura y entrenamiento

El modelo es un transformer de 8 capas con dimensión oculta de 512, entrenado como modelo generativo de flow matching: aprende un campo de velocidad que transforma ruido en representaciones EEG mediante Optimal-Transport Conditional Flow Matching (OT-CFM). La alineación Flow→Flow REPA actúa como regularización entre trayectorias de flujo, y la pérdida objetivo combina una `x0` multi-escala log-espectral, lo que orienta el aprendizaje hacia la estructura frecuencial de la señal EEG. El preentrenamiento se realizó sobre ventanas de 20 segundos de EEG clínico y de sueño, con muestreo equitativo por sujeto y sin solapamiento de sujetos con los benchmarks de evaluación (zero subject overlap), lo que reduce el riesgo de fuga de información en las métricas reportadas.

La innovación clave es la codificación de montajes arbitrarios: cada electrodo se representa mediante coordenadas continuas de 6 dimensiones, de modo que el modelo acepta cualquier subconjunto u orden de canales 10-20/10-10 sin reentrenamiento. La salida incluye embeddings agrupados por ventana (`pooled`, 512 dim), por electrodo (`per_channel`) y tokens espaciotemporales a 25 Hz (`tokens`). El preprocesado exigido es: 200 Hz de muestreo, filtro paso banda 0,3–75 Hz, notch de red 50/60 Hz, escalado dividiendo microvoltios entre 100 y recorte a [-20, +20].

## Capacidades

- Extracción de características (feature extraction) de señales EEG: embeddings pooled, por canal y tokens espaciotemporales.
- Soporte nativo de montajes arbitrarios 10-20/10-10, referenciales y bipolares, mediante coordenadas continuas de electrodo.
- Representación de ventanas de 20 s con tokens a 25 Hz, adecuada para tareas de clasificación y regresión sobre señales continuas.
- Aprendizaje de representaciones transferible a tareas clínicas: detección de actividad cerebral dañina, crisis epilépticas, estadificación del sueño, demencia y edad cerebral.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingües: no aplicable (modelo de señales, no de texto).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Monitorización de actividad cerebral dañina en UCI: usar los embeddings pooled del modelo como entrada a un clasificador lineal para las 6 clases del benchmark HMS6, aprovechando que el modelo fue preentrenado con ventanas clínicas de 20 s y muestreo equitativo por sujeto.
- Detección de crisis epilépticas en adultos y niños: extraer características por ventana y entrenar sondas lineales congeladas para Siena y CHB-MIT, donde el modelo reporta BAcc de 91,11% y 98,83% respectivamente.
- Estadificación del sueño: alimentar un clasificador de 5 clases con los embeddings de ventanas de 20 s para tareas de sleep staging (HMC), con BAcc agrupada de 77,08%.
- Apoyo a la investigación en demencia: usar los embeddings como representación intermedia para clasificación de tres clases (Alzheimer, demencia frontotemporal, control sano) en cohortes ADFTD.
- Regresión de edad cerebral clínica: emplear los embeddings para estimar la edad del paciente a partir de EEG (TUEG Brain Age, R²=0,6608, MAE=8,55 años), útil como marcador de envejecimiento cerebral en estudios longitudinales.
- Armonización de datos multi-centro: gracias al soporte de montajes arbitrarios, integrar registros de distintos hospitales con canales y órdenes diferentes en un mismo espacio de representación sin reentrenar el modelo.
- Preentrenamiento de pipelines de neurociencia: servir como extractor congelado para reducir la necesidad de datos etiquetados en nuevas tareas clínicas.

## Benchmarks y rendimiento

Resultados de sondas lineales congeladas (selección estricta de validación) reportados en la model card:

| Benchmark | Tarea | Métrica | Resultado |
|---|---|---|---|
| HMS6 (UCI) | 6 clases de actividad cerebral dañina | BAcc / KL / AUROC | 61,94% / 0,7521 / 0,8946 |
| Siena | Detección de crisis en adultos | BAcc / AUROC | 91,11% / 0,9620 |
| CHB-MIT | Detección de crisis pediátrica | BAcc / AUROC | 98,83% / 0,99974 |
| HMC | Estadificación del sueño (5 clases) | BAcc por canal / agrupada | 78,14% / 77,08% |
| ADFTD | Demencia (3 clases: EA / DFT / HC) | BAcc | 56,63% |
| TUEG Brain Age | Regresión de edad clínica | R² / MAE | 0,6608 / 8,55 años |

No se han publicado resultados de benchmarks comparativos con otros modelos EEG en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 51,1 M de parámetros en FP16 el checkpoint ocupa 102,4 MB y la inferencia cabe holgadamente en cualquier GPU consumer (menos de 1 GB en la práctica, incluyendo activaciones para lotes pequeños).
- GPU recomendadas: cualquier GPU moderna; RTX 4090, A100 o H100 no son necesarias, pero aceleran el procesado por lotes. El script de ejemplo usa autocast bfloat16 en CUDA.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos GB de VRAM (p. ej. RTX 3060, RTX 4090, e incluso CPU para inferencia puntual).
- Opciones de despliegue: PyTorch nativo mediante `eegfm.eval.run.load_encoder`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos EEG comparables ni sus especificaciones, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor prohíbe explícitamente su uso como única base para diagnóstico, triaje o decisiones clínicas.
- Licencia "other" sin detalle: no se especifican condiciones de uso comercial; es necesario contactar con el autor o revisar los términos completos antes de un uso en producción.
- Riesgo de alucinación: no aplicable en el sentido de texto, pero las representaciones pueden producir predicciones erróneas en cohortes fuera de la distribución de entrenamiento.
- Sesgos potenciales: el preentrenamiento usa EEG clínico y de sueño con muestreo equitativo por sujeto, pero la composición demográfica y geográfica de los datos no se detalla; el rendimiento en poblaciones no representadas puede degradarse.
- Dependencia del preprocesado: el modelo espera 200 Hz, filtro 0,3–75 Hz, notch de red y escalado µV/100 con recorte a [-20, +20]; desviaciones de este pipeline pueden invalidar los embeddings.
- Limitación de contexto: ventanas de 20 s; para registros largos es necesario segmentar y agregar embeddings.
- Idiomas: no aplicable; el modelo no procesa texto.
- Métricas modestas en algunas tareas: ADFTD (56,63% BAcc) y HMS6 (61,94% BAcc) indican que la separabilidad de esas clases es limitada con sondas lineales congeladas.

## Enlaces

- Hugging Face: https://huggingface.co/mkieffer/pEEG-Flow-50M-Clinical
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
