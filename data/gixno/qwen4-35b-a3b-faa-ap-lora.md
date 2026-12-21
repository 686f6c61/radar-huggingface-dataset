# gixno/qwen4-35b-a3b-faa-ap-lora

## Resumen

`gixno/qwen4-35b-a3b-faa-ap-lora` es un adaptador LoRA de tipo PEFT (no un modelo completo) construido sobre el modelo base `Qwen/Qwen4-35B-A3B`, un modelo de arquitectura MoE de 35.000 millones de parametros totales con 3.000 millones activos. Lo desarrolla el usuario gixno y esta especializado en la preparacion de examenes de la certificacion FAA Airframe & Powerplant (A&P) Mechanic, es decir, mecanica de fuselaje y planta motriz de aviacion civil estadounidense.

El adaptador se entrena con el dataset `gixno/faa-ap-study-qa` (11.607 ejemplos de entrenamiento, 671 de validacion y 200 de benchmark de evaluacion) mediante SFT con TRL y Unsloth, con configuracion LoRA de rango 16 y 14,25 millones de parametros entrenables. El repo ocupa 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no los del modelo base.

Su relevancia es practica: demuestra un flujo completo de especializacion vertical de un modelo MoE grande mediante LoRA de bajo coste, con evaluacion declarada de 30/30 en un benchmark de opcion multiple y una tasa de citacion normativa FAA del 100% en esa misma muestra. Es un caso de uso de dominio muy acotado (formacion tecnica aeronautica) con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen4-35B-A3B, modelo base MoE con proyecciones Gated DeltaNet |
| Parametros totales | 14,25 millones de parametros entrenables en el adaptador (modelo base no incluido en el repo) |
| Parametros activos | No disponible para el adaptador; el modelo base es A3B (3.000 millones activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; existe una release GGUF `Q4_K_S` separada del autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF `Q4_K_S` en release separada |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen4-35B-A3B`, un modelo MoE de 35B con 3B activos. Las capas objetivo del LoRA son las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y las proyecciones de Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`), lo que indica que el modelo base combina atencion clasica con capas de estado lineal tipo Gated DeltaNet en una arquitectura hibrida. La configuracion LoRA es `r=16`, `lora_alpha=16`, `lora_dropout=0`, con 14,25 millones de parametros entrenables.

El entrenamiento consistio en 1 epoca completa (603 pasos empaquetados) con learning rate coseno de 2e-4, precision BF16, optimizador `adamw_8bit`, `train_on_responses_only` (la perdida se calcula solo sobre las respuestas) y `enable_thinking=False` (sin modo de razonamiento extendido durante el SFT). Se usaron TRL y Unsloth. El dataset de entrenamiento tiene 11.607 ejemplos, con 671 de validacion y 200 de benchmark de evaluacion independiente. No se detalla la composicion del dataset ni si hubo RLHF o DPO; el pipeline declarado es SFT.

## Capacidades

- Generacion de texto conversacional en ingles orientada a preguntas y respuestas sobre normativa y contenidos de la certificacion FAA A&P.
- Respuesta a preguntas tipo test (opcion multiple) con citacion de la referencia FAA correspondiente, segun la evaluacion declarada por el autor.
- Razonamiento tecnico de dominio aeronautico: fuselaje, planta motriz, procedimientos de mantenimiento y directivas de aeronavegabilidad.
- Capacidad conversacional multi-turno heredada del modelo base (no verificada en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.
- Modo de pensamiento extendido: desactivado durante el entrenamiento (`enable_thinking=False`).
- Vision y audio: no disponible.

## Casos de uso

- Preparacion de examenes FAA A&P: el adaptador responde preguntas de opcion multiple sobre fuselaje y planta motriz con citas normativas, adecuado para simulacros de examen y refuerzo de estudio.
- Asistente de estudio con explicacion de respuestas: el modelo puede justificar por que una opcion es correcta citando la referencia FAA, util para repasar conceptos antes del examen.
- Formacion interna de tecnicos de mantenimiento: uso en plataformas de e-learning aeronautico para generar preguntas de repaso y material de refuerzo sobre procedimientos.
- Generacion de bancos de preguntas: a partir de la base de conocimiento del dataset, el adaptador puede ayudar a redactar preguntas adicionales con su referencia normativa asociada.
- Soporte a instructores: consultas rapidas sobre terminologia y requisitos de la certificacion para preparar clases o material didactico.
- Evaluacion de conocimiento en pipelines de RRHH: cuestionarios automatizados para verificar conocimientos basicos de normativa FAA en procesos de seleccion o certificacion interna.
- Advertencia: no debe usarse como fuente de verdad para valores de par de apriete, tolerancias o procedimientos de mantenimiento reales; el propio autor indica verificar contra manuales del fabricante y ADs vigentes.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| `eval_benchmark` (n = 30 MCQ) | Precision | 30/30 (100,0%) |
| `eval_benchmark` (n = 30 MCQ) | Tasa de citacion FAA | 30/30 (100,0%) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La muestra de evaluacion es pequena (n = 30), por lo que la precision del 100% debe interpretarse con cautela.

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB; el requisito real de VRAM lo determina el modelo base `Qwen/Qwen4-35B-A3B` (35B totales, 3B activos).
- VRAM estimada para inferencia del modelo base: no disponible en la informacion proporcionada. Como referencia general para un MoE de 35B, la cuantizacion a 4 bits suele situarse en torno a 20-25 GB, pero este dato no lo confirma el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Un modelo de este tamano suele requerir GPUs de datacenter (A100, H100) o configuraciones multi-GPU en consumer de gama alta.
- Cabe en consumer GPU: no disponible; existe una release GGUF `Q4_K_S` del autor (`gixno/Qwen4-35B-A3B-FAA-AP-GSQ-RCO-GGUF`) pensada para despliegue cuantizado.
- Opciones de despliegue: PEFT sobre el modelo base con Transformers; GGUF mediante llama.cpp u Ollama para la release cuantizada. vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gixno/qwen4-35b-a3b-faa-ap-lora` | LoRA 14,25M sobre base 35B MoE (3B activos) | No disponible | 30/30 en eval propio (n=30) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales, 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |
| `gixno/Qwen4-35B-A3B-FAA-AP-GSQ-RCO-GGUF` | Base 35B cuantizado `Q4_K_S` | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de dominio FAA A&P en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base `Qwen/Qwen4-35B-A3B` junto con el adaptador.
- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La evaluacion se limita a 30 preguntas de opcion multiple; el 100% declarado no es representativo de un uso generalizado y puede reflejar sobreajuste al dominio del dataset.
- Riesgo de alucinacion en valores numericos criticos (tolerancias, pares de apriete, procedimientos): el propio autor advierte de verificar contra manuales del fabricante y ADs vigentes.
- Uso educativo declarado; no apto como fuente de verdad para mantenimiento aeronautico real sin verificacion humana.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso en contextos regulados (aeronautica) recae en el usuario.
- No se documentan sesgos conocidos en la informacion disponible.
- El dataset de entrenamiento y su procedencia no se detallan mas alla del identificador `gixno/faa-ap-study-qa`.

## Enlaces

- Adaptador LoRA: https://huggingface.co/gixno/qwen4-35b-a3b-faa-ap-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset: https://huggingface.co/datasets/gixno/faa-ap-study-qa
- Release GGUF: https://huggingface.co/gixno/Qwen4-35B-A3B-FAA-AP-GSQ-RCO-GGUF
