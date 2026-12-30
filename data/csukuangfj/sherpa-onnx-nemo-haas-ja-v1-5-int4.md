# csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5-int4

## Resumen

`sherpa-onnx-nemo-haas-ja-v1.5-int4` es un paquete de exportación a ONNX del modelo de reconocimiento automático del habla (ASR) en japonés Haas-ja-v1.5, desarrollado originalmente por Third Intelligence y convertido por csukuangfj para su uso con la librería sherpa-onnx. El paquete está pensado para reconocimiento de voz offline en japonés y expone un grafo de codificador cuantizado en INT4 acompañado de decodificador y joiner en INT8.

La arquitectura subyacente es un transducer NeMo de tipo TDT (Token-and-Duration Transducer) con codificador de 24 capas. El tamaño total del repositorio es de 0,4 GB y la licencia es Apache-2.0, lo que facilita su integración en productos comerciales. La conversión emplea cuantización de pesos Q4 en 264 matrices del codificador (cuatro de feed-forward, cinco de atención y dos de convolución pointwise por capa), con grupos de 64 pesos, tres rondas de ajuste de escala y códigos en el rango [-8, 7].

Su relevancia actual radica en que permite ejecutar ASR en japonés completamente offline en dispositivos con recursos limitados, con dos modos de decodificación seleccionables por stream (`verbatim` e `intended`) que ajustan la transcripción según se quiera una salida literal o una interpretación más natural. No se ha publicado información sobre requisitos de hardware ni resultados de benchmarks en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo TDT (Token-and-Duration Transducer), codificador de 24 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (paquete completo), INT8 (todos los grafos) e INT4 en codificador (Q4 con decodificador y joiner en INT8) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder, decoder, joiner) con pesos externos (`encoder.weights`, `encoder.int8.weights`, `encoder.int4.weights`), `tokens.txt` y `bpe.vocab` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NeMo TDT, un transducer de token y duración con un codificador de 24 capas que incluye cuatro matrices de feed-forward, cinco de atención y dos de convolución pointwise por capa. La exportación selecciona 264 matrices del codificador para cuantización Q4 y aplica INT8 a los grafos completos de decodificador y joiner, además de la proyección de salida de subsampling del codificador (`encoder.pre_encode.out.weight`). El resto de los pesos del codificador, las activaciones y los estados del decodificador permanecen en FP32.

Los pesos Q4 empaquetan dos códigos de 4 bits por byte, con grupos de 64 pesos y escalas redondeadas a FP16 antes de almacenarse como FP32 para los operadores ONNX. Las convoluciones pointwise elegibles se convierten en transposiciones y operaciones `MatMulNBits` con `bits=4`. La conversión emplea un fichero `quantization.json` que identifica los pesos fuente por forma y contenido, de modo que el emparejamiento es independiente de los nombres de inicializadores generados. No se ha detallado en la documentación disponible la composición del dataset de entrenamiento, el número de tokens ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en japonés en modo offline.
- Transcripción con dos modos seleccionables por stream: `verbatim` (por defecto) e `intended`, que ajustan la salida a una transcripción literal o interpretada.
- El grafo del decodificador acepta un `mode ID` en cada paso de predicción: 0 selecciona `verbatim` y 1 selecciona `intended`.
- Ejecución mediante ONNX Runtime con soporte en API C++, API C y bindings de lenguajes que expongan opciones de stream.
- Uso de pesos externos para el codificador, que deben mantenerse junto al grafo correspondiente.
- No incluye enrolment de hablante ni streaming con búfer en esta exportación.

## Casos de uso

- Transcripción offline en dispositivos embebidos: al ser un paquete ONNX con codificador INT4 y decodificador/joiner INT8, puede desplegarse en dispositivos sin GPU dedicada para transcribir audio japonés localmente sin enviar datos a la nube.
- Subtitulado de vídeo pregrabado: el modo offline y la ausencia de dependencia de servicios externos permiten generar subtítulos en japonés por lotes sobre ficheros de audio ya almacenados.
- Atención al cliente telefónica: la integración con la API C++ de sherpa-onnx permite transcribir llamadas grabadas en japonés y alimentar pipelines de postprocesado o análisis QA.
- Accesibilidad para personas con discapacidad auditiva: transcripción de conversaciones o clases en japonés mediante el flujo de decodificación offline del reconocedor.
- Análisis de contenido para medios: indexación y búsqueda textual de archivos de audio japonés usando la salida de `verbatim` cuando se requiere fidelidad literal, o `intended` cuando se busca lectura natural.
- Integración en aplicaciones de escritorio y móviles mediante los bindings de sherpa-onnx, aprovechando el bajo tamaño del paquete (0,4 GB) para reducir el peso de la distribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño total del repositorio es de 0,4 GB, pero no se especifica el pico de memoria de inferencia para cada paquete.
- GPU recomendadas: no disponible en la información proporcionada.
- Ejecución en GPU de consumo: no se confirma en la documentación; el paquete está orientado a sherpa-onnx y ONNX Runtime, que pueden ejecutarse en CPU y GPU, pero no se detallan los requisitos mínimos.
- Opciones de despliegue: ONNX Runtime a través de sherpa-onnx (API C++, API C y bindings), herramienta `sherpa-onnx-offline` y scripts de Python de prueba incluidos en el repositorio de sherpa-onnx.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Cuantizacion | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| sherpa-onnx-nemo-haas-ja-v1.5-int4 | NeMo TDT, 24 capas | Q4 en codificador, INT8 en decodificador y joiner | japones | Apache-2.0 | ONNX |
| third-intelligence/Haas-ja-v1.5 | NeMo TDT (modelo base) | no disponible | japones | no disponible | no disponible |
| StudioYebisu-ship-it/Haas-ja-v1.5-Ternary-4bit | Ternario 4 bits (referencia de packing) | 4 bits ternario | japones | Apache-2.0 | no disponible |
| sherpa-onnx-nemo-haas-ja-v1.5 (FP32) | NeMo TDT, 24 capas | FP32 | japones | Apache-2.0 | ONNX |

## Limitaciones y advertencias

- Solo soporta el japonés; no se indica multilingüismo.
- La cuantización INT4 se aplica únicamente al codificador; el decodificador y el joiner son INT8, por lo que el ahorro de memoria es parcial.
- Las escalas de cuantización se redondean a FP16 pero se almacenan como FP32 para los operadores ONNX; no se afirma que toda la computación sea entera.
- Esta exportación no incluye enrolment de hablante ni streaming con búfer, aunque el modelo base pueda soportarlos.
- El codificador usa pesos externos; es obligatorio mantener `encoder.int4.weights` junto a `encoder.int4.onnx` o la carga fallará.
- Se desconoce el impacto de la cuantización Q4 en la tasa de error de palabra (WER) frente al modelo FP32, ya que no hay benchmarks publicados.
- No se dispone de información sobre sesgos específicos del modelo base ni sobre su dataset de entrenamiento.
- No se publica información sobre latencia, throughput ni requisitos de hardware.
- El fichero `quantization.json` no se incluye en el paquete de ejecución; solo se necesita para el proceso de exportación.

## Enlaces

- Página de Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5-int4
- Modelo base (Third Intelligence Haas-ja-v1.5): https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Referencia de packing ternario 4 bits: https://huggingface.co/StudioYebisu-ship-it/Haas-ja-v1.5-Ternary-4bit/blob/main/packing.py
- WAV de prueba `ja2.wav`: https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/ja2.wav
