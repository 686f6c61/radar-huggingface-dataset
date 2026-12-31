# baker76/voicegen-models

## Resumen

`baker76/voicegen-models` no es un modelo entrenado por su autor, sino un repositorio de distribucion de conversiones a ONNX de dos familias de modelos de sintesis de voz: VoxCPM2 (de OpenBMB) y Qwen3-TTS 12Hz 1.7B (de Qwen, en sus variantes Base y VoiceDesign). El objetivo es ejecutar text-to-speech y clonacion de voz en ONNX Runtime sin dependencia de Python, para integrarse en voicegen (una herramienta de linea de comandos en C++) y en las aplicaciones Voice Maker y Video Maker del mismo autor.

El repositorio ocupa 33,4 GB y agrupa nueve carpetas con distintos niveles de cuantizacion por modelo. Cada carpeta incluye los grafos ONNX necesarios (language model, diffusion head o talker, codificador y decodificador de codec, tokenizador y un fichero de configuracion `voicegen.json`). La licencia declarada es Apache-2.0, heredada de los checkpoints originales, y el pipeline es `text-to-speech`.

Su relevancia practica es de despliegue: ofrece builds reproducibles en INT8, INT4 y FP16 con informes de fidelidad frente al modelo en FP32, lo que permite ejecutar TTS de alta calidad en CPU o en GPU de consumo sin entorno Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM2 (language model + diffusion head DiT + AudioVAE) y Qwen3-TTS 12Hz 1.7B (text embed + talker + code predictor + codec decoder), exportados a ONNX |
| Parametros totales | 1,7B en Qwen3-TTS 12Hz 1.7B; no disponible para VoxCPM2 |
| Parametros activos | no disponible (no se indica si son MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (MatMulNBits, bloques de 32), INT4 (LLM en 4 bits, encoder local y DiT en 8 bits), FP16, FP32; AudioVAE siempre en FP32 |
| Idiomas soportados | Qwen3-TTS: 10 idiomas (24 kHz); VoxCPM2: no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`lm.onnx`, `dit.onnx`, `vae_encoder.onnx`, `vae_decoder.onnx`, `text_embed.onnx`, `talker.onnx`, `code_predictor.onnx`, `codec_decoder.onnx`) + `tokenizer.json` / `qwen.tiktoken` + `voicegen.json` |

## Arquitectura y entrenamiento

Los modelos originales no fueron entrenados ni ajustados por baker76: cada carpeta es una conversion directa del checkpoint de origen, con su model card original en `MODEL_README.md`. VoxCPM2 se exporta como un language model (`lm.onnx`), una cabeza de difusion DiT (`dit.onnx`) y un AudioVAE con encoder y decoder separados, siempre en FP32. Qwen3-TTS se exporta descompuesto en embedding de texto, talker, predictor de codigos y decoder de codec; las carpetas de "Base" incluyen ademas el encoder de codec y el encoder de hablante para clonacion.

La conversion se realiza con `tools/export_qwen3_tts.py` y se valida con `tools/verify_qwen3_tts.py`, que comprueba que en FP32 cada grafo coincide con el modelo PyTorch original. No se aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO, porque el autor no entrena ningun modelo.

## Capacidades

- Sintesis de voz (text-to-speech) con salida a 24 kHz en Qwen3-TTS.
- Clonacion de voz a partir de una grabacion o de un fichero de voz `.vgv` (variante Qwen3-TTS Base).
- Diseno de voz a partir de una descripcion textual (variante Qwen3-TTS VoiceDesign).
- Soporte multilingue en Qwen3-TTS: 10 idiomas.
- Ejecucion en ONNX Runtime sin Python, con variantes optimizadas para CPU y para CUDA (`*-fp16io`).
- Cuantizacion configurable por precision (INT8, INT4, FP16, FP32) con fidelidad documentada.
- No se mencionan tool calling, function calling, agentes, vision ni audio de entrada distinto de la grabacion de referencia para clonacion.

## Casos de uso

- Integracion en una CLI en C++: voicegen puede cargar los ficheros `voicegen.json` y los grafos ONNX y generar audio sin arrancar un entorno Python, lo que simplifica el empaquetado y el despliegue en escritorio.
- Clonacion de voz en aplicaciones de escritorio: la variante Qwen3-TTS 1.7B Base, con encoder de codec y encoder de hablante incluidos, permite generar voz personalizada a partir de una muestra de audio grabada por el usuario.
- Generacion de voces por descripcion en herramientas de creacion de video: la variante VoiceDesign permite crear una voz nueva a partir de una descripcion en texto, util en Voice Maker y Video Maker para locuciones sin necesidad de muestras previas.
- Servidores de TTS en CPU: las carpetas `*-int8` (3,2-3,5 GB) estan orientadas explicitamente a CPU, lo que permite servir sintesis de voz en maquinas sin GPU con un consumo de memoria moderado.
- Inferencia en GPU de consumo: las variantes `*-int8-fp16io` y `voxcpm2-fp16` (3,0-5,0 GB) estan pensadas para CUDA, con pesos en 8 o 16 bits y entradas/salidas en FP16.
- Doblaje y localizacion multilingue: Qwen3-TTS cubre 10 idiomas a 24 kHz, adecuado para generar locuciones en varios idiomas con una misma voz clonada.
- Entornos con restricciones de memoria: la variante `voxcpm2-int4` (2,6 GB) es la mas pequena y esta pensada para contextos donde el espacio o la RAM son limitados.

## Benchmarks y rendimiento

El autor publica una evaluacion de fidelidad frente al modelo en FP32 con 63 patches en modo teacher-forced:

| Modelo | Condicionamiento DiT (coseno medio / minimo) | Error relativo | Decisiones de parada cambiadas |
|---|---|---|---|
| int8 | 0,99981 / 0,99964 | 1,9% | 0 de 63 |
| int4 (DiT en int8) | 0,99663 / 0,99214 | 8,2% | 0 de 63 |

En ejecucion libre ("free-running"), todas las precisiones produjeron habla transcrita palabra por palabra por Whisper en ingles, chino, diseno de voz y clonacion, con duraciones dentro del 3% respecto a FP32.

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje o razonamiento.

## Requisitos de hardware

- VRAM/RAM estimada por variante: 2,6 GB (`voxcpm2-int4`), 3,0 GB (`voxcpm2-int8-fp16io`), 3,1-3,2 GB (`qwen3-tts-1.7b-voicedesign-int8*`), 3,4-3,5 GB (`qwen3-tts-1.7b-base-int8*` y `voxcpm2-int8`), 5,0 GB (`voxcpm2-fp16`), 9,5 GB (`voxcpm2-fp32`). Son tamanos de pesos; no se indica el pico de memoria en ejecucion.
- GPU recomendadas: no se especifica un modelo concreto; las variantes `-fp16io` y `fp16` estan marcadas para CUDA y el resto para CPU.
- Cabe en GPU de consumo: si, las variantes de 2,6 a 5,0 GB son compatibles con GPUs de consumo de 8 GB o mas, siempre que el pico de memoria en ejecucion no supere el tamanio de los pesos (no documentado).
- Opciones de despliegue: ONNX Runtime (unica runtime mencionada), con integracion via voicegen (CLI en C++). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `baker76/voicegen-models` (conversiones ONNX) | 1,7B en Qwen3-TTS; no disponible en VoxCPM2 | no disponible | Fidelidad frente a FP32: error relativo 1,9% (int8) y 8,2% (int4) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `openbmb/VoxCPM2` (original) | no disponible | no disponible | Referencia FP32 | Apache-2.0 (heredada) | Hugging Face |
| `Qwen/Qwen3-TTS-12Hz-1.7B-Base` (original) | 1,7B | no disponible | Referencia FP32 | Apache-2.0 (heredada) | Hugging Face |
| `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign` (original) | 1,7B | no disponible | Referencia FP32 | Apache-2.0 (heredada) | Hugging Face |

La diferencia principal frente a los originales es el formato: este repositorio ofrece grafos ONNX cuantizados y ejecutables sin Python, a cambio de posibles perdidas de precision cuantificadas en la tabla anterior.

## Limitaciones y advertencias

- El autor no entrena ni ajusta los modelos: cualquier limitacion de VoxCPM2 o Qwen3-TTS se hereda sin cambios.
- Las metricas publicadas son de fidelidad frente a FP32, no de calidad perceptual subjetiva ni de comparacion con otros TTS.
- El repositorio no indica los idiomas soportados por VoxCPM2 (solo los 10 idiomas de Qwen3-TTS).
- No se documenta el pico de memoria en ejecucion, solo el tamanio de los pesos, por lo que las estimaciones de VRAM pueden quedarse cortas.
- El repositorio tiene 0 descargas y 0 likes y fue creado en noviembre de 2026; no hay evidencia de uso en produccion por terceros.
- La clonacion de voz tiene implicaciones legales y eticas (suplantacion, consentimiento del hablante); la licencia Apache-2.0 no exime de esas obligaciones.
- No se indica si el AudioVAE en FP32 limita el ahorro de memoria de las variantes cuantizadas.
- No hay informacion sobre sesgos, tasas de alucinacion o comportamiento en entradas fuera de dominio.

## Enlaces

- Repositorio: https://huggingface.co/baker76/voicegen-models
- VoxCPM2 (OpenBMB): https://huggingface.co/openbmb/VoxCPM2
- Coleccion Qwen3-TTS: https://huggingface.co/collections/Qwen/qwen3-tts
- Qwen3-TTS 12Hz 1.7B Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Qwen3-TTS 12Hz 1.7B VoiceDesign: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
