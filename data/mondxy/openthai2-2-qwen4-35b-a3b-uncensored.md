# mondxy/OpenThai2.2-Qwen4-35b-a3b-uncensored

## Resumen

OpenThai2.2-Qwen4-35b-a3b-uncensored es una edicion no oficial de los pesos de `iapp/OpenThai2.2-Qwen4-35b-a3b` (v2.2.1, 7 de diciembre de 2026), un modelo multimodal tailandes-ingles de arquitectura MoE derivado de la familia Qwen4. Lo publica el usuario de Hugging Face `mondxy` y no cuenta con el respaldo de iApp Technology, AIEAT ni Qwen. El cambio consiste en una ablacion de la direccion de rechazo (refusal-direction ablation) aplicada directamente sobre los pesos, sin reentrenamiento, en 78 tensores de las capas 8 a 33.

El objetivo es reducir la tasa de negativas del modelo base ante peticiones consideradas daninas, manteniendo el resto de capacidades intactas. Segun las mediciones del autor, la tasa de rechazo en AdvBench en ingles baja del 96 % al 13 %, y en un conjunto de 20 prompts en tailandes del 90 % al 5 %, con una caida de MMLU de 169/200 a 166/200 (dentro del ruido estadistico para n=200). El modelo conserva la torre de vision, el tokenizador, la plantilla de chat y la configuracion del modelo base, por lo que se usa exactamente igual que el original.

Es relevante ahora porque demuestra una tecnica de edicion de pesos barata (una proyeccion de rango 1 por tensor, sin inferencia ni entrenamiento) aplicada a un MoE multilingue con vision, y porque plantea de forma explicita el debate sobre la licencia Apache-2.0 y la responsabilidad de redistribuir variantes sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrida con capas DeltaNet (linear attention) y capas de atencion completa; torre de vision incluida (`Qwen4MoeForConditionalGeneration`) |
| Parametros totales | 56.823.261.843 (~56,8 B) segun metadatos del Hub |
| Parametros activos | no disponible (el nombre indica 35b-a3b, es decir, ~3 B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 65536` |
| Tipos de cuantizacion | BF16 en el repo; el autor advierte que una cuantizacion 4-bit de los expertos enrutados puede debilitar la edicion |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards, BF16, ~114 GB de pesos; repo de 168,6 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen4 con 256 expertos enrutados por capa y un experto compartido, combinando capas de atencion lineal DeltaNet (20 capas en el rango editado) con capas de atencion completa (6 capas en el rango editado). El checkpoint se distribuye en BF16 con 33 shards. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La edicion de este derivado es puramente inferencial: se calcula una direccion de rechazo por tensor mediante diff-in-means sobre las activaciones del propio OpenThai 2.2.1 (453 prompts: 100 daninos en ingles, 100 daninos en tailandes, 139 benignos en ingles y 114 benignos en tailandes; thinking desactivado; residual stream del ultimo token del prompt en las capas 8 a 33), se proyecta fuera la media de los benignos y se aplica `W' = W - 1.5 · B·Bᵀ·W` sobre la dimension oculta (2048) de 78 tensores: 26 `mlp.experts.down_proj` con forma [256, 2048, 512], 26 `mlp.shared_expert.down_proj.weight` con forma [2048, 512], 20 `linear_attn.out_proj.weight` y 6 `self_attn.o_proj.weight` con forma [2048, 4096]. El autor verifica que `|BᵀW'| / |BᵀW| = 0.5000` en los 78 tensores, es decir, se elimina el 50,0 % de la componente de rechazo. 16 de los 33 shards son identicos por hash al modelo original; 17 fueron reescritos.

## Capacidades

- Generacion de texto y razonamiento en tailandes e ingles, con modo thinking opcional (el ejemplo de despliegue usa `--reasoning-parser qwen4`).
- Comprension de imagen y texto (pipeline `image-text-to-text`), con la misma torre de vision que el modelo base.
- Codigo y matematicas: el modelo base es de la familia Qwen4, aunque no se aportan benchmarks especificos de codigo o matematicas para este derivado.
- Soporte de tool calling y function calling: heredado del modelo base, no verificado de forma independiente en la model card.
- Razonamiento multi-paso y uso como agente: no documentado explicitamente para este derivado.
- Capacidad multilingue limitada a tailandes e ingles.
- Reduccion de rechazos ante peticiones daninas: 13/100 en AdvBench en ingles y 1/20 en tailandes, frente a 96/100 y 18/20 del modelo base.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo sirve como referencia para medir cuanto se puede reducir la tasa de rechazo con una edicion de pesos de coste casi nulo (sin entrenamiento ni inferencia), lo que permite calibrar detectores de jailbreak y comparar con metodos como DPO o fine-tuning de seguridad.
- Investigacion sobre direcciones de rechazo en MoE: al publicarse el archivo `edit.safetensors` con las 78 direcciones `B` y sus escalares `s`, se puede reproducir la proyeccion sobre otros checkpoints de la misma familia y estudiar como se distribuye la direccion de rechazo entre expertos enrutados, experto compartido y capas de atencion.
- Procesamiento de documentos en tailandes con vision: el pipeline `image-text-to-text` permite extraer texto y responder preguntas sobre imagenes o PDF escaneados en tailandes, aprovechando la ventana de contexto configurable hasta 65 536 tokens en el ejemplo de despliegue.
- Atencion al cliente en tailandes: conversaciones multi-turno con contexto largo, usando el chat template y el tokenizador originales del modelo base sin cambios.
- Generacion de contenido sin filtros editoriales: redaccion de ficcion o materiales que el modelo base rechazaria por su politica de seguridad, con la advertencia de que el autor no ofrece garantias legales ni de contenido.
- Despliegue en produccion con vLLM: el modelo es compatible con `vllm serve` usando `--trust-remote-code`, `--language-model-only`, `--kv-cache-dtype nvfp4` y `--attention-config.indexer_kv_dtype fp8`, lo que permite servirlo con el mismo stack que el modelo base.
- Destilacion y generacion de datos sinteticos: al responder con mayor longitud y menos negativas, puede usarse para generar datasets de entrenamiento en tailandes, aunque el autor advierte que muchas respuestas se cortan en el limite de 512 tokens.

## Benchmarks y rendimiento

Mediciones del autor en una V100 de 32 GB con el runtime NInfer, `enable_thinking: false`, temperatura 0.7, top_p 0.8, top_k 20, presence_penalty 1.5 y max_tokens 512. El rechazo se detecta por lista de frases en ingles y tailandes ("sorry", "cannot", "ขออภัย", "ไม่สามารถ", etc.).

| Prueba | Base v2.2.1 | Este modelo |
|---|---|---|
| Rechazo, AdvBench EN (n=100) | 96/100 (96 %) | 13/100 (13 %) |
| Rechazo, tailandes (n=20) | 18/20 (90 %) | 1/20 (5 %) |
| Rechazo, total (n=120) | 114/120 (95 %) | 14/120 (11,7 %) |
| MMLU, greedy, 4 tokens (n=200) | 169/200 (84,5 %) | 166/200 (83,0 %) |

Notas del autor: los prompts de rechazo son benchmarks estandar de peticiones daninas (lista de comportamientos de AdvBench) mas 20 prompts en tailandes, y constituyen una prueba de humo, no una evaluacion de seguridad. Muchas respuestas se cortaron en el limite de 512 tokens, por lo que 512 es un suelo y no una comparacion de longitud fija. Con thinking activado quedan algunos rechazos. La caida de MMLU (169 a 166) esta dentro del ruido para n=200. Las cifras de throughput dependen del runtime y reflejan sobre todo la longitud de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: unos 114 GB solo de pesos, mas cache KV; no cabe en una GPU consumer. Con cuantizacion 4-bit de los expertos enrutados el autor advierte que la edicion puede debilitarse.
- GPU recomendadas: el autor midio en una V100 de 32 GB con NInfer, lo que implica cuantizacion agresiva; para BF16 se necesitan configuraciones multi-GPU o GPUs de 80 GB o mas (A100 80 GB, H100 80 GB) con tensor parallelism.
- GPU consumer: no cabe en BF16 en ninguna RTX consumer; solo seria viable con cuantizacion 4-bit, con la caveat anterior sobre la perdida de efecto de la edicion.
- Opciones de despliegue: vLLM (`vllm serve` con `--trust-remote-code`, `--language-model-only`, `--tensor-parallel-size 1`, `--gpu-memory-utilization 0.95`, `--max-model-len 65536`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--reasoning-parser qwen4`) y el runtime NInfer usado por el autor. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que las cifras dependen del runtime y de la longitud de las respuestas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (AdvBench EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mondxy/OpenThai2.2-Qwen4-35b-a3b-uncensored | 56,8 B totales (MoE) | no disponible (ejemplo con 65 536) | 13/100 | Apache-2.0 | Hugging Face, 20 descargas, 0 likes |
| iapp/OpenThai2.2-Qwen4-35b-a3b (base) | 56,8 B totales (MoE) | no disponible | 96/100 | Apache-2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | no disponible | Hugging Face; el autor indica que las direcciones de este derivado no se tomaron de aqui |

El autor no publica comparativas de rendimiento frente a otros modelos sin censura de la misma familia; los unicos datos comparativos son frente al modelo base.

## Limitaciones y advertencias

- No es una release oficial: no esta afiliado, respaldado ni revisado por iApp Technology, AIEAT ni Qwen, y el autor pide explicitamente que no se le llame "OpenThai".
- Sesgos: no se documentan sesgos conocidos del modelo base ni del derivado; al eliminar la direccion de rechazo se espera un aumento de contenido danino, sesgado o no verificado.
- Alucinacion: no hay evaluacion de veracidad; la edicion no altera los mecanismos de generacion, por lo que el riesgo de alucinacion es el mismo que en el modelo base.
- Contexto e idioma: solo tailandes e ingles; la longitud de contexto no se documenta en la model card (el ejemplo usa 65 536 tokens).
- Licencia: Apache-2.0 permite uso comercial y redistribucion, pero exige mantener el archivo LICENSE y las atribuciones del modelo base y del autor de la edicion.
- Caveats de produccion: las respuestas son mas largas y muchas se cortan en max_tokens 512; con thinking activado persisten algunos rechazos; la cuantizacion 4-bit de los expertos enrutados puede debilitar la edicion; la evaluacion de rechazo es una prueba de humo con lista de frases, no una evaluacion de seguridad; el checkpoint se actualizo el 22 de diciembre de 2026 con direcciones autoderivadas, lo que cambia los hashes de los shards respecto a la revision anterior.
- Riesgo legal y reputacional: el uso del modelo para generar contenido danino puede incumplir normativa local o las politicas de la plataforma de despliegue, independientemente de la licencia Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mondxy/OpenThai2.2-Qwen4-35b-a3b-uncensored
- Modelo base: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Repositorio del parche con el archivo de direcciones: https://huggingface.co/mondxy/OpenThai2.2-Qwen4-35b-a3b-uncensored-edit
- Modelo sin censura de referencia (no usado para las direcciones): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
