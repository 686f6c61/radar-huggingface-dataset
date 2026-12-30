# cloudnathan5/Dory2.0-4B-Omni-BF16

## Resumen

Dory2.0-4B Omni (BF16) es un modelo multimodal any-to-any publicado por el usuario `cloudnathan5` sobre la base de dos modelos de NVIDIA: el backbone de lenguaje `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` (4,116B parámetros) y los codificadores multimodales extraídos de `nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16`. El modelo injerta una torre de visión C-RADIOv4-H (653,6M) y una torre de audio Parakeet-TDT-0.6B-v2 FastConformer (608,9M) sobre el backbone de texto, con proyecciones MLP adicionales (167,8M y 16,8M), alcanzando 5.563.298.648 parámetros totales y 1.876 tensores en un único checkpoint de bfloat16.

El modelo acepta texto, imagen y audio como entrada y produce texto como salida, y resuelve la necesidad de un modelo multimodal compacto (5,56B) que mantenga el razonamiento de texto de Dory 2.0 y sea competitivo con líneas base multimodales de 12B–30B en visión y audio. Su relevancia actual radica en que cabe en una GPU de 16 GB en BF16 (10,52 GiB en carga vLLM de petición única), mantiene compatibilidad con decodificación especulativa (`loop_draft`) y ofrece el mismo modelo en variantes FP8, NVFP4, MXFP4 y GGUF. El backbone tiene arquitectura híbrida Mamba/GDN con atención completa y un número variable de bucles recurrentes `k ∈ {1, 2, 3, 4}`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba/GDN + atención completa con bucles recurrentes variables (`k ∈ {1..4}`) y torres de visión y audio congeladas |
| Parametros totales | 5.563.298.648 (5.563B); backbone LLM 4,116B + visión 653,6M + `mlp1` 167,8M + audio 608,9M + `sound_projection` 16,8M |
| Parametros activos | no disponible (no es MoE; el control de cómputo se realiza mediante los bucles `n_recurrent_loops`) |
| Longitud de contexto | Hasta 262.144 tokens en el backbone; entrenado con `max_seq_len=3072` en SFT; la configuración de servicio del autor usa `--max-model-len 8192` |
| Tipos de cuantizacion | BF16; el autor publica además FP8 E4M3 por canal, NVFP4+MXFP8, MXFP4+MXFP8 y GGUF (8 niveles, BF16–Q2_K) en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | `openmdw-1.1-and-nvidia-open-model-agreement` (etiqueta `other`, con enlace a https://openmdw.ai/license/1-1/) |
| Formato de pesos | safetensors BF16 + plugin `vllm_plugin/` fuera del árbol; variante GGUF con `mmproj` compartido |

## Arquitectura y entrenamiento

El backbone de lenguaje es el Dory2.0-4B de NVIDIA, compuesto por 52 capas: 14 de entrada, 24 recurrentes y 14 de salida. La arquitectura combina capas recurrentes de tipo Mamba/GDN con capas de atención completa, y permite calcular con un número ajustable de bucles recurrentes (`n_recurrent_loops` entre 1 y 4), lo que permite intercambiar calidad por latencia sin cambiar los pesos. En el ajuste supervisado (SFT) se adaptaron 185 lineales de los mixers con FuRA y se fusionaron a BF16. La torre de visión emplea C-RADIOv4-H con resolución dinámica (1024–8192 parches) y pixel shuffle 2×2 seguido de una proyección `mlp1`; la torre de audio emplea un FastConformer adaptado de Parakeet-TDT-0.6B-v2 (16 kHz, mel de 128 bins, submuestreo 8×) con una proyección `sound_projection`.

Autores reconocidos en la model card: los codificadores se extrajeron de Nemotron-3-Nano-Omni y se injertaron sobre Dory 2.0 con los codificadores congelados, y el entrenamiento cubre los distintos bucles `k ∈ {1,2,3,4}`. Los conjuntos de datos declarados son `lmms-lab/LLaVA-ReCap-558K`, `lmms-lab/LLaVA-NeXT-Data`, `HuggingFaceM4/the_cauldron`, `openslr/librispeech_asr`, `gpt-omni/VoiceAssistant-400K`, `rajpurkar/squad` y `bespokelabs/Bespoke-Stratos-17k`. No se indica número de tokens de entrenamiento, composición detallada ni si hubo RLHF/DPO; el modelo hereda la plantilla de razonamiento de Dory 2.0 (`<|im_start|>` y etiquetas think, con interruptor `enable_thinking`). Reutiliza los tokens especiales preasignados de Dory 2.0 (18/19/20 para imagen, 27/28/29 para audio) sin redimensionado del vocabulario, y mantiene compatibilidad con decodificación especulativa `loop_draft` (K=4 objetivo, k=1 borrador).

## Capacidades

- Generación de texto y razonamiento con la plantilla nativa de Dory 2.0, incluido un modo de razonamiento activable o desactivable (`enable_thinking`).
- Comprensión de imagen: captions, recaps y preguntas visuales, con resolución dinámica entre 1024 y 8192 parches.
- Reconocimiento de voz y comprensión de audio (entrada de audio a salida de texto); el autor reporta una verificación de WER del 3,63% (`16/441`) en 20 clips de LibriSpeech.
- Modalidades de entrada: texto, imagen y audio; salida: texto (any-to-any limitado a salida de texto).
- Decodificación especulativa propia (`loop_draft`) verificada en texto, visión y audio, con configuración K=4 objetivo y k=1 borrador.
- Ajuste de coste mediante `n_recurrent_loops` (1–4) y modo de caché KV `recurrent_kv_cache_mode: last_loop`.
- Servicio HTTP compatible con vLLM (`vllm serve`) aceptando texto, `image_url` en base64 e `input_audio` en base64.
- Conjuntos de datos de entrenamiento declarados incluyen instrucciones de razonamiento (Bespoke-Stratos-17k) y preguntas-respuestas (SQuAD), lo que sugiere capacidad de QA y razonamiento paso a paso; no se reportan datos específicos de tool calling, function calling ni uso de agentes.
- Idiomas soportados: no disponible (no declarados en la model card ni en los metadatos).

## Casos de uso

- Asistente de voz conversacional: el modelo acepta audio de 16 kHz y devuelve texto, con WER verificado del 3,63% en LibriSpeech, lo que lo hace adecuado para transcripción y respuestas en un asistente de una sola petición.
- Atención al cliente automatizada multimodal: puede recibir imágenes adjuntas (capturas, fotografías de productos) y audio, manteniendo el contexto configurado en hasta 8192 tokens en servicio o 262.144 en el backbone.
- Descripción y recap de imágenes a escala: el entrenamiento sobre LLaVA-ReCap-558K y LLaVA-NeXT-Data apunta a tareas de generación de captions y recaps, útil en pipelines de catalogación o accesibilidad.
- Procesamiento de audio para archivos: transcripción de clips con el codificador Parakeet-TDT-0.6B-v2 sin necesidad de invocar un pipeline ASR separado.
- Despliegue en hardware modesto: con BF16 requiere 10,52 GiB de VRAM y 10,36 GiB en disco, y las variantes FP8 (6,96 GiB), NVFP4 (5,97 GiB), MXFP4 (5,90 GiB) y GGUF (1,61–7,68 GiB) permiten ejecutarlo en GPU de 16 GB, GPUs Blackwell o en CPU/Metal vía `llama.cpp`.
- Aceleración en producción con decodificación especulativa: `loop_draft` con K=4 y k=1 reduce la latencia sin necesitar un modelo borrador independiente, compatible con texto, visión y audio.
- Razonamiento con control de coste: al ajustar `n_recurrent_loops` entre 1 y 4 se puede usar `k=1` para tareas rápidas y `k=4` para razonamiento más profundo y los benchmarks del autor.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni de benchmarks comparativos de visión o audio; solo declara que el modelo «se comporta de forma competitiva con líneas base multimodales de 12B–30B en visión y audio» y aporta una verificación de WER del 3,63% (`16/441`) sobre 20 clips de LibriSpeech.

| Medida | Resultado | Contexto |
|---|---|---|
| WER LibriSpeech (20 clips) | 3,63% (`16/441`) | Verificación del autor con vLLM y plugin |
| MMLU | no disponible | — |
| HumanEval | no disponible | — |
| GSM8K | no disponible | — |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para BF16: 10,52 GiB en carga vLLM de petición única; el repo pesa 10,36 GiB. El autor recomienda 16+ GB de VRAM para el checkpoint de referencia.
- Variantes cuantizadas: FP8 E4M3 por canal, 6,96 GiB (Ada/Hopper/Blackwell con CUTLASS W8A8; Ampere/Turing con Marlin W8A16); NVFP4+MXFP8, 5,97 GiB (Blackwell SM100/SM120/SM121); MXFP4+MXFP8, 5,90 GiB (SM75+ con Marlin W4A16 y Blackwell); GGUF de 1,61 a 7,68 GiB más `mmproj` de 2,88 GiB (CUDA, Metal, CPU).
- GPU recomendadas: GPU de 16 GB o superiores para BF16; Blackwell para NVFP4; Ada/Hopper/Ampere para FP8; SM75+ para MXFP4; cualquier GPU con CUDA o Apple Silicon con Metal para GGUF. No se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- Despliegue con vLLM: requiere la rama `fladhak/vllm@dory2-rebase-20261103` (commit `ff70447f1857821d232112f52091037130156fb5`, PR `vllm-project/vllm#69214`) más las dependencias `soundfile` y `scipy`, y la instalación del plugin incluido con `pip install --no-deps -e ./Dory2.0-4B-Omni-BF16/vllm_plugin`.
- Despliegue con llama.cpp: requiere el parche `dory2_omni_mtmd.patch` y el `mmproj` compartido de la versión GGUF.
- Latencia y throughput: no disponibles. El autor menciona compatibilidad verificada con `loop_draft` y la opción `recurrent_kv_cache_mode: last_loop` para mantener la caché KV en el tamaño de un solo bucle, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cloudnathan5/Dory2.0-4B-Omni-BF16 | 5,563B | 262.144 (backbone); 8192 en servicio | Texto, imagen, audio → texto | openmdw-1.1 + NVIDIA Open Model Agreement | Hugging Face, runtime vLLM con plugin, GGUF con parche |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,116B | No disponible | Texto → texto | No disponible en esta ficha | Hugging Face (modelo base) |
| nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 | 30B totales, 3B activos (MoE) | No disponible | Multimodal (origen de las torres) | No disponible en esta ficha | Hugging Face (modelo base) |
| Otras variantes de la misma familia (`-FP8`, `-NVFP4`, `-MXFP4`, `-GGUF`) | Mismos 5,563B (cuantizados) | Igual | Igual | Igual | Hugging Face |

La comparación con líneas base de 12B–30B solo está afirmada de forma cualitativa por el autor; no hay cifras de benchmark que permitan una comparación numérica.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta sesgos ni evaluaciones de seguridad.
- Riesgo de alucinación: no se reportan métricas de fidelidad ni de grounding en visión o audio; las tareas de caption y QA pueden producir contenido no fiel a la entrada.
- Limitaciones de contexto e idioma: el backbone soporta 262.144 tokens, pero el SFT se realizó con `max_seq_len=3072` y la configuración de servicio usa 8192; no se declaran idiomas soportados, por lo que el multilingüismo no está garantizado.
- Restricciones de licencia: la licencia `openmdw-1.1-and-nvidia-open-model-agreement` es una etiqueta `other` que combina OpenMDW 1.1 con el acuerdo de modelos de NVIDIA; deben revisarse ambas condiciones antes de cualquier uso comercial o redistribución.
- Requisitos de runtime: necesita una rama concreta y no oficial de vLLM (`fladhak/vllm`, commit fijado) y un plugin fuera del árbol, o bien el parche `dory2_omni_mtmd.patch` en `llama.cpp`; esto introduce fragilidad ante actualizaciones de vLLM y `llama.cpp`.
- Numero de bucles: los resultados de calidad dependen del valor de `n_recurrent_loops` elegido; no hay curvas publicadas de calidad frente a latencia.
- Aviso de custodia: el repositorio está publicado por un usuario individual sobre pesos de NVIDIA; el autor original no avala el checkpoint, aunque la licencia y los modelos base están declarados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Checkpoint BF16: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-BF16
- Variante FP8: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-FP8
- Variante NVFP4: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-NVFP4
- Variante MXFP4: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-MXFP4
- Variante GGUF: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-GGUF
- Modelo base de texto: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Modelo base multimodal (origen de los codificadores): https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Rama de vLLM para Dory 2.0: https://github.com/fladhak/vllm/tree/dory2-rebase-20261103
- Pull request de vLLM: https://github.com/vllm-project/vllm/pull/69214
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
