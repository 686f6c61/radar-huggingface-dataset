# Aitherium/Aither-AudioProj-v3-WhisperSmall

## Resumen

Aither-AudioProj-v3-WhisperSmall es un paquete de adaptadores acusticos (projector Stage-1 y LoRA Stage-2 AudioVision) desarrollado por Aitherium para su familia de modelos Aither. No es un modelo de lenguaje autonomo: se trata de un proyector multimodal que conecta el encoder de audio Whisper-Small con los LLM de la familia Aither (AitherZeal-35B, AitherGale-95B, AitherBonsai-27B) para habilitar entrada de audio nativa en pipelines de audio-texto-a-texto. Los pesos se distribuyen en formato GGUF propietario `.audioproj.gguf` y se cargan mediante la libreria `libawzeal_whisper.so` del runtime `awzeal-core v1.6.0`.

El proyecto resuelve la integracion de audio en LLM locales sin depender de Whisper como servicio externo: el encoder `whisper-small-q8_0.gguf` (frozen) emite embeddings acusticos a 12.5 Hz que el proyector transforma al espacio latente del LLM destino (`768→3072→2048` para Qwen4, `768→4096→3072` para Nemochonk, `768→4096→5120` para Qwen35 denso). El repositorio agrega 46.153.728 parametros en total (suma de todos los ficheros `.gguf` del repo, no de un modelo unico) y ocupa 0,8 GB.

Su relevancia actual radica en que permite dar capacidades omni (audio + vision + texto) a modelos MoE y densos en hardware consumer (verificado en RTX 5090), con paridad CUDA 1.0000 frente a la referencia y recibos de rendimiento publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector acustico sobre encoder Whisper-Small (12.5 Hz, `stack_swiglu`, `n_mels=80`, `d_model=768`) + LoRA Stage-2 AudioVision; no es un LLM |
| Parametros totales | 46.153.728 (suma de todos los artefactos del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 para `whisper-small-q8_0.gguf`; projectors en `f16` (`.audioproj.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | `orrl-1.0` (metadatos Hub); la model card indica Apache-2.0 para los projectors Stage-1 y Whisper-small; los pesos base AitherGale dependen de Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | GGUF propietario (`.audioproj.gguf` y LoRA `.gguf`) |

## Arquitectura y entrenamiento

El componente Stage-1 es un proyector acustico entrenado para alinear los embeddings de Whisper-Small con el espacio latente de cada LLM objetivo. La dimension de entrada es 768 (salida del encoder Whisper-Small) y la de salida depende de la arquitectura destino: 2048 para Qwen4, 3072 para Nemochonk y 5120 para `qwen35_dense`. El bloque interno utiliza `stack_swiglu` a 12,5 Hz de tasa de frames, y el encoder Whisper se mantiene congelado (`frozen acoustic encoder`) en cuantizacion Q8_0.

El entrenamiento se realizo contra embeddings de voz multihablante codificados en vivo en CUDA usando `whisper-small-q8_0.gguf`, con validacion en conjunto disjunto: MSE entre 0.000016 y 0.000074, coseno entre 0.8038 y 0.8197 y norma entre 0.939 y 1.010 segun la variante. La paridad CUDA frente a la implementacion de referencia en `libawzeal_whisper.so` es 1.0000 con error maximo de 3.7e-5 a 4.6e-5. El componente Stage-2 anade un LoRA AudioVision (`scale=1.0`) que permite instrucciones conjuntas de audio y vision, verificado con `GATE 1 PASS`, `GATE 2 5/5 shards PASS` y 11/11 comprobaciones nativas de `input_audio` en `awzeal-core v1.6.0`.

## Capacidades

- Proyeccion de embeddings acusticos de Whisper-Small al espacio latente de los LLM de la familia Aither.
- Entrada de audio en pipelines de audio-texto-a-texto (`pipeline_tag: audio-text-to-text`).
- LoRA Stage-2 para instrucciones conjuntas de audio y vision (AudioVision).
- Integracion con tool calling y agentes a traves del LLM destino, no del proyector en si.
- Soporte de carga en runtime `awzeal-d` mediante las flags `--audio-proj`, `--whisper-gguf` y `--lora`.
- Compatibilidad multi-hablante verificada en validacion (embeddings de voz multihablante).
- Sin capacidades autonomas: no genera texto, no razona ni responde por si mismo.

## Casos de uso

- Transcripcion con LLM local: el proyector alimenta a AitherZeal-35B o AitherBonsai-27B con embeddings de audio para obtener transcripcion y resumen en una sola pasada, evitando un servicio Whisper separado.
- Asistentes de voz en produccion: integrado en `awzeal-d` sobre RTX 5090, permite conversacion audio-a-texto con TTFT medido de 56,3 ms (variante Whisper-v3) y de 195,6 ms (variante Whisper-Small 128E).
- Pipelines omni (audio + vision + texto): el LoRA AudioVision habilitado con `scale=1.0` permite instrucciones conjuntas sobre audio y capturas de pantalla, util en automatizacion de QA sobre grabaciones con interfaz.
- Atencion al cliente multihablante: al operar sobre embeddings reales de voces multiples, es adecuado para transcripcion y clasificacion de llamadas en centros de soporte con LLM local.
- Generacion de actas y notas de reunion: con el LLM destino (35B o 95B) se pueden resumir reuniones grabadas sin salida a la nube, usando el proyector para la parte acustica.
- Investigacion en alineacion multimodal: el paquete sirve como referencia reproducible por publicar MSE, coseno, norma y paridad CUDA 1.0000, apto para estudios de proyectores acusticos sobre LLM.
- Evaluacion en edge local: cabe en 48-88 MiB adicionales sobre los pesos base del LLM, por lo que se puede anadir a despliegues ya existentes en GPUs consumer sin recualificar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica recibos propios de validacion disjunta y de ejecucion en RTX 5090:

| Variante | MSE val | Coseno val | Norma val | Paridad CUDA | Rendimiento (RTX 5090, batch=1) |
|---|---|---|---|---|---|
| `AitherZeal-35B-v3-WhisperSmall-AudioProj` (qwen4) | 0.000016 | 0.8197 | 1.010 | 1.0000 (max_err 3.7e-5) | 36.11–112.25 tok/s, TTFT 195.6 ms, AitherBench 0.6667 |
| `AitherGale-95B-v3-WhisperSmall-AudioProj` (nemochonk) | 0.000074 | 0.8038 | 0.939 | 1.0000 (max_err 4.6e-5) | No disponible |
| `AitherBonsai-27B-v3-WhisperSmall-AudioProj` (qwen35_dense) | 0.000041 | 0.8076 | 0.940 | 1.0000 (max_err 2.2e-5) | No disponible |
| `AitherZeal-35B-v3-WhisperV3-AudioProj` (Whisper-v3) | No disponible | No disponible | No disponible | No disponible | 54.40–110.06 tok/s, TTFT 56.3 ms, AitherBench 0.6000 |

## Requisitos de hardware

- VRAM adicional para el proyector: 48.04 MiB (`AitherZeal-35B-128E`), 72.06 MiB (`AitherGale-95B`), 88.06 MiB (`AitherBonsai-27B`), mas 255.40 MiB para `whisper-small-q8_0.gguf` y 69.41 MiB para los LoRA Stage-2.
- La VRAM total dependera del LLM destino (AitherZeal-35B, AitherGale-95B o AitherBonsai-27B) y de su cuantizacion; no disponible en la informacion proporcionada.
- GPU verificada por el autor: NVIDIA RTX 5090 (entorno `awzeal-d v1.6.0`, self-hosted, coste declarado $0.00).
- Compatibilidad con GPU consumer: si, la RTX 5090 es consumer y es la unica verificada oficialmente; no hay datos para RTX 4090, A100 o H100.
- Opciones de despliegue: runtime `awzeal-d` (`awzeal-core v1.6.0`) con flags `--audio-proj`, `--whisper-gguf`, `--lora`; no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: TTFT 56.3 ms en variante Whisper-v3 y 195.6 ms en Whisper-Small 128E; 36.11–112.25 tok/s (Whisper-Small) y 54.40–110.06 tok/s (Whisper-v3), batch=1 en RTX 5090.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aither-AudioProj-v3-WhisperSmall | Proyector acustico + LoRA | 46.153.728 (repo) | No disponible | `orrl-1.0` / Apache-2.0 (projectors) | Hugging Face, `awzeal-core` |
| AitherBits-4B-v3-Omni | LLM omni todo-en-uno | No disponible | No disponible | No disponible | Hugging Face |
| AitherCore Anima 14B | LLM con adaptadores omni | No disponible | No disponible | No disponible | Hugging Face |
| Whisper-Small original | ASR standalone | ~244M | Ventana de audio 30 s | MIT | OpenAI |

No hay datos publicados para comparar benchmarks con Whisper-Small original ni con proyectores acusticos equivalentes de otros autores.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere emparejarse con los pesos base de Aither (AitherZeal-35B, AitherGale-95B, AitherBonsai-27B) y con el runtime `awzeal-core v1.6.0`; no funciona con llama.cpp estandar ni con vLLM sin trabajo adicional.
- Licencia: el Hub declara `orrl-1.0`, mientras que la model card indica Apache-2.0 para los projectors Stage-1 y Whisper-small y Mistral 5 Ecosystem Open-Weight License para los pesos base AitherGale. Hay inconsistencia documental y debe revisarse el fichero LICENSE antes de uso comercial.
- Idiomas soportados no informados: no se puede asumir cobertura multilingue, ya que no se declara el idioma de los datos de entrenamiento.
- Riesgo de alucinacion: heredado del LLM destino, no del proyector; el proyector pueden introducir errores de reconstruccion acustica (coseno val 0.80–0.82, MSE 1.6e-5 a 7.4e-5).
- Sesgos: no documentados; el entrenamiento con voz multihablante real no especifica distribucion de acentos, genero ni edad.
- Hardware: solo hay verificacion publicada en RTX 5090; la paridad CUDA 1.0000 se midio en ese entorno y no hay garantias en otras GPUs.
- Madurez: repositorio con 0 likes y 588 descargas, creado el 2026-12-18; ecosistema propietario con bajo respaldo comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Runtime `awzeal-core v1.6.0`: https://github.com/Aitherium/awzeal-core/releases/tag/v1.6.0
- AitherBits-4B-v3-Omni: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- AitherCore Anima 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- AitherCore Anima 8B: https://huggingface.co/Aitherium/AitherCore-8B-Hadamard-PTQ2_A32
- AitherCore Anima 3B: https://huggingface.co/Aitherium/AitherCore-3B-Hadamard-PTQ2_A32
- Recibos de release Omni: https://omni.a30.run/
- Aither Model Forge: https://app.aitherium.com/forge/models
