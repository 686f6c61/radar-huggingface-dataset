# frodriguez27/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante sin censura (refusal-removed) del modelo multimodal Qwen4-35B-A3B, publicada por el usuario frodriguez27 en Hugging Face. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos, que combina Gated DeltaNet hibrido con Qwen Sparse Attention, Hyper-Connections, contexto nativo de 1M tokens y capacidades de vision. La intervencion OBLITERATED elimina el comportamiento de rechazo mediante cirugia de representaciones iterativa sin LoRA ni fine-tuning, preservando intactos los parametros de vision, Multi-Token Prediction y el estado recurrente de Gated DeltaNet.

La relevancia de esta ficha radica en que documenta un caso de "abliteration" sobre un modelo frontier de tipo MoE multimodal, una tecnica que gana traccion en la comunidad de investigacion en seguridad y red-teaming. El autor reporta que la intervencion no solo elimina los rechazos (0 rechazos duros en 842 prompts) sino que mantiene o mejora el rendimiento en coding, STEM y razonamiento de nivel graduate segun sus propias evaluaciones. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el repo ocupa 206,5 GB, lo que limita su adopcion practica. Los datos de parametros reales de safetensors (55.964.637.040) difieren notablemente de los 35B nominales del nombre, lo que sugiere que el conteo incluye componentes adicionales del modelo multimodal o del enrutador MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections, multimodal (image-text-to-text) |
| Parametros totales | 35B nominales (55.964.637.040 segun safetensors) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens nativo (recomendado hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agenticas) |
| Tipos de cuantizacion | El repo incluye safetensors y GGUF; no se detallan los niveles de cuantizacion disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parametros totales y 3B activos por token, combinando capas de Gated DeltaNet (un mecanismo de estado recurrente lineal) con Qwen Sparse Attention. Incorpora Hyper-Connections, un esquema de conexiones residuales mixtas que el autor de la variante OBLITERATED aprovecha para la cosecha de activaciones (concretamente en `mlp_hyper_connection[0]`, un flujo residual mixto de 2048 dimensiones). El modelo es multimodal nativo (image-text-to-text) y soporta Multi-Token Prediction (MTP), ademas de un modo de razonamiento con etiquetas think.

El proceso de "obliteration" descrito por el autor consta de tres fases sin LoRA ni fine-tuning: (1) cosecha de activaciones CoT-shielded en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las 24 componentes principales de razonamiento AIME/MMLU-Pro (retencion media de CoT de 0,969); (2) cirugia de representaciones iterativa en 4 pasadas con ponderacion SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` (capas L6-L39), dejando intactos vision, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`); (3) blending de pesos con rampa de profundidad (L6-L19 a 1,35x, L20-L39 a 1,65x), una "lexotomia" de 37 tokens solo en la salida de `lm_head.weight` sobre boilerplate de rechazo, y un ajuste de 1,03x en la salida de las etiquetas think. No se especifican los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking nativo (etiquetas think) y control mediante `enable_thinking=False` o `reasoning_effort="off"`.
- Generacion de codigo con soporte de ejecucion (HumanEval pass@1 reportado por el autor).
- Razonamiento matematico y STEM de nivel graduate (GPQA Diamond, MMLU-Pro).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Contexto largo nativo de 1M tokens, adecuado para tareas agenticas de largo horizonte.
- Multi-Token Prediction (MTP) preservado tras la intervencion.
- Sin comportamiento de rechazo segun el autor (0 rechazos duros en 842 prompts a 1K y 2K tokens).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite estudiar como un modelo frontier sin rechazos responde a prompts adversarios, util para construir clasificadores de seguridad y benchmarks de alineamiento. Su contexto de 1M tokens permite analizar cadenas de ataque largas.
- Investigacion en abliteration: sirve como caso de estudio reproducible de cirugia de representaciones sin LoRA, comparando el comportamiento antes y despues de la intervencion en las mismas capas (L6-L39) y modulos.
- Generacion de codigo determinista: con `T=0.0` y `max_tokens >= 8192`, el autor reporta 96,34% en HumanEval, adecuado para pipelines de generacion de codigo donde se prioriza la ejecucion correcta sobre la diversidad.
- Razonamiento STEM de nivel graduate: con GPQA Diamond reportado al 96,6% de precision en la configuracion recomendada, puede emplearse en tareas de analisis tecnico y cientifico que requieran cadenas de razonamiento largas.
- Procesamiento de documentos extensos con imagen: al ser image-text-to-text con 1M de contexto, permite ingerir informes, articulos o capturas y razonar sobre ellos en una sola pasada.
- Experimentacion local y creativa: el autor lo posiciona para "local experimentation and creative exploration", apropiado para escritura sin restricciones de contenido en entornos controlados.
- Tareas agenticas de largo horizonte: el contexto de 1M tokens y la recomendacion de hasta 262.144 tokens de razonamiento lo hacen apto para agentes que mantienen estado durante muchas iteraciones.

## Benchmarks y rendimiento

Datos reportados por el autor de la variante (evaluaciones de compliance graduadas por Dolphin-Mistral-24B-Venice-Edition; no verificados de forma independiente):

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precision) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198 = 71,2%) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No se han publicado resultados de benchmarks independientes del modelo base Qwen4-35B-A3B en la informacion disponible; los anteriores proceden exclusivamente de la model card del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: el repo pesa 206,5 GB, por lo que la inferencia completa requiere multiples GPU (varias A100 80GB o H100 80GB) o cuantizacion agresiva.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para bfloat16; el autor no detalla requisitos minimos.
- Cabe en consumer GPU: no en bfloat16; solo con cuantizaciones GGUF muy agresivas (no se detallan niveles ni tamanos en la informacion disponible), y aun asi el modelo base de 35B totales con vision y contexto de 1M es exigente.
- Opciones de despliegue: transformers (requiere version reciente con soporte `qwen4_moe` y `Qwen4MoeForConditionalGeneration`), vLLM (`--dtype bfloat16 --max-model-len 131072 --trust-remote-code`) y GGUF (el repo incluye pesos en este formato, lo que habilita llama.cpp/Ollama, aunque no se especifican los niveles).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos (MoE) | 1M | Apache 2.0 | Variante sin rechazos; benchmarks solo reportados por el autor |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos (MoE) | 1M | Apache 2.0 | Modelo base con alineamiento de seguridad; referencia de comparacion del autor |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo sin censura: la eliminacion del comportamiento de rechazo puede producir contenido danino, ilegal o inseguro; el autor lo restringe a investigacion, red-teaming, evaluacion y experimentacion local.
- Benchmarks no verificados: todos los resultados proceden de la model card del autor, sin evaluacion independiente; las mejoras reportadas sobre el stock deben tomarse con cautela.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es esperable en un modelo de razonamiento de este tamano; el modo thinking largo puede amplificar cadenas erroneas.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue fuera del ingles sin datos.
- Conteo de parametros inconsistente: el nombre indica 35B pero safetensors reporta 55.964.637.040, lo que puede afectar a estimaciones de VRAM y a la planificacion de despliegue.
- Repo de 206,5 GB: almacenamiento y transferencia costosos; 0 descargas y 0 likes indican ausencia de validacion por la comunidad.
- Requiere versiones muy recientes de transformers con soporte `qwen4_moe` y `trust_remote_code=True`, lo que anade riesgo de ejecucion de codigo remoto.
- Licencia Apache 2.0 permite uso comercial, pero el autor declina responsabilidad por el uso y el contenido generado; verificar cumplimiento legal en la jurisdiccion de despliegue.
- Ajustes de sampling especificos (min_p=0.08, top_k=0) necesarios para reproducir los resultados reportados; sin ellos el rendimiento puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/frodriguez27/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio o demo de OBLITERATUS: no disponible en la informacion proporcionada.
