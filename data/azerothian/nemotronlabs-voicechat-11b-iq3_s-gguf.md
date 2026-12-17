# azerothian/NemotronLabs-VoiceChat-11B-IQ3_S-GGUF

## Resumen

NemotronLabs-VoiceChat-11B-IQ3_S-GGUF es una cuantizacion comunitaria en formato GGUF del modelo NVIDIA-NemotronLabs-VoiceChat-11B de NVIDIA, un sistema de voz a voz (speech-to-speech) en tiempo real con capacidad de tool calling. El paquete, publicado por el usuario azerothian, empaqueta todos los componentes necesarios (backbone LLM, codificador de voz, TTS y codec de audio) para ejecutarse en el runtime NeMo-Speech.cpp de NVIDIA.

El modelo resuelve el problema de mantener conversaciones de voz bidireccionales y full-duplex (escucha y habla simultaneamente) con un agente que ademas puede invocar funciones externas. La cuantizacion reduce el paquete de unos 22 GB en BF16 a 8,6 GB, aplicando IQ3_S al backbone LLM (Nemotron-H 9B, hibrido Mamba-2/attention) y manteniendo los componentes de voz en Q8_0. La novedad tecnica principal es que la matriz de importancia (imatrix) se calibro con audio real transmitido por el pipeline completo, no con texto.

Es relevante para desarrolladores que quieran desplegar agentes de voz en local con hardware modesto, aunque se trata de una cuantizacion no oficial, solo en ingles y con evaluacion limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2/attention (Nemotron-H 9B) para el LLM; FastConformer + RNN-T para percepcion; Gemma 3 778M para TTS |
| Parametros totales | 199.943.967 (metadatos del Hub, pesos completos del repo); backbone LLM de 9B segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (backbone LLM, ~4,35 bpw efectivos por fallback a IQ4_NL), Q8_0 (auxiliares, percepcion y TTS), F32 (codec y prompt de voz) |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW License Agreement v1.1 |
| Formato de pesos | GGUF (multiples ficheros: LLM, auxiliares, percepcion, TTS, codec) |

## Arquitectura y entrenamiento

El backbone LLM es Nemotron-H 9B, una arquitectura hibrida que combina capas Mamba-2 (SSM) con capas de atencion. El pipeline completo incluye un codificador FastConformer con RNN-T para percepcion de voz, un backbone TTS basado en Gemma 3 de 778M y un codec de audio. El modelo recibe cada 80 ms una representacion fusionada que combina caracteristicas de audio del usuario con canales de texto y de funcion propios, lo que permite el comportamiento full-duplex y el tool calling.

La cuantizacion IQ3_S no es homogenea: como el tamano oculto del LLM es 4480 (no multiplo de 256), ggml aplica un fallback a IQ4_NL en las matrices con filas de 4480 o 15680 elementos. Solo `ssm_out` (27 tensores) y `attn_output` (4 tensores) quedan en IQ3_S; `ssm_in`, `ffn_up`, `ffn_down` y `attn_q/k/v` usan IQ4_NL, al igual que la LM head y los embeddings. El resultado son unos 4,35 bits por peso de media, frente a los ~5,3 bpw del perfil Q4_K_M de NVIDIA. La imatrix se recopilo dentro de NeMo-Speech.cpp con 225 conversaciones de tres turnos (677 prompts hablados, 68,6 minutos de audio) procedentes de VoiceBench, en una A100 sobre el bundle BF16. No se han publicado datos sobre el entrenamiento original del modelo base (tokens, dataset, RLHF/DPO).

## Capacidades

- Generacion de voz a voz full-duplex: escucha y responde de forma simultanea.
- Tool calling / function calling integrado en el pipeline de voz.
- Razonamiento multi-turno en conversaciones habladas.
- Percepcion de voz mediante FastConformer + RNN-T.
- Sintesis de voz mediante TTS Gemma 3 (una unica voz).
- Soporte de agentes conversacionales multi-paso.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones de voz multi-turno con comportamiento full-duplex, por lo que puede interrumpir y ser interrumpido de forma natural; adecuado para centralitas y soporte telefonico en ingles.
- Asistentes de voz locales para agentes con herramientas: el tool calling integrado permite que el agente consulte APIs (calendario, clima, bases de datos) mientras conversa por voz.
- Integracion en aplicaciones de escritorio o movil: el paquete de 8,6 GB con runtime NeMo-Speech.cpp permite desplegar un agente de voz en una estacion de trabajo con GPU consumer.
- Pruebas de concepto de agentes conversacionales en investigacion: la imatrix calibrada con audio real y el bundle reducido facilitan experimentar con pipelines speech-to-speech sin infraestructura de gran escala.
- Evaluacion de cuantizaciones para despliegue en produccion: el repositorio incluye la imatrix y scripts de calibracion para re-cuantizar a otros tipos y comparar calidad frente al BF16.
- Sistemas de dictado o asistencia por voz en entornos controlados: al ser solo en ingles y con una voz, encaja en flujos internos donde el idioma y el timbre son fijos.
- Investigacion sobre modelos hibridos SSM/attention en modalidad audio: el backbone Nemotron-H 9B permite estudiar el comportamiento de Mamba-2 en tareas de voz en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion cualitativa es una comparacion en 8 conversaciones retenidas frente al bundle BF16: ambas versiones se mantienen coherentes, pero IQ3_S mostro un fallo de repeticion y un error factual adicional. No hay metricas numericas (MMLU, HumanEval, GSM8K ni equivalentes de voz).

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle completo ocupa 8,6 GB en disco; se necesita VRAM suficiente para cargar el LLM (4,84 GB), los componentes Q8_0 y los buffers de audio. No se especifica un minimo exacto.
- GPU recomendadas: la calibracion se realizo en una A100; el runtime NeMo-Speech.cpp solo compila actualmente con el preset `cuda-s2s`.
- GPU consumer: no hay confirmacion oficial de que quepa en GPUs consumer, aunque el tamano del bundle (8,6 GB) sugiere que podria ejecutarse en tarjetas con 12-16 GB de VRAM; requiere validacion.
- Opciones de despliegue: NeMo-Speech.cpp (`nemo-speech serve --s2s-model-dir`), con cliente Python `nemotron-voicechat-client.py`. No se mencionan vLLM, llama.cpp directo, Ollama ni TGI para este pipeline.
- Latencia y throughput: no disponibles. El modelo procesa frames cada 80 ms, pero no se publican cifras de latencia ni de streams concurrentes (el ejemplo usa `--s2s-max-streams 1`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemotronLabs-VoiceChat-11B-IQ3_S-GGUF (este) | ~9B LLM + componentes de voz; bundle 8,6 GB | no disponible | Cualitativo en 8 conversaciones | OpenMDW 1.1 | GGUF comunitario |
| NVIDIA-NemotronLabs-VoiceChat-11B (BF16) | ~11B; bundle 22 GB | no disponible | Referencia cualitativa | OpenMDW 1.1 | Oficial en Hugging Face |
| NemotronLabs-VoiceChat-11B-gptq-mlx-mixed | ~11B; formato MLX mixto | no disponible | no disponible | OpenMDW 1.1 | Comunitario en Hugging Face |

No se dispone de datos de benchmarks para establecer comparaciones cuantitativas con otros modelos de voz a voz.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria: NVIDIA no la ha creado, probado ni respaldado.
- Evaluacion muy limitada: solo 8 conversaciones retenidas, sin benchmark; se observaron un fallo de repeticion y un error factual adicional frente a BF16.
- El conjunto de calibracion es pequeno, con predominio de preguntas y sin sesiones de tool calling; el rendimiento en tool calling y sesiones largas no esta validado.
- Solo ingles y una unica voz.
- Hereda todas las limitaciones del modelo base (sesgos, seguridad, privacidad y explicabilidad documentados por NVIDIA).
- Riesgo de alucinacion y de repeticiones, agravado por la cuantizacion a ~4,35 bpw.
- El runtime NeMo-Speech.cpp solo compila actualmente con el preset `cuda-s2s`.
- Restricciones de licencia: OpenMDW License Agreement v1.1; revisar los terminos antes de uso comercial. El parche de calibracion es Apache-2.0 y el audio de VoiceBench no se redistribuye.

## Enlaces

- Hugging Face: https://huggingface.co/azerothian/NemotronLabs-VoiceChat-11B-IQ3_S-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B
- Runtime NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
- Build MLX mixto de referencia: https://huggingface.co/roman220220/NemotronLabs-VoiceChat-11B-gptq-mlx-mixed
- Dataset VoiceBench: https://huggingface.co/datasets/hlt-lab/voicebench
