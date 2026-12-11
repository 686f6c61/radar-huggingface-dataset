# Bluexxx/CoVeR

## Resumen

CoVeR (Counterfactual-View Reliability learning) es un conjunto de checkpoints de investigacion para aprendizaje multimodal incompleto, presentado en el articulo *Words Speak Louder? Exploring the Language Shortcut of LLM-Driven Incomplete Multimodal Learning* (arXiv:2611.20349, 2026) por autores de la Shandong University, la Hong Kong Polytechnic University, la National University of Singapore, la City University of Hong Kong y el Shenzhen Loop Area Institute. El modelo parte de Qwen3-0.6B como backbone de fusion multimodal y anade adaptadores LoRA sobre las proyecciones de atencion, manteniendo intacta la arquitectura y el procedimiento de inferencia del esquema LLM-Fusion.

El problema que aborda es el atajo linguistico (language shortcut) que aparece cuando un LLM procesa entradas multimodales incompletas: el modelo tiende a apoyarse en el texto y a ignorar las senales acusticas y visuales, lo que degrada la robustez cuando faltan modalidades en tiempo de prueba. CoVeR modifica unicamente el entrenamiento: genera vistas contrafactuales de cada muestra y las entrena como jueces unimodales, de modo que su desacuerdo decide que muestras supervisan la ruta fusionada.

Los checkpoints cubren siete corpus de analisis de afecto y sentimiento (CMU-MOSI, CMU-MOSEI, CH-SIMS, CH-SIMSv2, IEMOCAP, MELD y MUStARD++), con un run de semilla 42 por corpus, y se acompanan del benchmark MR-Bench-H (900 clips: 620 LS, 280 NS) para evaluar el atajo linguistico. Es relevante ahora porque ofrece una receta de entrenamiento reproducible y ligera (0,6 mil millones de parametros) para estudiar robustez multimodal bajo modalidades ausentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-0.6B) con fusion multimodal LLM-Fusion y adaptadores LoRA en las proyecciones de atencion; 4 tokens de fusion (K = 4) |
| Parametros totales | 0,6 mil millones (backbone Qwen3-0.6B) mas los tensores entrenados de fusion y LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch, `best.pt`) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT (checkpoints y codigo); backbone Qwen3-0.6B bajo Apache-2.0 |
| Formato de pesos | PyTorch (`best.pt` con los tensores fuera del LLM congelado y sus pesos LoRA; incluye la tabla de embeddings del tokenizador de Qwen3-0.6B) |

## Arquitectura y entrenamiento

CoVeR conserva la arquitectura, las entradas y el procedimiento de inferencia del backbone LLM-Fusion sin cambios: un Qwen3-0.6B con LoRA sobre las proyecciones de atencion y un conjunto reducido de tokens de fusion (K = 4) que integran las modalidades de texto, audio y video. La innovacion esta en el regimen de entrenamiento: las vistas contrafactuales de cada muestra se entrenan como jueces unimodales, y su grado de desacuerdo determina que muestras supervisan la ruta fusionada. En modo de precision (accuracy mode) el modelo emite la prediccion de la vista completa en un unico forward pass, con el mismo coste de inferencia que el backbone LLM-Fusion.

Los hiperparametros seleccionados en el split de validacion son tau = 0,4, lambda_uni = 2 y tasa de aprendizaje 2e-4, con promediado de pesos de 0,99 en la mayoria de los runs. El rango LoRA varia por corpus (16 en la mayoria, 32 en CH-SIMS) y el numero de epocas oscila entre 15 y 30 segun el corpus. Los datos de entrenamiento son los splits de entrenamiento de cada corpus fuente (CMU-MOSI, CMU-MOSEI, CH-SIMS, CH-SIMSv2, IEMOCAP, MELD, MUStARD++), con caracteristicas preprocesadas; no se especifica en la informacion disponible el numero total de tokens ni la composicion detallada del dataset. No se menciona RLHF ni DPO.

## Capacidades

- Clasificacion de sentimiento y emociones a partir de entradas multimodales (texto, audio y video) en los siete corpus cubiertos.
- Aprendizaje multimodal incompleto: mantiene el rendimiento bajo siete patrones de disponibilidad de modalidades y tasas de ausencia aleatorias.
- Modo robusto (`cover-robust`) adicional al modo de precision (`cover`), orientado a escenarios con modalidades ausentes.
- Evaluacion del atajo linguistico mediante el benchmark MR-Bench-H (LS y NS).
- Soporte bilingue: ingles y chino, segun los corpus de origen (CMU-MOSI/MOSEI/IEMOCAP/MELD/MUStARD++ en ingles; CH-SIMS/CH-SIMSv2 en chino).
- No se documenta soporte de tool calling, function calling, agentes, vision general, audio general ni modo de razonamiento extendido; las capacidades se limitan a la tarea de analisis de afecto multimodal para la que fue entrenado.

## Casos de uso

- Investigacion en robustez multimodal: usar los checkpoints para reproducir los experimentos del articulo y estudiar como afecta la ausencia de modalidades al rendimiento, gracias a los modos accuracy y robust y a los siete patrones de disponibilidad.
- Analisis de sentimiento en conversaciones: aplicar el checkpoint de CMU-MOSEI o MELD para clasificar sentimiento en dialogos con entradas de texto, audio y video, aprovechando el entrenamiento especifico sobre esos corpus.
- Reconocimiento de emociones en interacciones humanas: emplear el checkpoint de IEMOCAP para tareas de emocion en cuatro clases a partir de senales multimodales.
- Deteccion de sarcasmo: utilizar el checkpoint de MUStARD++ para clasificar sarcasmo en clips con texto, audio y video.
- Analisis de opinion en chino: emplear los checkpoints de CH-SIMS y CH-SIMSv2 para sentimiento y emociones en contenido audiovisual en chino.
- Benchmarking de atajos linguisticos: ejecutar `scripts/predict_mrbench_h.py` y `scripts/score_mrbench_h.py` sobre MR-Bench-H para medir la dependencia del texto frente a otras modalidades en modelos de fusion.
- Estudio de metodos de entrenamiento con vistas contrafactuales: reutilizar la receta (jueces unimodales y desacuerdo como criterio de supervision) como linea base para nuevas tecnicas de aprendizaje multimodal incompleto.

## Benchmarks y rendimiento

Resultados reportados en el articulo bajo modalidades incompletas, promediados sobre los siete patrones de disponibilidad en tiempo de prueba (Acc2 y F1 en %, media de 3 semillas):

| Benchmark | Acc2 | F1 | MAE | Corr |
|---|---|---|---|---|
| CMU-MOSI | 69,1 | 68,9 | 1,119 | 0,536 |
| CMU-MOSEI | 77,0 | 76,2 | 0,659 | 0,603 |
| CH-SIMS | 77,2 | 76,1 | 0,469 | 0,530 |
| CH-SIMSv2 | 76,9 | 76,7 | 0,357 | 0,615 |
| IEMOCAP | 82,6 | 82,6 | 0,534 | 0,681 |

MR-Bench-H, 900 clips (620 LS, 280 NS; media ± desviacion tipica sobre tres semillas):

| Modo | Precision LS (%) | Precision NS (%) | LS ShortErr (%) |
|---|---|---|---|
| CoVeR, accuracy | 61,7 ± 2,8 | 93,6 ± 1,3 | 38,3 |
| CoVeR, robust | 63,0 ± 2,0 | 84,8 ± 0,7 | 37,0 |

Con los checkpoints de semilla 42 incluidos en el repositorio, los comandos de evaluacion producen 62,4 LS / 93,9 NS en modo accuracy y 65,8 LS / 85,4 NS en modo robust (fichero `mrbench_h_s42.json`). No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no esta orientado a tareas generativas generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un backbone de 0,6 mil millones de parametros en precision FP16 se situaria en el entorno de 1,5-2 GB para los pesos, mas el coste de los tensores de fusion y las caracteristicas multimodales preprocesadas.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cualquier GPU consumer con al menos 4-8 GB de VRAM deberia ser suficiente, aunque no se confirma.
- Cabe en GPU consumer: probable por el tamano del backbone (0,6 B), si bien no hay confirmacion en la model card.
- Opciones de despliegue: el repositorio oficial (github.com/peacelwh/CoVeR) con `scripts/evaluate.py` y `scripts/predict_mrbench_h.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modo accuracy realiza un unico forward pass con el coste del backbone LLM-Fusion.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (aprendizaje multimodal incompleto con backbone LLM de 0,6 B) ni de sus especificaciones y resultados. Los unicos puntos de referencia son los corpus y el benchmark propios del articulo, sin comparaciones numericas con alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CoVeR (Qwen3-0.6B + LoRA) | 0,6 B | no disponible | MIT | Hugging Face (Bluexxx/CoVeR) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion: los autores no recomiendan su despliegue para reconocimiento de afecto en decisiones de alto riesgo sobre personas.
- Riesgo de atajo linguistico: el propio articulo documenta que los modelos LLM-Fusion tienden a apoyarse en el texto; CoVeR lo mitiga parcialmente, pero el LS ShortErr se situa en el 37-38 % en MR-Bench-H.
- Rendimiento limitado en LS: la precision en clips LS es del 61,7-63,0 %, muy inferior a la de clips NS (84,8-93,6 %), lo que indica dificultad para los casos que requieren integracion multimodal real.
- Cobertura linguistica restringida a ingles y chino.
- Dependencia de caracteristicas preprocesadas: la evaluacion requiere el pipeline de datos del repositorio (ver `data/README.md`), lo que limita su uso directo sobre entradas en bruto.
- Los checkpoints no son un modelo generativo de proposito general: no se documentan capacidades de codigo, matematicas, tool calling ni agentes.
- Licencia MIT para codigo y checkpoints, pero los corpus fuente conservan sus propios terminos, que deben respetarse.
- Solo se publica un run (semilla 42) por corpus; la variabilidad entre semillas reportada en el articulo (± 2,8 en LS) debe tenerse en cuenta al interpretar resultados.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos de sesgo ni de alucinacion en la informacion disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Bluexxx/CoVeR
- Articulo: https://arxiv.org/abs/2611.20349
- Codigo: https://github.com/peacelwh/CoVeR
- Dataset MR-Bench-H: https://huggingface.co/datasets/Bluexxx/MR-Bench-H
- Pagina del proyecto: https://peacelwh.github.io/CoVeR/
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
