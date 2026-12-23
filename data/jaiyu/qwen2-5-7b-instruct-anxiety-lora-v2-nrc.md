# jaiyu/Qwen2.5-7B-Instruct-anxiety-lora-v2-NRC

## Resumen

Qwen2.5-7B-Instruct-anxiety-lora-v2-NRC es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-7B-Instruct, desarrollado por el usuario jaiyu. No es un modelo completo, sino un ajuste fino especializado para una tarea concreta: asignar una puntuacion de ansiedad en escala 1-7 a palabras individuales, dentro del marco del dataset WorryWords / NRC. El adaptador se entrena sobre splits filtrados por NRC con 11.659 palabras de entrenamiento, 1.296 de validacion y 1.000 de test bloqueadas.

La relevancia de esta ficha es acotada: se trata de un adaptador de investigacion para una tarea de rating lexico, no de un modelo de proposito general. Su interes radica en documentar un flujo reproducible de fine-tuning con LoRA (r=8, alpha=16) sobre Qwen2.5-7B-Instruct, con metricas de regresion publicadas (MAE 0,373, RMSE 0,592, Pearson 0,782, Spearman 0,700 sobre 1.000 palabras de test) y una seleccion de epoch documentada.

El adaptador se aplica sobre el modelo base y responde en formato JSON con la puntuacion estimada para la palabra dada. Su licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 7B en el modelo base; el adaptador LoRA no reporta numero de parametros entrenables en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso max_length 1024 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

Parametros del adaptador LoRA: r=8, alpha=16, dropout=0.0, modulos objetivo q_proj, k_proj, v_proj, o_proj, learning rate 1e-4 con schedule constante, batch efectivo 16 (batch 2 x grad accum 8), seed 42, 3 epochs ejecutadas.

## Arquitectura y entrenamiento

El adaptador se entrena mediante LoRA sobre el modelo base Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. Los modulos adaptados son las proyecciones de atencion q_proj, k_proj, v_proj y o_proj, con rango 8 y alpha 16. No se adaptan las capas MLP ni los embeddings.

El entrenamiento usa los splits filtrados por NRC del dataset WorryWords para la tarea de ansiedad: 11.659 ejemplos de entrenamiento, 1.296 de validacion y 1.000 de test bloqueados que no se tocaron durante el entrenamiento ni la seleccion de modelo. Se ejecutaron 3 epochs con prompt zero-shot (prompt 0 del experimento de rating del 2026-07-13), con mensaje de sistema y usuario conteniendo `Word: <word>`, y decodificacion greedy (equivalente a temperatura 0). La seleccion de epoch se hizo sobre validacion: epoch 3 obtuvo MAE 0,370, RMSE 0,584, Pearson 0,792 y Spearman 0,705, frente a epoch 2 (MAE 0,383) y epoch 1 (MAE 0,385).

## Capacidades

- Prediccion de puntuacion de ansiedad (escala 1-7) para palabras individuales, devolviendo JSON con el formato `{"<word>": <rating>}`.
- Inferencia sobre el modelo base Qwen2.5-7B-Instruct, por lo que hereda sus capacidades generales de generacion de texto, razonamiento, codigo y multilingues, aunque el adaptador esta especializado en la tarea de rating.
- No soporta tool calling, agentes ni multi-step reasoning como capacidad entrenada en este adaptador.
- No tiene modo thinking, vision ni audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en psicologia computacional: evaluar la valencia ansiosa percibida de listas de palabras (por ejemplo, estimulos de experimentos) de forma automatica, usando el adaptador para predecir la puntuacion 1-7 y compararla con anotaciones humanas.
- Analisis lexico de corpus clinicos: puntuar terminos extraidos de transcripciones o cuestionarios para construir indices de carga ansiosa a nivel de palabra, aprovechando el MAE de 0,373 sobre el conjunto de test.
- Validacion de datasets de rating: usar el adaptador como baseline automatico para contrastar con anotadores humanos en nuevas listas de palabras, con las metricas de correlacion publicadas (Pearson 0,782, Spearman 0,700).
- Filtrado de estimulos en experimentos psicologicos: seleccionar palabras con una puntuacion de ansiedad objetivo antes de construir tareas conductuales, reduciendo el coste de pre-testeo manual.
- Reproduccion de experimentos de fine-tuning: servir como referencia reproducible de un flujo LoRA sobre Qwen2.5-7B-Instruct con hiperparametros y seleccion de epoch documentados.
- Analisis de sesgo lexico: comparar las puntuaciones del modelo con las humanas en subconjuntos de palabras para detectar discrepancias sistematicas por dominio o frecuencia.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test bloqueado (1.000 palabras), prediccion frente a media de anotadores humanos en escala 1-7:

| n | MAE | RMSE | Pearson | Spearman |
|---:|---:|---:|---:|---:|
| 1000 | 0,373 | 0,592 | 0,782 | 0,700 |

Historial de validacion (1.296 palabras):

| Epoch | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|
| 1 | 0,385 | 0,601 | 0,776 | 0,689 |
| 2 | 0,383 | 0,599 | 0,783 | 0,706 |
| 3 (seleccionada) | 0,370 | 0,584 | 0,792 | 0,705 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen2.5-7B-Instruct (aproximadamente 14-16 GB en bfloat16, menos con cuantizacion, aunque estos valores no estan confirmados en la model card).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: el adaptador se carga con `transformers` y `peft` (`PeftModel.from_pretrained`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores o modelos en la informacion disponible. El adaptador se compara internamente entre sus propios epochs (ver seccion de benchmarks), pero no frente a alternativas externas.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar Qwen/Qwen2.5-7B-Instruct como base.
- La tarea es muy especifica (rating de ansiedad 1-7 sobre palabras individuales); no debe usarse como modelo conversacional ni para generacion general.
- El prompt de entrenamiento es concreto (prompt zero-shot 0 con `Word: <word>` y salida JSON); desviarse de ese formato puede degradar el rendimiento.
- Riesgo de alucinacion en el formato de salida JSON si se usa fuera de distribucion.
- Sesgos conocidos: no documentados en la model card; el dataset WorryWords/NRC puede introducir sesgos lexicos y culturales.
- Limitaciones de idioma: no se especifican idiomas soportados; el dataset es en ingles presumiblemente, pero no esta confirmado en la informacion disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene su propia licencia que debe respetarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa.
- El tamano del repo reportado es 0.0 GB, lo que sugiere que los pesos del adaptador pueden no estar subidos o son de tamano minimo; conviene verificar antes de usar.

## Enlaces

- Hugging Face: https://huggingface.co/jaiyu/Qwen2.5-7B-Instruct-anxiety-lora-v2-NRC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
