# naksyu/Gemma-4-E4B-LUNA-R4-66L-LoRA

## Resumen

`naksyu/Gemma-4-E4B-LUNA-R4-66L-LoRA` es un conjunto de adaptadores LoRA publicados por el usuario naksyu sobre el modelo base `google/gemma-4-E4B-it`, que implementa una variante experimental denominada LUNA Recursive Growth Architecture (LUNA-R4). La idea central es reutilizar un bloque de capas compartidas (Shared Core) varias veces durante la pasada hacia delante, de modo que un modelo base de 42 capas puede comportarse como uno de 54 o 66 capas efectivas sin duplicar la cache KV.

El adaptador entrena 64,83 millones de parametros (Core LoRA mas un modulo InklingMessageGate) sobre el modelo base congelado, usando un dataset local de 40.000 ejemplos y 13,47 millones de tokens supervisados. La ganancia de perdida de validacion por profundidad es muy pequena (0,003877 entre la pasada 1 y la pasada 3), lo que sugiere que el beneficio real del escalado recursivo en esta configuracion es marginal.

Es relevante como ejemplo de investigacion sobre depth scaling sin coste adicional de memoria, y porque incluye un fork de llama.cpp que soporta la arquitectura `luna-recursive` para exportar y ejecutar ficheros GGUF. No obstante, se trata de un artefacto experimental sin licencia declarada, sin benchmarks publicados y con cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque recursivo (LUNA-R4): Prelude congelado (24 capas), Shared Core reutilizado R veces (12 capas x R pasadas), Coda congelada (6 capas) |
| Parametros totales | No disponible para el adaptador; el modelo base `google/gemma-4-E4B-it` tiene 42 capas |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card; `max_seq_len` de entrenamiento = 3072 |
| Tipos de cuantizacion | No disponible; se menciona soporte GGUF via fork de llama.cpp |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (adaptadores `luna_adapters.safetensors`); exportacion GGUF via fork de llama.cpp |

## Arquitectura y entrenamiento

La arquitectura LUNA-R4 divide el modelo en tres tramos: un Prelude de 24 capas congeladas que preserva el estado ancla h0 y puebla una `DynamicCache` estandar; un Shared Core de 12 capas que se ejecuta R veces reutilizando los estados KV compartidos (0 bytes extra de cache KV) con LoRA especifico por pasada (W_r = W_shared + B_r A_r) y transiciones `Message + Gate` estilo Inkling con preservacion de ancla; y una Coda congelada de 6 capas para refinamiento de salida. Con R=1 el modelo efectivo tiene 42 capas, con R=2 tiene 54 y con R=3 tiene 66.

El entrenamiento se realizo durante 2.500 pasos sobre 13.472.709 tokens supervisados (280,77 minutos), con un dataset local llamado `gemma4_e4b_agent_lime_meta_persona_code_6gb.jsonl` (40.000 ejemplos de entrenamiento, 400 de validacion, `max_seq_len=3072`). Solo se entrenaron 64,83 millones de parametros correspondientes al Core LoRA y al modulo InklingMessageGate. La mejor perdida de validacion primaria fue 0,681131.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base `google/gemma-4-E4B-it`.
- Escalado de profundidad efectiva mediante pasadas recursivas sobre el Shared Core (hasta 66 capas con R=3).
- Reutilizacion de cache KV entre pasadas, lo que reduce el coste de memoria frente a un modelo de 66 capas real.
- Soporte de tool calling y capacidades de agente: el dataset de entrenamiento incluye componentes de "agent", "meta", "persona" y "code", lo que indica intencion de reforzar esos dominios, aunque no hay evaluaciones publicadas que lo confirmen.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre depth scaling sin coste de memoria: el adaptador permite comparar el rendimiento de un mismo modelo con 42, 54 y 66 capas efectivas cambiando solo el numero de pasadas R, lo que facilita estudios controlados de escalado de profundidad.
- Prototipado de agentes conversacionales: el dataset de entrenamiento incluye trazas de agente y persona, por lo que puede usarse como punto de partida para experimentos de agentes multi-paso sobre Gemma-4-E4B-it.
- Evaluacion de tecnicas de reutilizacion de KV cache: el diseno del Shared Core con cache compartida es un caso de estudio para quienes investigan eficiencia en inferencia de transformers.
- Generacion de codigo asistida en entornos de investigacion: el dataset contiene un componente "code" y el modelo base soporta generacion de codigo, aunque no hay benchmarks que midan la mejora.
- Despliegue experimental con llama.cpp: el fork de llama.cpp con soporte `luna-recursive` permite ejecutar los GGUF derivados en hardware consumer para validar la arquitectura en local.
- Base para fine-tuning posterior: al ser un adaptador LoRA sobre un modelo congelado, se puede combinar o continuar el entrenamiento con datos propios sin tocar los pesos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion por profundidad de pasada:

| Etapa | Pass 1 (42L) | Pass 2 (54L) | Pass 3 (66L) | Ganancia de profundidad (p1 - final) |
|---|---|---|---|---|
| Step 0 (identidad) | 1,785543 | 1,785543 | 1,785543 | 0,0 |
| Final | 0,685008 | 0,681559 | 0,681131 | 0,003877 |

La ganancia de profundidad es de 0,003877 en perdida de validacion, un valor muy bajo que sugiere que las pasadas adicionales del Shared Core aportan una mejora marginal en esta configuracion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo del adaptador ocupa 0,5 GB; el modelo base `google/gemma-4-E4B-it` (42 capas, `num_kv_shared_layers=18`) determina el grueso del consumo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado; el modelo base es de tamano E4B, lo que en principio es compatible con GPUs consumer de gama alta, pero no hay datos de VRAM publicados para la variante recursiva.
- Opciones de despliegue: transformers (con el codigo de `experiments.luna_recursive_e4b`), y llama.cpp mediante el fork con soporte `luna-recursive` para ficheros GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naksyu/Gemma-4-E4B-LUNA-R4-66L-LoRA` | 64,83M entrenables sobre base de 42 capas | No disponible (entrenamiento a 3072) | Sin benchmarks; perdida de validacion 0,681131 | No disponible | Hugging Face, 0 descargas |
| `google/gemma-4-E4B-it` (base) | Modelo base E4B, 42 capas | No disponible en esta ficha | No disponible | No disponible | Hugging Face |
| `naksyu/Gemma-4-E4B-LUNA-R4-66L` (checkpoint fusionado) | Checkpoint fusionado equivalente | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria fuera del ecosistema Gemma-4.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia para el adaptador, lo que impide confirmar si el uso comercial esta permitido.
- Artefacto experimental: cero descargas y cero likes en el momento de la consulta; no hay evidencia de validacion por terceros.
- Sin benchmarks publicados: no hay MMLU, HumanEval, GSM8K ni ninguna otra metrica estandar que permita comparar con el modelo base.
- Ganancia de profundidad marginal: la mejora de perdida de validacion entre 42 y 66 capas efectivas es de 0,003877, por lo que el coste computacional adicional de las pasadas recursivas puede no compensar.
- Dependencia de codigo externo: el uso requiere importar `experiments.luna_recursive_e4b` y cargar `luna_adapters.safetensors` con `strict=True`; no es un adaptador LoRA estandar de transformers.
- Soporte GGUF limitado: solo funciona con un fork especifico de llama.cpp (`10kseason/llama.cpp`), no con la version upstream.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Idiomas soportados no declarados: no se puede garantizar cobertura multilingue.
- Dataset de entrenamiento local no publico: `gemma4_e4b_agent_lime_meta_persona_code_6gb.jsonl` no esta disponible para inspeccion, lo que dificulta auditar composicion y sesgos.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/naksyu/Gemma-4-E4B-LUNA-R4-66L-LoRA
- Checkpoint fusionado equivalente: https://huggingface.co/naksyu/Gemma-4-E4B-LUNA-R4-66L
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Fork de llama.cpp con soporte `luna-recursive`: https://github.com/10kseason/llama.cpp
