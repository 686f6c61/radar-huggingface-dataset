# cloudnathan5/Dory2.0-4B-Omni-FP8

## Resumen

Dory2.0-4B Omni FP8 es la versión cuantizada en FP8 E4M3 por canal del modelo multimodal any-to-any Dory2.0-4B Omni BF16, publicado por el usuario cloudnathan5 sobre el backbone NVIDIA Nemotron-Labs-Dory2.0-4B. El modelo acepta y genera texto, imagen y audio, cubriendo tareas de visión, OCR y reconocimiento automático de voz (ASR), y está pensado para servirse con vLLM mediante un plugin fuera del árbol oficial (`dory2-omni-vllm`).

Con 5.564.647.744 parámetros totales (etiquetado comercialmente como "4B Omni"), el autor afirma que mantiene el rendimiento de razonamiento textual de Dory 2.0 y compite con baselines multimodales de 12B–30B en visión y audio. La cuantización reduce el peso en disco de 10,36 GiB a 6,96 GiB y la VRAM de 10,52 GiB a 7,52 GiB, manteniendo las torres de visión y audio en BF16.

Es relevante ahora porque permite desplegar un modelo omni-modal en GPUs consumer de gama alta con kernels CUTLASS FP8 (Ada, Hopper, Blackwell) o Marlin FP8 W8A16 en Ampere y Turing, e incluye compatibilidad con decodificación especulativa propia (`loop_draft`) para acelerar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas recurrentes (parámetro `n_recurrent_loops` de 1 a 4); torres de visión y audio tipo encoder-proyector |
| Parametros totales | 5.564.647.744 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en la configuración de ejemplo de vLLM; no se especifica máximo oficial) |
| Tipos de cuantizacion | FP8 E4M3 por canal (400 matrices lineales del LLM) + BF16 (374 tensores del LLM y todas las torres multimodales); variantes de la familia: BF16, NVFP4, MXFP4, GGUF |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 para el LLM backbone y NVIDIA Open Model Agreement para los encoders de visión y audio (`openmdw-1.1-and-nvidia-open-model-agreement`) |
| Formato de pesos | safetensors (repo de 7,5 GB; 6,96 GiB en disco) |

## Arquitectura y entrenamiento

El modelo combina el LLM backbone NVIDIA Nemotron-Labs-Dory2.0-4B con dos torres multimodales tomadas de NVIDIA Nemotron-3-Nano-Omni-30B-A3B-Reasoning: `C-RADIOv4-H` como encoder de visión con proyector `mlp1`, y `Parakeet-TDT-0.6B-v2` como encoder de audio con `sound_projection`. El LLM incorpora capas recurrentes configurables mediante `n_recurrent_loops` (1, 2, 3 o 4) y mantiene compatibilidad con decodificación especulativa propia: el modo `loop_draft` usa iteraciones del propio bucle recurrente como borrador, con `num_speculative_tokens` y `draft_loops` ajustables, y existe la opción `recurrent_kv_cache_mode: "last_loop"` para mantener la caché KV en el tamaño de una sola iteración.

La cuantización FP8 E4M3 por canal sigue el manifiesto `quantization_allocation.json` (lista de sensibilidad `searched-3p5gb` de NVIDIA): se convierten 400 matrices lineales a FP8 y se dejan en BF16 las embeddings, normalizaciones, `conv1d`, condicionamiento de bucles y puertas (gates), así como las torres de visión y audio completas para no degradar OCR, gráficos ni ASR. No hay información disponible sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO en la cuantización (al ser una cuantización de un modelo base, no se entrena de nuevo).

## Capacidades

- Generación de texto y razonamiento textual (el autor indica que conserva el rendimiento de razonamiento de Dory 2.0).
- Comprensión de imagen: descripción de imágenes, OCR y lectura de gráficos (torre de visión C-RADIOv4-H mantenida en BF16).
- Reconocimiento automático de voz y procesamiento de audio (encoder Parakeet-TDT-0.6B-v2), con proyección al espacio del LLM.
- Pipeline any-to-any: entradas y salidas multimodales según el `pipeline_tag` del Hub (any-to-any).
- Compatibilidad con decodificación especulativa `loop_draft` en texto, imagen y audio (verificada en la model card).
- Ajuste de coste computacional por número de bucles recurrentes (`n_recurrent_loops` de 1 a 4).
- Soporte de tool calling, function calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Transcripción de audio a texto en producción: sirviendo el modelo con vLLM y el plugin `dory2-omni-vllm`, se obtiene un WER del 3,63% en LibriSpeech clean (20 clips) según la verificación del autor, adecuado para dictado o subtitulado interno.
- Atención al cliente multimodal: el modelo acepta imagen y audio además de texto dentro de una ventana de 8192 tokens, lo que permite adjuntar capturas o mensajes de voz en conversaciones multi-turno sin cambiar de modelo.
- Extracción de datos de documentos escaneados: OCR y descripción de gráficos con la torre de visión en BF16 para no perder precisión, integrable en un endpoint vLLM.
- Asistente de accesibilidad: descripción de imágenes y transcripción de audio en una sola pasada, útil para aplicaciones que convierten contenido visual y sonoro en texto.
- Razonamiento sobre problemas matemáticos en lotes pequeños: el smoke test GSM8K reporta 8/10 aciertos (N=10), por lo que es viable para prototipos y validaciones de razonamiento, no como benchmark definitivo.
- Despliegue en GPU de gama media o consumer: con 7,52 GiB de VRAM en FP8 y kernels Marlin FP8 W8A16 en Ampere/Turing, cabe en GPUs de 16–24 GB y permite servir el modelo en estaciones de trabajo o servidores modestos.
- Aceleración de inferencia latente con `loop_draft`: la decodificación especulativa permite reducir latencia en servicios interactivos con presupuesto de tokens especulativos de 3 y `draft_loops` de 1.

## Benchmarks y rendimiento

| Metrica | Resultado FP8 | Baseline BF16 |
|---|---|---|
| GSM8K sanity (N=10) | 8/10 | 3/3 (smoke check) |
| Vision (MMStar captions) | 5/5 correctas | 5/5 correctas |
| Audio WER (LibriSpeech clean, 20 clips) | 3,63% (16/441) | 3,63% (16/441) |
| Self-speculative `loop_draft` (K=4, k=1) | PASS (texto + imagen + audio) | PASS |

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, etc.) en la información disponible; el autor remite a la model card BF16 para las tablas de escalado por `k` y razonamiento textual.

## Requisitos de hardware

- VRAM estimada: 7,52 GiB en FP8 (frente a 10,52 GiB en BF16), sin contar la caché KV; con `--max-model-len 8192` y `--max-num-seqs 16` la huella real será mayor.
- Kernels por arquitectura: CUTLASS FP8 W8A8 (`cutlass_scaled_mm`) en Ada (SM89), Hopper (SM90) y Blackwell (SM100/SM120/SM121); fallback Marlin FP8 W8A16 en Ampere (SM80/SM86) y Turing (SM75).
- GPU recomendadas: A100 (SM80), H100/H200 (SM90), RTX 4090 (SM89), Blackwell (B200, RTX 50xx). En GPU consumer cabe en RTX 4090 (24 GB) y en tarjetas Ampere/Turing de 16 GB o más con el fallback Marlin.
- Opciones de despliegue: vLLM exclusivamente, usando el fork `fladhak/vllm` en la rama `dory2-rebase-20261103` (commit `ff70447f1857821d232112f52091037130156fb5`) con el plugin `dory2-omni-vllm` y las dependencias `soundfile` y `scipy`.
- Latencia y throughput estimados: no disponible; no se publican cifras concretas, solo la mejora cualitativa que ofrecería `loop_draft`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Dory2.0-4B Omni FP8 | 5,56B | 8192 | FP8 E4M3 | OpenMDW 1.1 + NVIDIA Open Model Agreement | Versión evaluada; 7,52 GiB VRAM |
| Dory2.0-4B Omni BF16 | 5,56B | 8192 | BF16 | OpenMDW 1.1 + NVIDIA Open Model Agreement | Baseline BF16; 10,52 GiB VRAM |
| Dory2.0-4B Omni NVFP4 | 5,56B | 8192 | NVFP4 + MXFP8 | OpenMDW 1.1 + NVIDIA Open Model Agreement | 5,97 GiB; orientado a Blackwell |
| Dory2.0-4B Omni MXFP4 | 5,56B | 8192 | MXFP4 + MXFP8 | OpenMDW 1.1 + NVIDIA Open Model Agreement | 5,90 GiB |
| Nemotron-3-Nano-Omni-30B-A3B | 30B (no disponible el número de activos) | no disponible | BF16 | NVIDIA Open Model Agreement | Fuente de los encoders de visión y audio |
| Nemotron-Labs-Dory2.0-4B | 4B | no disponible | BF16 | OpenMDW 1.1 | Backbone LLM textual |

No se dispone de comparativa numérica frente a modelos externos como Llama 3.2 Vision o Qwen2.5-Omni, ya que la información proporcionada solo cita baselines multimodales de 12B–30B sin cifras concretas.

## Limitaciones y advertencias

- Licencia compuesta: el backbone es OpenMDW 1.1, pero los encoders de visión y audio están bajo NVIDIA Open Model Agreement, con condiciones adicionales para uso comercial; hay que revisar ambos textos antes de producción.
- Requiere un fork de vLLM fuera del árbol oficial (`fladhak/vllm` en un commit concreto) y un plugin externo; no funciona con vLLM estándar ni con `llama.cpp`, Ollama o TGI.
- El máximo de contexto utilizado en la configuración de ejemplo es de 8192 tokens; no se ha publicado el máximo oficial, por lo que no conviene asumir ventanas mayores.
- Los benchmarks publicados son muy pequeños (GSM8K N=10, MMStar 5/5, 20 clips de LibriSpeech): son pruebas de humo, no cifras representativas de rendimiento general.
- Riesgo de alucinación en OCR, gráficos y ASR en audios con ruido o documentos de baja calidad; no se han publicado evaluaciones de robustez fuera de LibriSpeech clean.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe del backbone ni de los encoders.
- Sesgos potenciales no documentados en la información disponible.
- Las torres multimodales permanecen en BF16, así que el ahorro de VRAM respecto al BF16 total es menor que en un FP8 puro (de 10,52 GiB a 7,52 GiB, aproximadamente un 28%).
- El modelo se apoya en `loop_draft` como decodificación especulativa propia; su ganancia real de throughput no está cuantificada en la documentación.

## Enlaces

- Modelo FP8: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-FP8
- Modelo base BF16 y plugin vLLM: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-BF16
- Variante NVFP4: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-NVFP4
- Variante MXFP4: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-MXFP4
- Variante GGUF: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-GGUF
- Backbone LLM: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Encoders de visión y audio: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Repositorio del fork de vLLM: https://github.com/fladhak/vllm (rama `dory2-rebase-20261103`, commit `ff70447f1857821d232112f52091037130156fb5`)
- PR referenciado de vLLM: vllm-project/vllm#69214
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
