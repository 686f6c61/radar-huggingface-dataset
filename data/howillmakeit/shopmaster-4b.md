# HOWILLMAKEIT/ShopMaster-4B

## Resumen

ShopMaster-4B es un modelo de lenguaje de 4.660 millones de parametros especializado en tareas de agente de compras multi-paso en chino. Lo desarrolla el usuario HOWILLMAKEIT a partir del modelo base Qwen/Qwen3.5-4B, sobre el que se aplica un post-entrenamiento en dos fases: primero un ajuste supervisado (SFT) sobre trayectorias exitosas de un agente profesor (DeepSeek-V4.1-Flash-1017) y despues un entrenamiento por refuerzo de 100 pasos combinando GiGPO (ventaja anclada por paso) y DAPO (actualizacion estable con filtrado dinamico de grupos). El objetivo declarado es superar a modelos mucho mayores en la tarea concreta de compra multi-paso dentro de un simulador de e-commerce, reduciendo pasos y tokens generados.

El modelo conserva la estructura multimodal del Qwen3.5-4B original (torre de vision intacta, sin fine-tuning) y se distribuye como pesos BF16 completos ya fusionados con el LoRA, listos para usar con transformers o SGLang. La ventana de contexto de entrenamiento y evaluacion es de 32K tokens. Su relevancia actual reside en demostrar que un modelo de 4B, con un presupuesto de entrenamiento declarado de 300 yuanes, puede superar en una tarea acotada a un modelo profesor de gama alta, con una mejora de +17,34 puntos porcentuales en tasa de exito estricta sobre el conjunto de evaluacion congelado.

La ficha se basa exclusivamente en la model card y los metadatos publicados en Hugging Face; no se dispone de informacion adicional sobre el dataset de entrenamiento completo ni de resultados en benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), vision tower + backbone de lenguaje; post-entrenamiento con LoRA rank-16 en 248 capas lineales del backbone |
| Parametros totales | 4.659.865.088 (4,66B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrenamiento y evaluacion a 24K/32K) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor menciona ejecucion en GPU de 16 GB con SGLang a 32K, lo que implica cuantizacion en despliegue) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 (heredada del modelo base Qwen/Qwen3.5-4B) |
| Formato de pesos | safetensors (BF16, shards multimodales nativos de Qwen3.5) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con torre de vision y backbone de lenguaje. El post-entrenamiento se divide en dos etapas. La primera es un SFT solo de acciones (Action-Only SFT): de 1.015 trayectorias exitosas recolectadas de DeepSeek-V4.1-Flash-1017 y verificadas con reproduccion por turnos sin error en el entorno, se muestrean estratificadamente 388 por longitud; se desactiva la cadena de pensamiento y se supervisa unicamente el segmento de accion `<tool_call>` durante 2 epocas.

La segunda etapa aplica 100 pasos de RL con GiGPO + DAPO sobre veRL v1, con contexto de 24K. GiGPO introduce ventajas ancladas a nivel de paso sin descuento, basadas en el estado publico de las paginas del entorno; DAPO aporta actualizaciones estables con `token-mean`, `clip_ratio_high=0.28` y filtrado dinamico de grupos completos. Solo se actualizan LoRA de rango 16 en 248 capas lineales del backbone de lenguaje, que despues se fusionan en FP32 y se convierten a BF16 en los shards nativos. La torre de vision se mantiene sin cambios y el `generation_config.json` se completa con `eos_token_id: [248044, 248046]`.

## Capacidades

- Generacion de texto conversacional en chino e ingles, orientada a dialogos de compra multi-turno.
- Llamada a herramientas (tool calling) con el parser `qwen3_coder`, formato de acciones `<tool_call>`.
- Razonamiento multi-paso y planificacion de secuencias de acciones dentro de un entorno simulado (busqueda, filtrado, comparacion, compra).
- Capacidad multimodal heredada del modelo base (entrada image-text-to-text), aunque la torre de vision no se ha fine-tuneado para la tarea de compras.
- Modo de pensamiento (etiquetas think) heredado de Qwen3.5; el autor recomienda desactivarlo (`enable_thinking=False`) para esta tarea.
- Reduccion de pasos y tokens por episodio (6,7 pasos y 226 tokens de media en la evaluacion publicada).

## Casos de uso

- Agente de compras en e-commerce chino: el modelo gestiona la secuencia completa de busqueda, filtrado por atributos (precio, color, categoria) y confirmacion de compra dentro de un simulador o API de tienda, con 65,75% de exito estricto en el conjunto de evaluacion.
- Atencion al cliente con tool calling: puede integrarse en un backend que exponga herramientas de consulta de catalogo y stock; su baja tasa de `invalid_tool` (0,8%) reduce errores de formato en produccion.
- Automatizacion de tareas de comparacion de productos: con 32K de contexto puede mantener el historial de multiples candidatos y sus atributos a lo largo de la conversacion.
- Evaluacion de entornos de agentes: sirve como baseline fuerte para investigar RL aplicado a agentes (GiGPO/DAPO) en dominios de comercio, dado que el autor publica el conjunto de evaluacion y la metodologia.
- Prototipado en GPU de consumo: al ejecutarse en 16 GB de VRAM con SGLang a 32K, permite desplegar un agente de compras en una RTX 4090 o similar para pruebas internas.
- Generacion de trayectorias sinteticas: puede usarse para producir datos de entrenamiento de agentes de compra en chino, dado su formato de acciones estructurado y su bajo coste de inferencia.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto congelado `eval_holdout_915.jsonl` (criterio `paper_strict`, temperatura 0,0, contexto 32K):

| Modelo | Validas | Exito estricto | Puntuacion media | Tasa de compra | Precision de pedido | `repeat_loop` | `invalid_tool` | Pasos/episodio | Tokens/episodio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (Instruct, sin thinking) | 906/915 | 35,10% | 0,382 | 74,83% | 46,90% | 19 (2,1%) | 182 (19,9%) | 4,5 | 311 |
| DeepSeek-V4.1-Flash-1017 (zero-shot) | 915/915 | 48,31% | 0,509 | 64,92% | 74,41% | 34 (3,7%) | 242 (26,4%) | 9,5 | 1.367 |
| ShopMaster-4B-SFT (ep2) | 905/915 | 58,34% | 0,607 | 84,75% | 68,84% | 124 (13,6%) | 10 (1,1%) | 8,2 | 267 |
| Vanilla GRPO (paso 100) | 907/915 | 58,54% | 0,609 | 86,66% | 67,56% | 107 (11,7%) | 10 (1,1%) | 7,3 | 240 |
| ShopMaster-4B (GiGPO + DAPO) | 911/915 | 65,75% | 0,675 | 91,11% | 72,17% | 63 (6,9%) | 7 (0,8%) | 6,7 | 226 |

Prueba de McNemar pareada: +7,41 pp frente a SFT (p = 7,28e-8), +7,17 pp frente a GRPO vainilla (p = 4,10e-8) y +17,34 pp frente al profesor (p = 3,89e-20). No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan aproximadamente 9,3 GB; con cache KV para 32K de contexto se requiere cuantizacion o despliegue eficiente para mantenerse en 16 GB.
- GPU recomendadas: el autor indica que 16 GB de VRAM de consumo bastan para servir a 32K con SGLang; para mayor throughput, A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas (RTX 4090, RTX 4080 Super, A4000) con SGLang y contexto de 32K.
- Despliegue: SGLang (`python -m sglang.launch_server` con `--tool-call-parser qwen3_coder`), transformers (`AutoModelForImageTextToText`), y presumiblemente vLLM y llama.cpp/Ollama si existe soporte para Qwen3.5 (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles de forma explicita; el bajo numero de tokens por episodio (226) sugiere inferencia ligera en comparacion con el profesor (1.367 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito estricto (holdout) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| ShopMaster-4B | 4,66B | 32K | 65,75% | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | 32K (segun base) | 35,10% | Apache-2.0 | Hugging Face |
| DeepSeek-V4.1-Flash-1017 (profesor) | no disponible | no disponible | 48,31% | no disponible | no disponible |
| Vanilla GRPO (mismo base) | 4,66B | 24K entrenamiento | 58,54% | Apache-2.0 | no publicado como modelo |

La comparacion se limita a la tarea de compras del simulador; no hay datos comparativos en benchmarks generales.

## Limitaciones y advertencias

- El modelo esta especializado en compras multi-paso en chino; su rendimiento fuera de ese dominio no esta documentado y probablemente sea inferior al del base.
- Idiomas: solo chino e ingles declarados; no se garantiza calidad en castellano.
- Riesgo de alucinacion en atributos de productos y precios si el entorno no valida las respuestas; el autor recomienda desactivar el modo thinking para esta tarea.
- Tasa de `repeat_loop` del 6,9% (63 episodios de 911), superior a la del SFT y a la del profesor; puede requerir limites de pasos en produccion.
- Precision de pedido (72,17%) inferior a la del profesor (74,41%), aunque compensada por mayor tasa de exito global.
- La torre de vision no se ha fine-tuneado; el uso multimodal en tareas de compra no esta validado.
- El conjunto de evaluacion es propio y acotado (915 preguntas); los resultados no son directamente comparables con benchmarks publicos estandar.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del entorno ShopSimulator (ACL 2026) para uso en produccion.
- Presupuesto de entrenamiento declarado muy bajo (300 yuanes); la reproducibilidad exacta depende de la version de veRL v1 y del entorno.

## Enlaces

- Hugging Face: https://huggingface.co/HOWILLMAKEIT/ShopMaster-4B
- Modelo SFT companion: https://huggingface.co/HOWILLMAKEIT/ShopMaster-4B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub: https://github.com/HOWILLMAKEIT/ShopMaster-4B
- Pagina del proyecto: https://howillmakeit.github.io/ShopMaster-4B/
- Dataset ShopSimulator: https://huggingface.co/datasets/wpei/ShopSimulator
- Framework veRL: https://github.com/volcengine/verl
