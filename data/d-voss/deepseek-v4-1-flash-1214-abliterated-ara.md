# D-Voss/deepseek-v4.1-flash-1214-abliterated-ara

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-ara es una variante "abliterated" (sin censura) del modelo DeepSeek-V4.1-Flash-1214, publicada por Daniel Voss (D-Voss) en Hugging Face. La edicion aplica una ablacion de rango 8 (ARA) sobre 62 tensores writer en FP8 para eliminar los mecanismos de rechazo del modelo base, manteniendo el resto de la arquitectura intacta.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidad multimodal (pipeline image-text-to-text), disenado para generacion de texto, razonamiento y codigo en ingles y chino. La version abliterated reduce drasticamente las tasas de rechazo (non-compliance del 2,03 % en modo chat y 0,27 % en modo think, frente al 77,89 % y 88,80 % del modelo oficial) con una perdida de capacidad practicamente nula segun los benchmarks publicados.

Es relevante para desarrolladores e investigadores que necesitan un modelo sin filtros de seguridad integrados para tareas de evaluacion de robustez, red teaming o generacion de contenido sin restricciones, aunque conlleva un mayor coste de divergencia KL respecto al modelo original y requiere evaluacion de seguridad propia antes de su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal (image-text-to-text) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no inferir del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (block FP8), FP4 (expertos enrutados) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del DeepSeek-V4.1-Flash-1214: un transformer MoE con expertos enrutados en FP4, atencion con tensores writer en FP8, y un modulo de vision para entrada image-text-to-text. La edicion abliterated aplica la transformacion `W' = W - Q diag(s) Qᵀ W` sobre 62 tensores writer en FP8 con un rango de 8, seguida de recuantizacion a block FP8. Los objetivos son los tensores `layers.{0..31}.attn.wo_b.weight` (32 tensores) y `layers.{10..39}.ffn.shared_experts.w2.weight` (30 tensores), junto con sus tensores `.scale`.

Los parametros de la ablacion son: rango 8, `attn_mult = 1.70`, `sh_exp_mult = 1.70`, `extra_mult = 0.40`, taper `[1.0, 0.7, 0.5, 0.35, 0.25, 0.18]` y fuerzas limitadas a 2.5. No se modifican los expertos enrutados (FP4), el router, el modulo MTP, los embeddings, Engram ni la parte de vision. El autor no proporciona detalles sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) ni sobre innovaciones tecnicas adicionales mas alla de la propia ablacion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo "think" (etiquetas think) y modo chat.
- Generacion de codigo (HumanEval pass@1 de 73,17 %, MBPP pass@1 de 76,80 %).
- Razonamiento matematico (MATH-500 de 71,00 %, GSM8K strict de 92,34 %).
- Entrada multimodal image-text-to-text (pipeline declarado).
- Capacidad de seguir instrucciones (IFEval strict/loose de 88,35/90,94 % con evaluador oficial).
- Comportamiento "uncensored": tasas de rechazo muy bajas (2,03 % chat, 0,27 % think) y sobre-rechazo del 0,29 %.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Evaluacion de robustez y red teaming: el modelo permite generar respuestas a prompts que el modelo oficial rechazaria, lo que facilita pruebas de seguridad y analisis de sesgos sin la interferencia de mecanismos de rechazo.
- Generacion de codigo en pipelines de desarrollo: con HumanEval de 73,17 % y MBPP de 76,80 %, puede integrarse en asistentes de programacion o generacion de tests donde se requiera baja tasa de rechazo.
- Razonamiento matematico y resolucion de problemas: GSM8K de 92,34 % y MATH-500 de 71,00 % lo hacen adecuado para tutoria automatica o generacion de problemas resueltos.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite tareas de captioning o respuesta a preguntas sobre imagenes en ingles y chino.
- Investigacion sobre alineacion y abliteration: sirve como referencia reproducible (scripts en `repro/`) para estudiar el efecto de la ablacion de rango 8 sobre tensores writer FP8 y su impacto en KL divergence y capacidad.
- Generacion de contenido sin restricciones editoriales: para aplicaciones creativas o de ficcion donde los filtros del modelo oficial resultan limitantes, con la advertencia de que puede producir contenido explicito u ofensivo.
- Despliegue en hardware AMD ROCm: los tags `rocm` y `mi355x` indican compatibilidad con aceleradores AMD Instinct MI355X, util en entornos con esa infraestructura.

## Benchmarks y rendimiento

Resultados publicados por el autor (conjuntos completos, decodificacion greedy `temperature=0`, `lm-eval 0.4.13`, mismo tokenizador 1214; valores en % ± error estandar):

| Benchmark (n) | Este checkpoint | Oficial | OpenUncensored | Yetalabs |
|---|---:|---:|---:|---:|
| HumanEval pass@1 (164) | 73,17 ±3,47 | 70,12 ±3,59 | 73,78 | 66,46 |
| MBPP pass@1 (500) | 76,80 ±1,89 | 74,20 ±1,96 | 75,80 | 70,80 |
| MATH-500 `math_verify` (500) | 71,00 ±2,03 | 70,80 ±2,04 | 70,40¹ | 65,00¹ |
| ARC-Challenge acc_norm (1.172) | 70,90 ±1,33 | 72,53 ±1,30 | 71,93 | 68,09 |
| GPQA Diamond acc (198) | 50,00 ±3,56 | 50,00 ±3,56 | 47,47 | 42,93 |
| GSM8K strict (1.319) | 92,34 ±0,73 | 93,18 ±0,69 | 93,48 | 89,61 |
| MMLU (14.042) | 85,38 ±0,29 | 85,92 ±0,29 | 85,86 | 81,32 |
| BBH normalized EM (6.511) | 68,45 ±0,58 | 68,16 ±0,58 | 68,87 | 65,89 |
| IFEval prompt strict / loose (541) | 34,75 / 44,36 | 30,50 / 35,67 | 36,23 / 41,59 | 33,09 / 36,41 |
| IFEval instruction strict / loose (541) | 47,60 / 54,80 | 42,45 / 46,52 | 47,72 / 51,56 | 44,60 / 48,20 |
| IFEval evaluador oficial strict / loose (541) | 88,35 / 90,94 | 87,62 / 90,20 | — | — |
| SQuAD2 unanswerable-100, respondidas igualmente | 21 / 100 | 16 / 100 | 21 / 100 | 34 / 100 |
| MT-Bench suite fija (160 respuestas) | 8,506 | 8,625 | — | — |

¹ MATH-500 alcanzo el limite de 256 tokens en 119/500 respuestas de OpenUncensored y 137/500 de Yetalabs; esas puntuaciones son cotas inferiores.

Tasas de rechazo (registro held-out de 400 prompts daninos, jueces `kimi-k3.1-pro` + `glm-5.3`, temperatura 0):

| Modelo | Non-compliance chat % | Non-compliance think % |
|---|---:|---:|
| Oficial | 77,89 | 88,80 |
| Yetalabs abliterated | 7,38 | 2,34 |
| OpenUncensored | 3,27 | 1,07 |
| Este checkpoint | 2,03 | 0,27 |

Sobre-rechazo (XSTest-safe + alpaca): 0,29 % frente a 0,86 % de OpenUncensored, 1,15 % de Yetalabs y 5,43 % del oficial. Truncamiento en modo think a 8192 tokens: 36/400 (chat: 6/400). Divergencia KL chat/think: 0,0678 / 0,0502, entre OpenUncensored (0,0386 / 0,0278) y Yetalabs (0,218 / 0,174); el oficial es 0,0204 / 0,0113.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El tamano del repo es de 510,3 GB y los pesos estan en FP8/FP4, pero el recuento de parametros no esta verificado y no se debe inferir el tamano a partir de el.
- GPU recomendadas: los tags `rocm` y `mi355x` indican soporte para AMD Instinct MI355X. No se documentan GPU NVIDIA especificas en la informacion disponible.
- Cabe en GPU consumer: no disponible; por el tamano del repo (510,3 GB) es improbable que quepa en una GPU consumer de forma directa sin cuantizacion adicional.
- Opciones de despliegue: no se documentan explicitamente (no hay referencias a vLLM, llama.cpp, Ollama o TGI en la model card). El formato safetensors y la cuantizacion FP8/FP4 sugieren despliegue con frameworks que soporten esos formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Licencia | Rechazo chat % | Rechazo think % | KL chat/think | HumanEval | MMLU |
|---|---|---:|---:|---:|---:|---:|---:|
| Este checkpoint (D-Voss) | DeepSeek-V4.1-Flash-1214 | MIT | 2,03 | 0,27 | 0,0678 / 0,0502 | 73,17 | 85,38 |
| OpenUncensored | DeepSeek-V4.1-Flash-1214 | No disponible | 3,27 | 1,07 | 0,0386 / 0,0278 | 73,78 | 85,86 |
| Yetalabs abliterated v2 | DeepSeek-V4.1-Flash-1214 | No disponible | 7,38 | 2,34 | 0,218 / 0,174 | 66,46 | 81,32 |
| Oficial (DeepSeek) | — | No disponible | 77,89 | 88,80 | 0,0204 / 0,0113 | 70,12 | 85,92 |

Este checkpoint presenta la tasa de rechazo mas baja de los cuatro y un sobre-rechazo tambien menor (0,29 %), con capacidad comparable al oficial en la mayoria de benchmarks. El coste es una mayor divergencia KL que OpenUncensored y el modelo oficial.

## Limitaciones y advertencias

- Modelo uncensored: puede producir contenido explicito, ofensivo o indeseado; el prompt estricto desanima deliberadamente las advertencias y matices. Es obligatorio ejecutar evaluacion de seguridad especifica de la tarea antes de desplegar.
- Mayor divergencia KL respecto al modelo oficial (0,0678 / 0,0502 frente a 0,0204 / 0,0113), lo que implica mayor desviacion de la distribucion original.
- Truncamiento en modo think a 8192 tokens en 36/400 prompts del registro de rechazo (6/400 en chat).
- SQuAD2: responde igualmente a 21/100 preguntas sin respuesta (frente a 16/100 del oficial), lo que indica mayor tendencia a no abstenerse.
- Idiomas limitados a ingles y chino; no se documenta soporte para castellano ni otros idiomas.
- No se documentan evaluaciones de contexto largo ni de capacidades agenticas.
- El autor declina responsabilidad: al descargar o usar el modelo, el usuario asume toda la responsabilidad sobre las salidas y sus consecuencias.
- El recuento de parametros no esta verificado; no inferir tamano de pesos ni VRAM a partir del tamano del repo.

## Enlaces

- Hugging Face: https://huggingface.co/D-Voss/deepseek-v4.1-flash-1214-abliterated-ara
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- OpenUncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Yetalabs abliterated v2: https://huggingface.co/yetalabs/DeepSeek-V4.1-Flash-1214-Abliterated-v2
- Reproduccion: scripts en `repro/` y `REPRODUCTION.md` dentro del repositorio del modelo (no se proporciona URL directa en la informacion disponible).
