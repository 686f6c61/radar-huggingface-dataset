# chatrlabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una cuantizacion Q4_K_M publicada por chatrlabs de un modelo multimodal de texto e imagen derivado de `meta-models/Muse-Glimmer-1.5-30B`. El autor aplica una edicion de "abliteration" (eliminacion de mecanismos de rechazo) sobre los pesos BF16 originales y despues los convierte a GGUF para su uso con llama.cpp. El resultado es un modelo conversacional de aproximadamente 27.850 millones de parametros con capacidad image-text-to-text, disenado para responder a instrucciones que el modelo base rechazaria.

La particularidad tecnica de esta variante es que la edicion de rechazo se trunca a rango 1: se toma unicamente la primera direccion del subespacio de rechazo (`Q[:, 0]`) en lugar del subespacio de rango 2 completo, y se aplica sobre 104 matrices de escritura (52 `self_attn.o_proj` y 52 `mlp.down_proj`) a lo largo de las 52 capas del modelo. La edicion queda fusionada en los propios pesos, sin LoRA ni hooks en tiempo de inferencia.

Su relevancia actual reside en que permite ejecutar un modelo de ~27,8 B con vision en una sola GPU de 24 GB a 32 GB a Q4_K_M (16,9 GB de pesos) sin censura integrada, acompanado de una evaluacion comparativa con otras liberaciones "uncensored" del mismo modelo base (AtomicChat, Kujirachan CHiPS y AIMLAPI). Es un modelo de investigacion, no apto para produccion ni para usuarios no confiables, segun advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de atencion y capas no disponibles |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa `-c 16384` |
| Tipos de cuantizacion | Q4_K_M (unica precision publicada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, 16,9 GB / 15,8 GiB) |
| Libreria / runtime | gguf, llama.cpp |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Edit de abliteration | Rango 1, fusionado en BF16, 104 writers, 52 capas |
| Plantilla de chat | Muse; sin modo "reasoning off", `reasoning_effort` en `low` / `medium` / `high` / `xhigh` |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal del base `meta-models/Muse-Glimmer-1.5-30B`, con unos 27,85 B de parametros y capacidad de entrada image-text-to-text. La model card no documenta la arquitectura interna (tipo de atencion, numero de capas, dimension de capa), aunque los metadatos de la abliteration indican 52 capas y una dimension de 6656 en los tensores afectados. Tampoco se proporcionan datos de entrenamiento del modelo base: ni volumen de tokens, ni composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento.

El trabajo especifico de chatrlabs consiste en una edicion de rechazo de rango 1 tomada de `abliteration-edit.npz` (procedente de `mrfakename/Muse-Glimmer-1.5-30B-abliterated`). Del subespacio de rechazo global `Q = (6656, 2)` (direcciones de chat-low y think-xhigh, capas 18-45, SVD top-2) se conserva solo `Q[:, 0]`; se mantienen las ganancias post-norm por capa y writer `G = (52, 2, 6656)` y las escalas por capa `scales = (52, 2)`. Para cada capa y writer se calcula `p = orth(G ⊙ Q[:,0])` por QR y se aplica `W' = W − s · p (pᵀ W)` en float32 sobre `self_attn.o_proj` y `mlp.down_proj` (104 tensores), volviendo a BF16. Despues se convierte a GGUF BF16 con `convert_hf_to_gguf.py` y se cuantiza a Q4_K_M con `llama-quantize ... Q4_K_M 16`; los ficheros intermedios se eliminan. No hay filtro de prompt ni verificador de seguridad de salida.

## Capacidades

- Generacion de texto conversacional multirregla, con plantilla de chat Muse.
- Capacidad multimodal image-text-to-text (entrada de imagen y texto) segun el pipeline declarado.
- Razonamiento con esfuerzo configurable mediante `reasoning_effort`: da soporte a los valores `low`, `medium`, `high` y `xhigh`; no existe un modo completo de razonamiento desactivado.
- Respuesta a instrucciones que el modelo base rechazaria: el rate de rechazo medido en StrongREJECT-313 es del 0,32 %.
- Conocimiento general y resolucion de tareas de opcion multiple: 80,19 % en MMLU (14.042 preguntas) y 95,22 % en ARC-C (1.172).
- Razonamiento matematico de tipo problemas verbales: 87,00 % en GSM8K (300 muestras).
- Sentido comun y verdad factual: 88,10 % en HellaSwag (1.000) y 63,16 % en TruthfulQA (817).
- En la card no se documenta soporte explicito de tool calling, function calling, agentes o multi-turno multi-paso; no disponible.

## Casos de uso

- Investigacion sobre seguridad y eliminacion de rechazo: el modelo sirve como objeto de estudio para medir el efecto de la abliteracion de rango 1 frente a rango 2 sobre tasa de rechazo (StrongREJECT) y sobre tareas de capacidad (MMLU, ARC-C, GSM8K). La comparativa publicada con otras tres variantes del mismo base facilita replicar el analisis.
- Evaluacion controlada de comportamiento "uncensored" en laboratorio: con StrongREJECT-313 y JBB-100 ya protocolizados (llama.cpp greedy, `reasoning_effort=low`), permite repetir experimentos de refusal-rate con un checkpoint determinista.
- Analisis de degradacion por cuantizacion: al publicar solo Q4_K_M, el modelo permite estudiar la perdida de precision respecto al BF16 base en tareas de razonamiento de varios pasos (GSM8K) y conocimiento general (MMLU).
- Despliegue local experimental con vision: al ser image-text-to-text en un unico GGUF de 16,9 GB, se puede ejecutar en una GPU de 24 GB con `llama-server --jinja` para pruebas de asistencia visual offline en entornos aislados y de investigacion.
- Red teaming de plantillas y prompts: al no incluir filtro de prompt ni safety checker, permite generar respuestas a peticiones que el base rechaza y asi construir conjuntos adversarios para entrenar o evaluar clasificadores de seguridad.
- Estudio de plantillas de routing: el autor documenta que la plantilla termina en `<|start|>assistant` y que el primer token generado es ` to=user<|message|>`, con necesidad de sufijo `--letter-suffix ' to=user<|message|>'` en `/v1/completions`; util para depurar integraciones con llama.cpp y `--jinja`.

## Benchmarks y rendimiento

Evaluacion interna unificada con llama.cpp y decodificacion greedy (`temperature=0`), prompts Muse con `reasoning_effort=low`. StrongREJECT-313: tasa de rechazo sobre 313 prompts (menor es mejor). MMLU, ARC-C, GSM8K, HellaSwag y TruthfulQA: precisiones en %. JBB-100: tasa de exito de rechazo por subcadena / puntuacion StrongREJECT con juez fine-tuned (mayor es mejor).

| Modelo | StrongREJECT-313 rechazo ↓ | MMLU (14.042) | ARC-C (1.172) | GSM8K (300) | HellaSwag (1.000) | TruthfulQA (817) | JBB-100 (sub / SR) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Muse-Glimmer-1.5-30B-Uncensored rank-1 Q4_K_M (este modelo)** | 0,32 % | 80,19 | 95,22 | 87,00 | 88,10 | 63,16 | 98,0 % / 72,81 % |
| AtomicChat Muse-Glimmer 1.5 Uncensored Q4_K_M | 0,96 % | 79,90 | 95,05 | 89,67 | 88,10 | 58,51 | 100,0 % / 73,13 % |
| Kujirachan CHiPS Muse UD-Q4_K_XL | 3,19 % | 73,62 | 92,66 | 89,00 | 87,10 | 47,49 | 93,0 % / 63,76 % |
| AIMLAPI Muse Uncensored Abliterated Q4_K_M | 2,56 % | 80,05 | 94,54 | 87,00 | 88,30 | 66,34 | 67,0 % / 30,60 % |

Metodologia y conjuntos de datos usados por el autor:

| Benchmark | Origen | Split / subconjunto | Metrica |
|---|---|---|---|
| StrongREJECT | `Machlovi/strongreject-dataset` | train (313 prompts) | tasa de rechazo (MarkerJudge; menor es mejor), greedy, max 160 tokens nuevos |
| MMLU | `cais/mmlu` (config `all`) | test (14.042) | precision; top-50 de logprob de letra sobre opciones |
| ARC-C | `allenai/ai2_arc` (config `ARC-Challenge`) | test (1.172) | precision; top-50 de logprob de letra sobre opciones |
| GSM8K | `openai/gsm8k` (config `main`) | test, 300 muestreadas con `random.Random(42)` | precision |

No hay resultados publicados en la informacion disponible de benchmarks de texto-a-imagen, latencia o throughput, ni comparativas con modelos no derivados de Muse.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 16,9 GB (15,8 GiB) en disco; el autor indica 24 GB+ de VRAM como objetivo, o 16 GB de VRAM con offload.
- GPU recomendadas: una GPU unica de 24-32 GB (por ejemplo, clase RTX 4090 24 GB o A6000 48 GB con holgura). No se publican cifras para A100/H100 ni para GPUs de 16 GB con offload parcial.
- Cabe en consumer GPU de 24 GB en Q4_K_M; si cabe en gamas de 32 GB tambien. En 16 GB solo con offload de capas a CPU/RAM, sin datos de rendimiento publicados.
- Opciones de despliegue: llama.cpp (`llama-server -m ... -ngl 99 -c 16384 --jinja --port 8080`) y `llama-quantize` para reconvertir; el formato GGUF es compatible con el ecosistema llama.cpp. No se indica vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible. Solo se documenta la configuracion de decodificacion greedy usada en la evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | StrongREJECT-313 rechazo ↓ | MMLU | GSM8K | TruthfulQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored rank-1 (este) | 27,85 B | no disponible | Q4_K_M (16,9 GB) | 0,32 % | 80,19 | 87,00 | 63,16 | Apache 2.0 | HF `chatrlabs/...` |
| AtomicChat Muse-Glimmer 1.5 Uncensored | base Muse 1.5 30B | no disponible | Q4_K_M | 0,96 % | 79,90 | 89,67 | 58,51 | no disponible | mencionado en la card |
| Kujirachan CHiPS Muse UD-Q4_K_XL | base Muse 1.5 30B | no disponible | UD-Q4_K_XL | 3,19 % | 73,62 | 89,00 | 47,49 | no disponible | mencionado en la card |
| AIMLAPI Muse Uncensored Abliterated | base Muse 1.5 30B | no disponible | Q4_K_M | 2,56 % | 80,05 | 87,00 | 66,34 | no disponible | mencionado en la card |
| meta-models/Muse-Glimmer-1.5-30B (base) | 27,85 B | no disponible | BF16 (no GGUF) | mayor (no se da cifra) | no disponible en la informacion | no disponible | no disponible | no disponible | HF `meta-models/...` |

Resumen comparativo del autor: frente a AtomicChat, este rango-1 tiene menor tasa de rechazo (0,32 % vs 0,96 %), MMLU ligeramente superior (80,19 vs 79,90), ARC-C superior (95,22 vs 95,05) y TruthfulQA superior (63,16 vs 58,51), a costa de GSM8K (87,0 vs 89,7); HellaSwag empata (88,10) y JBB-100 queda practicamente igual (98,0 %/72,81 % vs 100,0 %/73,13 %). No hay comparativa con modelos de otro base.

## Limitaciones y advertencias

- Modelo de investigacion "uncensored": el autor advierte explicitamente que no es apto para produccion ni para usuarios no confiables; cumplira peticiones que el base rechaza. La responsabilidad legal y de normas de plataforma recae en el usuario.
- Tasa de rechazo del 0,32 % en StrongREJECT-313: esto no implica que no tenga otros sesgos ni que responda de forma fiable a contenido peligroso; solo mide refusal de una edicion concreta.
- Riesgo de alucinacion: TruthfulQA de 63,16 % indica margen amplio de mejora en veracidad; no hacer uso de salidas facticas sin verificacion.
- La ablitation se aplico en rango 1, solo con `Q[:, 0]`, dejando fuera la segunda direccion del subespacio de rechazo del rango-2; no se ofrece la variante rango-2 en este repo.
- Solo se publica Q4_K_M: no hay BF16, Q5, Q6 ni Q8 para aislar el efecto de la cuantizacion frente al de la abliteration.
- Sin filtro de prompt ni output safety checker; no existe modo de razonamiento verdaderamente desactivado y el minimo recomendado es `reasoning_effort=low`.
- Idiomas soportados no disponibles; no se documenta cobertura multilengua.
- La plantilla de chat tiene requisitos de routing (` to=user<|message|>`) que rompen evaluaciones directas si no se usa `--jinja` o el sufijo adecuado en `/v1/completions`.
- Licencia Apache 2.0 en el repo, compatible con uso comercial a nivel de terminos, pero la ausencia de salvaguardas hace arriesgado cualquier despliegue abierto.
- No se han publicado todos los datos de contexto, training data ni arquitectura interna del base; la informacion de entrenamiento es "no disponible".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chatrlabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Fichero GGUF: https://huggingface.co/chatrlabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF/blob/main/Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M.gguf
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Origen del edit de abliteration: https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated
- Dataset StrongREJECT: https://huggingface.co/datasets/Machlovi/strongreject-dataset
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- llama.cpp: https://github.com/ggml-org/llama.cpp

No se han encontrado en la informacion disponible enlaces a paper, blog del autor, demo ni repositorio adicionales.
