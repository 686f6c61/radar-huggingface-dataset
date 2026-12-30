# billingsmoore/tibetan-asr-xbmu-amdo31-whisper-small

## Resumen
`tibetan-asr-xbmu-amdo31-whisper-small` es un ajuste fino de `openai/whisper-small` para reconocimiento automatico del habla (ASR) en tibetano amdo (བོད་སྐད), desarrollado por billingsmoore (J. Moore) en el marco de un estudio de evaluacion comparativa sobre ASR tibetano. Transforma audio en tibetano amdo en texto, un escenario de bajos recursos donde la mayoria de los modelos multilingues tienen un rendimiento pobre.

El modelo tiene 241.734.912 parametros y hereda la arquitectura encoder-decoder transformer de Whisper Small, con una ventana de contexto de audio de 30 segundos (Whisper no emplea contexto textual extenso: procesa ventanas de 30 s). Su relevancia radica en que es un checkpoint reproducible de un estudio publicado (arXiv:2610.27002) que evalua el ASR tibetano en varios dialectos y regimenes de adaptacion, con metricas mas alla del CER (SER, BoTok-SWER, BERT-SWER, PER).

Es un checkpoint de investigacion, no un modelo de produccion: el autor lo publica para que se puedan verificar y reproducir los resultados del estudio, y recomienda evaluarlo en datos propios antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder, base `openai/whisper-small`) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (estandar de Whisper); contexto textual no aplicable |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser safetensors de transformers, admite cuantizacion con herramientas estandar) |
| Idiomas soportados | Tibetano (codigo `bo`), variante amdo |
| Licencia | Apache 2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo parte de `openai/whisper-small`, un transformer encoder-decoder disenado para ASR, y se ajusta finamente en dominio sobre el corpus **XBMU-AMDO31** (tibetano amdo), fuente OpenSLR SLR133, construido por el grupo de Li Guanyu en la Northwest Minzu University. El entrenamiento sigue un presupuesto fijo y se publica con los pesos finales, sin seleccion de checkpoint.

El ajuste fino forma parte del estudio "Evaluating Tibetan Speech Recognition Across Dialects and Adaptation Regimes: A Multi-Granularity Analysis" (arXiv:2610.27002), que extiende el trabajo previo sobre Segmented Word Error Rate (IEEE Access, vol. 14, 2026) a cinco subconjuntos de corpus (amdo, kham, lhasa y shigatse) y a una ablacion de rango de LoRA frente a volumen de datos. El checkpoint no incluye procesador: el feature extractor y el tokenizer son los de `openai/whisper-small` y deben cargarse desde el modelo base con `language="bo"` y `task="transcribe"`.

## Capacidades
- Transcripcion de voz a texto en tibetano amdo (pipeline `automatic-speech-recognition`).
- Evaluacion con metricas a nivel de caracter, silaba y fonologia (CER, SER, BoTok-SWER, BERT-SWER, PER).
- Decodificacion greedy con un maximo de 444 tokens nuevos.
- Integracion nativa con la libreria `transformers` (`WhisperProcessor` + `WhisperForConditionalGeneration`).
- No soporta tool calling, agentes, vision, audio de salida ni modos de razonamiento extendido.
- Capacidad multilingue limitada al codigo `bo` (tibetano); no se declaran otros idiomas.

## Casos de uso
- Investigacion academica en ASR de bajos recursos: el checkpoint sirve como referencia reproducible para comparar tecnicas de adaptacion (full fine-tuning frente a LoRA) y metricas segmentadas en tibetano amdo.
- Transcripcion de grabaciones de campo en tibetano amdo: con un CER de 0,0846 en el test in-domain, es util para digitalizar entrevistas y corpus orales con revision humana posterior.
- Construccion de corpus etiquetados: sirve para pre-anotar audio en tibetano amdo y reducir el coste de anotacion manual, dado que el autor advierte de mayores errores fuera de dominio.
- Linea base en benchmarks dialectales: util como punto de partida en estudios que comparen amdo con kham, lhasa o shigatse dentro de la coleccion Tibetan ASR.
- Prototipos de evaluacion de metricas: permite probar CER, SER y SWER sobre nuevos conjuntos de audio tibetano.
- Docencia y demostraciones: modelo pequeno (241 M parametros) y con licencia Apache 2.0, adecuado para practicas de ajuste fino y evaluacion de ASR.

## Benchmarks y rendimiento
Evaluacion in-domain sobre el conjunto de test de XBMU-AMDO31 (2041 enunciados, particion sin solapamiento de hablantes), promedio micro, decodificacion greedy con maximo 444 tokens nuevos. Datos declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| CER | 0,0846 |
| SER | 0,1532 |
| BoTok-SWER (Segmented WER) | 0,2330 |
| BERT-SWER | 0,3165 |
| PER (Phonological Error Rate) | 0,0627 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K, etc.), por no ser tareas aplicables a este modelo.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1 GB en fp32 (241,7 M de parametros) mas overhead de activaciones; el repo pesa 1,9 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; funciona en CPU con latencias mayores. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4090, etc., y tambien en Apple Silicon.
- Opciones de despliegue: `transformers` (Python) directamente; conversion a ONNX o CTranslate2, o exportacion a GGUF, aunque el autor no publica variantes preconvertidas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tibetan-asr-xbmu-amdo31-whisper-small` | 241,7 M | Audio 30 s | CER 0,0846; SER 0,1532 (test XBMU-AMDO31) | Apache 2.0 | Hugging Face |
| `openai/whisper-small` | 244 M | Audio 30 s | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Otros checkpoints tibetanos (amdo, kham, lhasa, shigatse) | No disponible | Audio 30 s | No disponible | No disponible | Coleccion Tibetan ASR de billingsmoore |

No se dispone en la informacion proporcionada de datos numericos de modelos alternativos para una comparacion cuantitativa directa.

## Limitaciones y advertencias
- Es un checkpoint de investigacion, no de produccion; el autor recomienda evaluarlo en datos propios antes de usarlo.
- Rendimiento validado solo in-domain (XBMU-AMDO31, test sin solapamiento de hablantes); se esperan mas errores con otros hablantes, dialectos o condiciones de grabacion.
- Solo cubre tibetano amdo; no esta validado para kham, lhasa, shigatse ni otros idiomas.
- No incluye procesador: es imprescindible cargar el feature extractor y el tokenizer desde `openai/whisper-small`.
- Riesgo de alucinacion tipico de Whisper en audio ruidoso o con vocabulario fuera de dominio.
- Entrenado con presupuesto fijo y sin seleccion de checkpoint.
- Licencia Apache 2.0 para el modelo; el dataset XBMU-AMDO31 tiene licencia CC BY-SA 4.0, con implicaciones de atribucion y compartir igual en usos derivados de los datos.
- No se documentan sesgos especificos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-xbmu-amdo31-whisper-small
- Preprint: https://arxiv.org/abs/2610.27002
- Articulo IEEE Access: doi 10.1109/ACCESS.2026.3709206
- Coleccion Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Dataset XBMU-AMDO31: https://huggingface.co/datasets/syzym/xbmu_amdo31
- Repositorio del dataset: https://github.com/sendream/xbmu_amdo31
- OpenSLR SLR133: https://www.openslr.org/133/
- Modelo base: https://huggingface.co/openai/whisper-small
- Datos y paper: https://openslr.org/133/ y https://arxiv.org/abs/2610.27002
