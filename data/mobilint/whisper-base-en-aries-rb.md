# mobilint/whisper-base.en-aries-rb

## Resumen

`mobilint/whisper-base.en-aries-rb` es una compilación cuantizada de Whisper base.en de OpenAI preparada por Mobilint para ejecutarse en su NPU aries-rb. No se trata de un modelo nuevo: es el checkpoint `openai/whisper-base.en` (commit `911407f4214e0e1d82085af863093ec0b66f9cd6`) transformado al formato propietario `.mxq` y calibrado para el acelerador aries-rb, con un runtime específico (`transformers-mblt` 0.1.0) que carga los ficheros compilados.

El modelo resuelve transcripción de voz a texto en inglés sobre hardware de borde. Su relevancia es práctica: demuestra que un ASR de 26,8 millones de parámetros puede ejecutarse en una NPU de bajo consumo con cuantización de 8 bits y mantener, e incluso mejorar ligeramente, la tasa de error de palabra respecto al modelo en coma flotante (WER de 0,0743 en NPU frente a 0,0752 en float sobre FLEURS en_us, retención del 101,30 %).

La variante compilada es `m3-hqsym-bcoff-head-floor`, con encoder y decoder cuantizados a 8 bits en pesos y activaciones de 8 o 16 bits según la proyección, batch size de runtime 1 y longitud máxima de secuencia y caché de 512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), compilado para NPU aries-rb |
| Parametros totales | 26.783.744 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 (maxSequenceLength y maxCacheLength del decoder) |
| Tipos de cuantizacion | Pesos en 8 bits en todas las proyecciones; activaciones en 8 bits (query, key, value, head, router) y 16 bits (output, ffn.up, ffn.gate, ffn.down) |
| Idiomas soportados | Ingles (modelo base `.en`) |
| Licencia | Apache 2.0 (heredada de openai/whisper-base.en) |
| Formato de pesos | `.mxq` (encoder.mxq, decoder.mxq) para la NPU, mas `model.safetensors` en el repositorio |
| Tamano del repositorio | 0,2 GB |
| Dispositivo objetivo | Mobilint aries-rb (cores `0:0:0` para encoder, `0:1:0` para decoder) |
| Runtime | transformers-mblt 0.1.0, batch size 1, modo single-core |

## Arquitectura y entrenamiento

Whisper base.en es un transformer encoder-decoder para reconocimiento automático de voz. El encoder procesa espectrogramas log-Mel y el decoder genera tokens de texto de forma autorregresiva. En esta compilación, ambos componentes se han mapeado a la NPU aries-rb con un esquema de inferencia `all`, sin overrides de bit-width por capa y con caché de hasta 512 posiciones.

No hubo entrenamiento nuevo: el modelo parte del checkpoint oficial de OpenAI y se sometió a un proceso de compilación y cuantización con un dataset de calibración propio (`mobilint/whisper-base.en_CalibrationDataset`, commit `71766f1f...`). La variante resultante se identifica como `m3-hqsym-bcoff-head-floor` dentro de la ejecución `20261222T183744Z-26f3a3bb`. No se dispone de información sobre el número de tokens de entrenamiento original ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Transcripción de voz a texto en inglés (pipeline `automatic-speech-recognition`).
- Procesamiento de audio de hasta 512 posiciones en el decoder, suficiente para segmentos de audio de hasta 30 segundos, el límite estándar de Whisper.
- Ejecución en NPU aries-rb con cuantización de 8 bits y batch size 1.
- Compatibilidad con la API de `transformers` mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor` con `trust_remote_code=True`.
- No soporta tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés por ser la variante `.en`.

## Casos de uso

- Transcripción en dispositivos de borde: el modelo está compilado para la NPU aries-rb, lo que permite ejecutar ASR en hardware de bajo consumo sin depender de la nube, con un WER de 0,0743 en FLEURS en_us.
- Subtitulado y actas de reuniones en inglés: con ventanas de hasta 30 segundos por segmento y un decoder de 512 posiciones, es adecuado para transcribir grabaciones divididas en bloques.
- Asistentes de voz locales: integración en dispositivos con NPU aries-rb para comandos y dictado en inglés, con latencia baja al ejecutarse en acelerador dedicado y batch size 1.
- Pipelines de accesibilidad: generación de transcripciones para contenido en inglés en entornos con restricciones de conectividad o privacidad, ya que el modelo corre íntegramente en local.
- Evaluación de hardware de ASR: el repositorio incluye métricas de retención (NPU frente a float) que permiten validar la calidad de la cuantización en un despliegue concreto antes de adoptarlo.
- Prototipado con transformers: al exponerse mediante `AutoModelForSpeechSeq2Seq`, se puede integrar en scripts existentes de Hugging Face cambiando únicamente el identificador del modelo y el flag `trust_remote_code=True`.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluacion | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| FLEURS | fleurs/fleurs-whisper-macro@1 | fleurs/test/en_us-all-647 | 647 | WER | 0,0743 | 0,0752 | 101,30 % |

La retención se calcula como NPU/float para métricas de precisión y float/NPU para tasas de error; en este caso el modelo cuantizado obtiene un WER ligeramente inferior al de coma flotante sobre el mismo conjunto y protocolo.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo está compilado para la NPU aries-rb y el repositorio ocupa 0,2 GB. Los ficheros `.mxq` suman aproximadamente 79 MB (encoder 23,3 MB y decoder 56,0 MB).
- GPU recomendadas: no disponible; el destino declarado es la NPU aries-rb, no GPU.
- Cabe en GPU de consumo: no disponible para esta compilación; el runtime `transformers-mblt` está orientado a la NPU aries-rb.
- Opciones de despliegue: `transformers` con `transformers-mblt` 0.1.0 y `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El runtime usa batch size 1 y modo single-core, lo que sugiere un escenario de inferencia secuencial en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| mobilint/whisper-base.en-aries-rb | 26,8 M | 512 | Ingles | Apache 2.0 | `.mxq` + safetensors | Compilado para NPU aries-rb, WER 0,0743 en FLEURS en_us |
| openai/whisper-base.en | 26,8 M | 512 | Ingles | Apache 2.0 | safetensors | Modelo base en coma flotante, WER 0,0752 en el mismo conjunto |
| openai/whisper-small.en | 244 M | 512 | Ingles | Apache 2.0 | safetensors | Mayor tamano y precision, sin compilacion para NPU |

La comparativa se limita al modelo base y a la variante small de la misma familia; no se dispone de datos de benchmarks de otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la variante `.en` no transcribe otros idiomas.
- Ventana de audio limitada a segmentos de hasta 30 segundos (512 posiciones en el decoder); audio más largo requiere segmentación previa.
- Dependencia de hardware propietario: la ejecución requiere la NPU aries-rb y el paquete `transformers-mblt`; no es portable a GPU o CPU sin recompilar.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio (`proxy_whisper.py`); conviene auditar ese fichero antes de usarlo en producción.
- Riesgo de alucinación inherente a Whisper en audio con ruido, silencios largos o acentos no representados en el conjunto de evaluación.
- La evaluación se limita a 647 muestras de FLEURS en_us; no hay datos publicados sobre otros dominios (llamadas telefónicas, audio médico, etc.).
- Licencia Apache 2.0 heredada del modelo base; el repositorio no concede derechos adicionales.
- Sin soporte de batch: el runtime fija batch size 1, lo que limita el throughput en cargas concurrentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/whisper-base.en-aries-rb
- Modelo base: https://huggingface.co/openai/whisper-base.en
- Dataset de calibración: https://huggingface.co/datasets/mobilint/whisper-base.en_CalibrationDataset/tree/71766f1f017d74e059aee19895f67f2e8b150223
- Dataset de evaluación: https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset/tree/bda7a15d997515ab549eab5a153a036f3e944a50
- Licencia (texto upstream): https://huggingface.co/openai/whisper-base.en
