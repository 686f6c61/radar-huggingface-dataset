# mobilint/whisper-small.en-aries-rb

## Resumen

`mobilint/whisper-small.en-aries-rb` es una compilación del modelo de reconocimiento automático del habla (ASR) Whisper small.en de OpenAI, preparada por Mobilint para ejecutarse en su acelerador NPU aries-rb. No se trata de un modelo nuevo: es el checkpoint `openai/whisper-small.en` (commit `e8727524f962ee844a7319d92be39ac1bd25655a`) cuantizado y compilado con el formato propietario `.mxq`, junto con los ficheros de runtime que carga el dispositivo.

El repositorio pesa 0,4 GB e incluye los pesos en safetensors (160 702 712 bytes) y los binarios compilados del encoder (93 637 546 bytes) y del decoder (170 038 679 bytes). El modelo base tiene 40 175 616 parámetros de pesos completos y está orientado exclusivamente a transcripción en inglés, con una ventana de audio estándar de Whisper (30 segundos por segmento).

Su relevancia es acotada: interesa a quien despliegue ASR en hardware de Mobilint aries-rb, no a quien busque un modelo de propósito general. La evaluación publicada se limita a un único benchmark (FLEURS en inglés de EE. UU.) con una retención de precisión del 95,51 % respecto al modelo en coma flotante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small.en) compilado para NPU aries-rb |
| Parametros totales | 40 175 616 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en el decoder (`maxSequenceLength: 512`, `maxCacheLength: 512`); audio en segmentos de 30 s |
| Tipos de cuantizacion | Pesos en 8 bits en todas las proyecciones (query, key, value, output, head, router, ffn.up, ffn.gate, ffn.down); activaciones en 8 o 16 bits según proyección; sin overrides por capa |
| Idiomas soportados | No disponible en los metadatos; el modelo base es `whisper-small.en`, orientado a inglés |
| Licencia | Apache 2.0 (heredada del modelo upstream, sin derechos adicionales) |
| Formato de pesos | `model.safetensors` más binarios compilados `encoder.mxq` y `decoder.mxq` |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper small.en, un transformer encoder-decoder de OpenAI entrenado para transcripción de voz en inglés. El encoder procesa espectrogramas log-Mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva con un vocabulario BPE multitokens. La versión `.en` está especializada en inglés, a diferencia de los checkpoints multilingües de la familia Whisper.

Lo específico de este repositorio es el proceso de compilación para el NPU aries-rb, identificado como variante `m3-hqsym-bcoff-head-floor` (run `20261222T192753Z-d1070d67`). Se cuantizaron los pesos a 8 bits usando un dataset de calibración propio (`mobilint/whisper-small.en_CalibrationDataset`), con activaciones mixtas de 8 y 16 bits. El encoder se asigna al core `0:0:0` y el decoder al core `0:1:0`, ambos en modo `single` y con batch size de runtime igual a 1. La evaluación se realizó con `transformers-mblt` 0.1.0. No se documentan detalles de entrenamiento adicionales, ya que el modelo no se reentrenó: solo se cuantizó y compiló.

## Capacidades

- Reconocimiento automático del habla en inglés (transcripción de audio a texto).
- Procesamiento de segmentos de audio de hasta 30 segundos por inferencia.
- Generación de texto autoregresiva en el decoder con contexto máximo de 512 tokens.
- Ejecución en hardware NPU aries-rb mediante el runtime `transformers-mblt`.
- No se documentan capacidades de traducción, tool calling, agentes, visión, audio bidireccional ni modo de razonamiento extendido.
- Multilingüismo: no disponible; el checkpoint base es monolingüe en inglés.

## Casos de uso

- Transcripción en tiempo casi real en dispositivos con NPU aries-rb: el modelo compilado ejecuta encoder y decoder en cores dedicados con batch size 1, adecuado para dictado o subtitulado local sin depender de la nube.
- Procesamiento de audio en el borde (edge computing): al caber en 0,4 GB de repositorio y ejecutarse en un NPU de bajo consumo, es apto para grabadoras, asistentes de voz empotrados o dispositivos industriales con micrófono.
- Transcripción por lotes de llamadas o reuniones en inglés: los segmentos de 30 segundos permiten trocear audios largos y transcribirlos secuencialmente con un WER de 0,0627 en FLEURS en_us.
- Integración en pipelines de accesibilidad: generación de subtítulos para contenido en inglés desplegado en hardware Mobilint.
- Evaluación comparativa de cuantización: sirve como referencia para medir la pérdida de precisión (95,51 % de retención) frente al modelo en coma flotante en un protocolo reproducible.
- Base para fine-tuning o destilación posterior en inglés: al mantener el formato safetensors y la licencia Apache 2.0, puede reutilizarse como punto de partida si se dispone del runtime adecuado.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| FLEURS | fleurs/fleurs-whisper-macro@1 | fleurs/test/en_us-all-647 | 647 | WER | 0,0627 | 0,0599 | 95,51 % |

La retención se define como NPU / float para esta métrica de tasa de error. No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb (cores `0:0:0` para encoder y `0:1:0` para decoder).
- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB y los binarios compilados suman unos 264 MB.
- GPU recomendadas: no aplica; el modelo está compilado para NPU, no para GPU.
- Compatibilidad con GPU de consumo: no disponible; los ficheros `.mxq` requieren el runtime de Mobilint.
- Opciones de despliegue: `transformers-mblt` 0.1.0 con `trust_remote_code=True` (ver ejemplo de la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El batch size de runtime es 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mobilint/whisper-small.en-aries-rb | 40,2 M (pesos) | 512 tokens decoder; audio 30 s | Apache 2.0 | Hugging Face, runtime propietario `transformers-mblt` | Compilado para NPU aries-rb; WER 0,0627 en FLEURS en_us |
| openai/whisper-small.en | 244 M (modelo small estándar) | 448 tokens decoder; audio 30 s | Apache 2.0 | Hugging Face, transformers estándar | Modelo upstream en coma flotante; WER 0,0599 en el mismo conjunto |
| openai/whisper-small | 244 M | 448 tokens decoder; audio 30 s | Apache 2.0 | Hugging Face | Variante multilingüe de la misma familia |

Los datos de parámetros de `openai/whisper-small.en` y `openai/whisper-small` no aparecen en la información proporcionada; se indica como referencia habitual de la familia. La comparación directa con otros modelos ASR (por ejemplo, Wav2Vec 2.0 o Conformer) no está disponible en la documentación del repositorio.

## Limitaciones y advertencias

- Modelo monolingüe en inglés: el checkpoint base `whisper-small.en` no está pensado para otros idiomas.
- Dependencia de hardware y runtime propietarios: los pesos `.mxq` solo se ejecutan en NPU aries-rb con `transformers-mblt`; no hay ruta documentada para GPU o CPU estándar.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio (`proxy_whisper.py`); conviene auditar antes de producción.
- Cuantización a 8 bits: la retención del 95,51 % en FLEURS implica una degradación medible del WER (0,0627 frente a 0,0599 en float).
- Evaluación limitada a un único benchmark y a un solo idioma/acento (en_us); no hay datos de robustez frente a ruido, acentos no estadounidenses o audio de baja calidad.
- Riesgo de alucinación típico de Whisper en segmentos silenciosos o con ruido, no cuantificado en la documentación.
- Licencia Apache 2.0 heredada del upstream; el repositorio no concede derechos adicionales.
- Batch size de runtime fijo a 1 y contexto de decoder de 512 tokens: limita el procesamiento paralelo y transcripciones muy largas sin troceado previo.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/whisper-small.en-aries-rb
- Modelo base: https://huggingface.co/openai/whisper-small.en
- Dataset de calibración: https://huggingface.co/datasets/mobilint/whisper-small.en_CalibrationDataset/tree/5cc3ff11fb277ed4a8107132faeb0c6c7f2b83c2
- Dataset de evaluación: https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset/tree/bda7a15d997515ab549eab5a153a036f3e944a50
- Licencia upstream: https://huggingface.co/openai/whisper-small.en
