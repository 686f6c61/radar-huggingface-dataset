# JackyHoCL/Qwen3.6-35B-A3B-Cantonese-Audio-exp

## Resumen

Qwen3.6-35B-A3B-Cantonese-Audio-exp es un modelo experimental (prueba de concepto) desarrollado por el usuario JackyHoCL que adapta el modelo base Qwen/Qwen3.6-35B-A3B para dotarlo de capacidad de comprensión de audio en cantonés. Se trata de un thinker multimodal que recibe audio directamente a través de la API de chat (campo `input_audio`), lo transcribe, lo interpreta y responde aprovechando el contexto conversacional. La arquitectura es un transformer multimodal con un codificador de voz AuT y una cola de audio entrenada, sobre un backbone de tipo MoE con aproximadamente 36.600 millones de parámetros totales.

El modelo se distribuye en formato FP8 y ocupa 72,5 GB en el repositorio, con pesos en safetensors. La versión actual es la v5 thinker, publicada el 28 de noviembre de 2026, que incorpora una pasada de entrenamiento para rechazo de habla no reconocible (permanece en silencio ante ruido puro y silencio en lugar de alucinar una transcripción). Sustituye a la versión 112501, retirada por regresiones en código y disciplina de rechazo.

Su relevancia radica en que valida la vía de "audio directo a thinker" para cantonés, un idioma con recursos limitados, sobre un modelo base de gran tamaño con capacidades de razonamiento y tool calling. No está pensado para producción: el propio autor lo posiciona como experimento de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MoE en el backbone, codificador de voz AuT y cola de audio entrenada) |
| Parametros totales | 36.604.013.040 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos distribuidos en FP8) |
| Idiomas soportados | Cantonés (audio y texto), inglés (evaluado en ASR), code-switching cantonés-inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer de tipo mixture-of-experts con unos 36.600 millones de parámetros totales. Sobre ese backbone se añade un front-end de audio compuesto por el codificador de voz AuT y una cola de audio entrenada, empaquetados en `audio.safetensors`. El adaptador de texto es un LoRA del lado textual, y siete filas especiales de audio están integradas en los pesos base. El repositorio conserva intactos los 1.560 tensores `mtp.*` y los 333 tensores `model.visual.*`, idénticos bit a bit al base FP8 original.

El entrenamiento combina ajuste supervisado (SFT) sobre datos de audio en cantonés con una pasada específica de rechazo de habla no reconocible. La versión 112501, retirada, mezclaba SFT mixto y mostraba regresiones en HumanEval (82,9 % frente al 95,7 % de la v5) y en disciplina de rechazo (50 % en Restraint & Refusal). El reentrenamiento limpio del 27 de noviembre de 2026, partiendo de la raíz v5, confirmó que la dirección de datos de aquella mezcla producía una regresión significativa en código (HumanEval 144 frente a 157, McNemar p = 0,0024) sin ganancia de conocimiento (GPQA +5,6 puntos, p = 0,11 sobre 198 ítems). El mecanismo se identificó en la composición de la mezcla: el 69 % de las filas de código eran soluciones aceptadas de programación competitiva, 941 de 1.749 sin `def` y con `isinstance` presente solo en el 1 %.

## Capacidades

- Reconocimiento automático de habla (ASR) en cantonés con ruta nativa `input_audio`, incluyendo transcripción y respuesta con contexto conversacional.
- Comprensión de audio con code-switching cantonés-inglés.
- Rechazo de habla no reconocible: permanece en silencio ante ruido puro y silencio en lugar de alucinar transcripciones.
- Generación de texto y razonamiento de tipo thinker heredado del modelo base.
- Generación de código: 95,7 % en HumanEval (157/164) en modo directo y greedy.
- Tool calling y function calling, evaluado con ToolEvalBench (82/100 en la v5).
- Capacidades de visión heredadas del base (tensores `model.visual.*` presentes e idénticos al base).
- Capacidades multilingües limitadas a los idiomas evaluados (cantonés, inglés).
- Modo de respuesta directa y modo con etiquetas think (el autor distingue ambos protocolos en sus evaluaciones).

## Casos de uso

- Transcripción de audio en cantonés para actas y subtitulado: el modelo procesa audio directamente vía `input_audio` y ofrece 2,27 % de CER macro en clips reales de Common Voice, adecuado para generar transcripciones de reuniones o contenido audiovisual en cantonés.
- Asistencia conversacional por voz en cantonés: integrado en una API de chat, mantiene contexto multi-turno y responde a consultas habladas, útil para asistentes de atención al cliente en mercados de habla cantonesa.
- Análisis de sesiones legislativas: con 12,60 / 13,85 % de CER en 800 clips reales de consejo legislativo y 62,0 / 68,3 % de recall en nombres propios, sirve para indexar y buscar intervenciones parlamentarias.
- Filtrado de audio ruidoso en pipelines de ASR: el rechazo de ruido (199/200 en ruido puro, 50/50 en silencio) permite descartar segmentos no válidos antes de procesar, reduciendo alucinaciones en producción.
- Prototipado de agentes de voz con tool calling: la combinación de entrada de audio y ToolEvalBench 82/100 permite construir agentes que reciben órdenes habladas y ejecutan funciones, siempre en fase de investigación.
- Evaluación de robustez frente a ruido: los datos de CER bajo ruido aditivo (39,3 / 25,4 / 19,4 / 12,0 % a SNR −3 / 0 / +5 / +10 dB) permiten caracterizar el rendimiento en entornos reales antes de desplegar.
- Investigación en adaptación de modelos grandes a idiomas de bajos recursos: sirve como referencia metodológica para estudiar el equilibrio entre ganancias de conocimiento y regresiones en código y rechazo.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| ASR cantonés, 20 clips reales no vistos (Common Voice, ruta nativa) | 2,27 % CER macro, 16/20 exactos a nivel de carácter |
| ASR retenido, 300 clips por conjunto: cantonés (cv22) | 7,60 % CER |
| ASR retenido, inglés (LibriSpeech) | 4,93 % WER |
| ASR code-switched | 16,64 % CER |
| Consejo legislativo real, 800 clips retenidos (val / test) | CER hablado 12,60 / 13,85; recall de nombres propios 62,0 / 68,3 % |
| Rechazo de habla no reconocible | ruido puro 199/200; silencio 50/50 |
| CER bajo ruido aditivo (SNR −3 / 0 / +5 / +10 dB) | 39,3 / 25,4 / 19,4 / 12,0 % (referencia en silencio 15,7 %) |
| GPQA Diamond, 198 preguntas, zero-shot CoT, greedy, modo directo | 49,5 % (base sin tocar: 50,5 %) |
| ToolEvalBench, 69 escenarios, seed 42 | 82/100 (base: 88/100) |
| HumanEval, 164 tareas, greedy, modo directo | 95,7 % (157/164) |
| Velocidad de decodificación | 46,7 tok/s con CUDA graphs; 8 peticiones en paralelo, TTFT p50 0,49 s |

El autor advierte que el GPQA de ~50 % frente al 86 % de la model card del base se debe al protocolo: la card usa few-shot con modo thinking, mientras que esta medición es zero-shot, greedy, modo directo y con tope de 2.048 tokens de respuesta (101 de 198 filas alcanzaron el tope también en el base).

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 72,5 GB en FP8; la inferencia requiere al menos ese espacio más overhead de activaciones y KV cache.
- GPU recomendadas: el autor midió sobre una única NVIDIA GB10 con 121 GB de memoria unificada. Para FP8 se necesitan GPUs con soporte de FP8 nativo (H100, H200, B200) o suficiente memoria unificada.
- GPU de consumo: no cabe en GPUs de consumo convencionales de 24 GB en FP8; se requeriría cuantización adicional no publicada en este repositorio.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles; el autor menciona una "serve recipe" propia al final de la model card. No se documentan vLLM, llama.cpp ni Ollama para este checkpoint.
- Latencia y throughput: 46,7 tok/s de decodificación con CUDA graphs activados; con 8 peticiones en paralelo, TTFT p50 de 0,49 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ASR cantonés | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Cantonese-Audio-exp (este) | 36,6 B | no disponible | 2,27 % CER (20 clips) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 36,6 B | no disponible | no soporta audio | apache-2.0 | Hugging Face |
| Alternativas de ASR cantonés dedicadas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el base es la más informativa: el modelo adaptado iguala el conocimiento de múltiples opciones (GPQA 49,5 % frente a 50,5 %) y cede algo de tool calling (82 frente a 88 en ToolEvalBench) a cambio de la capacidad de audio en cantonés. No se dispone de datos de otros modelos comparables de audio en cantonés en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de prueba de concepto: el autor lo posiciona explícitamente como no apto para producción.
- Regresión en tool calling frente al base: 82/100 frente a 88/100 en ToolEvalBench.
- El CER se degrada notablemente con ruido: hasta 39,3 % a SNR −3 dB frente al 15,7 % en silencio.
- El CER en code-switching (16,64 %) es sustancialmente peor que en cantonés puro (7,60 %).
- El recall de nombres propios en audio legislativo real es moderado (62,0–68,3 %), lo que limita su uso en dominios con terminología especializada.
- Riesgo de alucinación en transcripciones: mitigado parcialmente por la pasada de rechazo de ruido y silencio, pero no eliminado en audio con habla real degradada.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia apache-2.0: permite uso comercial, pero el estado experimental y las regresiones medidas desaconsejan su despliegue en producción.
- La versión 112501 está retirada y disponible solo en la etiqueta git `archive-112501`; no debe usarse como referencia de rendimiento.
- El protocolo de evaluación (zero-shot, greedy, modo directo, tope de 2.048 tokens) difiere del de la model card del base, por lo que las comparaciones de GPQA deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackyHoCL/Qwen3.6-35B-A3B-Cantonese-Audio-exp
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Versión retirada (etiqueta git): https://huggingface.co/JackyHoCL/Qwen3.6-35B-A3B-Cantonese-Audio-exp/tree/archive-112501
