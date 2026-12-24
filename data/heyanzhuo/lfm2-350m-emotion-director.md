# heyanzhuo/lfm2-350m-emotion-director

## Resumen

El modelo `heyanzhuo/lfm2-350m-emotion-director` es un ajuste fino de `LiquidAI/LFM2-350M` desarrollado por el usuario heyanzhuo. Se trata de un modelo director de emociones y de indicaciones de actuacion vocal (voice direction) para sintesis de voz (TTS), disenado para clasificar texto en 12 emociones vocales y generar indicaciones concisas de 3 a 8 palabras en formato `<mood> | <cue>` tanto para ingles como para chino.

El modelo parte de la arquitectura hibrida ShortConv+GQA de LFM2, con 354 millones de parametros totales, y esta optimizado para ejecucion en el borde (edge AI), concretamente en los nucleos CPU ARMv9 de un Snapdragon 8 Gen 3 (QC8650) sin uso de GPU ni contencion con el acelerador HTP. Se distribuye con pesos en safetensors y cuantizaciones GGUF precalculadas mediante `imatrix`, lo que reduce el peso a unos 219 MB en `Q4_K_M`.

Su relevancia radica en que actua como "fast-path director" local: clasifica la emocion y genera la indicacion de actuacion para un modelo TTS mayor (como `heyanzhuo/qwen3-tts-0.6b-march7-emotion`), y permite enrutar las frases de baja confianza a un director de mayor tamano. El modelo solo soporta ingles y chino, y no se especifica licencia en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida ShortConv + GQA (base LFM2) |
| Parametros totales | 354.483.968 (aprox. 354M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, IQ4_NL, Q8_0 (con fichero imatrix) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en `LiquidAI/LFM2-350M`, una arquitectura hibrida que combina convoluciones cortas (ShortConv) con atencion de consulta agrupada (GQA). El ajuste fino se realizo sobre un conjunto de 36.964 ejemplos de entrenamiento compuesto por tres fuentes: el dataset `heyanzhuo/dorian-gray-emotion-director` (5.776 ejemplos de entrenamiento en ingles y 494 de validacion aislados por capitulo), `heyanzhuo/march7-drama3-tts-clean` (27.617 clips de audiolibro en ingles y chino, con 1.539 de validacion) y 3.571 muestras equilibradas de las 12 emociones en chino y conversacional moderno en ingles y chino, aumentadas mediante `qwen3_8_27b_fp8` (con 240 muestras de validacion `val_zh_chat`).

El objetivo del ajuste es doble: clasificar la emocion vocal entre 12 categorias permitidas (`neutral`, `observational`, `warm`, `playful`, `tender`, `dry`, `firm`, `uneasy`, `tense`, `somber`, `angry`, `fearful`) y generar una indicacion de actuacion TTS concisa en formato `<mood> | <cue>`. La tasa de formato valido es del 100 %. Las cuantizaciones GGUF se calibraron con `llama-imatrix` sobre 840 muestras equilibradas en ingles y chino (12 emociones, formato ChatML, 160 fragmentos, PPL = 4,928). El modelo alcanza el mejor rendimiento en la epoca 2.

## Capacidades

- Clasificacion de emociones vocales en 12 categorias predefinidas.
- Generacion de indicaciones de actuacion vocal (voice-acting cues) de 3 a 8 palabras en formato `<mood> | <cue>`.
- Procesamiento de texto en ingles y chino.
- Generacion de salida estructurada con formato validado (100 % de tasa de formato valido).
- Enrutamiento selectivo por confianza: las predicciones de mayor confianza (top 50 %) superan la media del modelo de 2B en el conjunto `dorian-gray` (61,1 % frente a 54,7 %), lo que permite derivar las frases de baja confianza a un director mayor.
- Ejecucion en CPU ARMv9 sin GPU ni contencion con HTP (edge AI).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Direccion de TTS en audiolibros: el modelo clasifica la emocion de cada frase y genera la indicacion de actuacion que consume un modelo TTS mayor (por ejemplo, `heyanzhuo/qwen3-tts-0.6b-march7-emotion`), permitiendo una narracion expresiva sin intervencion manual.
- Enrutamiento selectivo en pipelines de audio: por su capacidad de estimar confianza, las frases con prediccion segura se resuelven localmente y las inciertas se derivan a un director de mayor tamano (`heyanzhuo/qwen-audiobook-director-lora`), optimizando coste y latencia.
- Ejecucion en dispositivos de borde: al ocupar unos 219 MB en `Q4_K_M` y correr en nucleos CPU ARMv9 de un Snapdragon 8 Gen 3 sin GPU, es adecuado para aplicaciones moviles o embebidas que necesitan direccion de voz local sin conexion.
- Procesamiento por lotes de guiones y dialogos: el modelo puede etiquetar grandes volumenes de texto en ingles y chino con emociones y cues, facilitando la revision y el control de calidad de guiones de doblaje o audiolibros.
- Asistente de doblaje y locucion: integrado en una herramienta de escritorio, sugiere la emocion y la indicacion de actuacion para cada linea, acelerando la produccion de contenido narrado.
- Prototipado rapido de personajes TTS: permite experimentar con las 12 emociones y sus cues asociados para definir el estilo vocal de un personaje antes de entrenar un modelo TTS especifico.
- Clasificacion de emociones en conversaciones: puede analizar turnos de dialogo en ingles y chino para etiquetar la emocion dominante, util en analisis de interacciones o moderacion de contenido.

## Benchmarks y rendimiento

Resultados de validacion publicados (mejor epoca 2):

| Benchmark | Acc | Macro-F1 | Top-2 | ECE | AUROC | cov50 Acc | cov70 Acc |
|---|---:|---:|---:|---:|---:|---:|---:|
| `dorian-gray` val (494, con contexto) | 0,4656 | 0,4314 | 0,6640 | 0,0780 | 0,7094 | 0,6113 | 0,5607 |
| `dorian-gray` val (494, frase unica) | 0,4534 | 0,4358 | 0,6397 | 0,0765 | 0,6856 | 0,5830 | 0,5405 |
| `march7-drama3` EN val (1.464) | 0,5854 | 0,5182 | 0,7678 | 0,0167 | 0,7263 | 0,7473 | 0,6800 |
| `zh_chat` balanced 12-mood val (240) | 0,4750 | 0,4743 | 0,6750 | 0,0452 | 0,7127 | 0,6250 | 0,5536 |

- Tasa de formato valido (`<mood> | <cue>`): 1,00 (100 %).
- Enrutamiento selectivo: el top 50 % de predicciones con mayor confianza alcanza un 61,1 % de precision en `dorian-gray`, frente al 54,7 % de la media del modelo de 2B sobre el conjunto completo.
- Rendimiento de inferencia en CPU ARMv9 (QC8650, `Q4_K_M`): 560 tok/s en prefill (pp) y 87 tok/s en generacion (tg).
- Perplejidad de la calibracion imatrix: PPL = 4,928 sobre 840 muestras en ingles y chino.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo esta disenado para CPU (ARMv9). En GPU, el peso en `Q4_K_M` es de unos 219 MB, por lo que cabe en cualquier GPU consumer con muy poca memoria.
- GPU recomendadas: no aplica para el caso de uso previsto; en caso de ejecutarse en GPU, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, con margen amplio (219 MB en `Q4_K_M`, 362 MB en `Q8_0`).
- Opciones de despliegue: llama.cpp (formato GGUF con imatrix), Ollama, y cualquier runtime compatible con GGUF; el modelo esta etiquetado como `endpoints_compatible`.
- Latencia y throughput estimados: en Snapdragon 8 Gen 3 (QC8650), nucleos CPU ARMv9 con `-dev none -ngl 0 -t 4`, 560 tok/s en prefill y 87 tok/s en generacion con `Q4_K_M`. No se dispone de datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `heyanzhuo/lfm2-350m-emotion-director` | 354M | No disponible | Acc 0,45-0,59 segun conjunto; formato valido 100 % | No disponible | Hugging Face (safetensors + GGUF) |
| `LiquidAI/LFM2-350M` (base) | 350M | No disponible | No disponible | No disponible | Hugging Face |
| `heyanzhuo/qwen3-tts-0.6b-march7-emotion` | 0,6B | No disponible | No disponible | No disponible | Hugging Face |
| `heyanzhuo/qwen-audiobook-director-lora` | 2B (referencia en la model card) | No disponible | Media en `dorian-gray` del 54,7 % | No disponible | Hugging Face |

El modelo se posiciona como un director rapido y ligero que complementa a los modelos TTS y directores de mayor tamano del mismo autor. No se dispone de datos de licencia ni de contexto para los modelos comparados.

## Limitaciones y advertencias

- La precision de clasificacion es moderada: la exactitud (Acc) oscila entre 0,45 y 0,59 segun el conjunto de validacion, por lo que no es adecuado como unico clasificador en escenarios que exijan alta precision.
- La licencia no esta especificada en la informacion disponible, lo que impide confirmar las condiciones de uso comercial.
- Solo soporta ingles y chino; no se garantiza el comportamiento en otros idiomas.
- La longitud de contexto no esta documentada, lo que limita el diseno de aplicaciones que requieran ventanas largas.
- El modelo esta especializado en clasificacion de emociones y generacion de cues TTS; no se dispone de informacion sobre otras capacidades (razonamiento, codigo, matematicas, tool calling).
- Las metricas de validacion se obtuvieron sobre conjuntos propios del autor; no hay evaluacion independiente ni benchmarks estandar publicados.
- El uso previsto es como director de voz en pipelines TTS; su salida debe interpretarse con un consumidor compatible con el formato `<mood> | <cue>`.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heyanzhuo/lfm2-350m-emotion-director
- Modelo base: https://huggingface.co/LiquidAI/LFM2-350M
- Modelo TTS asociado: https://huggingface.co/heyanzhuo/qwen3-tts-0.6b-march7-emotion
- Director de mayor tamano: https://huggingface.co/heyanzhuo/qwen-audiobook-director-lora
- Dataset: https://huggingface.co/datasets/heyanzhuo/dorian-gray-emotion-director
- Dataset: https://huggingface.co/datasets/heyanzhuo/march7-drama3-tts-clean
