# anthonyrose/Audio8-ASR-Infinite-MLX-4bit

## Resumen

Audio8-ASR-Infinite-MLX-4bit es una conversión cuantizada a 4 bits del modelo de reconocimiento automático del habla Edge0/Audio8-ASR-Infinite, adaptada para ejecutarse en hardware Apple Silicon mediante el framework MLX. La conversión la firma Sasan Sotoodehfar (CAVI AI) y no tiene vinculación oficial con Edge0, el desarrollador del modelo original. El resultado es un modelo de unos 4.086 millones de parámetros que ocupa 3,74 GB en safetensors y que puede ejecutarse localmente en un Mac con chip de la serie M.

El modelo resuelve transcripción de voz a texto en streaming con baja latencia: decodifica un token de texto cada 80 ms y mantiene una ventana de decodificación deslizante de 30 segundos para audio largo. Soporta únicamente inglés y chino mandarín, y está pensado para escenarios donde se necesita ASR en tiempo real sin depender de servicios en la nube. La arquitectura combina una torre de audio de tipo Voxtral Realtime con un decoder de texto, e incorpora cabeceras de detección de actividad de voz (VAD) semántica.

Su relevancia actual radica en que demuestra que un modelo ASR de esta familia puede cuantizarse agresivamente a 4 bits con una degradación de WER contenida (8,35 % frente a 7,30 % en bf16 sobre el subset de validación de LibriSpeech) y ejecutarse en un portátil Apple con un pico de memoria de 4,2 GB para clips de 6 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de audio Voxtral Realtime + decoder de texto transformer con embeddings atados, cabeceras VAD semanticas y MLPs ada_rms_norm |
| Parametros totales | 4.086.290.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de decodificacion deslizante de 30 s de audio; longitud de contexto de texto no disponible |
| Tipos de cuantizacion | 4-bit affine con group size 64 en el decoder de texto; resto de componentes en bf16 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 (pesos y configuracion); MIT (codigo en `audio8_asr_infinite/`) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura parte del modelo base Edge0/Audio8-ASR-Infinite, que combina una torre de audio Voxtral Realtime con un decoder de texto transformer. La conversión a MLX cuantiza a 4 bits (afín, group size 64) únicamente el decoder de texto, incluido el embedding de tokens atado; mantiene en bf16 la torre de audio, el proyector multimodal, el embedding de longitud de frame, las cabeceras de VAD semántica y los MLPs ada_rms_norm. Esta decisión de diseño preserva la calidad de la representación acústica mientras reduce el grueso del peso en el componente lingüístico.

La decodificación es greedy en streaming, con un token de texto por cada paso de 80 ms y una ventana de decodificación deslizante de 30 segundos para audio largo. El parámetro `transcription_delay_ms` (múltiplo positivo de 80, por defecto 480) controla el retardo de transcripción. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La verificación de portabilidad indica que el código MLX y una referencia PyTorch en fp32 construida con clases de `transformers` produjeron transcripciones idénticas en 4 clips.

## Capacidades

- Reconocimiento automático del habla en streaming con latencia controlada (un token cada 80 ms).
- Transcripción de audio largo mediante ventana de decodificación deslizante de 30 s.
- Detección de actividad de voz semántica integrada (cabeceras VAD).
- Soporte de inglés y chino mandarín, con selección obligatoria de idioma en la llamada.
- Entrada de audio como ruta de fichero o array mono a 16 kHz.
- Ajuste del retardo de transcripción mediante `transcription_delay_ms`.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción en tiempo real en aplicaciones de escritorio para macOS: el modelo se ejecuta en MLX sobre Apple Silicon y decodifica en streaming, lo que permite subtitulado en vivo con un retardo configurable de 480 ms por defecto.
- Dictado por voz local en herramientas de productividad: al no requerir conexión a servicios en la nube, es adecuado para entornos con requisitos de privacidad donde el audio no debe salir del dispositivo.
- Subtitulado de reuniones y videollamadas: la ventana deslizante de 30 s permite transcribir sesiones largas sin truncar el audio, con soporte para participantes que hablen inglés o chino.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones en un Mac para generar textos buscables, con un pico de memoria de 4,2 GB en clips cortos.
- Prototipado de asistentes de voz en investigación: la licencia Apache-2.0 y el código MLX en MIT facilitan la experimentación y la integración en pipelines propios.
- Evaluación comparativa de ASR en hardware de consumo: sirve como referencia de rendimiento de un modelo de 4.086 millones de parámetros cuantizado a 4 bits frente a la versión bf16 en el mismo código MLX.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Apple M5 Max.

| Prueba | 4-bit (este repo) | bf16, mismo codigo MLX |
|---|---|---|
| LibriSpeech validation-clean (subset `hf-internal-testing/librispeech_asr_dummy`, 73 enunciados, 1.150 palabras), WER | 8,35 % | 7,30 % |
| Grabacion en ingles de 96 s, WER | 7,11 % (decodificada en 23,4 s) | no disponible |
| Grabacion en mandarin | transcripcion exacta | no disponible |
| Pico de memoria, clip de 6 s | 4,2 GB | no disponible |

El WER se calcula en mayúsculas, sin puntuación salvo apóstrofos y sin normalización de números ni ortografía, por lo que los valores no son directamente comparables con métricas que aplican normalización.

## Requisitos de hardware

- Hardware obligatorio: Mac con Apple Silicon (el framework MLX no soporta otras plataformas).
- Memoria: pico medido de 4,2 GB para un clip de 6 s; el fichero de pesos ocupa 3,74 GB.
- Cabe en Mac con memoria unificada de 8 GB o superior; no aplica a GPU NVIDIA o AMD.
- Software: Python 3.12 y `mlx-audio==0.5.7`; la arquitectura no está incluida en esa versión y debe registrarse manualmente con el código de `audio8_asr_infinite/`.
- Despliegue: carga mediante `mlx_audio.stt.utils.load_model`; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 96 s de audio decodificados en 23,4 s en un M5 Max (aproximadamente 4,1 veces más rápido que tiempo real en esa prueba).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Audio8-ASR-Infinite-MLX-4bit (este) | 4.086 M | en, zh | 4-bit MLX | Apache-2.0 / MIT (codigo) | Apple Silicon |
| Edge0/Audio8-ASR-Infinite (base) | no disponible | en, zh | bf16 | Apache-2.0 | multiplataforma |
| cavi-ai/Audio8-ASR-Infinite-MLX-8bit | no disponible | en, zh | 8-bit MLX | Apache-2.0 | Apple Silicon |

No se dispone de datos de benchmarks de los modelos base ni de la versión de 8 bits en la información proporcionada, por lo que no es posible comparar rendimiento entre ellos más allá de la referencia bf16 del propio autor.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon; no es desplegable en GPU NVIDIA, AMD ni en CPU convencional mediante MLX.
- Soporta únicamente inglés y chino; el parámetro `language` es obligatorio y no hay detección automática de idioma documentada.
- La cuantización a 4 bits degrada el WER aproximadamente un punto porcentual frente a bf16 (8,35 % frente a 7,30 % en LibriSpeech validation-clean).
- El WER reportado no aplica normalización estándar, lo que limita la comparación directa con otros sistemas.
- No hay información publicada sobre sesgos, tasa de alucinación en audio ruidoso ni comportamiento con acentos o dialectos distintos del estándar.
- La integración requiere registrar manualmente la arquitectura, ya que `mlx-audio 0.5.7` no la incluye; esto añade fragilidad ante actualizaciones de la librería.
- El modelo no está afiliado ni respaldado por Edge0; la conversión es de un tercero y la responsabilidad de validación recae en el usuario.
- La licencia Apache-2.0 permite uso comercial de los pesos, pero el código MLX se distribuye bajo MIT, con condiciones distintas que conviene revisar por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anthonyrose/Audio8-ASR-Infinite-MLX-4bit
- Modelo base: https://huggingface.co/Edge0/Audio8-ASR-Infinite
- Version 8-bit: https://huggingface.co/cavi-ai/Audio8-ASR-Infinite-MLX-8bit
- Codigo upstream: https://github.com/Edge0-AI/Audio8-ASR-Infinite
- Fuente del port MLX: https://github.com/cavi-ai/mlx-agent
- CAVI AI: https://cavi-ai.xyz
