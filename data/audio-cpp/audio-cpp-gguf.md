# audio-cpp/audio.cpp-gguf

## Resumen

`audio-cpp/audio.cpp-gguf` no es un modelo único, sino un repositorio agregador de conversiones GGUF nativas de audio.cpp para decenas de modelos de audio de código abierto. Lo mantiene el proyecto audio.cpp (repositorio `0xShug0/audio.cpp`) y su propósito es ofrecer pesos ya convertidos y cuantizados, listos para cargar directamente con el runtime audio.cpp, cubriendo familias como TTS, ASR, conversión de voz, separación de fuentes, diarización de hablantes, restauración y generación musical.

El repositorio es relevante porque concentra en un solo lugar paquetes GGUF de modelos muy dispares (desde Kitten TTS mini de pocos millones de parámetros hasta VibeVoice-ASR-Streaming-7B, Qwen3-TTS-1.7B, Higgs Audio v3 TTS 4B o PersonaPlex 7B), con distintas precisiones (F32, BF16, F16, Q8, Q4_0, Q4_K) según el paquete. El tamaño del repositorio es de 1751,7 GB, lo que refleja la suma de todos los modelos incluidos, no el de un modelo individual.

La ficha se centra en la naturaleza del repositorio y en el runtime audio.cpp, ya que no existe una arquitectura, un número de parámetros ni un contexto únicos aplicables al conjunto. Cada subdirectorio corresponde a un modelo base distinto con su propia licencia y características.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Variable por paquete (transformer, codec de audio, modelos híbridos; no disponible un valor único) |
| Parámetros totales | No disponible (el recuento no está verificado y no debe inferirse del tamaño del repo) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F32, BF16, F16, Q8, Q4_0, Q4_K (según el paquete) |
| Idiomas soportados | No disponible (depende del modelo base de cada paquete) |
| Licencia | `other`; cada paquete hereda la licencia de su modelo original (MIT, Apache-2.0, CC-BY-4.0, CC-BY-NC-4.0, BSD-3-Clause, CC-BY-SA-4.0, licencias no comerciales, etc.) |
| Formato de pesos | GGUF nativo de audio.cpp |
| Librería | audio.cpp |
| Pipeline | text-to-speech (etiqueta principal); el repo cubre también ASR, voice conversion, source separation, diarization |
| Tamaño del repositorio | 1751,7 GB |
| Descargas | 11.345.593 |
| Likes | 372 |
| Creado | 2026-07-14 |
| Actualizado | 2026-12-16 |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: convierte y cuantiza modelos de audio de terceros a un formato GGUF compatible con el runtime audio.cpp. Cada subdirectorio (`ACE-Step1.5-GGUF`, `Chatterbox-GGUF`, `CosyVoice3-GGUF`, `DotTTS-*-GGUF`, `Canary-180M-Flash-GGUF`, `Dettato-GGUF`, etc.) corresponde a una familia de audio.cpp distinta y a un modelo base concreto, con su propia arquitectura (codecs neuronales, transformers de audio, modelos de separación tipo RoFormer, etc.).

Las precisiones ofrecidas varían por paquete: algunos solo incluyen F32 u original, otros BF16 + Q8, y otros añaden Q4_0 y Q4_K. El autor advierte que los paquetes se validan con métricas automáticas, pero que la calidad percibida por oyentes humanos puede diferir, por lo que recomienda validar el paquete, backend y ruta concretos antes de usarlos en producción. No se proporcionan datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) porque el repositorio no entrena modelos.

## Capacidades

- Text-to-speech (TTS) mediante múltiples familias: Chatterbox, CosyVoice3, DotTTS (MF, SOAR, Edit), Breeze-TTS-2, Confucius4-TTS, entre otras.
- Reconocimiento automático de voz (ASR): Canary-180M-Flash, Citrinet, Cohere Transcribe, CrisperWhisper 2.0, entre otros.
- Conversión de voz (voice conversion) y audio-a-audio.
- Separación de fuentes (source separation): BS-RoFormer (incluida variante de seis stems), MossFormer2.
- Diarización de hablantes (speaker diarization).
- Restauración y mejora de audio: superresolución (MossFormer2 SR 48K) y mejora de voz (MossFormer2 SE 48K).
- Generación musical y de efectos de sonido: ACE-Step 1.5, Stable Audio 3 (medium, small-music, small-sfx), MOSS-SoundEffect v2.0.
- Clasificación y etiquetado de audio: AST-AudioSet, CED.
- Modelos multimodales de audio-lenguaje: Qwen3-ASR, Qwen3-TTS, VibeVoice, Higgs Audio v3, Voxtral Mini 4B Realtime, Granite Speech 5.0 2B.
- Carga directa de archivos GGUF y soporte de sidecar embedding según la guía de audio.cpp.

## Casos de uso

- Atención al cliente con voz sintética: usar los paquetes TTS (Chatterbox, CosyVoice3, DotTTS) para generar respuestas habladas en tiempo real desde un runtime local, eligiendo la cuantización Q8 para equilibrar calidad y latencia.
- Transcripción de reuniones y llamadas: desplegar Canary-180M-Flash o Cohere Transcribe en formato GGUF con audio.cpp para ASR local, combinado con diarización (SortFormer) para separar hablantes.
- Producción musical asistida: emplear ACE-Step1.5-GGUF (BF16 o Q8, variantes Base y Turbo) para generar pistas o acompañamientos a partir de texto, con la ventaja de ejecutarse en el runtime audio.cpp sin dependencias de Python pesadas.
- Postproducción de audio y podcasting: usar BS-RoFormer-SW (seis stems) para separar voces, batería, bajo y otros instrumentos, y MossFormer2 SE/SR para limpiar y mejorar la señal.
- Doblaje y clonación de voz: aprovechar M5-TTS-50M-VoiceClone, MeanVC2 o SeedVC-MLX para conversión de voz y clonación en flujos de localización de contenido.
- Efectos de sonido para videojuegos y vídeo: Stable Audio 3 small-sfx y MOSS-SoundEffect v2.0 para generar SFX bajo demanda desde prompts de texto.
- Pipelines de accesibilidad: TTS local con paquetes pequeños (Kitten TTS mini, Pocket TTS) para lectores de pantalla en dispositivos con recursos limitados.
- Investigación en modelos de audio: comparar variantes cuantizadas (F32 vs Q8 vs Q4_K) del mismo modelo base para estudiar el impacto de la cuantización en calidad percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas comparativas (WER, MOS, MMLU ni similares) para los paquetes; el autor solo indica que los paquetes se validan con métricas automáticas internas sin publicar valores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del paquete elegido. Los modelos pequeños (Kitten TTS mini, Pocket TTS, Canary-180M, Citrinet) caben en GPUs de consumo de 4-8 GB con cuantización Q8; los modelos de 1,7B-7B (Qwen3-TTS-1.7B, VibeVoice-ASR-Streaming-7B, PersonaPlex-7B, Higgs Audio v3 TTS 4B) requieren entre 8 y 24 GB según precisión.
- GPU recomendadas: RTX 3060/4060 para modelos pequeños en Q8; RTX 4090 o A100/H100 para los modelos de 4B-7B en BF16 o F16.
- Cabe en GPU de consumo: sí, para la mayoría de paquetes pequeños y medianos en Q8 o Q4; los modelos de mayor tamaño pueden requerir cuantización agresiva o GPU profesional.
- Opciones de despliegue: runtime audio.cpp (principal), con carga directa de GGUF; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | audio-cpp/audio.cpp-gguf | Repositorios GGUF individuales (p. ej. Chatterbox-GGUF) | Frameworks Python (p. ej. Transformers + PyTorch) |
|---|---|---|---|
| Naturaleza | Agregador de decenas de modelos de audio | Un modelo por repo | Runtime generalista |
| Formatos | GGUF nativo audio.cpp | GGUF (llama.cpp o audio.cpp) | safetensors, PyTorch |
| Cobertura de tareas | TTS, ASR, VC, separación, diarización, música, SFX | Una tarea por repo | Depende del modelo |
| Licencia | `other` (heredada por paquete) | Variable | Variable |
| Despliegue | audio.cpp | Según runtime | Python + GPU |

Como alternativas concretas de la misma categoría (repositorios de conversión GGUF de audio) se pueden citar los repos individuales por modelo (por ejemplo, las conversiones GGUF de Chatterbox o CosyVoice3 publicadas por separado), que ofrecen un único modelo pero con menor tamaño de descarga. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El repositorio agrega modelos con licencias muy distintas; algunas son no comerciales (Breeze-TTS-2, CrisperWhisper 2.0, ControlFoley CC-BY-NC-4.0, DramaBox) y otras tienen condiciones específicas. Es obligatorio revisar la licencia de cada paquete antes de uso comercial.
- La licencia global del repo es `other`; no implica una licencia única para todos los pesos.
- El tamaño del repositorio (1751,7 GB) hace inviable clonarlo completo; conviene descargar solo los subdirectorios necesarios.
- La calidad percibida de los paquetes cuantizados puede diferir de la del modelo original; el autor recomienda validar paquete, backend y ruta en el caso de uso concreto.
- No hay información sobre sesgos, idiomas soportados por paquete ni riesgos de alucinación (en ASR, errores de transcripción; en TTS, prosodia incorrecta).
- El recuento de parámetros no está verificado y no debe usarse para inferir VRAM.
- No se publican benchmarks, por lo que la selección entre paquetes debe basarse en pruebas propias.
- La fecha de actualización (2026-12-16) y el gran volumen de descargas indican un proyecto activo, pero la compatibilidad con versiones concretas de audio.cpp debe comprobarse en la guía GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/audio-cpp/audio.cpp-gguf
- Proyecto audio.cpp en GitHub: https://github.com/0xShug0/audio.cpp
- Guía GGUF de audio.cpp: https://github.com/0xShug0/audio.cpp/blob/main/docs/gguf.md
- Referencia de licencias de modelos de audio.cpp: https://github.com/0xShug0/audio.cpp/blob/main/docs/model_licenses.md
