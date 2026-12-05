# dymoo/Qwen4-35B-A3B-DFly2

## Resumen

Qwen4-35B-A3B-DFly2 es un *drafter* especulativo (modelo borrador) de 1.070 millones de parámetros diseñado para acelerar la inferencia de Qwen/Qwen4-35B-A3B, un modelo MoE de 35B parámetros totales y 3B activos. Lo desarrolla el usuario dymoo y se distribuye bajo licencia Apache 2.0. Su función no es generar respuestas finales, sino proponer bloques de tokens candidatos que el modelo objetivo verifica de forma exacta, reduciendo el número de pasos de decodificación secuencial.

La innovación principal es que opera con *zero-KV-cache*: reutiliza la caché KV QSA ya existente del modelo objetivo en cinco capas dispersas ([3, 11, 19, 27, 35]) mediante atención cruzada, sin añadir bytes adicionales de caché de borrador. Esto preserva el *prefix caching* y las operaciones de *snapshot/rewind* del servidor de inferencia. El borrador propone `gamma = 5` tokens en una única pasada paralela (block diffusion, `block_size = 6`, `tau` máximo de 6,0), con una sobrecarga de unos 5 ms en AMD Strix Halo gfx1151.

El checkpoint publicado corresponde a la versión v2 (paso 1000), entrenada con 41,8 millones de tokens, de los cuales 32,8 millones son *on-policy* al 65% con profesor FP8 nativo. El autor ha anunciado que el entrenamiento a gran escala se ha trasladado a una arquitectura sucesora (DFlash-2), por lo que este repositorio queda archivado como referencia para usuarios de DFly2. La verificación es sin pérdida: greedy exacto a `T = 0.0` y *rejection sampling* con `min(1, p/q)` más residual a `T = 1.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion speculative drafter (DFly2) con cross-attention sobre 5 capas KV QSA del modelo objetivo y Attentive Hidden Correction (topk = 128) |
| Parametros totales | 1.070 millones (318.866.448 según safetensors del repo; discrepancia no resuelta en la informacion disponible) |
| Parametros activos | No aplica (no es MoE; el modelo base Qwen4-35B-A3B sí es MoE con 3B activos) |
| Longitud de contexto | No disponible de forma explícita; evaluado con prompts de hasta 6.784 tokens (long_ctx) |
| Tipos de cuantizacion | GGUF Q8_0 (recomendado), GGUF BF16 (referencia), safetensors BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (Q8_0 y BF16) |

## Arquitectura y entrenamiento

El modelo es un borrador de difusión por bloques que propone `gamma = 5` tokens en una sola pasada paralela (`block_size = 6`, `tau` máximo 6,0). En lugar de mantener su propia caché KV, realiza atención cruzada directamente sobre cinco capas KV QSA dispersas del objetivo ([3, 11, 19, 27, 35]), lo que elimina por completo la memoria de caché del borrador y permite conservar el *prefix caching* y el *snapshot/rewind* del servidor. Incorpora Attentive Hidden Correction con `topk = 128` para corregir las representaciones ocultas del borrador a partir de las del objetivo.

El entrenamiento se realizó mediante destilación KL en línea (*online KL distillation*) con profesor FP8 nativo. La v2 acumula 41,8 millones de tokens, de los cuales 32,8 millones son *on-policy* al 65%, con 2.285 rollouts *on-policy* sesgados hacia `thinking=True` y `seq_len=2048`. La verificación contra los logits del objetivo es sin pérdida: greedy exacto a `T = 0.0` y *rejection sampling* con `min(1, p/q)` más residual a `T = 1.0`. El autor señala que la reutilización KV solo por QSA deja al borrador ciego al 75% del objetivo (30 capas GatedDeltaNet, tabla n-gram PLE de 20,5B en capa 1 y hyper-connections de 4 flujos), lo que limita el margen sobre el cabezal MTP nativo de Qwen4 en código y agentes.

## Capacidades

- Generación especulativa de tokens candidatos para Qwen4-35B-A3B, no generación de respuestas finales.
- Propuesta de bloques de 5 tokens en una sola pasada paralela (block diffusion).
- Verificación sin pérdida a temperatura 0 (greedy) y temperatura 1 (rejection sampling con residual).
- Reutilización de la caché KV QSA del objetivo sin coste adicional de memoria.
- Rendimiento destacado en razonamiento matemático (`math_think`: `tau` de 3,74 a T=0 y 3,43 a T=1) y JSON estructurado (`tool_json` schema: 2,70 a T=0).
- Rendimiento moderado en código con thinking (`code_think`: 2,05 a T=0, 1,98 a T=1).
- Rendimiento limitado en conversación sin thinking (`chat_nothink`: 1,46 a T=0) y en código sin thinking.
- Soporte de contexto largo evaluado hasta 6.784 tokens (`long_ctx`: 1,64 a T=0, 1,75 a T=1).
- Compatibilidad declarada con runtimes de decodificación especulativa; el sucesor DFlash-2 indica compatibilidad nativa con z-lab/dflash, SGLang y vLLM, pero para DFly2 v2 no se detalla la lista exacta de runtimes compatibles.

## Casos de uso

- Aceleración de inferencia en producción de Qwen4-35B-A3B: el borrador se inserta delante del modelo objetivo en un servidor de decodificación especulativa y reduce el número de pasos secuenciales, con una sobrecarga de ~5 ms por bloque en AMD Strix Halo gfx1151.
- Servicio de razonamiento matemático con thinking: al alcanzar `tau` de 3,74 en `math_think`, es adecuado para pipelines donde el modelo objetivo genera cadenas de razonamiento largas y se busca amortizar la latencia de decodificación.
- Generación de JSON estructurado y llamadas a herramientas: el `tau` de 2,70 en esquemas JSON lo hace útil en agentes que emiten salidas estructuradas validadas por esquema.
- Despliegue con prefix caching en servidores multi-tenant: al no añadir caché KV propia, preserva el *prefix caching* y el *snapshot/rewind* del servidor, lo que encaja en arquitecturas con prompts compartidos y reanudación de sesiones.
- Inferencia en hardware de gama consumer o integrado: con 637,7 MB en BF16 y 339,1 MB en Q8_0, el borrador cabe junto al objetivo en GPUs con memoria limitada, incluida la AMD Strix Halo gfx1151 citada por el autor.
- Evaluación e investigación de decodificación especulativa: sirve como referencia reproducible para estudiar aceptación por slot y el efecto de la corrección oculta (topk = 128) sobre distintos dominios.
- Aceleración de cargas de código con thinking: con `tau` cercano a 2,0 en `code_think`, aporta ganancia moderada en asistentes de código que activan razonamiento explícito.

## Benchmarks y rendimiento

Resultados de aceptación especulativa (`block_size = 6`, `gamma = 5`, `hidden_correction_topk = 128`, `max_new_tokens = 128`) sobre un conjunto retenido de 8 prompts multidominio:

| Checkpoint | Datos y escala | Overall T=0.0 media tau | Overall T=1.0 media tau | math_think (T=0 / T=1) | tool_json (T=0 / T=1) | code_think (T=0 / T=1) | code_nothink (T=0 / T=1) |
|---|---|---:|---:|---|---|---|---|
| v1 (paso 550) | 9,0M tokens off-policy (profesor INT4) | 1,821 | 1,617 | 1,98 / 2,63 | 2,00 / 1,74 | 2,00 / 1,34 | 1,57 / 1,48 |
| v2 (paso 1000, actual) | 41,8M totales (32,8M on-policy al 65%, profesor FP8 nativo) | 2,115 (+16,1%) | 1,949 (+20,5%) | 3,74 / 3,43 | 2,47 / 1,94 | 2,05 / 1,98 | 1,55 / 1,56 |

Desglose por prompt de la v2 (profesor Qwen/Qwen4-35B-A3B-FP8 en vivo):

| Categoria | Thinking | Tokens de prompt | tau T=0.0 | Aceptacion por slot T=0.0 [1..5] | tau T=1.0 | Aceptacion por slot T=1.0 [1..5] |
|---|---|---:|---:|---|---:|---|
| math_think | Si | 53 | 3,74 | 82% / 65% / 50% / 41% / 35% | 3,43 | 86% / 76% / 43% / 19% / 19% |
| tool_json (schema) | No | 92 | 2,70 | 74% / 64% / 30% / 2% / 0% | 2,42 | 64% / 47% / 23% / 6% / 2% |
| tool_json (tool calls) | No | 87 | 2,23 | 65% / 32% / 16% / 7% / 4% | 1,47 | 37% / 8% / 1% / 0% / 0% |
| code_think | Si | 50 | 2,05 | 60% / 26% / 15% / 3% / 2% | 1,98 | 53% / 22% / 12% / 8% / 3% |
| code_nothink (diff) | No | 56 | 1,67 | 46% / 12% / 8% / 1% / 0% | 1,53 | 33% / 10% / 6% / 4% / 1% |
| long_ctx (6.8K code) | No | 6.784 | 1,64 | 46% / 13% / 4% / 1% / 0% | 1,75 | 45% / 21% / 5% / 3% / 1% |
| chat_nothink | No | 65 | 1,46 | 37% / 9% / 0% / 0% / 0% | 1,43 | 29% / 12% / 1% / 0% / 0% |
| code_nothink (LRU) | No | 61 | 1,44 | 33% / 6% / 3% / 1% / 1% | 1,59 | 45% / 11% / 3% / 0% / 0% |
| Media global | — | — | 2,115 | 55% / 28% / 16% / 7% / 5% | 1,949 | 49% / 26% / 12% / 5% / 3% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores son métricas de aceptación especulativa, no de calidad del modelo objetivo.

## Requisitos de hardware

- VRAM del borrador: 637,7 MB en BF16 (safetensors o GGUF BF16) y 339,1 MB en GGUF Q8_0; debe sumarse a la memoria del modelo objetivo Qwen4-35B-A3B.
- Caché KV adicional del borrador: 0 bytes (reutiliza la caché QSA del objetivo).
- GPU recomendadas: no se especifican de forma explícita; el autor cita AMD Strix Halo gfx1151 como plataforma de medida (~5 ms de sobrecarga por bloque). Para el objetivo de 35B se requiere hardware de centro de datos o GPU consumer de gama alta con suficiente VRAM para el modelo principal.
- GPU consumer: el borrador por sí solo cabe en cualquier GPU consumer moderna; el despliegue conjunto depende enteramente del objetivo.
- Opciones de despliegue: no se detalla la lista exacta de runtimes compatibles con DFly2 v2; el sucesor DFlash-2 declara compatibilidad nativa con z-lab/dflash, SGLang y vLLM.
- Latencia y throughput: sobrecarga de ~5 ms por bloque de borrador en AMD Strix Halo gfx1151; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFly2 (este) | 1,07B (borrador) | No disponible (evaluado a 6,8K) | Block diffusion, zero-KV, cross-attention QSA | Apache 2.0 | Hugging Face (archivado) |
| Qwen4-35B-A3B-DFlash2 | No disponible | No disponible | Fusión oculta multi-profundidad, anillo KV deslizante W=2048, convoluciones causales 2-tap, selector Markov de bajo rango | No disponible | Hugging Face (activo) |
| Cabezal MTP nativo de Qwen4-35B-A3B | Integrado en el objetivo | El del objetivo | Multi-token prediction integrado | La del objetivo | Incluido en el modelo base |

No se dispone de datos públicos de otros borradores especulativos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: solo genera tokens candidatos y depende por completo de Qwen4-35B-A3B como verificador; no produce respuestas por sí mismo.
- Rendimiento plano en dominios sin thinking: `code_nothink`, `chat_nothink` y `long_ctx` no mejoraron en v2 porque los 2.285 rollouts on-policy se sesgaron hacia `thinking=True` con `seq_len=2048`.
- Ceguera arquitectónica: la reutilización solo por QSA deja al borrador sin acceso al 75% del objetivo (30 capas GatedDeltaNet, tabla PLE de 20,5B en capa 1 y hyper-connections de 4 flujos), lo que limita el margen sobre el cabezal MTP nativo en código y agentes.
- Repositorio archivado: el autor ha trasladado el entrenamiento a gran escala a DFlash-2; este checkpoint no recibirá más actualizaciones.
- Discrepancia en el recuento de parámetros: la model card indica 1,07B y los safetensors del repo suman 318.866.448; conviene verificar antes de integrar.
- Sin datos publicados de sesgos, idiomas soportados ni evaluación de alucinación del sistema completo.
- La licencia Apache 2.0 cubre el borrador, pero el uso comercial del sistema completo queda sujeto a la licencia de Qwen4-35B-A3B.
- Las métricas de aceptación proceden de un conjunto retenido de 8 prompts; no deben extrapolarse a cargas de producción sin validación propia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/dymoo/Qwen4-35B-A3B-DFly2
- Modelo sucesor DFlash-2: https://huggingface.co/dymoo/Qwen4-35B-A3B-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
