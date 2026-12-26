# jaiyu/Qwen2.5-7B-Instruct-anxiety-lora-v2-NRC

## Resumen

Qwen2.5-7B-Instruct-anxiety-lora-v2-NRC es un adaptador LoRA (PEFT) sobre el modelo Qwen/Qwen2.5-7B-Instruct, publicado por el usuario jaiyu en Hugging Face. Su proposito es especializar el modelo base en una tarea concreta de evaluacion: asignar a palabras una puntuacion numerica de 1 a 7 en la dimension de ansiedad, siguiendo el formato de anotacion humana del conjunto WorryWords.

La ficha no describe un modelo de proposito general, sino un experimento de ajuste fino orientado a investigacion psicometrica y NLP. Se entrena sobre splits filtrados del dataset NRC (11.659 palabras de entrenamiento, 1.296 de validacion y 1.000 de test), con hiperparametros modestos: LoRA de rango 8, alpha 16, dropout 0, modulos de atencion (q_proj, k_proj, v_proj, o_proj), learning rate 1e-4 y 3 epocas.

Su relevancia es limitada pero concreta: demuestra que un adaptador pequeno (el repositorio ocupa 0.0 GB y tiene 29 descargas) puede ajustar un LLM de 7B para predecir valoraciones subjetivas de palabras con una MAE de 0.373 y correlacion de Pearson de 0.782 en el test, lo que sirve como linea base para pipelines de evaluacion lexica y estudios de sesgo emocional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | Modelo base: 7B (no detallado en la informacion); adaptador LoRA: rango 8, no se indica numero exacto de parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | El modelo base Qwen2.5-7B-Instruct soporta hasta 32K tokens (dato del modelo base, no confirmado en la model card); max_length de entrenamiento: 1024 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only. Los unicos modulos adaptados son las proyecciones de atencion q_proj, k_proj, v_proj y o_proj, con LoRA de rango 8, alpha 16 y dropout 0.0. El entrenamiento usa tasa de aprendizaje 1e-4 constante, batch size efectivo 16 (2 por dispositivo, acumulacion de 8), seed 42, max_length 1024 y 3 epocas planificadas y ejecutadas.

Los datos provienen de los splits NRC del conjunto de ratings WorryWords: 11.659 palabras de entrenamiento, 1.296 de validacion y 1.000 de test, con el conjunto de test bloqueado durante el entrenamiento y la seleccion del modelo. El prompt es el zero-shot prompt 0 del experimento de ratings del 2026-07-13 (qwen_prompt0.json), con mensaje de sistema y mensaje de usuario en formato `Word: <palabra>`, y la decodificacion es greedy (equivalente a temperatura 0). El modelo responde en formato JSON `{"<word>": <rating>}`. La seleccion de epoca se hizo conjuntamente en validacion para seis ejecuciones (tres modelos x dos tareas), quedandose con la epoca 3 (MAE de validacion 0.380 frente a 0.390 de la epoca 2).

## Capacidades

- Prediccion de valoraciones numericas de ansiedad (escala 1-7) para palabras en ingles.
- Salida estructurada en JSON con pares palabra-valoracion.
- Muestreo determinista mediante decodificacion greedy para reproducibilidad de evaluaciones.
- Uso como adaptador ligero sobre Qwen2.5-7B-Instruct via PEFT; las capacidades generativas que no sean esta tarea dependen del modelo base.
- Tool calling, agentes, razonamiento multi-paso, vision, audio y modo thinking: no constan como capacidades entrenadas; el adaptador solo ha sido ajustado para la tarea de rating.
- Multilingue: no disponible.

## Casos de uso

- Evaluacion de sesgo lexico-emocional: el adaptador permite puntuar listas de palabras segun su carga de ansiedad percibida, lo que facilita auditar vocabularios y detectar sesgos en datasets o filtros de contenido.
- Linea base en investigacion psicometrica computacional: sirve para comparar LLMs frente a anotadores humanos (961 palabras de validacion o las 1.000 de test) en la escala 1-7, con metricas de MAE, RMSE y correlaciones.
- Analisis de corpus clinicos o de salud mental: etiquetar terminos de un glosario con su nivel de ansiedad para construir diccionarios de vocabulario emocional.
- Filtrado de vocabulario sensible en plataformas: asignar puntuaciones de riesgo auxiliares a palabras candidatas antes de incluirlas en un lexico de moderacion.
- Experimento de ajuste fino reproducible: los hiperparametros completos y las metricas por epoca se publican, lo que permite reproducir o comparar adaptadores equivalentes en otras tareas.
- Generacion de datasets sinteticos parciales: usar las salidas como etiquetas preliminares en conjuntos donde la anotacion humana es costosa, siempre con revision humana posterior.
- Estudio de interpretabilidad de adaptadores LoRA: analizar si rango 8 sobre proyecciones de atencion es suficiente para aprender una tarea de regresion ordinal.

## Benchmarks y rendimiento

Resultados del adaptador en el conjunto de test (1.000 palabras), comparando la prediccion con la media de anotadores humanos en escala 1-7:

| Conjunto | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| Test | 1000 | 0.373 | 0.592 | 0.782 | 0.700 |

Evolucion en validacion (n = 1296):

| Epoca | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|
| 1 | 0.385 | 0.601 | 0.776 | 0.689 |
| 2 | 0.383 | 0.599 | 0.783 | 0.706 |
| 3 (seleccionada) | 0.370 | 0.584 | 0.792 | 0.705 |

No hay comparacion publicada con otros modelos o adaptadores en la informacion disponible.

## Requisitos de hardware

- Inferencia con el modelo base Qwen2.5-7B-Instruct cargado en bfloat16: alrededor de 15-16 GB de VRAM; el adaptador LoRA anade una cantidad marginal (rango 8).
- En carga de 8 bits o 4 bits (si se cuantiza el modelo base), la VRAM requerida baja aproximadamente a 8 GB y 5-6 GB respectivamente; la model card no detalla cuantizaciones probadas.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para despliegues con batch alto; RTX 4090 (24 GB) para inferencia en bfloat16 con una sola peticion.
- Cabe en GPU de consumo con 24 GB en precision bfloat16; en GPUs de 8-12 GB es necesario cuantizar el modelo base.
- Despliegue: transformers + peft (formato mostrado en la model card), vLLM o TGI con soporte de adaptadoresLoRA, y llama.cpp/Ollama si se fusionan los pesos o se convierte el adaptador; no se documentan configuraciones probadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-anxiety-lora-v2-NRC | 7B + LoRA r=8 | 1024 de entrenamiento (modelo base hasta 32K) | Rating de ansiedad 1-7 en ingles | apache-2.0 | Hugging Face, 29 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | hasta 32K | Instrucciones generales | apache-2.0 | Hugging Face, ampliamente usado |
| Otros adaptadores LoRA de WorryWords | no disponible | no disponible | Rating emocional de palabras | no disponible | no disponible en la informacion |

No se dispone de datos publicados de modelos comparables en la misma tarea de rating de WorryWords mas alla de las referencias internas del experimento (tres modelos x dos tareas).

## Limitaciones y advertencias

- Tarea muy restringida: el adaptador solo esta entrenado para producir un rating de ansiedad 1-7; fuera de ese uso su comportamiento es el del modelo base sin garantias adicionales.
- Dependencia del prompt: se entreno con un prompt zero-shot concreto y decodificacion greedy; cambios en el formato del prompt o del mensaje de sistema pueden degradar las metricas.
- Idioma: los datos son en ingles ("worrywords"); el soporte multilingue no esta confirmado.
- Riesgo de alucinacion en el formato de salida: el modelo puede emitir texto adicional o JSON mal formado si el prompt no se controla.
- Sesgos: las valoraciones humanas reflejan sesgos de los anotadores; el adaptador puede heredarlos y reproducirlos.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del conjunto de datos NRC y del modelo base (Qwen2.5-7B-Instruct, apache-2.0 segun la model card).
- Repositorio con tamano de 0.0 GB y solo 29 descargas: no hay evidencia de validacion externa ni de uso en produccion.
- No se documentan cuantizaciones, soporte de tool calling ni pruebas de robustez fuera del conjunto de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/jaiyu/Qwen2.5-7B-Instruct-anxiety-lora-v2-NRC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se encontraron otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
