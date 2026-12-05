# audio-cpp/audio.cpp-gguf

## Resumen

audio.cpp-gguf es un repositorio de conversiones nativas al formato GGUF de un amplio conjunto de modelos de audio (text-to-speech, reconocimiento automático del habla, conversión de voz, separación de fuentes, diarización de hablantes y generación musical), empaquetadas para su uso con el runtime audio.cpp. Lo mantiene el proyecto audio.cpp (autor de la organización audio-cpp), no es un modelo entrenado desde cero sino una colección de pesos cuantizados derivados de decenas de modelos base de terceros (Qwen3-TTS, IndexTTS, Kokoro-adjacent, Kitten TTS, Chatterbox, VibeVoice, Parakeet, entre otros).

El repositorio tiene un tamaño de 1.710,6 GB y acumula más de 10,5 millones de descargas, lo que refleja su uso como puerta de entrada práctica para desplegar modelos de audio en local con un único runtime. Cada subdirectorio corresponde a una familia de audio.cpp y ofrece distintas precisiones (F32, BF16, F16, Q8, Q4_0, Q4_K) según el modelo original.

La ficha se centra en el paquete como artefacto de distribución: su valor está en la interoperabilidad con audio.cpp y en la variedad de tareas cubiertas, no en una arquitectura única. El campo "parámetros totales" de safetensors (16.578.590) corresponde a un componente concreto del repo, no al conjunto agregado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Múltiples (transformer, codec neuronal, conformer, U-Net según el modelo base); runtime audio.cpp |
| Parámetros totales | 16.578.590 (dato safetensors de un componente; el repo agrega decenas de modelos) |
| Parámetros activos | no disponible (no es un MoE único) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F32, BF16, F16, Q8, Q4_0, Q4_K (según paquete) |
| Idiomas soportados | no disponible (variable por modelo base; incluye multilingual, griego, japonés, francés, etc.) |
| Licencia | other (cada paquete hereda la licencia del modelo original: MIT, Apache-2.0, CC-BY-4.0, CC-BY-NC-4.0, BSD-3-Clause, no comercial, etc.) |
| Formato de pesos | GGUF (nativo audio.cpp) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado de forma unificada. Cada directorio del repo es una conversión GGUF de un modelo base distinto, con su propia arquitectura: TTS basados en transformer con codec de audio (Qwen3-TTS, IndexTTS-2, dots.tts, CosyVoice3), ASR de tipo conformer/CTC o transducer (Parakeet, Canary, Citrinet, Cohere Transcribe), separadores de fuentes tipo RoFormer (BS-RoFormer, Mel-Band RoFormer), modelos de restauración y superresolución (AudioSR, MossFormer2 SR/SE), diarización (Sortformer) y generación musical (ACE-Step, Stable Audio 3). El runtime audio.cpp implementa las capas y operaciones necesarias para cargar cada layout GGUF.

El "entrenamiento" es el de los modelos originales; este repo solo realiza conversión de formato y cuantización. La model card indica que los paquetes convertidos y cuantizados se validan con métricas automáticas, pero advierte que la calidad percibida por oyentes humanos puede diferir, por lo que recomienda validar el paquete, backend y ruta concretos antes de usarlos en producción. No se documentan tokens de entrenamiento, composición de dataset ni fases de RLHF/DPO en esta información.

## Capacidades

- Síntesis de voz (text-to-speech) con múltiples familias: Qwen3-TTS (Base, CustomVoice, VoiceDesign), IndexTTS-2/2.5, dots.tts, CosyVoice3, Chatterbox, Kitten TTS, MOSS-TTS, entre otras.
- Reconocimiento automático del habla (ASR): Parakeet, Canary, Citrinet, Cohere Transcribe, GigaAM, VibeVoice-ASR, Qwen3-ASR.
- Conversión de voz (voice conversion) y clonación de voz (M5-TTS VoiceClone, MeanVC2, SeedVC).
- Text-to-audio y audio-to-audio (efectos de sonido, Foley con ControlFoley, MOSS-SoundEffect).
- Separación de fuentes y stems (BS-RoFormer, Mel-Band RoFormer, MossFormer2 SS).
- Diarización de hablantes (Sortformer 4spk).
- Restauración, mejora y superresolución de audio (MossFormer2 SR/SE, AudioSR).
- Generación musical (ACE-Step 1.5, Stable Audio 3).
- Alineación forzada (Qwen3-ForcedAligner).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente multi-paso: no disponible.
- Capacidades multilingües: variable por modelo base (hay paquetes multilingües y específicos de griego, francés, japonés, etc.).

## Casos de uso

- Síntesis de voz en local para asistentes: cargar un paquete Qwen3-TTS o Kitten TTS en audio.cpp y generar locuciones sin depender de APIs en la nube, con control de voz mediante VoiceDesign o CustomVoice.
- Transcripción de reuniones y audio de archivo: usar los paquetes Parakeet, Canary o Cohere Transcribe para ASR offline con cuantización Q8, reduciendo VRAM frente a F32.
- Doblaje y clonación de voz: emplear M5-TTS-50M-VoiceClone o MeanVC2 para convertir la voz de un hablante en otro idioma manteniendo el timbre, útil en localización de contenido.
- Producción musical asistida: ACE-Step 1.5 en BF16/Q8 para generar acompañamientos o stems, y BS-RoFormer para separar pistas de una mezcla existente antes de remezclar.
- Limpieza de audio para podcast: MossFormer2 SE y SR para eliminar ruido y elevar la frecuencia de muestreo a 48 kHz en un pipeline previo a la publicación.
- Diarización de entrevistas: Sortformer 4spk para etiquetar quién habla en grabaciones de hasta cuatro participantes, combinado con ASR para obtener transcripciones atribuidas.
- Efectos de sonido para videojuegos: ControlFoley o MOSS-SoundEffect para generar Foley sincronizado con eventos visuales.
- Investigación en procesamiento de audio: comparar precisiones (F32 vs Q8 vs Q4) sobre el mismo modelo base para medir el impacto de la cuantización en métricas objetivas y perceptuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende del paquete. Los modelos pequeños (Kitten TTS mini, phonon-40m, M5-TTS-50M, MOSS-TTS-Nano-100M) caben en GPUs de consumo con pocos GB; los grandes (MiniMax-H3, VibeVoice-ASR-Streaming-7B, personaplex-7b, higgs-audio-v3-tts-4b, Voxtral-Mini-4B) requieren GPUs de 16-24 GB o superiores en BF16.
- GPU recomendadas: RTX 3060/4060 para paquetes pequeños en Q8; RTX 4090 o A100/H100 para los paquetes BF16 de mayor tamaño y para lotes grandes.
- Cabe en GPU de consumo: sí para la mayoría de paquetes cuantizados Q4/Q8 de modelos por debajo de ~2B; los de 4-7B necesitan 16 GB o más.
- Opciones de despliegue: runtime audio.cpp (requerido para estos GGUF); no se indica compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo / paquete | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| audio.cpp-gguf (este repo) | Colección GGUF multi-tarea | Variable por paquete | no disponible | other (heredada por paquete) | Hugging Face, runtime audio.cpp |
| Qwen3-TTS-12Hz-1.7B (original) | TTS | 1,7B | no disponible | según model card original | Hugging Face, transformers |
| Chatterbox (original) | TTS | no disponible | no disponible | MIT | Hugging Face |
| Parakeet-TDT-0.6B-v3 (original) | ASR | 0,6B | no disponible | según model card original | Hugging Face, NeMo |

La comparativa directa es limitada porque este repositorio agrega decenas de modelos de categorías distintas; la alternativa real es usar cada modelo original con su framework nativo (transformers, NeMo, etc.) frente a la versión GGUF ejecutada en audio.cpp.

## Limitaciones y advertencias

- No es un modelo único: los parámetros, idiomas y licencias varían por subdirectorio; hay que consultar la tabla de la model card para cada paquete.
- Licencias heterogéneas: algunos paquetes son no comerciales (Breeze-TTS-2, CrisperWhisper2.0, ControlFoley CC-BY-NC-4.0) y otros tienen procedencia no documentada (BS-RoFormer-ep368); verificar antes de uso comercial.
- La cuantización puede degradar la calidad percibida; la model card recomienda validación humana del paquete y backend concretos.
- Riesgo de alucinación y artefactos en TTS/ASR: posible pronunciación incorrecta, omisión de palabras o transcripciones erróneas, especialmente en audio ruidoso o idiomas minoritarios.
- Idiomas soportados no documentados de forma agregada; la cobertura depende del modelo base.
- Dependencia del runtime audio.cpp: no se garantiza interoperabilidad con otros motores GGUF.
- Tamaño del repo (1,7 TB): la descarga completa es inviable en muchos entornos; conviene descargar solo el subdirectorio necesario.
- Sesgos: no documentados en esta información; heredados de los datasets de cada modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/audio-cpp/audio.cpp-gguf
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
- Guía GGUF de audio.cpp: https://github.com/0xShug0/audio.cpp/blob/main/docs/gguf.md
- Referencia de licencias de modelos: https://github.com/0xShug0/audio.cpp/blob/main/docs/model_licenses.md
- Licencia Breeze-TTS-2: https://huggingface.co/BreezeBlue/Breeze-TTS-2/blob/main/LICENSE
- Licencia Dramabox: https://huggingface.co/ResembleAI/Dramabox/blob/main/LICENSE
