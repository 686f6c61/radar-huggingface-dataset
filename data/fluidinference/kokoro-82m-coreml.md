# FluidInference/kokoro-82m-coreml

## Resumen

Kokoro-82M CoreML es una conversión a Apple Core ML del modelo de síntesis de voz Kokoro-82M desarrollado originalmente por hexgrad. FluidInference publica esta versión optimizada para ejecutarse sobre el Neural Engine (ANE) y la GPU de los chips Apple, con el objetivo de ofrecer síntesis de voz de baja latencia en dispositivos macOS e iOS sin depender de infraestructura de servidor. El modelo base es un TTS ligero de 82 millones de parámetros, lo que lo sitúa en la categoría de modelos pequeños aptos para inferencia en dispositivo.

La relevancia de esta conversión radica en su rendimiento medido: la ruta híbrida (ANE para el encoder y decodificador, GPU para el generador) alcanza latencias de 35,85 ms en japonés, 49,45 ms en inglés y 53,97 ms en mandarín sobre un Apple M5 Pro, según las mediciones locales reportadas por el autor. Esto lo hace adecuado para aplicaciones de lectura en voz alta, asistentes por voz y accesibilidad en el ecosistema Apple.

El repositorio incluye tanto la conversión base como una versión «ANE v3» opcional con buckets de longitud fija, DSP nativo y un generador adaptado para GPU. La licencia Apache 2.0 del modelo original se mantiene, lo que facilita su uso comercial. El SDK FluidAudio v0.17.6 proporciona la integración en Swift para consumir estos modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para TTS (iSTFTNet con encoder Albert, decodificador y generador); conversión Core ML del modelo Kokoro-82M |
| Parametros totales | 82 millones (modelo base Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | fp32 (versiones `KokoroProsody_v2` y `KokoroTail_v2` en fp32); el modelo base aparece como cuantizado en los tags; no se detallan otros formatos |
| Idiomas soportados | Ingles, japones, mandarin |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`); el modelo base original en safetensors |
| Tamano del repo | 7,0 GB |
| Pipeline | text-to-speech |
| Plataformas | macOS 15 / iOS 18 (inferencia fisica en iOS no validada) |

## Arquitectura y entrenamiento

El modelo base Kokoro-82M es una arquitectura de síntesis de voz que combina un encoder estilo Albert, un módulo de alineación, un predictor de prosodia y un generador iSTFTNet que produce la forma de onda final. La conversión a Core ML descompone este pipeline en submodelos (`KokoroAlbert`, `KokoroProsody`, `KokoroTail`, decodificador y generador) que se ejecutan bajo políticas de cómputo diferenciadas: Albert, PostAlbert, Alignment, Prosody y el decodificador enmascarado solicitan `.cpuAndNeuralEngine`, mientras que el generador rápido solicita `.cpuAndGPU`, y el DSP nativo (source/STFT) corre en CPU/Accelerate.

La versión ANE v3 incorpora buckets de longitud fija para Albert y el decodificador, DSP nativo y un generador adaptado a GPU. Se han añadido pares de buckets fold y decodificador en pasos de 20 frames (de 100 a 200 frames acústicos, más 240) para mantener frases de 5-6 segundos en el par ANE. Los datos de entrenamiento del modelo original no se detallan en la información proporcionada; no se especifican tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés, japonés y mandarín.
- Generación de audio PCM a partir de texto con selección de voces por variante e idioma.
- Ejecución en dispositivo sobre Apple Neural Engine y GPU mediante Core ML.
- Soporte de múltiples voces (variantes nativas y voces de variante por idioma).
- Integración mediante el SDK FluidAudio v0.17.6 con `KokoroAneManager` para inglés, japonés y mandarín.
- Modo híbrido de enrutamiento de cómputo (ANE + GPU + CPU) con políticas configurables.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Lectura en voz alta en aplicaciones macOS/iOS: el modelo sintetiza texto a audio con latencias de decenas de milisegundos en M5 Pro, adecuado para lectores de pantalla y apps de accesibilidad que requieren respuesta casi inmediata.
- Asistentes de voz en dispositivo: al ejecutarse sobre ANE y GPU locales, permite conversaciones por voz sin enviar texto a servidores externos, reduciendo latencia y preservando privacidad.
- Audiolibros y podcasts generados: la ventana de síntesis y las voces por idioma permiten generar narraciones largas por fragmentos manteniendo consistencia de voz.
- Aprendizaje de idiomas: la disponibilidad de inglés, japonés y mandarín con voces nativas permite practicar pronunciación y escucha en tres idiomas.
- Integración en apps de navegación o notificaciones: la baja latencia (35-54 ms en la ruta híbrida) hace viable la síntesis de avisos cortos en tiempo real sin bloquear la interfaz.
- Prototipado y demos de TTS en el ecosistema Apple: el SDK FluidAudio y los `.mlpackage` facilitan incorporar síntesis de voz en proyectos Swift sin infraestructura de servidor.
- Síntesis embebida en entornos con requisitos de privacidad: al no requerir conexión, encaja en aplicaciones sanitarias o financieras donde el texto no puede salir del dispositivo.

## Benchmarks y rendimiento

Mediciones locales reportadas por el autor sobre Apple M5 Pro, 24 GiB, macOS 27.0 (mediana de cinco llamadas tras dos calentamientos, una entrada de demo por idioma):

| Política de cómputo | Inglés | Japonés | Mandarín |
|---|---:|---:|---:|
| Híbrida actual | 49,45 ms | 35,85 ms | 53,97 ms |
| CPU+ANE en todo | 511,40 ms | 474,45 ms | 584,19 ms |
| `.all` en todo | SIGABRT | SIGABRT | SIGABRT |
| CPU+GPU en todo | SIGABRT | SIGABRT | SIGABRT |

El autor advierte que son comprobaciones exploratorias locales, no resultados de corpus ni entre dispositivos. Las capturas de la demo en vivo mostraron 57,8-79,8 ms en ejecuciones seriales seleccionadas, con aceleraciones de 1,88x / 5,29x / 2,25x frente a la versión legacy (observaciones individuales, no media de benchmark). Los buckets fold reportan 45,1-45,7 dB frente a PyTorch fp32 y latencias de 25,9-61,9 ms en M5 Pro.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM/espacio: el repositorio ocupa 7,0 GB; cada par fold + decodificador añade 78,6 MB.
- Plataformas soportadas: macOS 15 / iOS 18 o superior; la inferencia física en iOS no está validada según el autor.
- Hardware de referencia: Apple M5 Pro con 24 GiB; no se reportan mediciones en otras GPU (A100, H100, RTX 4090) ni en chips Apple anteriores.
- Cabe en hardware consumer Apple (chips M-series); no aplica a GPU NVIDIA por ser Core ML.
- Despliegue: Core ML mediante el SDK FluidAudio v0.17.6 (`KokoroAneManager` con versiones `.v3` o `.legacy`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: latencia de 0,26 ms por frame acústico en los buckets fold, sin coste fijo, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Plataforma | Latencia reportada |
|---|---|---|---|---|---|
| Kokoro-82M CoreML (este) | 82 M | en, ja, zh | Apache 2.0 | Core ML (Apple) | 35,85-53,97 ms (M5 Pro, híbrida) |
| hexgrad/Kokoro-82M (original) | 82 M | en, ja | Apache 2.0 | PyTorch/ONNX | no disponible en esta ficha |
| hexgrad/Kokoro-82M-v1.1-zh | 82 M | zh | Apache 2.0 | PyTorch/ONNX | no disponible en esta ficha |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre tres idiomas (inglés, japonés, mandarín); no hay soporte documentado para castellano.
- La inferencia física en iOS permanece sin validar según el autor; no debe asumirse su funcionamiento en producción móvil.
- Las mediciones de latencia son exploratorias, de un único dispositivo y entradas de demo; no constituyen un benchmark de corpus ni entre dispositivos.
- Las políticas `.all` y CPU+GPU abortan con SIGABRT durante Prosody (`GPURNNOps: JIT not supported`); el enrutamiento híbrido es obligatorio en la práctica.
- Los planes de cómputo y las muestras de energía no garantizan la ejecución real por proceso en el ANE.
- Riesgo de artefactos o degradación de calidad en frases fuera de los buckets de longitud fija; el autor reporta 43,5-45,7 dB frente a fp32, no calidad perfecta.
- No se documentan sesgos del modelo base en la información proporcionada; al ser un TTS, puede reflejar sesgos de las voces y datos de entrenamiento originales.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base hexgrad/Kokoro-82M y de las voces utilizadas.
- El SDK fija revisiones concretas (`6c0750dd...` y `006395f6...`); actualizaciones del modelo pueden requerir cambios en la integración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FluidInference/kokoro-82m-coreml
- Modelo base inglés/japonés: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo base mandarín: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- SDK FluidAudio: https://github.com/FluidInference/FluidAudio
- Documentación TTS KokoroAne: https://github.com/FluidInference/FluidAudio/blob/d7931323eebea4e39874b0d2e75d1b0e90e13084/Documentation/TTS/KokoroAne.md
- Benchmarks: https://github.com/FluidInference/FluidAudio/blob/d7931323eebea4e39874b0d2e75d1b0e90e13084/Documentation/TTS/Benchmarks.md
- Perfilado ANE: https://github.com/FluidInference/FluidAudio/blob/d7931323eebea4e39874b0d2e75d1b0e90e13084/Documentation/ANE_Profiler.md
- README ANE v3 inglés: ANE-v3/README.md (dentro del repositorio)
- README ANE v3 japonés: ANE-v3/ja/README.md
- README ANE v3 mandarín: ANE-v3/zh/README.md
