# exoplanet/canary-1b-v2-finnish-coreml

## Resumen

`exoplanet/canary-1b-v2-finnish-coreml` es una conversión a Core ML del modelo de reconocimiento automático del habla (ASR) `RASMUS/Finnish-ASR-Canary-v2`, a su vez un ajuste fino sobre `nvidia/canary-1b-v2` especializado en finés. Lo publica el usuario `exoplanet` y su objetivo es permitir la inferencia local en dispositivos Apple (iPhone, iPad y Mac) mediante el Neural Engine, sin depender de servidores ni de frameworks de Python en tiempo de ejecución.

La conversión sigue el esquema de tres partes de `FluidInference/canary-1b-v2-coreml` (procesador de audio, encoder y decoder) pero procesa ventanas de 30 segundos de audio de una sola vez, con pesos cuantizados a 8 bits en el encoder y el decoder. El modelo base tiene 1.000 millones de parámetros y arquitectura tipo encoder-decoder transformer (familia Canary de NVIDIA), con un vocabulario de 16.384 piezas BPE.

Es relevante porque demuestra que un modelo ASR de mil millones de parámetros puede ejecutarse en un iPhone 15 Pro transcribiendo 30 segundos de audio en unos 2 segundos, con un consumo de aplicación de aproximadamente 1,2 GB. El repo ocupa 1,0 GB y se distribuye con licencia MIT, lo que facilita su integración en aplicaciones comerciales de iOS y macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Canary, familia NVIDIA NeMo), convertido a Core ML; tres componentes: `Sound.mlmodelc`, `Encoder.mlmodelc`, `Decoder.mlmodelc` |
| Parametros totales | 1.000 millones (heredados de `nvidia/canary-1b-v2` / `RASMUS/Finnish-ASR-Canary-v2`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por pasada (entrada de 480.000 muestras a 16 kHz); 376 frames de salida del encoder (`heard` [1, 376, 1024]) y 256 posiciones de decoder (`place` [1, 256]) |
| Tipos de cuantizacion | Pesos de 8 bits en `Encoder.mlmodelc` y `Decoder.mlmodelc`; `Sound.mlmodelc` en float32 |
| Idiomas soportados | Finés (`fi`) |
| Licencia | MIT |
| Formato de pesos | Core ML (`mlmodelc`), más `vocab.json` con 16.384 piezas |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder de la familia Canary (NVIDIA NeMo). El pipeline Core ML se divide en tres submodelos: un procesador de audio en float32 (`Sound.mlmodelc`) que transforma `audio` [1, 480000] más `length` en `features` y `feature_length`; un encoder en Neural Engine con pesos de 8 bits que recibe `features` [1, 128, 3001] y produce `heard` [1, 376, 1024] con su máscara `heard_mask`; y un decoder también en Neural Engine con pesos de 8 bits que toma `tokens`, `written`, `place` [1, 256], `heard` y `heard_mask` y devuelve `scores` [1, 16384] para el token siguiente a `place`.

La decodificación es voraz (greedy), sin caché KV y sin el modelo de lenguaje auxiliar opcional que sí incorpora el modelo original. Para finés con puntuación, los tokens de inicio son `16053, 7, 4, 16, 70, 70, 5, 9, 11, 13` y el token de fin es `3`. La información disponible no especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el ajuste fino del modelo finés; se trata de datos del modelo base `RASMUS/Finnish-ASR-Canary-v2` y de `nvidia/canary-1b-v2` que no aparecen en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en finés, con salida de texto y puntuación.
- Transcripción de audio en ventanas de hasta 30 segundos por inferencia.
- Funcionamiento completamente local en dispositivos Apple con Neural Engine, sin conexión de red.
- Inferencia en tiempo real práctica: 30 segundos de audio en aproximadamente 2 segundos sobre un iPhone 15 Pro.
- Vocabulario de 16.384 tokens BPE, suficiente para finés y signos de puntuación.
- No se documenta soporte de tool calling, function calling, agentes, capacidades multimodales (visión, audio como entrada más allá del propio ASR) ni modo de razonamiento extendido.
- No se documenta traducción ni detección automática de idioma; el modelo está orientado exclusivamente al finés.

## Casos de uso

- Transcripción de notas de voz en aplicaciones iOS: el modelo procesa hasta 30 segundos de audio por pasada directamente en el Neural Engine, por lo que una app de notas puede transcribir grabaciones sin enviar datos a la nube, algo especialmente relevante para contenido personal o confidencial.
- Subtitulado y actas de reuniones locales en macOS: integrado en un flujo de captura de micrófono, permite generar transcripciones en finés en un Mac con Apple Silicon sin depender de servicios externos y cumpliendo requisitos estrictos de privacidad.
- Accesibilidad para personas con discapacidad auditiva: una app puede convertir voz en texto en tiempo real en el propio dispositivo, con latencia baja (unos 2 segundos por cada 30 de audio en iPhone 15 Pro), útil en conversaciones cara a cara.
- Búsqueda sobre archivos de audio en finés: indexar grabaciones de llamadas o podcasts y hacerlas consultables mediante transcripción por lotes en servidores Mac o en una granja de dispositivos Apple.
- Dictado en aplicaciones de terceros: el modelo sirve como motor de voz a texto para editores de texto o formularios, aprovechando la cuantización de 8 bits para mantener un tamaño de app razonable (aproximadamente 1,2 GB en el dispositivo).
- Investigación sobre ASR en lenguas de menor difusión: dado que el modelo base `RASMUS/Finnish-ASR-Canary-v2` está ajustado para finés y la conversión expone pesos de 8 bits, resulta útil para experimentos de evaluación y comparación de esquemas de cuantización en dispositivos móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica únicamente una prueba cualitativa: sobre nueve clips sintéticos, ocho transcripciones fueron idénticas a las del modelo original y una difirió en dos frases. Las tasas de error (WER) no se midieron para esta conversión y remiten a la model card del modelo original.

## Requisitos de hardware

- Inferencia exclusiva en dispositivos Apple con Core ML: requiere iOS 18 o macOS 15 como mínimo.
- En un iPhone 15 Pro, 30 segundos de audio se transcriben en aproximadamente 2 segundos y la aplicación ocupa alrededor de 1,2 GB de memoria.
- El primer cargamento tras la instalación tarda aproximadamente 40 segundos.
- El encoder y el decoder se ejecutan en el Neural Engine con pesos de 8 bits; el procesador de audio (`Sound.mlmodelc`) corre en CPU en float32.
- Tamaño del repositorio: 1,0 GB.
- No cabe en GPU de escritorio convencional en esta forma, ya que los pesos están en formato Core ML y no en safetensors o GGUF; para desplegar el modelo base en servidores habría que usar `RASMUS/Finnish-ASR-Canary-v2` o `nvidia/canary-1b-v2` con NeMo, vLLM u otro runtime compatible.
- No se proporcionan datos de throughput o latencia para hardware distinto del iPhone 15 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `exoplanet/canary-1b-v2-finnish-coreml` | 1.000 M | 30 s de audio por pasada | Finés | MIT | Core ML; ejecución local en Apple |
| `RASMUS/Finnish-ASR-Canary-v2` | 1.000 M (modelo base) | Ventana definida por el modelo NeMo original (no detallada en la información) | Finés | No indicada en la información proporcionada | NeMo (`canary-finnish-v2.nemo`); referencia para servidores |
| `nvidia/canary-1b-v2` | 1.000 M | Ventana del modelo original (no detallada en la información) | Multilingüe (no detallado en la información) | CC BY 4.0 | NeMo; base sobre la que se ajustó el modelo finés |
| `FluidInference/canary-1b-v2-coreml` | aproximadamente 1.000 M (misma base) | Procesado por partes, sin ventana única de 30 s | Multilingüe (no detallado) | No indicada en la información proporcionada | Core ML; esquema de tres componentes del que deriva esta conversión |

La ventaja diferencial de esta versión frente a los modelos NeMo es la ejecución nativa en dispositivos Apple sin Python ni GPU de servidor. Su desventaja es la pérdida de la decodificación con caché y del modelo de lenguaje auxiliar del original, además de que no se han medido tasas de error formales.

## Limitaciones y advertencias

- No se han medido tasas de error (WER) para esta conversión; solo se reporta una comparación cualitativa sobre nueve clips sintéticos, con una discrepancia en dos frases, por lo que el impacto de la cuantización a 8 bits no está cuantificado.
- La decodificación es greedy, sin caché KV y sin el modelo de lenguaje auxiliar del original, lo que puede degradar la calidad frente a la versión NeMo en casos ambiguos.
- La ventana es de 30 segundos por pasada: los audios más largos requieren segmentación externa por parte de la aplicación y pueden sufrir errores en los cortes.
- El modelo está especializado solo en finés; no se documenta detección de idioma ni soporte multilingüe, y su uso en otras lenguas puede producir transcripciones sin sentido.
- No se documentan sesgos específicos, pero al ser un ASR dependiente de datos de entrenamiento no detallados, es esperable un rendimiento menor en acentos regionales, ruido de fondo o habla solapada.
- Riesgo de alucinación del decoder en silencios o audio ruidoso, como es habitual en modelos de ASR autoregresivos; no se documenta mecanismo de mitigación.
- Requiere iOS 18 o macOS 15 o posteriores; no funciona en versiones anteriores.
- La licencia del artefacto es MIT, pero el modelo original de NVIDIA es CC BY 4.0, lo que introduce obligaciones de atribución en la cadena de derivación.
- No se admite el uso en servidores Linux con GPU sin reconvertir a otro formato, ya que el repo solo contiene artefactos Core ML.

## Enlaces

- [Modelo en Hugging Face: exoplanet/canary-1b-v2-finnish-coreml](https://huggingface.co/exoplanet/canary-1b-v2-finnish-coreml)
- [Modelo base: RASMUS/Finnish-ASR-Canary-v2](https://huggingface.co/RASMUS/Finnish-ASR-Canary-v2)
- [Modelo original: nvidia/canary-1b-v2](https://huggingface.co/nvidia/canary-1b-v2)
- [Conversión de referencia: FluidInference/canary-1b-v2-coreml](https://huggingface.co/FluidInference/canary-1b-v2-coreml)
- [Licencia CC BY 4.0 del modelo original de NVIDIA](https://creativecommons.org/licenses/by/4.0/)
