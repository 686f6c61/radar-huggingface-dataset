# GoooIce/LoopLFM3-Omni-2B-ZH-Voice

## Resumen

LoopLFM3-Omni-2B-ZH-Voice es un ajuste fino del modelo multimodal LiquidAI/LFM3-Omni-2B (2.182 millones de parametros) orientado a sintesis de voz en mandarin continental, publicado por el usuario GoooIce bajo la licencia LFM Open License v1.0. El modelo parte de la base congelada de LiquidAI y anade dos modificaciones concretas: un adaptador de voz de 15,82 millones de parametros que desplaza el timbre hacia una voz masculina de aproximadamente 126 Hz sin herencia de acento extranjero, y una reparacion de bloqueos por coma integrada directamente en los pesos de las capas 0 y 1 del DepthDecoder.

La innovacion principal es la tecnica BaseRSI (Base Reweighted SwiGLU Interpolation), que reescribe 194 de las 8.448 neuronas SwiGLU (un 2,3 por ciento) del DepthDecoder para corregir el problema de estancamiento en frases con multiples comas, sin anadir hooks ni FLOPs adicionales en tiempo de inferencia. El modelo mantiene intactas las 24 capas del backbone linguistico, por lo que conserva las capacidades de texto, vision y ASR del modelo original, y solo modifica el camino de generacion de audio.

Se distribuye como un unico archivo `model.safetensors` de 4,19 GB que incluye tanto los pesos base como el adaptador y el tokenizador de audio. Esta pensado para despliegue en Apple Silicon mediante Metal con el runtime propio omni-rs, y para uso en Python via transformers. Su relevancia actual radica en que demuestra que es posible corregir fallos especificos de un modelo omni (en este caso, el estancamiento en pausas de habla) mediante edicion quirurgica de pesos, sin reentrenar el backbone ni anadir coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal omni (LFM3 Omni) con DepthDecoder para audio y adaptador loop-lfm3-v1 |
| Parametros totales | 2.182.749.440 (2,18 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (adaptador), FP16/BF16 (inferencia recomendada); no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | zh (mandarin continental), en |
| Licencia | LFM Open License v1.0 (other) |
| Formato de pesos | safetensors (un unico archivo de 4.193,6 MB) + loop_config.json + audio_tokenizer (140 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3 Omni de LiquidAI, un transformer multimodal con un backbone linguistico de 24 capas y un modulo DepthDecoder especifico para la generacion de tokens de audio. Sobre esta base congelada se aplican dos intervenciones. La primera es una destilacion de voz Loop (version v11_a92) que entrena un adaptador `loop-lfm3-v1` con rango LoRA 16 tanto en `core_lora_rank` como en `coda_lora_rank`, aplicado a las capas 18 a 23. Este adaptador, de 15,82 millones de parametros con T = 2, desplaza el timbre de la voz masculina por defecto hacia una voz de aproximadamente 126 Hz sin acento extranjero, partiendo del prompt limpio `Perform TTS in Chinese.` de la base.

La segunda intervencion es BaseRSI (Base Reweighted SwiGLU Interpolation), una reescritura in-place de 194 de las 8.448 neuronas SwiGLU del DepthDecoder en las capas 0 y 1. Como `Lfm3OmniDepthDecoder` establece `use_sandwich_norm = False`, la reescritura de las 96 + 1 neuronas menos activas por capa es algebraicamente exacta. Se anade una puerta de enrutamiento lineal (pendiente 14,0, umbral 0,50) que se activa en frames de silencio o pausa (route = 0,96-0,97, reduciendo el KL de pausa un 83,4 por ciento hacia el cursor T = 1 sin estancamiento) y permanece cerrada en habla voiced (route = 0,03-0,04, p95 <= 0,24, voiced_drift = 0,0079). La busqueda de linea de validacion conserva las capas L0 (peso 1,25) y L1 (peso 1,0) y rechaza automaticamente L2 (peso 0,0). No se documentan datos sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Sintesis de voz en mandarin continental con timbre masculino personalizado de aproximadamente 126 Hz y sin acento extranjero.
- Reparacion de bloqueos por coma en frases largas con multiples comas, integrada en los pesos sin coste adicional en inferencia.
- Generacion de texto y respuesta a preguntas (Text QA) conservada del modelo base.
- Capacidades de vision y reconocimiento automatico de voz (ASR) heredadas del modelo base, no modificadas por el ajuste.
- Sintesis de voz en ingles (EN Female TTS, 212,4 Hz) preservada segun las pruebas de retencion del autor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a chino y ingles.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Sintesis de voz para asistentes conversacionales en mandarin: el modelo genera audio natural con un timbre consistente y sin acento extranjero, adecuado para integraciones de atencion al cliente o asistentes de voz en produccion, usando el prompt `Perform TTS in Chinese.` y decodificacion greedy.
- Lectura de articulos y documentos largos en chino: la reparacion BaseRSI elimina los bloqueos en pausas de frases con multiples comas, lo que permite narrar textos con puntuacion compleja sin cortes ni silencios anormalmente largos.
- Audiolibros y contenido educativo: el timbre masculino estable de aproximadamente 126 Hz y la retencion de capacidades de texto permiten convertir material didactico o literario en audio con calidad consistente.
- Integracion en aplicaciones nativas de Apple Silicon: el runtime omni-rs con precision f16 en Metal alcanza 8 de 8 finalizaciones correctas y un CER del 3,30 por ciento, lo que lo hace apto para apps de escritorio o moviles en macOS.
- Generacion de avisos y anuncios por voz: la preservacion de Text QA permite construir un pipeline en el que el modelo responde a una consulta de texto y sintetiza la respuesta en audio en una sola pasada.
- Pruebas de retencion multimodal: al mantener intactos los caminos de texto, vision y ASR, el modelo puede usarse para validar que un ajuste de voz no degrada las capacidades generales del modelo base.
- Prototipado de voces personalizadas con consentimiento: el adaptador de voz se entreno con consentimiento explicito del donante, lo que sirve como referencia para proyectos de clonacion de voz etica.

## Benchmarks y rendimiento

| Suite de evaluacion | Antes de BaseRSI (v11_a92) | Despues de BaseRSI-DD (esta version) | Significacion / notas |
|---|---|---|---|
| TEST_20 multi-coma retenido (PyTorch BF16) | EOS 10/20 (50,0%), CER 32,11%, cos 0,9477 | EOS 20/20 (100,0%), CER 6,10%, cos 0,9753, F0 128,3 Hz | dEOS +50,0 pp (p = 0,0005), dCER -26,01 pp (p = 0,0002) |
| Rust Metal nativo `--precision f16` (8 frases) | Bloqueos por coma en frases largas | EOS 8/8 (100%), CER 3,30% (6/8 al 0,0%), cos 0,9750, F0 126,7 Hz | Frases de tres comas zh_03, zh_12 y ext_04 con 0,0% CER y reason=stop |
| Rust Metal nativo `--precision f32` (8 frases) | — | EOS 7/8, CER 10,33%, cos 0,9635, F0 125,2 Hz | dev-read-01 alcanzo reason=limit en greedy f32; las otras 7 terminaron con stop |
| Retencion de capacidad general (Rust Metal f16) | — | EN Female TTS 212,4 Hz / stop; Text QA 2/2 exacto | El DepthDecoder es solo de audio; el camino de texto, vision y ASR no se modifica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 4,19 GB en safetensors; en FP16 se requiere aproximadamente 4,4 GB de memoria para los pesos, mas overhead de activaciones y del tokenizador de audio.
- GPU recomendadas: el autor valida el despliegue en Apple Silicon con Metal (precision f16 recomendada). Para GPU NVIDIA no se documentan pruebas; por tamano, una RTX 4090 (24 GB) o superior seria suficiente, aunque no esta verificado.
- Cabe en GPU consumer: si, por el tamano de 2,18 mil millones de parametros, cabe en GPUs consumer con 8 GB o mas de VRAM en FP16, aunque no se aportan mediciones.
- Opciones de despliegue: runtime nativo omni-rs (Rust, Metal en Apple Silicon) y CLI interactivo en Python via transformers (`experiments/looplfm3/zh_voice_chat.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| LoopLFM3-Omni-2B-ZH-Voice | 2,18 mil millones | no disponible | zh, en | LFM Open License v1.0 | Ajuste de voz y reparacion de comas sobre LFM3-Omni-2B |
| LiquidAI/LFM3-Omni-2B (modelo base) | 2,18 mil millones | no disponible | zh, en | LFM Open License v1.0 | Modelo omni original; el ajuste congela su backbone |
| LoopLFM3-Omni-2B (modelo hermano) | no disponible | no disponible | no disponible | no disponible | Version del mismo autor orientada a razonamiento multimodal general |

No se dispone de datos de benchmarks comparativos con otros modelos de sintesis de voz en la informacion proporcionada.

## Limitaciones y advertencias

- En decodificacion greedy con `--precision f32` puede producirse alargamiento vocálico ocasional en frases cortas (7 de 8 finalizaciones correctas frente a 8 de 8 en f16, que es el ajuste recomendado).
- El modelo esta limitado a chino (mandarin continental) e ingles; no se documenta soporte para otras lenguas.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas de sesgo ni de alucinacion en la informacion proporcionada.
- La licencia LFM Open License v1.0 impone obligaciones de aviso de modificacion (seccion 4(b)); es necesario revisar los terminos para uso comercial.
- Uso etico de la voz: el modelo se entreno con consentimiento explicito del donante de voz; no debe usarse para suplantacion, fraude ni clonacion de voz sin consentimiento.
- El modelo depende del runtime omni-rs para el rendimiento validado; el soporte en otros frameworks no esta verificado.
- La reparacion BaseRSI solo afecta al DepthDecoder de audio; no corrige posibles fallos en el camino de texto o vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GoooIce/LoopLFM3-Omni-2B-ZH-Voice
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio omni-rs: https://github.com/GoooIce/omni-rs
- Script de destilacion de voz: https://github.com/GoooIce/omni-rs/blob/main/experiments/looplfm3/train_looplfm3_zh_voice_distill.py
- Script de reparacion de comas: https://github.com/GoooIce/omni-rs/blob/main/experiments/looplfm3/apply_basersi_comma_repair.py
- Modelo hermano en Hugging Face: https://huggingface.co/GoooIce/LoopLFM3-Omni-2B
- Modelo hermano en ModelScope: https://modelscope.cn/models/goooice/LoopLFM3-Omni-2B
