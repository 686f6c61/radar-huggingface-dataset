# Avalon-S/HeightProg-finetuned-baselines

## Resumen

HeightProg fine-tuned baselines es un repositorio de dos adaptadores LoRA publicados por Avalon-S para el modelo base Qwen2.5-VL-7B-Instruct. No se trata de un modelo entrenado desde cero, sino de los baselines supervisados del proyecto HeightProg (Typed Programs over Frozen Sensors for Metric 3D Question Answering on Aerial Images), un sistema de respuesta visual a preguntas sobre imagenes aereas con magnitudes metricas (alturas, elevaciones y distancias 3D). El repositorio sirve como referencia para comparar el enfoque sin entrenamiento de HeightProg con alternativas de ajuste fino supervisado.

Los adaptadores se entrenan sobre dos conjuntos de datos: Geo3DVQA (102.556 preguntas de entrenamiento y 980 de formato libre) y el split de entrenamiento de AltiBench-CH (3.357 preguntas). El modelo base Qwen2.5-VL-7B-Instruct aporta la torre visual y el decodificador de lenguaje; los LoRA solo modifican las capas lineales del modelo de lenguaje, dejando la torre visual congelada.

La relevancia de esta publicacion es metodologica: permite reproducir los numeros de referencia del paper arXiv:2611.38730 y evaluar hasta que punto un ajuste fino LoRA de rango 8 mejora (o no) frente a un pipeline de programas tipados sobre sensores congelados en tareas de VQA metrica sobre imagenes aereas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-language) |
| Parametros totales | 7B en el modelo base; los adaptadores LoRA son de rango 8 y alpha 16 sobre todas las capas lineales del LM (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible (los pesos publicados son safetensors en precision de entrenamiento, bf16) |
| Idiomas soportados | no disponible (los datasets de entrenamiento son en ingles y posiblemente otros; no se especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 8 y alpha 16 aplicado a todas las capas lineales del modelo de lenguaje de Qwen2.5-VL-7B-Instruct; la torre visual permanece congelada durante el entrenamiento. El recetario sigue el de Geo3DVQA y se implementa con LLaMA-Factory 0.9.3 sobre torch 2.6.0, transformers 4.52.4 y peft 0.15.2. Se usa AdamW con learning rate 3e-5, tres epocas, schedule coseno con 10% de warm-up, weight decay 0.01, gradient clipping en 1.0, batch efectivo 8 y bf16.

El adaptador `geo3dvqa/` se entrena con 102.556 preguntas de Geo3DVQA mas 980 preguntas de formato libre; el adaptador `altibench/` se entrena con el split de entrenamiento de AltiBench-CH (3.357 preguntas). No se menciona RLHF ni DPO: es ajuste fino supervisado puro sobre pares pregunta-respuesta. La innovacion principal del proyecto HeightProg no reside en el ajuste fino, sino en el pipeline de programas tipados sobre sensores congelados que estos adaptadores sirven para comparar.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre imagenes aereas y de teledeteccion.
- Razonamiento metrico 3D: estimacion de alturas, elevaciones y distancias a partir de imagenes aereas.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text).
- Generacion de respuestas en formato de preguntas de Geo3DVQA y AltiBench.
- Capacidades heredadas del modelo base Qwen2.5-VL-7B-Instruct (no reentrenadas): descripcion de imagenes, OCR, grounding visual y conversacion multimodal.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para estos adaptadores.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de referencia en investigacion: usar los adaptadores como baseline supervisado para comparar contra el pipeline HeightProg sin entrenamiento en las mismas particiones de AltiBench y Geo3DVQA.
- Reproducibilidad de resultados: ejecutar los runners del branch `baselines/finetune` para verificar las cifras publicadas (27.8% pooled en AltiBench y 55.6% en Geo3DVQA con el adaptador geo3dvqa).
- Analisis de alturas en cartografia aerea: responder preguntas metricas sobre edificios y terreno en imagenes aereas de GeoNRW, util para validar flujos de teledeteccion.
- Estudio de transferencia entre dominios: comparar el adaptador entrenado en AltiBench-CH (Suiza) frente al entrenado en Geo3DVQA (Alemania) para medir el efecto del dominio geografico.
- Prototipado de asistentes de analisis geoespacial: integrar el adaptador en un pipeline de Qwen2.5-VL-7B-Instruct para consultas en lenguaje natural sobre ortoimagenes.
- Docencia y formacion: servir de ejemplo reproducible de ajuste fino LoRA multimodal con LLaMA-Factory sobre un modelo VLM de 7B.

## Benchmarks y rendimiento

Resultados publicados en la model card (precision en %, con el formato de entrenamiento de cada modelo y decodificacion greedy; Geo3DVQA sobre el conjunto de test completo con el scorer oficial):

| Adaptador | AltiBench CH | AltiBench FR | AltiBench pooled | Geo3DVQA |
|---|---|---|---|---|
| `geo3dvqa/` | 27.5 | 28.1 | 27.8 | 55.6 |
| `altibench/` | 41.7 | 41.0 | 41.3 | no evaluado |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para estos adaptadores.

## Requisitos de hardware

- El modelo base Qwen2.5-VL-7B-Instruct en bf16 requiere aproximadamente 14-16 GB de VRAM para los pesos, mas memoria para activaciones y cache KV; con cuantizacion de 4 bits puede caber en GPUs consumer de 12-16 GB (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPUs recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en bf16 sin cuantizar.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bf16 y en GPUs de 12-16 GB con cuantizacion (sujeto a verificacion).
- Despliegue: los adaptadores se publican en formato PEFT y se cargan junto al modelo base; el repositorio oficial usa LLaMA-Factory 0.9.3 para entrenamiento y runners propios para evaluacion. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no se detalla en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AltiBench pooled | Geo3DVQA | Licencia |
|---|---|---|---|---|---|
| HeightProg finetuned (geo3dvqa) | 7B + LoRA r8 | no disponible | 27.8 | 55.6 | Apache 2.0 |
| HeightProg finetuned (altibench) | 7B + LoRA r8 | no disponible | 41.3 | no evaluado | Apache 2.0 |
| Qwen2.5-VL-7B-Instruct (base, sin adaptador) | 7B | no disponible | no disponible | no disponible | Apache 2.0 |
| HeightProg (pipeline sin entrenamiento) | no aplica | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Apache 2.0 (segun repo) |

No se dispone en la informacion proporcionada de cifras del modelo base sin adaptador ni del pipeline HeightProg completo, por lo que la comparativa cuantitativa queda incompleta.

## Limitaciones y advertencias

- Los adaptadores solo modifican el modelo de lenguaje; la torre visual queda congelada, lo que limita la adaptacion a dominios visuales muy distintos de los de entrenamiento.
- El adaptador `altibench/` se entrena con solo 3.357 preguntas, lo que aumenta el riesgo de sobreajuste al dominio suizo (CH) y de generalizacion limitada.
- El rendimiento absoluto es bajo en AltiBench (27-41% de precision), por lo que no es adecuado como sistema de produccion sin validacion adicional.
- Riesgo de alucinacion en magnitudes metricas: el modelo puede generar alturas o distancias plausibles pero incorrectas; requiere verificacion contra fuentes de elevacion.
- Sesgos geograficos: los datos de entrenamiento cubren Alemania (GeoNRW) y Suiza (AltiBench-CH); el comportamiento en otras regiones no esta caracterizado.
- Idiomas soportados no documentados; el uso en castellano no esta validado.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento tienen sus propias condiciones (GeoNRW CC BY 4.0, AltiBench CC BY 4.0, Geo3DVQA Apache 2.0), que deben respetarse en la redistribucion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Avalon-S/HeightProg-finetuned-baselines
- Paper: https://arxiv.org/abs/2611.38730
- Repositorio GitHub (branch baselines/finetune): https://github.com/Avalon-S/HeightProg/tree/baselines/finetune
- Dataset AltiBench: https://huggingface.co/datasets/Avalon-S/AltiBench
- Dataset Geo3DVQA: https://huggingface.co/datasets/mt129/Geo3DVQA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
