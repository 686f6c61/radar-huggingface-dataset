# iapp/OpenThai2.0-ASR-Streaming-ONNX

## Resumen

OpenThai2.0-ASR-Streaming-ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) en tailandés OpenThai2.0-ASR-Streaming de iApp Technology, desarrollado en el marco del proyecto OpenThai (anteriormente OpenThaiGPT) y presentado junto con AIEAT. El modelo original parte de un checkpoint NeMo y esta exportación permite ejecutarlo únicamente con ONNX Runtime, sin Python ni PyTorch, sobre CPU. Es la build que el asistente ChindaBot descarga para su función de dictado (botón de micrófono).

Arquitectónicamente es un encoder FastConformer cache-aware de 24 capas y anchura 1024 (609 M parámetros) con un prompt de idioma, acoplado a un decoder RNN-T basado en una LSTM de 2 capas y 640 unidades sobre un vocabulario de 14.988 piezas SentencePiece, sumando 640 M parámetros en total. La exportación fija el contexto de atención del encoder en [56, 6], lo que corresponde a un contexto de 560 ms, adecuado para transcripción en streaming.

Su relevancia práctica reside en que ofrece ASR tailandés con licencia OpenMDW-1.1 en un paquete autónomo y ligero (3,6 GB de repositorio, con variantes fp32 e int8) que se puede integrar en aplicaciones de escritorio o embedded sin dependencias de frameworks de deep learning. La model card advierte de que las cifras de precisión publicadas corresponden al modelo NeMo original, no a esta exportación, y de que la variante int8 no ha sido medida sobre habla real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer cache-aware (24 capas, 1024) + decoder RNN-T (LSTM 2 capas, 640) |
| Parametros totales | 640 M (609 M en el encoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto de atención del encoder [56, 6], equivalente a 560 ms de audio por ventana |
| Tipos de cuantizacion | fp32 (completa) e int8 (MatMuls del encoder cuantizadas) |
| Idiomas soportados | Tailandés (th); prompt 32 para tailandés, prompt 63 para tailandés mezclado con inglés |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | ONNX (opset 17): `encoder.onnx`, `decoder_joint.onnx`, `tokens.txt`, junto a ficheros `.onnx.data` |

## Arquitectura y entrenamiento

El modelo combina un encoder FastConformer cache-aware con atención a contexto limitado, lo que permite procesar audio de forma incremental manteniendo un estado de caché entre fragmentos. La entrada es audio mono a 16 kHz representado como 128 bandas log-mel (ventana Hann de 25 ms, salto de 10 ms, pre-énfasis 0,97, sin normalización). El encoder recibe `audio_signal` con forma `[1, 128, T]`, `length` `[1]` y `prompt_index` `[1]`, y devuelve `encoded` con forma `[1, T/8, 1024]` con el prompt ya aplicado.

El decoder es un RNN-T greedy de un paso: `decoder_joint.onnx` toma `encoder_outputs` `[1, 1024, 1]`, `targets` `[1, 1]`, `target_length` `[1]` y los dos estados de la LSTM `[2, 1, 640]`, y produce 14.989 puntuaciones (la última es el token blank, id 14988) junto con los estados siguientes. Antes del argmax debe sumarse un sesgo a la puntuación del blank: −1,0 en modo estándar y −2,5 para clips de menos de dos segundos. El vocabulario son 14.988 piezas SentencePiece, donde `▁` representa un espacio.

La model card no detalla el volumen ni la composición del dataset de entrenamiento, ni si hubo RLHF o DPO (no aplica habitualmente en ASR). El modelo se construye sobre el modelo ASR streaming de NVIDIA Nemotron. La exportación se realizó el 10 de noviembre de 2026 con opset 17 y se validó contra una referencia numpy + ONNX Runtime y contra la implementación en Rust de ChindaBot, obteniendo el mismo texto token a token que el modelo NeMo en tres clips de 3,5 s, 8 s y 26 s.

## Capacidades

- Reconocimiento de voz en tailandés en modo streaming con ventanas de 560 ms.
- Soporte de habla mixta tailandés-inglés mediante el prompt de idioma 63.
- Ejecución autónoma con ONNX Runtime sobre CPU, sin Python ni PyTorch.
- Inferencia de baja latencia: en una CPU Apple M3 Max procesa 3,5 s de habla en 0,16 s con precisión completa.
- Decodificación greedy RNN-T con control del sesgo del token blank para ajustar el comportamiento en clips cortos.
- Dos variantes de precisión (fp32 e int8) para equilibrar calidad y consumo de memoria.
- Uso previsto en dictado (una utterance cada vez) y en transcripción por fragmentos cortados en pausas.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del propio ASR.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: ChindaBot ya lo usa para el botón de micrófono, sustituyendo la escritura por voz en tailandés; el modelo está optimizado para procesar una utterance cada vez, que es exactamente el patrón del dictado.
- Transcripción de reuniones y notas de voz: dividiendo la grabación en fragmentos cortados en pausas y decodificando cada uno, se obtiene la transcripción completa evitando la pérdida de palabras tras silencios prolongados que sufre la decodificación en un único stream.
- Subtitulado y transcripción en streaming de contenido en tailandés: el contexto de 560 ms y el encoder cache-aware permiten alimentar audio de forma incremental con latencia baja, adecuado para aplicaciones de accesibilidad o monitorización.
- Integración en aplicaciones móviles o embedded sin stack de Python: al ejecutarse solo con ONNX Runtime sobre CPU, puede embeberse en apps nativas (por ejemplo, la implementación Rust de ChindaBot) y en dispositivos sin GPU.
- Procesado por lotes en servidores sin GPU: la variante int8 reduce el peso del encoder de 2,45 GB a 0,88 GB, lo que permite desplegar transcripción masiva en máquinas CPU con memoria limitada, aceptando la advertencia de que su precisión no ha sido medida.
- Asistentes de voz para atención al cliente en tailandés: el prompt de idioma mixto (63) permite manejar consultas donde el usuario intercala términos en inglés, frecuente en contextos técnicos y comerciales.
- Investigación y evaluación de ASR tailandés: al ser una exportación ONNX verificada token a token contra el modelo NeMo, sirve como referencia reproducible para comparar pipelines de inferencia sin depender de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta exportación ONNX. La model card incluye una gráfica que compara el modelo NeMo del que procede (iapp/OpenThai2.0-ASR-Streaming) frente a Typhoon ASR Streaming 0.6B (tal cual y con su LM de 4-gramas) y la base Nemotron, con tasas de error de caracteres medias sobre FLEURS, GigaSpeech2, TVSpeech, LOTUSDIS e Isan a 560 ms, pero los valores numéricos no se recogen en el texto proporcionado. Las cifras de la variante int8 no han sido medidas.

Datos de rendimiento disponibles: en una CPU Apple M3 Max, el modelo en precisión completa transcribe 3,5 s de habla en 0,16 s (aproximadamente 22 veces más rápido que tiempo real). No se dispone de datos de throughput en otras plataformas.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para ejecución en CPU con ONNX Runtime.
- Memoria RAM estimada: en torno a 2,5-3 GB para la variante fp32 (pesos del encoder de 2,45 GB más el decoder y el runtime) y en torno a 1 GB para la variante int8 (0,88 GB de pesos del encoder).
- GPU: no se documenta soporte ni requisitos de GPU; el caso de uso declarado es CPU.
- Consumer GPU: no disponible; el diseño no la requiere.
- Opciones de despliegue: ONNX Runtime (referencia numpy + ONNX Runtime validada) y la implementación en Rust de ChindaBot. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia: 0,16 s para 3,5 s de audio en Apple M3 Max (fp32). No hay datos de latencia para int8 ni para otras CPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| OpenThai2.0-ASR-Streaming-ONNX (este) | 640 M | 560 ms por ventana | Tailandés (+ mezcla con inglés) | OpenMDW-1.1 | ONNX |
| OpenThai2.0-ASR-Streaming (NeMo) | 640 M | 560 ms por ventana | Tailandés (+ mezcla con inglés) | OpenMDW-1.1 | NeMo |
| Typhoon ASR Streaming 0.6B | 0,6 B (aprox.) | no disponible | Tailandés | no disponible | no disponible |
| Nemotron ASR streaming (base) | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card sitúa a este modelo frente a Typhoon ASR Streaming 0.6B (con y sin su LM de 4-gramas) y frente a la base Nemotron en la gráfica de error de caracteres, pero no se proporcionan los valores numéricos ni los detalles de licencia y formato de los competidores. El modelo NeMo del que se exporta es funcionalmente equivalente en texto generado, según la validación token a token descrita.

## Limitaciones y advertencias

- Las cifras de precisión publicadas corresponden al modelo NeMo original, no a esta exportación ONNX; las variantes int8 no han sido medidas sobre habla real.
- Decodificado como un único stream largo, el modelo pierde algunas palabras tras pausas de casi silencio; es necesario cortar la grabación en pausas o usar dictado utterance a utterance.
- Solo soporta tailandés (y tailandés mezclado con inglés mediante prompt); no es un modelo multilingüe general.
- El sesgo del token blank debe ajustarse manualmente (−1,0 estándar, −2,5 para clips de menos de dos segundos); un valor incorrecto degrada la salida.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; la model card remite al fichero LICENSE y al enlace oficial, y no se detallan aquí las restricciones concretas.
- El modelo se construye sobre el modelo ASR streaming de NVIDIA Nemotron, por lo que pueden aplicar condiciones adicionales derivadas de esa base.
- No se documentan sesgos específicos, tasas de alucinación ni comportamiento en acentos o dialectos distintos de los conjuntos de evaluación (FLEURS, GigaSpeech2, TVSpeech, LOTUSDIS e Isan).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.0-ASR-Streaming-ONNX
- Modelo NeMo original: https://huggingface.co/iapp/OpenThai2.0-ASR-Streaming
- ChindaBot: https://huggingface.co/iapp/chindabot
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Recursos de la model card (gráfica de benchmarks y logos): https://huggingface.co/datasets/iapp/OpenThai2.0-model-card-assets
