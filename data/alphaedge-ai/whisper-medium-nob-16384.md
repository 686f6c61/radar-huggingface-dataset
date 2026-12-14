# alphaedge-ai/whisper-medium-nob-16384

## Resumen

`alphaedge-ai/whisper-medium-nob-16384` es una version podada (trimmed) del modelo de reconocimiento automatico del habla `openai/whisper-medium`, especializada en noruego bokmal (`nb`). El autor, `alphaedge-ai`, ha aplicado la tecnica de trimming descrita por Hugging Face para reducir el vocabulario del tokenizer de 51.865 a 16.384 tokens, lo que elimina el 68,41% de las entradas y reduce el numero de parametros un 4,76% (de 763.857.920 a 727.525.376). El modelo conserva la arquitectura encoder-decoder Transformer original de Whisper y la licencia Apache 2.0.

El objetivo es obtener un checkpoint mas ligero en memoria y disco (repo de 1,5 GB) manteniendo un rendimiento cercano al original en transcripcion de audio en noruego bokmal. Es relevante para despliegues en produccion con requisitos de huella reducida, entornos con recursos limitados o servicios especificos de un solo idioma, donde no se necesita el vocabulario multilingue completo de Whisper. La contrapartida es que el modelo pierde cobertura para otros idiomas, ya que los tokens eliminados no se pueden recuperar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder Transformer) |
| Parametros totales | 727.525.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | noruego bokmal (`nb`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-medium`, un encoder-decoder Transformer entrenado con supervision debil a gran escala para tareas de reconocimiento del habla y traduccion (paper arXiv:2212.04356). Sobre esa base, `alphaedge-ai` aplica trimming: se seleccionan los tokens del vocabulario mas relevantes para el noruego bokmal y se recorta el embedding y la capa de salida, reduciendo el vocabulario de 51.865 a 16.384 tokens. El proceso de mineria utilizo 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens conservar.

La reduccion afecta al tamano del modelo (4,76% menos parametros) y al footprint de memoria, pero no modifica la arquitectura ni el proceso de entrenamiento original de Whisper. No se documenta en la informacion disponible si hubo fine-tuning adicional tras el recorte, ni detalles sobre datos de entrenamiento, RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) en noruego bokmal.
- Transcripcion de audio con ventana de 30 segundos propia de Whisper.
- Soporte de tarea `transcribe` mediante `generate_kwargs` en el pipeline de `transformers`.
- Integracion con `transformers` (`AutoModelForSpeechSeq2Seq`, `AutoProcessor`, `pipeline`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas en noruego bokmal: el modelo procesa audio a 16 kHz y genera texto plano, adecuado para actas automaticas en empresas noruegas con requisitos de privacidad y despliegue local.
- Subtitulado de contenido audiovisual en noruego: integrable en pipelines que convierten audio a texto y luego generan subtitulos, con menor huella de memoria que el Whisper medium completo.
- Atencion al cliente por voz en noruego: transcripcion de grabaciones o streams para analitica de calidad y busqueda en historicos de llamadas.
- Archivado y busqueda de audio: indexacion de grabaciones en noruego bokmal para recuperacion por texto en archivos corporativos o institucionales.
- Investigacion en ASR de bajo recurso: punto de partida para experimentos de trimming o fine-tuning especifico de un idioma con un checkpoint mas ligero.
- Despliegue en entornos con recursos limitados: al reducir el vocabulario y el numero de parametros, cabe en GPUs consumer y en servicios con cuotas de memoria ajustadas.
- Prototipado rapido de aplicaciones de voz en noruego: carga sencilla via `transformers` y pipeline de ASR con configuracion de idioma explicita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de WER (word error rate) ni comparaciones numericas con el modelo original u otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 727 millones de parametros en fp32 se situa en torno a 2,9 GB solo de pesos, y en fp16 alrededor de 1,5 GB, mas overhead de activaciones.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 y en aceleradores de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 4-8 GB de VRAM o superiores, aunque el autor no lo confirma.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-medium-nob-16384` | 727.525.376 | 16.384 | no disponible | apache-2.0 | Hugging Face |
| `openai/whisper-medium` | 763.857.920 | 51.865 | no disponible | apache-2.0 | Hugging Face |
| `openai/whisper-small` | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a la variante small de la familia Whisper; no se dispone de datos de rendimiento para establecer diferencias cualitativas entre ellos.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para noruego bokmal; el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens del vocabulario.
- Riesgo de alucinacion propio de Whisper en audios con ruido, silencios largos o dominios no vistos.
- No se han publicado metricas de calidad (WER) que confirmen que el rendimiento se mantiene respecto al original.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `openai/whisper-medium`.
- El proceso de trimming puede afectar a la tokenizacion de caracteres o simbolos poco frecuentes en noruego bokmal.
- No se documentan sesgos especificos, pero hereda los del modelo base de Whisper.
- La fecha de creacion (2026-06-01) y actualizacion (2026-12-14) indican un modelo reciente con pocas descargas (30) y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-nob-16384
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
