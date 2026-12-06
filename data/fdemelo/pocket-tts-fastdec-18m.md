# fdemelo/pocket-tts-fastdec-18m

## Resumen

pocket-tts-fastdec-18m es un decodificador neuronal alternativo para el modelo de síntesis de voz Pocket-TTS de Kyutai, concretamente para la variante inglesa `english_18m_refl_2026-10`. No es un modelo TTS completo: sustituye únicamente el decodificador Mimi original (el módulo que convierte los latentes de 32 dimensiones a 12,5 Hz en audio PCM a 24 kHz) por una versión convolucional causal mucho más ligera, destilada para que Pocket-TTS pueda ejecutarse en tiempo real en CPUs muy modestas, hasta una Raspberry Pi Zero W.

El repositorio contiene solo el nuevo decodificador (2,05 M de parámetros, 8,2 MB en fp32) junto con un pequeño paquete Python (`pocket_tts_fastdec`) que lo conecta al modelo original de Kyutai. El language model de flujo, el tokenizador, las voces y el codificador Mimi siguen siendo los de Kyutai y deben descargarse por separado (el repo base está restringido y requiere aceptar sus términos).

La relevancia de esta pieza es de ingeniería: demuestra que se puede recortar drásticamente el coste computacional del decodificador de un TTS moderno (de 249-435 MMAC/s a 114 MMAC/s) con una pérdida de calidad medida de aproximadamente 0,3 UTMOS, manteniendo decodificación estrictamente causal y streaming exacto. Está publicado por el usuario fdemelo bajo licencia CC-BY-4.0 y referencia el paper arXiv:2509.06926.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador convolucional causal (5 capas residuales a 12,5 Hz: LayerNorm → conv depthwise causal k=4 → LayerNorm → MLP 256→512→256) + SEANet causal podado en canales (strides 6/5/4, canales 128/64/32/16, hidden 32/16/8) |
| Parametros totales | 2,05 M (solo el decodificador; el modelo Pocket-TTS completo no está incluido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de texto; el decodificador procesa latentes a 12,5 Hz con estado de streaming explícito y contexto causal acotado |
| Tipos de cuantizacion | fp32 (pesos publicados); Q8_0 mencionado en las pruebas con el motor loom/ggml |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (`decoder.safetensors` + `config.json`); conversión a Q8_0 para ggml |
| Modelo base | kyutai/pocket-tts (`english_18m_refl_2026-10`) |
| Frecuencia de muestreo de salida | 24 kHz |
| Tasa de latentes de entrada | 12,5 Hz, 32 dimensiones |
| Coste computacional | 114 MMAC/s (frente a 249 MMAC/s del Mimi stock en 2m y 435 MMAC/s en 7m/18m) |
| Tamano del repo | 0,0 GB (pesos del decodificador ~8,2 MB) |

## Arquitectura y entrenamiento

El decodificador original de Mimi en Pocket-TTS realiza una proyección del cuantizador (32→128), un sobremuestreo ×16 hasta 200 Hz, un transformer causal de 4 capas a 200 Hz (d=128, atención sobre 50 pasos) y un decodificador SEANet de anchura base 24. Este reemplazo elimina esas cuatro etapas y las sustituye por una capa de entrada `Linear(32→256)`, una cabeza que predice 16 subframes de 128 canales por frame latente (más una convolución depthwise de suavizado), cinco capas residuales que operan directamente a 12,5 Hz y un SEANet causal podado en canales con la misma estructura de strides (6/5/4) pero anchuras 128/64/32/16 y hidden 32/16/8.

El entrenamiento es una destilación del decodificador Mimi original: el alumno aprende a reproducir la salida del profesor manteniendo el language model de flujo, los latentes, el tokenizador, los embeddings de voz y el codificador Mimi intactos. Los pesos del cuantizador, sobremuestreador, transformer y SEANet del profesor se descartan al cargar el modelo. El decodificador es estrictamente causal y mantiene un estado de streaming explícito, de modo que la decodificación por trozos produce el mismo audio que la decodificación completa (diferencia máxima de 3e-6, verificada en `tests/`). Los mismos pesos funcionan con las variantes inglesas `refl_2026-10` de 2m, 7m y 18m, que comparten normalización de latentes.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a 24 kHz, integrada en el pipeline de Pocket-TTS.
- Decodificación de latentes Mimi a audio con arquitectura convolucional causal.
- Streaming chunk-by-chunk con resultado idéntico a la decodificación completa (diferencia máxima 3e-6).
- Clonación de voz desde un wav de referencia, ya que el codificador Mimi original se conserva.
- Uso de las voces del catálogo de Pocket-TTS (por ejemplo `alba`, `marius`, `javert`).
- Compatibilidad con las variantes de 2m, 7m y 18m del modelo inglés `refl_2026-10`.
- Inferencia en CPU de muy baja potencia, incluida Raspberry Pi Zero W con el motor loom/ggml y pesos Q8_0.
- API Python (`load_model`, `attach_fast_decoder`, `generate_audio`, `generate_audio_stream`) y CLI (`pocket-tts-fastdec generate`).
- No incluye generación de texto, razonamiento, código, visión ni tool calling: es exclusivamente un componente de decodificación de audio.

## Casos de uso

- Síntesis de voz en dispositivos embebidos: el decodificador de 2,05 M de parámetros y 8,2 MB permite generar audio en una Raspberry Pi Zero W, lo que habilita asistentes por voz locales sin conexión en hardware de menos de 10 dólares.
- Lectura de textos largos en streaming: el estado causal explícito y la equivalencia exacta entre decodificación por trozos y completa permiten emitir audio conforme llegan los latentes, reduciendo la latencia percibida en aplicaciones de lectura.
- Clonación de voz ligera: al conservar el codificador Mimi de Kyutai, se puede pasar un wav de referencia y generar voz clonada en el mismo dispositivo de bajos recursos.
- Integración en pipelines de TTS existentes con Pocket-TTS: `attach_fast_decoder` permite parchear un modelo ya cargado sin reescribir el código de la aplicación, útil para reducir coste de CPU en servidores multiinquilino.
- Prototipado e investigación en destilación de decodificadores de audio: el repositorio incluye tests de equivalencia de streaming y comparativas UTMOS que sirven como referencia reproducible para experimentos similares.
- Sistemas de anuncios o interfaces habladas en kioscos y electrodomésticos: la licencia CC-BY-4.0 permite uso comercial con atribución, y el reducido consumo computacional encaja en SoCs ARM de gama baja.
- Evaluación comparativa de calidad TTS: los samples incluidos (stock frente a fastdec, con las voces `alba`, `marius` y `javert`) permiten medir la degradación subjetiva antes de adoptar el decodificador en producción.

## Benchmarks y rendimiento

| Metrica | Mimi stock | fastdec-18m |
|---|---|---|
| UTMOS22 (12 frases Harvard, voz `alba`, fp32) | 4,40 | 4,20 |
| Caida media UTMOS (6 voces, 72 utterances) | referencia | ~0,3 |
| WER (Whisper base.en) | referencia | dentro del ruido estadístico |
| Coste computacional del decodificador | 249 MMAC/s (2m) / 435 MMAC/s (7m, 18m) | 114 MMAC/s |
| Parametros del decodificador | no disponible | 2,05 M (8,2 MB fp32) |
| Diferencia streaming vs. decodificacion completa | no aplica | 3e-6 max |

Tiempos en Raspberry Pi Zero W (motor loom/ggml, Q8_0, 4,8 s de audio; no son cifras de PyTorch):

| Variante | GPU VC4 | CPU |
|---|---|---|
| 2m | 3,1 s | 3,9 s |
| 7m | 4,7 s | 5,8 s (aprox. tiempo real) |
| 18m | 8,5-9 s | 8,5-9 s |

En el caso de 18m, el language model stock ya es demasiado pesado para esa placa, por lo que el cuello de botella no es el decodificador. El ruido de semilla es de aproximadamente ±0,03 UTMOS.

## Requisitos de hardware

- VRAM estimada: el decodificador ocupa 8,2 MB en fp32; el modelo completo requiere cargar además el language model de flujo y el codificador Mimi de Kyutai, cuyo peso no se detalla en la información disponible.
- GPU recomendadas: no se especifican; el diseño está orientado a CPU. Cualquier GPU con soporte PyTorch 2.5 o superior puede ejecutar la variante fp32.
- CPU: funciona en Raspberry Pi Zero W con el motor loom/ggml y cuantización Q8_0; en PyTorch fp32 se necesita una CPU convencional.
- Cabe en GPU de consumo: sí, con holgura, siempre que se disponga de memoria para el resto del pipeline Pocket-TTS.
- Opciones de despliegue: paquete Python `pocket_tts_fastdec` sobre PyTorch ≥ 2.5 y `pocket-tts>=4.0.1`; CLI `pocket-tts-fastdec`; motor loom/ggml con pesos Q8_0 para entornos embebidos. No se mencionan vLLM, TGI ni llama.cpp.
- Latencia y throughput: en Raspberry Pi Zero W, 4,8 s de audio se generan en 3,1-3,9 s (2m), 4,7-5,8 s (7m) y 8,5-9 s (18m). En hardware superior no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tasa | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocket-tts-fastdec-18m (este) | 2,05 M (solo decodificador) | latentes 12,5 Hz, streaming causal | UTMOS 4,20 (alba) | CC-BY-4.0 | Hugging Face, requiere pesos base de Kyutai |
| Mimi decoder stock (Pocket-TTS 18m) | no disponible | transformer a 200 Hz, contexto de 50 pasos | UTMOS 4,40 (alba) | la del modelo base de Kyutai | integrado en kyutai/pocket-tts |
| Pocket-TTS 2m / 7m con este decodificador | mismos pesos de decodificador | idéntico | no disponible por variante | CC-BY-4.0 | un repo por tamano |

La comparación directa solo es posible contra el decodificador Mimi original del propio Pocket-TTS, ya que este repositorio no es un modelo TTS independiente. No se dispone de datos de otros decodificadores neuronales de audio comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo TTS autónomo: requiere descargar los pesos restringidos de `kyutai/pocket-tts` y aceptar sus términos; sin ellos no genera audio.
- Solo soporta inglés y solo se ha probado con las variantes `english_18m_refl_2026-10` de 2m, 7m y 18m; no se garantiza funcionamiento con otros modelos de Pocket-TTS.
- El decodificador es deliberadamente lossy: la caída media es de ~0,3 UTMOS, pero algunas voces pierden más que otras (se cita `marius` como caso desfavorable).
- Ruido de semilla de ±0,03 UTMOS: las comparaciones de calidad deben promediarse sobre varias utterances.
- En Raspberry Pi Zero W con la variante 18m el cuello de botella es el language model stock, no el decodificador; el tiempo real no está garantizado en esa combinación.
- Riesgo de artefactos o degradación en voces no evaluadas y en textos fuera del dominio de las frases Harvard usadas para la medición.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no exime de cumplir la licencia del modelo base de Kyutai.
- No se han publicado evaluaciones de sesgo, robustez ante ruido de referencia o comportamiento en idiomas distintos del inglés.
- El repositorio tiene 0,0 GB de tamaño declarado, por lo que el paquete Python y los samples se descargan aparte; conviene verificar la integridad de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fdemelo/pocket-tts-fastdec-18m
- Modelo base Pocket-TTS de Kyutai: https://huggingface.co/kyutai/pocket-tts
- Paper de referencia: https://arxiv.org/abs/2509.06926
- Samples de audio: https://huggingface.co/fdemelo/pocket-tts-fastdec-18m/tree/main/samples
- Instalación del paquete: `pip install "git+https://huggingface.co/fdemelo/pocket-tts-fastdec-18m"`
