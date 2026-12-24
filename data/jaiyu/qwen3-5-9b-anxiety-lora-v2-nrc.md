# jaiyu/Qwen3.5-9B-anxiety-lora-v2-NRC

## Resumen

Qwen3.5-9B-anxiety-lora-v2-NRC es un adaptador LoRA (PEFT) publicado por el usuario jaiyu sobre el modelo base Qwen/Qwen3.5-9B, disenado para una tarea muy concreta: predecir una puntuacion de ansiedad en escala 1-7 para una palabra dada. El adaptador se ha entrenado sobre los splits filtrados de NRC del corpus WorryWords, con 11.659 palabras de entrenamiento, 1.296 de validacion y 1.000 de test reservadas.

El modelo no es un asistente generativo generalista, sino un regresor de valoracion lexica: recibe un prompt de chat con la palabra objetivo y devuelve un JSON con la puntuacion estimada. Su relevancia es metodologica: demuestra que un LoRA de apenas 1,97 millones de parametros entrenables sobre Qwen3.5-9B puede alcanzar una correlacion de Pearson de 0,781 y un MAE de 0,369 en el conjunto de test, util para investigacion en psicologia computacional, analisis de textos y validacion de lexicos emocionales.

El adaptador tiene 1.966.080 parametros entrenables, licencia Apache 2.0 y se distribuye como pesos safetensors compatibles con la libreria `peft`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.5-9B, arquitectura hibrida de 32 capas con 8 capas de atencion completa |
| Parametros totales | No disponible (el adaptador tiene 1.966.080 parametros entrenables; el modelo base no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.024 tokens (max_length usado en entrenamiento); la del modelo base no se especifica |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); el modelo base se carga aparte |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un modelo hibrido de 32 capas del que solo 8 son de atencion completa. El LoRA se inyecta exclusivamente en las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de esas 8 capas de atencion completa, con rango `r=8`, `alpha=16`, `dropout=0.0` y una tasa de aprendizaje constante de 1e-4. El entrenamiento se realizo durante 3 epocas con batch efectivo de 16 (micro-batch 8 x acumulacion 2), semilla 42 y longitud maxima de 1.024 tokens.

El corpus procede de los splits filtrados de NRC del dataset WorryWords: 11.659 ejemplos de entrenamiento, 1.296 de validacion y 1.000 de test reservados sin tocar durante el entrenamiento ni la seleccion del modelo. El prompt es el prompt zero-shot 0 del experimento de rating del 2026-07-13 (mensaje de sistema mas mensaje de usuario con `Word: <word>`), renderizado con `enable_thinking=False`, y la decodificacion usada es greedy (temperatura 0). La seleccion de checkpoint fue por epoch 3 (MAE de validacion 0,341) frente a epoch 1 (0,370) y epoch 2 (0,371).

## Capacidades

- Prediccion de valoracion de ansiedad en escala 1-7 para una palabra dada.
- Salida en formato JSON `{"<word>": <rating>}` tras el prompt de chat especifico de entrenamiento.
- Aprendizaje de un comportamiento de regresion calibrado sobre anotaciones humanas medias (100 anotadores por palabra).
- No es un asistente conversacional generalista: no se entrena ni evalua para generacion libre, razonamiento abierto ni codigo.
- No se documenta soporte de tool calling, agentes, vision ni audio.
- No se documenta thinking mode (el prompt usa `enable_thinking=False`).
- La capacidad multilingue no esta documentada.

## Casos de uso

- Analisis de lexicos emocionales: dado un listado de palabras, estimar su carga de ansiedad para construir o ampliar diccionarios afectivos con puntuaciones continuas 1-7, evitando trabajo manual de anotacion.
- Validacion de modelos de ansiedad previos: usar el adaptador como referencia para contrastar las valoraciones producidas por otros modelos o por anotadores humanos en un corpus nuevo.
- Investigacion en psicologia computacional: medir la correlacion entre la valoracion del modelo y escalas humanas en experimentos de juicio lexical.
- Filtrado de corpus: puntuar terminos de un dataset y descartar los de mayor carga de ansiedad o mantener los mas neutros en funcion del objetivo del estudio.
- Analisis de redes sociales o texto libre: extraer palabras y estimar su intensidad afectiva para, en conjuncion con otros modelos, construir indicadores agregados de ansiedad.
- Benchmarking de adaptadores LoRA: usar la configuracion y el prompt como plantilla reproducible para entrenar adaptadores equivalentes en otras tareas de rating (por ejemplo, motivacion, emociones) sobre el mismo modelo base.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado de 1.000 palabras (prediccion frente a media de anotadores humanos, escala 1-7):

| Conjunto | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| Test | 1.000 | 0,369 | 0,589 | 0,781 | 0,698 |
| Validacion (epoch 3) | 1.296 | 0,341 | 0,546 | 0,817 | 0,716 |
| Validacion (epoch 1) | 1.296 | 0,370 | 0,587 | 0,783 | 0,676 |
| Validacion (epoch 2) | 1.296 | 0,371 | 0,598 | 0,776 | 0,686 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.5-9B; en bfloat16 se necesita aproximadamente 18-20 GB solo para los pesos, mas memoria para activaciones y KV cache. El adaptador LoRA en si ocupa unos pocos MB.
- GPU recomendadas: A100 40 GB, H100, o GPUs consumer de 24 GB como RTX 4090 si se usa cuantizacion del modelo base.
- Cabe en consumer GPU: si, con el modelo base cuantizado en 4 bits (por ejemplo, mediante bitsandbytes o llama.cpp) o mediante offloading; no en GPUs de 8-12 GB sin cuantizacion agresiva.
- Opciones de despliegue: `transformers` con `peft` (como se muestra en la model card) para el adaptador; vLLM, TGI, llama.cpp u Ollama requieren el modelo base y pueden o no soportar la carga del adaptador LoRA segun la version.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El adaptador es especifico de una tarea y dataset (valoracion de ansiedad sobre WorryWords/NRC), por lo que la comparativa relevante seria frente a otros adaptadores de la misma serie (por ejemplo, el equivalente en motivacion o el adaptador sobre Qwen2.5), de los que solo se menciona que fueron entrenados en el mismo experimento con resultado de MAE de validacion de 0,380 para epoch 3 frente a 0,390 para epoch 2.

## Limitaciones y advertencias

- Es un adaptador de tarea unica: fuera del prompt y formato para el que fue entrenado, su comportamiento no esta evaluado y no debe usarse como modelo conversacional.
- El error residual es notable: MAE de 0,369 y RMSE de 0,589 sobre una escala 1-7 implican incertidumbre sustancial por palabra.
- No hay informacion sobre sesgos en las puntuaciones por idioma, dominio o demografia de anotadores.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por separado; no se documenta su licencia en esta ficha.
- El adaptador se entrena con greedy decoding y `enable_thinking=False`; usar sampling o thinking mode previsiblemente degrada la calibracion.
- El corpus esta filtrado con criterios NRC y procede de un unico dataset; la generalizacion a otros dominios o idiomas no esta documentada.
- Riesgo de alucinacion en el sentido de que el modelo puede devolver puntuaciones fuera de rango o no seguir el formato JSON si el prompt se desvia del entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaiyu/Qwen3.5-9B-anxiety-lora-v2-NRC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
