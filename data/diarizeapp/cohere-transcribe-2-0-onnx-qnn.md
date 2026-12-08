# diarizeapp/cohere-transcribe-2.0-onnx-qnn

## Resumen

Cohere Transcribe 2.0 (2B) en formato Qualcomm Hexagon HTP es una compilación precompilada del modelo de reconocimiento automático del habla (ASR) Cohere Transcribe 2.0, desarrollado originalmente por Cohere Labs. Esta versión concreta la mantiene el equipo de diarizeapp y empaqueta los grafos del encoder y del decoder como EPContext de ONNX Runtime para el proveedor de ejecución QNN (Qualcomm Neural Network), de modo que el modelo se ejecute sobre la NPU Hexagon de los SoC Snapdragon X Elite sin necesidad de compilar en tiempo de ejecución.

El modelo base es un sistema ASR de aproximadamente 2.000 millones de parámetros con soporte para 14 idiomas (inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, árabe, japonés, chino, vietnamita y coreano). Esta variante no es un modelo nuevo: es un artefacto de despliegue optimizado que conserva los pesos del modelo original pero los reorganiza en buckets estáticos de frames mel (encoder) y de caché KV (decoder), con pesos compartidos entre buckets.

Su relevancia es práctica: permite ejecutar un modelo ASR de 2B en portátiles con Snapdragon X Elite aprovechando la NPU en lugar de la CPU o la GPU, lo que reduce consumo energético y mejora la latencia en aplicaciones de transcripción y diarización en local. El repositorio ocupa 0,3 GB, coherente con pesos cuantizados y grafos precompilados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (modelo base Cohere Transcribe 2.0), exportado a ONNX con EPContext para QNN |
| Parametros totales | ~2B (según el título del repositorio: "Cohere Transcribe 2.0 (2B)") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el encoder usa buckets estáticos de frames mel (500, 1000, 2000, 3000) y el decoder buckets de caché KV (64, 128, 256) |
| Tipos de cuantizacion | no disponible (el artefacto incluye ficheros `_qnn.bin` de pesos para QNN; el esquema exacto no se detalla) |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, vi, ko (14 idiomas) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (EPContext) + ficheros binarios QNN (`encoder_model_f500_ctx_qnn.bin`, `decoder_model_merged_kv64_ctx_qnn.bin`) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR encoder-decoder de tipo transformer con unos 2.000 millones de parámetros. El encoder procesa frames mel del audio de entrada y el decoder genera la transcripción consumiendo una caché KV. Esta variante concreta no aporta información sobre el entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la model card de CohereLabs/cohere-transcribe-2.0.

La innovación técnica de este artefacto está en el despliegue: se han generado buckets estáticos para el encoder (`encoder_model_f500`, `f1000`, `f2000`, `f3000`) y para el decoder (`decoder_model_merged_kv64`, `kv128`, `kv256`), todos con pesos compartidos, y se han precompilado como EPContext de ONNX Runtime para el QNNExecutionProvider. Esto evita la compilación JIT en el dispositivo y permite que la NPU Hexagon del Snapdragon X Elite ejecute los grafos directamente. El bucket de encoder se selecciona según la duración del audio y el de decoder según la longitud de la secuencia generada.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 14 idiomas.
- Procesamiento por buckets de duración: el encoder admite entradas de 500, 1000, 2000 y 3000 frames mel, lo que cubre desde fragmentos cortos hasta audios de varios minutos según la tasa de frames.
- Decoder con caché KV estática en buckets de 64, 128 y 256 posiciones, adecuado para transcripciones de longitud corta y media.
- Ejecución acelerada en NPU Hexagon mediante QNNExecutionProvider de ONNX Runtime.
- Integración con la herramienta `diarize` para resolución automática de hardware y pipelines de diarización.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción local en portátiles Snapdragon X Elite: el modelo se ejecuta sobre la NPU Hexagon, lo que permite transcribir reuniones o notas de voz sin conexión y con bajo consumo energético.
- Diarización de reuniones: integrado en `diarize`, el modelo proporciona la transcripción por segmentos que luego se atribuyen a cada hablante, aprovechando los buckets de encoder para audios de distinta duración.
- Subtitulado de vídeo en 14 idiomas: el soporte multilingüe permite generar subtítulos en inglés, español, francés, alemán, japonés o coreano a partir del audio original.
- Actas y resúmenes de llamadas: la transcripción resultante alimenta pipelines posteriores de resumen o extracción de acciones, ejecutándose en local para cumplir requisitos de privacidad.
- Atención al cliente con grabaciones: transcripción de llamadas para análisis de calidad y búsqueda, desplegada en estaciones de trabajo con Snapdragon X Elite sin depender de la nube.
- Investigación en ASR: el formato ONNX con buckets estáticos facilita experimentar con latencias y consumo en hardware ARM, comparando el rendimiento de la NPU frente a CPU y GPU.
- Accesibilidad: dictado y transcripción en tiempo real para usuarios con discapacidad auditiva en aplicaciones de escritorio sobre hardware Snapdragon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm Snapdragon X Elite con NPU Hexagon y soporte de QNNExecutionProvider en ONNX Runtime.
- VRAM: no aplica; el modelo se ejecuta sobre la NPU y la memoria del sistema. El repositorio ocupa 0,3 GB, por lo que la huella de pesos es reducida.
- GPU recomendadas: no aplica para esta variante; para el modelo base sin compilar se requeriría una GPU con suficiente memoria para 2B parámetros (no especificado).
- Cabe en hardware consumer: sí, específicamente en portátiles con Snapdragon X Elite; no está pensado para GPU NVIDIA ni para CPU genérica sin recompilar.
- Opciones de despliegue: ONNX Runtime con QNNExecutionProvider sobre Windows on ARM; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al tratarse de un artefacto ASR específico de Qualcomm.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (esta variante QNN) | ~2B | buckets estáticos (500-3000 frames mel; KV 64-256) | 14 | cc-by-4.0 | ONNX/QNN para Snapdragon X Elite |
| CohereLabs/cohere-transcribe-2.0 (modelo base) | ~2B | no disponible | 14 | cc-by-4.0 | Pesos originales en Hugging Face |
| Whisper large-v3 | ~1,55B | 30 s de audio por ventana | ~99 | MIT | PyTorch, ONNX, CTranslate2, whisper.cpp |
| NVIDIA Parakeet TDT 0.6B | ~0,6B | audio variable | principalmente inglés | cc-by-4.0 | NeMo, ONNX |

La comparativa con Whisper y Parakeet se ofrece como referencia de categoría; no se dispone de datos de rendimiento comparativo para esta variante concreta.

## Limitaciones y advertencias

- Artefacto específico de hardware: solo funciona con QNNExecutionProvider y NPU Hexagon de Snapdragon X Elite; no es portable a otras plataformas sin recompilar.
- Los buckets son estáticos: audios fuera de los rangos cubiertos (más de 3000 frames mel o transcripciones de más de 256 tokens en el bucket mayor) requieren gestión externa o recompilación.
- No se documentan datos de entrenamiento, sesgos ni tasas de alucinación del modelo base; deben consultarse en la model card original de CohereLabs.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base y de los pesos originales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte limitados.
- No se especifica el esquema exacto de cuantización ni la pérdida de precisión respecto al modelo original.
- El rendimiento en idiomas distintos del inglés no está cuantificado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diarizeapp/cohere-transcribe-2.0-onnx-qnn
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Perfil del autor: https://huggingface.co/diarizeapp
- ONNX Runtime QNN Execution Provider: https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html
- Qualcomm Snapdragon X Elite: https://www.qualcomm.com/products/mobile-computers/snapdragon-x-elite
