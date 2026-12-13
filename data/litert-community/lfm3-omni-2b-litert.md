# litert-community/LFM3-Omni-2B-LiteRT

## Resumen

LFM3-Omni-2B-LiteRT es la conversión al runtime LiteRT-LM de Google del modelo multimodal LFM3-Omni-2B de Liquid AI, publicada por la comunidad litert-community. Se distribuye como un único archivo `.litertlm` de 3,23 GB que acepta texto, imagen y audio como entrada y devuelve texto, además de un conjunto de grafos TFLite y un runner en Python para generar salida de voz. El objetivo es claro: llevar un modelo any-to-any de 2,17 mil millones de parámetros a dispositivos móviles y edge sin depender de la nube.

El modelo base combina un decoder en int8 con encoders de visión y audio empaquetados dentro del mismo archivo, y está pensado para ejecutarse sobre CPU o GPU de teléfonos Android. Según la model card, en una Galaxy S26 con GPU y LiteRT-LM 0.18.1 alcanza 27,0 tokens/s de decodificación y reproduce exactamente las mismas respuestas que en un Mac en las 14 pruebas publicadas (28 de octubre de 2026).

La relevancia actual está en que permite integrar comprensión de imagen y audio, ASR y síntesis de voz en aplicaciones locales con un contexto de 4.096 tokens, sin servidores intermedios. Existen además paquetes precompilados AOT para NPU (Google Tensor G6 y Qualcomm SM8850) y una variante CPU int8 dinámica, lo que amplía el abanico de hardware compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-Omni-2B; decoder + encoders de visión y audio; empaquetado LiteRT-LM) |
| Parametros totales | 2,17 B (BF16 en el modelo base; decoder int8 en el `.litertlm`) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | int8 (decoder del `.litertlm`), float32 y float16 en grafos de visión/adaptador según dispositivo, variante CPU dynamic-int8 |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | `.litertlm` (LiteRT-LM), `.tflite` (grafos de voz), tokenizer.json |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base LiquidAI/LFM3-Omni-2B más allá de describirlo como un modelo any-to-any que lee texto, imágenes, vídeo y audio y responde en texto o voz. La conversión a LiteRT mantiene el decoder cuantizado a int8 y embebe los encoders de visión y audio dentro del archivo `.litertlm`, de modo que una sola pieza de 3,23 GB cubre las entradas multimodales. El audio de entrada se procesa en ventanas de 30 segundos.

La salida de voz se implementa con grafos TFLite independientes: un decoder de profundidad (`depth_step` y `depth_frame2`), un embedder de frame, un decoder de códec (12 frames o 1 frame por llamada) y una ventana de overlap-add. El grafo `depth_frame2` incorpora en su interior las tres pasadas y el muestreo de los 12 códigos, con temperatura 0,4 y penalización de repetición 1,2 como constantes. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto a partir de texto, imagen o audio (pipeline any-to-any).
- Comprensión de imágenes: descripción y respuesta a preguntas sobre una foto.
- Reconocimiento automático de habla (ASR) en inglés mediante prompt de sistema.
- Entrada de vídeo: el sample Android procesa los primeros 13 segundos (un fotograma por segundo con su audio).
- Salida de voz: TTS y respuestas habladas, incluyendo modo intercalado (pregunta hablada, respuesta hablada).
- Audio de entrada largo: lecturas en ventanas de 30 s mientras quepan en el contexto de 4.096 tokens (una grabación de 251 s cupo; una de 502 s no).
- Ejecución on-device en CPU y GPU; paquetes AOT para NPU Tensor G6 y Qualcomm SM8850.
- Soporte de tool calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Asistente de voz offline en móvil: el `.litertlm` responde en texto y los grafos de `speech/` generan la respuesta hablada, todo en el dispositivo, sin enviar audio a servidores. Adecuado por su tamaño de 3,23 GB y su decodificación a 27 tokens/s en GPU de gama alta.
- Transcripción de notas de voz: con `--audio speech.wav --system "Perform ASR in English."` se obtiene la transcripción; grabaciones de hasta 251 s caben en el contexto de 4.096 tokens.
- Descripción de imágenes para accesibilidad: el modo `--image photo.png` permite generar descripciones de fotos en local, útil en aplicaciones que no pueden subir imágenes a la nube.
- Respuestas habladas intercaladas en un chat de fotos y voz: el sample `photo_voice_chat` de litert-samples procesa un vídeo de 12 s y lo deja listo para preguntas en 11,0 s (Galaxy S26) o 23,6 s (Pixel 11 Pro), habilitando conversaciones multimodales en tiempo casi real.
- Lectura de documentos con audio: combinar entrada de imagen (captura de una página) y audio (pregunta dictada) para respuestas textuales en aplicaciones de productividad móvil.
- Pruebas de integración en CI con el runner de Python: `examples/run_omni.py --fixtures` ejecuta los 14 prompts de referencia con sus comprobaciones, lo que permite validar regresiones de la conversión LiteRT antes de desplegar en Android.
- Prototipado de TTS en escritorio: `--speech tts` genera un WAV a partir de texto usando los grafos de voz en un Mac, sin necesidad de hardware móvil.

## Benchmarks y rendimiento

| Prueba | Hardware / runtime | Resultado |
|---|---|---|
| Decodificación de texto | Galaxy S26 GPU, LiteRT-LM 0.18.1 | 27,0 tokens/s |
| Consistencia de respuestas | Galaxy S26 vs. Mac, 14 prompts | 14/14 idénticas |
| Vídeo de 12 s listo para preguntas | Galaxy S26 (encoder visión float32, GPU) | 11,0 s (media de 4 lecturas) |
| Vídeo de 12 s listo para preguntas | Pixel 11 Pro (encoder visión float16, GPU) | 23,6 s (media de 4 lecturas) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el `.litertlm` ocupa 3,23 GB; los grafos de voz suman aproximadamente 435 MB (depth), 198 MB (embed) y 152 MB por decoder de códec. El repositorio completo son 31,1 GB.
- GPU móviles medidas: Galaxy S26 (GPU y CPU) y Pixel 8a (GPU) para texto, imagen y audio; Pixel 11 Pro para vídeo y voz.
- NPU: paquetes precompilados AOT para Google Tensor G6 y Qualcomm SM8850; el `LFM3-Omni-2B_int8.litertlm` original es solo CPU/GPU.
- Consumer GPU de escritorio (RTX 4090, etc.): no disponible en la información proporcionada.
- Despliegue: runtime LiteRT-LM 0.18.1, runner de Python en `runner/`, ejemplo `examples/run_omni.py` y sample Android `photo_voice_chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 27,0 tokens/s en Galaxy S26 GPU; el bucle de voz corre en CPU y el decoder de profundidad puede ir en GPU (S26).
- Audio de entrada: WAV mono 16 bits a 16 kHz; la salida de voz acepta texto o una grabación de 30 s o menos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-LiteRT | 2,17 B | 4.096 tokens | Texto, imagen, audio, vídeo (13 s), salida de voz | lfm1.0 | LiteRT-LM, TFLite, paquetes NPU |
| LiquidAI/LFM3-Omni-2B | 2,17 B (BF16) | no disponible | Texto, imagen, vídeo, audio; respuesta en texto o voz | lfm1.0 | Pesos originales en Hugging Face |
| LiquidAI/LFM3-Omni-2B-GGUF | 2,17 B | no disponible | Igual que el base | lfm1.0 | GGUF para llama.cpp y similares |

No se dispone de datos de benchmarks comparativos con otros modelos any-to-any de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el campo `language` declara únicamente `en`; no hay soporte multilingüe documentado.
- Contexto limitado a 4.096 tokens: una grabación de 502 s no cupo en el contexto, según la propia model card.
- Audio de entrada restringido a ventanas de 30 s para respuestas de texto y a 30 s o menos para salida de voz.
- Vídeo limitado a los primeros 13 s (un fotograma por segundo con su audio) y solo mediante el sample Android.
- Licencia lfm1.0 con `license: other`: es necesario revisar el archivo LICENSE antes de uso comercial; la model card no detalla restricciones.
- El `.litertlm` original es solo CPU/GPU; el soporte NPU requiere paquetes AOT específicos para Tensor G6 y SM8850.
- El ejemplo crea un nuevo Engine por pregunta, lo que puede afectar a la latencia en producción si no se reutiliza.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- El runner de Python copia los grafos del decoder y embedder (2,05 GB) a `~/.cache/lfm3-omni-2b-litert/sections/`, lo que consume espacio adicional en disco.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM3-Omni-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Versión GGUF del modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF
- Licencia: https://huggingface.co/litert-community/LFM3-Omni-2B-LiteRT/blob/main/LICENSE
- Sample Android photo_voice_chat: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/photo_voice_chat
