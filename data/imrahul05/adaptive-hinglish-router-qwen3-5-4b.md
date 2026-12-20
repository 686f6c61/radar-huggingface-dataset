# imrahul05/adaptive-hinglish-router-qwen3.5-4b

## Resumen

Adaptive Hinglish Router es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por Rahul Kumar (imRahul05) en el marco del reto Anvita x Adaption en HackCulture. Su funcion es clasificar transcripciones de voz (ASR) en una de tres categorias de idioma: `hindi`, `english` o `hinglish`, devolviendo una unica palabra como respuesta. Resuelve un problema concreto de los productos de voz en la India: enrutar cada transcripcion hacia el pipeline downstream adecuado (hindi, ingles o code-mixed) cuando un router ligero de primera pasada no tiene suficiente confianza.

El modelo se entrena mediante SFT con LoRA (rango 32) sobre 1.434 utterances sinteticas generadas con asistencia de IA a partir de una especificacion de etiquetado, cubriendo 17 dominios (banca/UPI, reparto, transporte, telecomunicaciones, salud, compras, etc.) en escritura latina, devanagari y mixta. La evaluacion se realiza sobre un conjunto de test sintetico de 210 utterances, donde el adaptador alcanza un 99,5 % de exactitud y un 98,3 % en el subconjunto dificil, frente al 66,2 % del modelo base sin ajuste.

Es relevante ahora porque demuestra un patron de despliegue barato y reproducible: un router de regresion softmax sin dependencias como primera pasada y este adaptador como ruta de escalado para los casos ambiguos, todo con licencia MIT para el adaptador y el dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen/Qwen3.5-4B) con adaptador LoRA |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA ocupa 0,2 GB en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi, ingles y hindi-ingles code-mixed (Hinglish) en escritura latina, devanagari y mixta |
| Licencia | MIT para el adaptador y el dataset; el modelo base conserva su propia licencia |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 montado sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. Los modulos objetivo del adaptador son las proyecciones q, k, v, o, gate, up y down; la torre de vision queda excluida. El entrenamiento se realizo con AutoScientist SFT en la plataforma Adaption, con hiperparametros de learning rate, batch size y epocas fijados por la propia plataforma.

Los datos de entrenamiento son 1.434 utterances sinteticas escritas con asistencia de IA a partir de una especificacion de etiquetado (`spec/LABEL_SPEC.md`), repartidas en 17 dominios y balanceadas entre las tres etiquetas, con comprobacion de fuga entre train y test. Un paso previo de Adaptive Data modifico 142 de las 1.434 etiquetas, en su mayoria por criterio de escritura, por lo que todas se restauraron a su valor original antes del SFT. El conjunto de test (210 utterances, con un subconjunto dificil de 60) se escribio por separado y nunca se edito para mejorar las puntuaciones.

## Capacidades

- Clasificacion de idioma en tres clases (`hindi`, `english`, `hinglish`) a partir de una unica utterance.
- Manejo de escritura latina, devanagari y mixta, incluida la variante en minusculas propia de las transcripciones ASR.
- Respuesta en formato de una sola palabra, adecuada para enrutamiento automatico.
- Funciona como ruta de escalado para utterances en las que el router de referencia (regresion softmax) no supera el umbral de confianza.
- Capacidad multilingue limitada a hindi, ingles y su mezcla.
- No soporta tool calling, agentes, vision, audio ni generacion libre: el prompt de entrenamiento restringe la salida a la etiqueta.

## Casos de uso

- Enrutamiento de transcripciones ASR en productos de voz indios: cada transcript se envia al pipeline de hindi, ingles o code-mixed segun la etiqueta devuelta, reduciendo errores de idioma en la fase de comprension.
- Escalado selectivo desde un router ligero: el router de regresion softmax resuelve los casos con confianza (97,4 % de exactitud en no escalados con tau = 0,80) y solo el 9,0 % restante pasa a este adaptador, bajando el coste computacional.
- Investigacion sobre identificacion de idioma en habla code-mixed: el modelo y su dataset MIT permiten reproducir experimentos de clasificacion hindi-ingles con escritura mixta.
- Docencia sobre fine-tuning con LoRA: el repositorio incluye especificacion de etiquetado, dataset en CSV/JSONL y configuracion del adaptador, util como ejemplo completo de SFT.
- Clasificacion previa en pipelines de atencion al cliente: separar consultas en hindi, ingles o Hinglish antes de aplicar modelos de respuesta o plantillas especificas por idioma.
- Filtrado y analisis de corpus: etiquetar grandes volumenes de transcripciones sinteticas o de prueba para construir conjuntos de evaluacion por idioma.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test sintetico de 210 utterances, con exact match sobre la respuesta de una palabra tras pasar a minusculas y recortar espacios.

| Sistema | Exactitud | Macro F1 | Exactitud subconjunto dificil |
|---|---|---|---|
| Baseline (devanagari -> hindi, resto -> english) | 50,0 % | 0,394 | 50,0 % |
| Baseline 2: escritura + listas de palabras clave | 69,0 % | 0,680 | 66,7 % |
| Router de referencia (regresion softmax) | 94,3 % | 0,943 | 88,3 % |
| Router de referencia con escalado (tau = 0,80) | 97,4 % en no escalados, 9,0 % escalados | No disponible | No disponible |
| Qwen/Qwen3.5-4B sin fine-tune | 66,2 % | 0,673 | 58,3 % |
| Este modelo (Qwen/Qwen3.5-4B + LoRA) | 99,5 % | 0,995 | 98,3 % |

Resultados por clase de este modelo: recall de english 100 % (70/70), hindi 100 % (70/70), hinglish 98,6 % (69/70). El informe de entrenamiento de Adaption (win rate 55 frente a 45, validation loss 0,007) no es exactitud de test y se mantiene separado de la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al partir de un modelo base de 4B, la inferencia en precision completa requiere del orden de 8-10 GB y en cuantizacion de 4 bits alrededor de 2-3 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: el autor indica que el entrenamiento y la evaluacion se realizaron en una GPU T4 gratuita de Kaggle, lo que sugiere que el adaptador y la inferencia caben en GPUs de gama media.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas en cuantizacion; no hay datos publicados de latencia ni throughput.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaptive Hinglish Router (este modelo) | Base 4B + LoRA rango 32 | No disponible | 99,5 % exactitud en test sintetico | MIT (adaptador) | Hugging Face |
| Qwen/Qwen3.5-4B sin fine-tune | 4B | No disponible | 66,2 % exactitud en el mismo test | Licencia del modelo base | Hugging Face |
| Router de referencia (regresion softmax) | No aplica (modelo ligero) | No aplica | 94,3 % exactitud; 97,4 % con escalado | No disponible | GitHub del autor |
| Baseline escritura + palabras clave | No aplica | No aplica | 69,0 % exactitud | No disponible | No disponible |

No se han identificado otros adaptadores publicados especificamente para clasificacion hindi-ingles code-mixed en la informacion disponible.

## Limitaciones y advertencias

- Datos exclusivamente sinteticos: no se usaron transcripciones de voz reales, por lo que el ruido ASR, los acentos y las muletillas solo estan aproximados.
- Conjunto de test tambien sintetico: la exactitud real en produccion sera inferior al 99,5 % reportado.
- Frontera de etiquetas difusa: decidir si "hindi con prestamos del ingles" es hindi o hinglish es una decision de criterio.
- Variacion regional y social: los datos reflejan la redaccion de la especificacion y del proceso de generacion asistida, y pueden infrarrepresentar variedades regionales.
- Formato de salida: al ser un modelo generativo, puede responder ocasionalmente algo distinto a las tres etiquetas; el codigo downstream debe validar la respuesta.
- Fuera de alcance: otros idiomas, otros pares code-mixed (tamil-ingles, bengali-ingles), traduccion, transcripcion o cualquier tarea generativa mas alla de la etiqueta.
- Uso etico: no debe emplearse para inferir identidad, origen, educacion o capacidad de una persona a partir de su forma de hablar.
- Decisiones de alto impacto: no usar sin ruta de respaldo humana, dado que el entrenamiento y la evaluacion son solo sinteticos.
- Licencia: el adaptador y el dataset son MIT, pero el modelo base Qwen/Qwen3.5-4B conserva su propia licencia, que debe revisarse para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/imrahul05/adaptive-hinglish-router-qwen3.5-4b
- Repositorio GitHub: https://github.com/imRahul05/adaptive-hinglish-router
- Notebook de Kaggle: https://www.kaggle.com/code/imrahul05/notebook7877e7d813
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
