# bjnortier/coreai-parakeet-tdt-0.6b-v3-float16-static

## Resumen

`bjnortier/coreai-parakeet-tdt-0.6b-v3-float16-static` es una exportación del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt-0.6b-v3` al formato Core AI de Apple, preparada por el desarrollador bjnortier. No se trata de pesos PyTorch ni de un checkpoint NeMo: el repositorio contiene un archivo comprimido con assets `.aimodel` que se ejecutan exclusivamente mediante el runtime Core AI de Apple en macOS 27 / iOS 27 o posteriores. El objetivo es permitir inferencia de ASR totalmente en dispositivo (on-device) sobre silicio de Apple, sin dependencias de Python ni de servidores externos.

El modelo subyacente es un transducer TDT (token-and-duration transducer) de NVIDIA con encoder FastConformer de aproximadamente 0,6 mil millones de parámetros, cuantizado a float16 y con forma estática en el encoder. Esta especialización estática evita la respecialización del grafo para cada longitud de entrada, un coste que en la variante dinámica se paga en cada arranque de proceso.

La relevancia actual es doble: por un lado, lleva un modelo ASR multilingüe de calidad a aplicaciones nativas de Apple con latencia baja y privacidad por diseño; por otro, demuestra el patrón de exportación de modelos NeMo a Core AI, un paso necesario para que el ecosistema open source llegue al runtime de inferencia de Apple. El paquete cubre 25 idiomas europeos y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (token-and-duration transducer) con encoder FastConformer, red de predicción LSTM y red conjunta |
| Parametros totales | 0,6 B (aproximadamente, según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrada a 16 kHz mono float32) |
| Tipos de cuantizacion | float16 (única variante publicada en este repositorio) |
| Idiomas soportados | 25: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.aimodel` (assets de Apple Core AI) empaquetados en `parakeet-tdt-0.6b-v3_float16_static.zip` (~1,16 GB); no compatible con `transformers` ni NeMo |
| Tamano del repositorio | 2,3 GB |
| Entrada de audio | 16 kHz mono float32 |
| Mel bins | 128 |
| Subsampling del encoder | 8x |
| Vocabulario | 8193 tokens (blank = 8192) |
| Duraciones TDT | [0, 1, 2, 3, 4] |
| Maximo de simbolos por paso | 10 |
| Requisito de plataforma | macOS 27 / iOS 27 o superior con runtime Core AI |

## Arquitectura y entrenamiento

La arquitectura es un transducer TDT, una variante de RNN-Transducer en la que la red conjunta predice de forma conjunta el token y su duración. El encoder es un FastConformer (Conformer con subsampling agresivo, 8x en este caso) que consume espectrogramas mel de 128 bins a 16 kHz; la red de predicción es una LSTM de un solo paso y la red conjunta combina ambas representaciones. El vocabulario tiene 8193 entradas con blank en la posición 8192, y el decodificador permite duraciones discretas de 0 a 4 frames y hasta 10 símbolos por paso.

Esta exportación no aporta entrenamiento nuevo: solo cambia la serialización del modelo de NVIDIA. Los detalles de datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o ajuste fino supervisado) no están disponibles en la información proporcionada y deben consultarse en la model card upstream de `nvidia/parakeet-tdt-0.6b-v3`. La innovación técnica de este repositorio es la especialización estática del grafo del encoder, que reutiliza una única especialización para todas las longitudes de entrada y elimina el coste de respecialización por cada nueva entrada y por cada arranque de proceso, algo relevante en despliegues móviles.

## Capacidades

- Transcripción de voz a texto en 25 idiomas europeos (español, inglés, francés, alemán, italiano, portugués, neerlandés, lenguas escandinavas, eslavas, bálticas y griego, entre otras).
- Reconocimiento de habla en dispositivo sobre silicio de Apple, sin envío de audio a servidores externos.
- Procesamiento de archivos de audio completos mediante `CirceFileTranscriber` o `SpeechRecognitionModel` de `apple/coreai-models`.
- Decodificación TDT con predicción conjunta de token y duración, lo que reduce pasos de decodificación frente a transducers clásicos.
- Tokenización integrada mediante el directorio `processor/` del bundle.
- No dispone de tool calling, function calling, razonamiento multi-paso, visión ni audio generation: es un modelo puramente ASR.
- No se documenta modo thinking ni etiquetas think en la información disponible.

## Casos de uso

- Transcripción de reuniones en macOS: una aplicación nativa puede cargar el bundle `.aimodel` y transcribir grabaciones largas localmente, sin cuotas de API y con el audio sin salir del dispositivo.
- Subtitulado de vídeo en iOS: integración en un editor móvil que genera subtítulos en varios idiomas europeos a partir de la pista de audio, aprovechando el encoder estático para latencia predecible.
- Dictado por voz en aplicaciones de productividad: el modelo a 16 kHz mono encaja en un pipeline de captura de micrófono en tiempo real y permite dictado multilingüe con cambio de locale (`en_US`, `es_ES`, etc.).
- Notas clínicas o de campo con privacidad estricta: entornos donde el cumplimiento normativo impide enviar audio a la nube se benefician de la inferencia on-device y de la licencia CC-BY-4.0 para uso comercial.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de un archivo histórico de grabaciones para generar índices de texto searchables, ejecutada en un Mac con silicio de Apple.
- Accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en aplicaciones iOS, con funcionamiento sin conectividad.
- Preprocesado de datasets multilingües: generación de transcripciones para corpus en las 25 lenguas soportadas antes de un pipeline de entrenamiento o anotación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta exportación remite explícitamente a la model card upstream de `nvidia/parakeet-tdt-0.6b-v3` para datos de evaluación y resultados.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en el runtime Core AI de Apple sobre memoria unificada del sistema, no en GPUs discretas.
- Almacenamiento: el archivo comprimido ocupa aproximadamente 1,16 GB y el repositorio completo 2,3 GB; el bundle descomprimido requiere espacio adicional en disco.
- Hardware compatible: dispositivos Apple con macOS 27 o iOS 27 y posteriores (Apple silicon). No se especifican modelos concretos de chip en la información disponible.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este formato; para esas plataformas debe usarse el modelo original de NVIDIA en NeMo o un export alternativo.
- Opciones de despliegue: runtime Core AI de Apple, a través de `CirceKit` (backend `.coreAI(.bundle(...))`) o de `CoreAISpeech` del repositorio `apple/coreai-models`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| bjnortier/coreai-parakeet-tdt-0.6b-v3-float16-static | 0,6 B | 25 | `.aimodel` (Core AI) | CC-BY-4.0 | macOS 27 / iOS 27 |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | 25 | NeMo / PyTorch | CC-BY-4.0 | GPU NVIDIA, CPU |
| Whisper large-v3 (referencia de la categoría) | no disponible en la información proporcionada | multilingüe amplio | safetensors, GGUF, etc. | MIT (según el proyecto original) | múltiple |
| Export dinámico Core AI del mismo modelo | 0,6 B | 25 | `.aimodel` dinámico | CC-BY-4.0 | macOS 27 / iOS 27 |

La comparación con Whisper se incluye solo como referencia de categoría; los datos concretos de parámetros y contexto de ese modelo no forman parte de la información proporcionada y no se afirman aquí. Frente al export dinámico, la variante estática intercambia flexibilidad de formas por menor coste de arranque y latencia más predecible.

## Limitaciones y advertencias

- Solo funciona en el runtime Core AI de Apple; no se puede cargar con `transformers` ni con NeMo, lo que limita su uso a ecosistemas Apple.
- Requiere macOS 27 / iOS 27 o superior, una restricción de plataforma que puede excluir dispositivos y versiones anteriores.
- El encoder estático reutiliza una especialización de grafo para todas las entradas; entradas muy largas o muy cortas pueden no estar óptimamente cubiertas por esa especialización.
- Es un modelo ASR: no genera texto libre, no razona y no soporta tool calling; no debe evaluarse con benchmarks de LLM.
- Riesgo de errores de transcripción en audio con ruido, acentos no representados en el entrenamiento o solapamiento de hablantes; no hay datos de WER publicados en esta ficha para cuantificarlo.
- Sesgos: no se documentan sesgos específicos en la información disponible; deben consultarse en la model card upstream.
- La licencia CC-BY-4.0 permite uso comercial con atribución obligatoria a NVIDIA como autor del modelo original y a bjnortier por la exportación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Verificar la integridad del ZIP y del bundle antes de desplegar: un bundle corrupto fallará en el runtime sin mensajes de error detallados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bjnortier/coreai-parakeet-tdt-0.6b-v3-float16-static
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Apple Core AI (documentación para desarrolladores): https://developer.apple.com
- CirceKit: https://github.com/bjnortier
- apple/coreai-models: https://github.com/apple/coreai-models
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
