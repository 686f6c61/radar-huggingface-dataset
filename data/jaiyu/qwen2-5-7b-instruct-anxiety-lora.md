# jaiyu/Qwen2.5-7B-Instruct-anxiety-lora

## Resumen

Qwen2.5-7B-Instruct-anxiety-lora es un adaptador LoRA (PEFT) publicado por el usuario jaiyu sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Su proposito no es la generacion de texto general, sino una tarea muy acotada: predecir una puntuacion de ansiedad en escala 1-7 para una palabra dada, entrenado sobre datos de anotacion humana del proyecto WorryWords / motivation rating.

El adaptador se ha entrenado con rango LoRA 16, alpha 32 y dropout 0.05, durante 2 epocas con un batch efectivo de 16 y tasa de aprendizaje 1e-4, partiendo de un prompt zero-shot concreto (system + user con `Word: <word>`). El modelo devuelve una respuesta en formato JSON del tipo `{"<word>": <rating>}`.

Su relevancia es metodologica: demuestra que un ajuste fino ligero sobre un modelo de 7B permite aproximar juicios humanos de tipo psicologico y afectivo con una correlacion de Pearson de 0.779 y un MAE de 0.380 sobre un conjunto de test de 1.000 palabras mantenido fuera del entrenamiento y de la seleccion de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (el adaptador ocupa 0.2 GB en el repo; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos safetensors en el repo del adaptador; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32 con dropout 0.05, aplicado sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. El adaptador se entrena con tasa de aprendizaje 1e-4, batch efectivo de 16 y semilla 42. Se planificaron 3 epocas pero se detuvo tras la epoca 2 por meseta en validacion, con el objetivo de pasar despues a una fase de entrenamiento con recompensa (reward run).

El prompt de entrenamiento es el prompt zero-shot 0 del experimento de rating del 2026-07-13 (fichero `qwen_prompt0.json`), compuesto por un mensaje de sistema y un mensaje de usuario con `Word: <word>`. La salida esperada es un objeto JSON con la palabra como clave y la puntuacion como valor. Los datos provienen de WorryWords / motivation rating, con particiones bloqueadas: 1.000 palabras de test nunca se usaron ni en entrenamiento ni en seleccion de modelo.

La validacion muestra una mejora clara frente al modelo base zero-shot: MAE pasa de 0.780 a 0.375 en la epoca 1 y 0.375 en la epoca 2; Pearson sube de 0.515 a 0.787 y 0.795 respectivamente; Spearman pasa de 0.333 a 0.691 y 0.704. La epoca 2 se selecciona como mejor modelo.

## Capacidades

- Prediccion de puntuaciones de ansiedad en escala 1-7 para palabras individuales, devolviendo JSON con la palabra como clave.
- Ajuste fino especifico de dominio sobre juicios humanos afectivos (WorryWords / motivation rating).
- Capacidades generales heredadas del modelo base Qwen2.5-7B-Instruct (generacion de texto, razonamiento, codigo, matematicas, tool calling, multilingue), aunque el adaptador puede degradar el comportamiento general al estar especializado.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.
- No se documenta soporte explicito de agentes ni multi-step reasoning para este adaptador.

## Casos de uso

- Anotacion automatica de palabras en estudios psicologicos: el adaptador produce una puntuacion 1-7 por palabra con MAE 0.380 y Pearson 0.779 sobre 1.000 palabras de test, lo que permite pre-anotar grandes listas lexicas antes de la revision humana.
- Filtrado previo en datasets de salud mental: clasificar vocabulario potencialmente ansioso en corpus de texto para priorizar revision o generar etiquetas debiles en pipelines de datos.
- Investigacion en linguistica afectiva: usar las predicciones como variable dependiente en analisis de correlacion con otras dimensiones (valencia, arousal, dominancia) sin necesidad de reclutar anotadores para cada lista.
- Construccion de diccionarios lexicos ponderados: generar una tabla palabra-puntuacion exportable a JSON que alimente analizadores de sentimiento o modulos de seguridad en aplicaciones de chat.
- Evaluacion comparativa de modelos: servir como referencia reproducible (mismo prompt, mismo split bloqueado) para medir cuanto mejora un modelo base frente a un ajuste LoRA en tareas de rating humano.
- Prototipado de sistemas de triaje textual: combinar la puntuacion por palabra con agregaciones simples (media, maximo) para señalar mensajes con carga ansiosa alta antes de derivar a revision humana.
- Docencia y experimentacion con PEFT: ejemplo compacto (0.2 GB) de adaptador LoRA sobre Qwen2.5-7B para ensenar ajuste fino con prompt fijo y evaluacion por correlacion.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test bloqueado de 1.000 palabras (prediccion frente a media de anotadores humanos, escala 1-7):

| Conjunto | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| Test (1.000 palabras) | 1000 | 0.380 | 0.608 | 0.779 | 0.707 |

Historial de validacion reportado por el autor:

| Modelo | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| Zero-shot 7B (base) | 778 | 0.780 | 1.038 | 0.515 | 0.333 |
| Epoca 1 (LoRA) | 1296 | 0.375 | 0.583 | 0.787 | 0.691 |
| Epoca 2 (LoRA, seleccionada) | 1296 | 0.375 | 0.590 | 0.795 | 0.704 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0.2 GB; el modelo base Qwen2.5-7B-Instruct debe cargarse aparte.
- VRAM estimada para inferencia del modelo base en bfloat16: aproximadamente 14-16 GB; en cuantizacion 8 bits, 8-9 GB; en 4 bits, 5-6 GB (estimacion orientativa, no facilitada por el autor).
- GPU recomendadas: A100, H100, L40S para produccion; RTX 4090 (24 GB) para bfloat16 en una sola GPU; RTX 3090/4080 para cuantizacion 8 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) si se cuantiza el modelo base a 8 o 4 bits.
- Opciones de despliegue: transformers + peft (unico metodo documentado por el autor), y vLLM, TGI, llama.cpp u Ollama si se fusiona el adaptador o se sirve el modelo base con el adaptador cargado (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros adaptadores o modelos de rating afectivo en la informacion disponible. La unica comparacion interna es frente al modelo base zero-shot, recogida en la seccion de benchmarks (mejora de MAE de 0.780 a 0.380 y de Pearson de 0.515 a 0.779 en validacion).

| Modelo | Parametros | Contexto | MAE (validacion) | Pearson | Licencia |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct (zero-shot) | 7B | no disponible | 0.780 | 0.515 | Apache 2.0 |
| Qwen2.5-7B-Instruct-anxiety-lora (epoca 2) | 7B + LoRA r=16 | no disponible | 0.375 | 0.795 | Apache 2.0 |

## Limitaciones y advertencias

- El adaptador esta especializado en una unica tarea (rating 1-7 de ansiedad por palabra) y depende de un prompt fijo; usarlo con otras plantillas o formatos puede degradar la calidad de las predicciones.
- El modelo base Qwen2.5-7B-Instruct puede alucinar en generacion libre; el adaptador no corrige ese comportamiento fuera de la tarea de rating.
- Sesgos conocidos: no disponibles; al estar entrenado sobre anotaciones humanas de WorryWords, hereda los sesgos culturales y linguisticos de esos anotadores.
- Cobertura idiomatica: no disponible; los datos de WorryWords pueden estar sesgados hacia un idioma concreto.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta garantias de calidad ni soporte.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-21; no hay evidencia de uso en produccion.
- La metrica de evaluacion es correlacion y error medio frente a la media de anotadores, no exactitud; no se reportan intervalos de confianza.
- El adaptador se detuvo tras 2 epocas por meseta; no se documento el resultado de la fase de reward posterior.

## Enlaces

- Hugging Face: https://huggingface.co/jaiyu/Qwen2.5-7B-Instruct-anxiety-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
