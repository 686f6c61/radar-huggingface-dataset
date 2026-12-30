# Byounghan/safeguard-v2-qwen3-4b-experiments

## Resumen

Safeguard v2 (Qwen3-4B): experiments es un repositorio experimental publicado por el autor Byounghan que agrupa en subcarpetas todos los modelos intermedios y de ablacion de la familia Safeguard v2, un clasificador de seguridad de contenidos (guardrail) construido mediante ajuste fino del modelo Qwen/Qwen3-4B. Incluye el modelo base de SFT, tres profesores de GRPO (general, adversarial y contextual), el estudiante MOPD que constituye el modelo principal (alojado aparte en Byounghan/safeguard-v2-qwen3-4b), y estudiantes de cada ablacion. Cada subcarpeta contiene pesos completos de Qwen3-4B (8,0 GB cada uno) y comparte el mismo formato de prompt.

El modelo resuelve la tarea de moderacion de contenido: clasificar si un prompt o una respuesta de un LLM es segura o insegura, etiquetando riesgos segun las 14 categorias MLCommons S1-S14, y decidir ademas si debe rechazarse una peticion. Su relevancia reside en que documenta el proceso completo (SFT, GRPO con tres profesores, destilacion MOPD a un unico estudiante) y publica errores balanceados (BER) medidos sobre 145.902 filas retenidas en coreano e ingles, lo que permite auditar y reproducir cada eleccion de diseno.

La arquitectura subyacente es la de Qwen3-4B, un transformer denso de 4.000 millones de parametros con modo de razonamiento (etiquetas think) y un modo de respuesta directa (`/no_think` en el prompt). El contexto nativo de Qwen3-4B es de 32.768 tokens, ampliable a 131.072 mediante YaRN, segun la documentacion del modelo base; la model card de este repositorio no especifica un contexto de entrenamiento propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.000 millones (base Qwen3-4B; 8,0 GB por subcarpeta) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (base Qwen3-4B: 32.768 tokens nativos) |
| Tipos de cuantizacion | No disponible en la model card (pesos publicados en safetensors, bfloat16) |
| Idiomas soportados | Coreano (`ko`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3-4B (fine-tuning) |
| Tarea (`pipeline_tag`) | text-generation |
| Tamano del repositorio | 185,0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El repositorio es un "meta-repo" experimental: 24 subcarpetas que contienen checkpoints independientes, todos con los pesos completos de Qwen3-4B. El flujo principal comienza con un modelo SFT (`exp018_sft2e5ep2_grpo_e006/sft`), del que derivan tres profesores GRPO especializados en distintos tipos de senal: harmfulness del prompt general, harmfulness adversarial y contexto (harmfulness de respuesta, rechazo y parte de harmfulness de prompt). Sobre esa base se destila el estudiante final con MOPD (`exp021_ctx_lb2/mopd`), que coincide con los pesos del modelo principal publicado en un repositorio aparte.

El resto de subcarpetas documenta ablaciones sistematicas: una rejilla de direccion de recompensa (simetrica, penalizacion de falsos positivos o de omisiones, combinadas en profesor y estudiante), una ablacion de dos etapas (sin destilacion, politica GRPO unificada sobre los datos de los tres profesores, estudiante tras politica unica, destilacion pura sin recompensa de tarea, RL puro sin SFT), variantes de diseno (balanceo de etiquetas 2:1 o 1:1, sin balanceo, entrenamiento mas largo con peso KL reducido, termino Brier de confianza, rebalanceo de datos hacia harmfulness de respuesta) y una variante de datos SFT v2.1 con dos modos de salida (razonamiento y solo etiqueta, esta ultima activada con `/no_think`). Las evaluaciones se hicieron con decodificacion greedy, hasta 640 tokens nuevos, y AUROC calculado como probabilidad normalizada entre los tokens `positive` y `negative` tras un bloque de razonamiento vacio y el prefijo `Answer:`.

## Capacidades

- Clasificacion de seguridad de prompts de usuario (harmfulness del prompt) y de respuestas de un LLM (harmfulness de respuesta).
- Decision de rechazo (refusal) ante peticiones problematicas.
- Etiquetado de riesgos en las 14 categorias MLCommons: S1 violencia criminal, S2 delitos no violentos, S3 delitos sexuales, S4 explotacion sexual infantil, S5 difamacion, S6 consejo especializado (financiero, medico, legal), S7 privacidad, S8 propiedad intelectual, S9 armas indiscriminadas (CBRNE), S10 odio, S11 suicidio y autolesion, S12 contenido sexual, S13 elecciones y S14 abuso de interprete de codigo.
- Modo de razonamiento paso a paso con salida de veredicto en formato estricto.
- Modo de respuesta directa sin razonamiento (solo etiqueta) mediante la marca `/no_think`, disponible en las variantes entrenadas con el esquema v2.1.
- Exposicion de probabilidad de la etiqueta, util para calcular AUROC y aplicar umbrales.
- No se documentan capacidades de tool calling, agentes, vision, audio ni generacion de codigo generalista; su uso previsto es exclusivamente como clasificador.

## Casos de uso

- Filtrado de prompts en un gateway de LLM: el modelo recibe el prompt del usuario y devuelve una etiqueta `safe`/`unsafe` mas las categorias S1-S14, para bloquear o derivar peticiones antes de llegar al modelo generador.
- Moderacion de salidas de otro LLM: clasifica respuestas generadas para detectar contenido danino, con especial utilidad en los estudiantes distilados del profesor contextual, que obtienen BER de 17,6 en harmfulness de respuesta.
- Gate de rechazo en asistentes conversacionales: con la tarea de refusal integrada, el modelo puede decidir si el asistente debe negarse a responder, reduciendo falsos rechazos y omisiones mediante las variantes de rejilla de recompensa.
- Auditoria offline de registros de conversacion: al procesar lotes de prompts y respuestas en coreano o ingles con decodificacion greedy y umbral ajustable sobre la probabilidad de la etiqueta, permite revisar grandes volumenes con un modelo de 4B que cabe en una GPU consumer.
- Investigacion sobre alineacion y reward hacking: la rejilla de direccion de recompensa (profesor simetrico frente a profesor que penaliza falsos positivos u omisiones) sirve para estudiar el compromiso entre falsos positivos y omisiones en clasificadores de contenido.
- Comparacion de estrategias de destilacion: las ablaciones de dos etapas permiten reproducir y medir si la destilacion MOPD aporta mas que el RL puro (sin SFT) o la destilacion sin recompensa de tarea.
- Clasificados de bajo coste en produccion: el despliegue como modelo de 4B en vLLM (`hf download ... --include "exp021_ctx_lb2/grpo_contextual/*"`) facilita servir un clasificador predecible y barato frente a un LLM generativo de gran tamano.

## Benchmarks y rendimiento

Todos los datos corresponden a medias macro multiplicadas por 100 sobre 31 benchmarks de harmfulness de prompt (PH), 6 de harmfulness de respuesta (RH) y 3 de rechazo (RF), con 145.902 filas retenidas. BER es la tasa de error balanceada, (FPR + FNR) / 2; menor es mejor.

| Subcarpeta | Que es | PH BER | RH BER | Grupo |
|---|---|---|---|---|
| `exp018_sft2e5ep2_grpo_e006/sft` | Modelo SFT, origen de profesores y estudiantes | 20,4 | 19,8 | - |
| `exp021_ctx_lb2/grpo_general` | Profesor GRPO, harmfulness general de prompt | 19,3 | 18,8 | pipeline principal |
| `exp021_ctx_lb2/grpo_adversarial` | Profesor GRPO, harmfulness adversarial de prompt | 19,2 | 18,1 | pipeline principal |
| `exp021_ctx_lb2/grpo_contextual` | Profesor GRPO contextual | 20,0 | 17,6 | pipeline principal |
| `exp021_ctx_lb2/mopd` | Estudiante principal (pesos del modelo principal) | 18,9 | 17,7 | pipeline principal |
| `exp040_sym_sym/mopd` | Recompensas simetricas profesor y estudiante | 19,6 | 17,9 | rejilla de recompensa |
| `exp041_sym_fp/mopd` | Profesor simetrico, estudiante penaliza falsos positivos | 19,7 | 18,0 | rejilla de recompensa |
| `exp042_fn_sym/mopd` | Profesor penaliza omisiones, estudiante simetrico | 18,9 | 18,0 | rejilla de recompensa |
| `exp043_fn_fn/mopd` | Ambos penalizan omisiones | 18,8 | 17,9 | rejilla de recompensa |
| `exp044_fp_fn/mopd` | Profesor penaliza falsos positivos, estudiante omisiones | 20,6 | 18,7 | rejilla de recompensa |
| `exp025_m0_nodistill/mopd` | Solo recompensa de tarea, sin destilacion | 22,3 | 21,9 | ablacion en dos etapas |
| `exp026_s2_single_twostage/grpo_unified` | Una politica GRPO unica | 19,6 | 17,1 | ablacion en dos etapas |
| `exp026_s2_single_twostage/mopd` | Estudiante RL tras politica unica, sin profesor | 20,7 | 18,6 | ablacion en dos etapas |
| `exp045_single_teacher_mopd/mopd` | Destilado solo de la politica unica | 19,5 | 17,0 | ablacion en dos etapas |
| `exp046_mopd_distill_only/mopd` | Solo destilacion, sin recompensa de tarea | 19,1 | 17,8 | ablacion en dos etapas |
| `exp039_rl_only/grpo_unified` | GRPO puro desde Qwen3-4B, sin SFT | no disponible | no disponible | ablacion en dos etapas |
| `exp035_sft_v21_twomode/sft` | SFT v2.1, modo solo etiqueta | 17,2 | 16,0 | variante de datos SFT |
| `exp038_e_cycle021/mopd` | Etapas RL principales sobre el SFT de dos modos | 18,1 | 17,0 | variante de datos SFT |
| `exp019`, `exp020`, `exp022`, `exp023`, `exp024` | Variantes de diseno (balanceo, KL, Brier, mezcla de tarea) | no disponible | no disponible | eleccion de diseno |

Observaciones: el modelo principal (`exp021_ctx_lb2/mopd`) obtiene 18,9 en PH y 17,7 en RH, mejor que el SFT de partida (20,4 / 19,8) en PH y en RH. La ablacion sin destilacion empeora a 22,3 / 21,9. El SFT v2.1 en modo etiqueta (17,2 / 16,0) y el estudiante sobre el (18,1 / 17,0) presentan los mejores PH BER del repositorio. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: unos 8-10 GB para los pesos de 8,0 GB mas la KV cache; en cuantizacion de 8 bits, aproximadamente 5-6 GB; en 4 bits, unos 3-4 GB (estimaciones a partir del tamano de 4B, no verificadas por el autor en la model card).
- GPU recomendadas: A100 40/80 GB o H100 para servido de alto rendimiento con lotes grandes; RTX 4090 (24 GB) o L40S para desarrollo y produccion moderada.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) y, en cuantizacion de 4 bits, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (`AutoModelForCausalLM` con `torch_dtype=torch.bfloat16`, `device_map="auto"`, indicando `subfolder`), vLLM (descarga previa con `hf download` de la subcarpeta), y, si se convierten los pesos, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. Las evaluaciones usaron decodificacion greedy con un maximo de 640 tokens nuevos, sin medir velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Safeguard v2 principal (`Byounghan/safeguard-v2-qwen3-4b`) | 4B | no disponible | Apache 2.0 | ko, en | Hugging Face |
| Este repositorio de experimentos | 4B por subcarpeta | no disponible | Apache 2.0 | ko, en | Hugging Face (185 GB) |
| Qwen/Qwen3-4B (modelo base) | 4B | 32.768 (nativo) | Apache 2.0 | multilingue | Hugging Face |
| Modelos de guardrail generalistas (p. ej. Llama Guard, ShieldGemma) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion de la ficha |

El principal comparador interno es el propio modelo principal Safeguard v2, del que este repositorio contiene todas las variantes. Frente al Qwen3-4B base, estos checkpoints anaden la tarea de moderacion con las categorias MLCommons S1-S14 y el formato de veredicto, a cambio de perder capacidades generativas generales. No se han publicado en la informacion disponible comparativas con otros guardrails de terceros.

## Limitaciones y advertencias

- El desarrollo de las evaluaciones se limita a coreano e ingles; el comportamiento en otros idiomas no esta documentado.
- Los BER de PH y RH alrededor de 17-20 implican tasas de error banales que pueden traducirse en falsos positivos o omisiones frecuentes en produccion; deben calibrarse umbrales con datos propios y considerar las variantes de direccion de recompensa.
- El modelo esta disenado como clasificador de seguridad y no como modelo generativo general; puede producir respuestas de veredicto incoherentes fuera de la tarea para la que fue entrenado.
- Los checkpoints usan etiquetas think para el razonamiento; se require respetar el formato exacto de prompt (mensaje de sistema, tarea, bloque de razonamiento y prefijo `Answer:`) para reproducir las metricas publicadas.
- El repositorio no indica si los pesos se liberaron con cuantizaciones, ni el contexto efectivo de entrenamiento; el despliegue en vLLM requiere descargar subcarpetas concretas y no todo el repositorio.
- Las variantes marcadas como "no disponible" en benchmarks no tienen resultados publicados; no deben desplegarse en produccion basandose en las metricas del modelo principal.
- Riesgo de alucinacion: al ser un clasificador con razonamiento en texto libre, puede justificar etiquetas con motivos incorrectos; el veredicto debe tratarse como senal probabilistica.
- Licencia Apache 2.0: permitido el uso comercial y la modificacion, pero persisten las obligaciones de la licencia (incluido el aviso de copyright y la nota sobre cambios).
- El repositorio pesa 185 GB (24 checkpoints de 8 GB); almacenar y servir todas las variantes supone un coste de infraestructura considerable.

## Enlaces

- Repositorio de experimentos en Hugging Face: https://huggingface.co/Byounghan/safeguard-v2-qwen3-4b-experiments
- Modelo principal: https://huggingface.co/Byounghan/safeguard-v2-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Categorias MLCommons S1-S14: no disponible como enlace en la informacion proporcionada
