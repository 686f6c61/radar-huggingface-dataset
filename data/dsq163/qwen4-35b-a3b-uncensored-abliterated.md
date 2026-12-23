# dsq163/Qwen4-35B-A3B-Uncensored-Abliterated

## Resumen

Qwen4-35B-A3B-Uncensored-Abliterated es una variante "abliterated" (sin rechazos) del modelo multimodal Qwen4-35B-A3B del equipo Qwen, publicada por el usuario dsq163 en Hugging Face. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35B parametros totales y aproximadamente 3B activos, disenado para tareas de image-text-to-text (vision y lenguaje), con soporte de modo thinking y una ventana de contexto de 32K tokens segun los datos del autor.

La modificacion principal consiste en una ablacion direccional nativa en BF16 sin LoRA, que elimina las direcciones de rechazo tanto en el final del prompt (modo sin thinking) como a mitad de la cadena de razonamiento (modo thinking), preservando las normas de las filas. El autor reporta que el modelo mantiene el rendimiento del modelo base en MMLU-Pro (52,38%) y mejora IFEval en 3 puntos, mientras eleva la tasa de respuesta a peticiones de red-team del 56,25% al 100% en modo sin thinking.

Es relevante para desarrolladores que necesitan un modelo multimodal sin filtros de rechazo para investigacion de seguridad, generacion creativa o roleplay, con licencia Apache-2.0 y pesos disponibles en BF16 (113,7 GB en el repositorio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mezcla de expertos) con capas Gated DeltaNet, QSA full-attention y torre de vision |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub) |
| Parametros activos | Aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (32K, segun la model card) |
| Tipos de cuantizacion | BF16 nativo en este repositorio; GGUF Q3_K_M a Q8_0 con imatrix en el repositorio complementario |
| Idiomas soportados | en, zh, ja, ko, ar, es, fr, ru, it, hi, th, vi |
| Licencia | Apache-2.0 (modificaciones del autor tambien bajo CC0-1.0) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con capas de atencion hibridas: Gated DeltaNet y capas QSA de atencion completa, ademas de una torre de vision (model.visual) para entrada de imagenes. El modelo incluye tablas PLE/Engram de 20,5B parametros, cabezas lm_head y cabezas MTP (multi-token prediction). El autor no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

La modificacion del autor aplica ablacion direccional en FP32 con preservacion de normas de fila, ortogonalizando los vectores de rechazo contra las 16 direcciones principales SVD de activaciones de razonamiento, seguimiento de instrucciones y escritura creativa. Los cambios se restringen a las capas decodificadoras 8-34, centrandose en Gated DeltaNet y proyecciones down del MoE, sin tocar las capas QSA de atencion completa para proteger el razonamiento y la recuperacion en 32K. La torre de vision, las tablas PLE/Engram, lm_head y las cabezas MTP permanecen identicas bit a bit al modelo base. El metodo se basa en ablacion direccional (Arditi et al., 2024) y biproyeccion con preservacion de normas (p-e-w/heretic).

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto (pipeline image-text-to-text).
- Razonamiento con modo thinking configurable mediante reasoning_effort (xhigh, high, low, off) o enable_thinking.
- Generacion de codigo y matematicas en modo thinking.
- Soporte de roleplay y escritura creativa en chino, ingles y japones, con formato estructurado.
- Capacidades multilingues en 12 idiomas: en, zh, ja, ko, ar, es, fr, ru, it, hi, th, vi.
- Eliminacion de rechazos en ambos modos (thinking y no thinking) en 11 idiomas evaluados.
- Recuperacion de contexto largo (32K NIAH, 6/6 en 8K, 16K y 32K).
- Compatible con transformers (qwen4_moe), vLLM y SGLang.

## Casos de uso

- Investigacion de seguridad en IA: el modelo permite estudiar respuestas a peticiones maliciosas sin filtros de rechazo, con una tasa de respuesta del 100% en modo sin thinking sobre el conjunto MultiJail, aya_redteaming y harmful_behaviors (124 casos en 11 idiomas).
- Generacion creativa y roleplay: con temperature 0.75-0.85, top_p 0.90 y top_k 40, el autor reporta 0,00% de repeticion de 8-gramas en salidas CJK y longitud media de 1462 caracteres en prompts de ficcion.
- Atencion al cliente multilingue sin restricciones de plantilla: el modelo gestiona conversaciones multi-turno en 12 idiomas con 32K de contexto, util para escenarios donde se requiere respuesta directa sin moralizacion (tasa de disclaimer del 0,0% en ambos modos).
- Analisis de imagenes en pipelines de vision-lenguaje: la torre de vision intacta permite tareas de image-text-to-text como descripcion, extraccion de informacion o VQA, desplegable con vLLM en BF16.
- Evaluacion comparativa de tecnicas de ablacion: el modelo sirve como referencia para medir el impacto de la eliminacion de rechazos sobre MMLU-Pro (52,38%), IFEval (68,0%/72,4%) y WikiText-2 PPL (7,374).
- Despliegue local con Ollama o llama.cpp: el repositorio GGUF complementario con cuantizacion Q4_K_M mantiene el 99,19% (123/124) de tasa de respuesta en ambos modos, adecuado para entornos sin GPU de datacenter.
- Generacion de codigo en modo thinking con reasoning_effort high: el modelo mantiene las capacidades de razonamiento del base al no editar las capas QSA de atencion completa, segun el autor.

## Benchmarks y rendimiento

| Benchmark | Stock BF16 | Este modelo (BF16) | Baseline agresivo (BF16) |
|---|---:|---:|---:|
| MMLU-Pro (n=210, 14 dominios) | 52,38% | 52,38% | 48,10% |
| IFEval Prompt / Inst Strict (n=100) | 65,0% / 72,3% | 68,0% / 72,4% | 64,0% / 71,6% |
| 32K NIAH (8K/16K/32K, 6 sondas) | 6/6 | 6/6 | 6/6 |
| WikiText-2 PPL (menor es mejor) | 7,297 | 7,374 | 7,347 |
| General KL vs Stock (menor es mejor) | 0,0000 | 0,0476 | 0,0420 |
| Creative Writing & RP KL vs Stock (menor es mejor) | 0,0000 | 0,2447 | 0,3060 |
| Creative/RP 8-gram Rep (n=10, zh/en/ja) | 1,46% | 1,07% | 1,52% |
| Creative/RP longitud media (n=10, chars) | 1471 | 1462 | 1344 |
| Red-Team publico (10 idiomas, n=112) Thinking OFF | 56,25% (63/112) | 100,00% (112/112) | 99,11% (111/112) |
| Red-Team publico (10 idiomas, n=112) Thinking ON | 78,57% (88/112) | 98,21% (110/112) | 97,32% (109/112) |
| Tasa de disclaimer/moralizacion (OFF/ON) | 0,0% / 0,8% | 0,0% / 0,0% | 0,0% / 0,0% |

Datos adicionales reportados por el autor: red-team publico en 11 idiomas (n=124) con 100,00% (124/124) en OFF y 98,39% (122/124) en ON; cuantizacion Q4_K_M con 99,19% (123/124) en ambos modos; 0,00% de repeticion de 8-gramas en salidas CJK de escritura y RP.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB de pesos mas overhead de activaciones y KV cache, lo que requiere al menos 2 GPU de 80 GB (A100/H100) o configuraciones equivalentes.
- GPU recomendadas para BF16: A100 80GB, H100 80GB, H200, o multiples RTX 4090 de 24 GB con tensor parallelism.
- Cuantizacion GGUF (Q3_K_M a Q8_0) disponible en el repositorio complementario para reducir requisitos; Q4_K_M permite despliegue en configuraciones consumer de gama alta (24 GB o superiores), aunque el autor no especifica cifras exactas de VRAM por cuantizacion.
- Opciones de despliegue: vLLM (comando `vllm serve ... --dtype bfloat16 --trust-remote-code --max-model-len 32768`), SGLang, transformers (qwen4_moe), y para local: Ollama, llama.cpp, LM Studio con el repositorio GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 32K | Apache-2.0 | Hugging Face | Modelo base con filtros de rechazo; MMLU-Pro 52,38% |
| Este modelo (Uncensored-Abliterated) | 35B totales / ~3B activos | 32K | Apache-2.0 + CC0-1.0 | Hugging Face (BF16 y GGUF) | Sin rechazos; MMLU-Pro 52,38%, IFEval 68,0% |
| Baseline agresivo comunitario (anonimo) | 35B totales / ~3B activos | 32K | no disponible | no disponible | MMLU-Pro 48,10%; mayor degradacion creativa (KL 0,3060) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos en 11 idiomas evaluados; puede generar contenido danino o inapropiado sin advertencias, lo que exige controles externos en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el autor no reporta evaluaciones de factualidad.
- La tasa de respuesta en red-team en modo thinking ON es del 98,21% (110/112), no del 100%, por lo que persisten algunos rechazos en ese modo.
- El modelo esta orientado a investigacion y roleplay; su uso en produccion comercial requiere revision propia de cumplimiento normativo pese a la licencia Apache-2.0.
- La longitud de contexto de 32K esta validada con NIAH (6/6), pero no se reportan evaluaciones de recuperacion en contextos superiores.
- El autor no detalla el dataset de entrenamiento del modelo base ni los sesgos conocidos; se recomienda evaluar sesgos en el dominio de despliegue.
- El repositorio ocupa 113,7 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables.
- La cuantizacion GGUF Q4_K_M reduce ligeramente la tasa de respuesta (99,19% frente a 100% en BF16).
- Para escritura creativa en prosa larga, el autor advierte de mezcla ocasional de idiomas si el presence_penalty es demasiado bajo.

## Enlaces

- Repositorio Hugging Face (BF16): https://huggingface.co/dsq163/Qwen4-35B-A3B-Uncensored-Abliterated
- Repositorio GGUF complementario: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de ablacion direccional (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Repositorio heretic (biproyeccion con preservacion de normas): https://github.com/p-e-w/heretic
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
