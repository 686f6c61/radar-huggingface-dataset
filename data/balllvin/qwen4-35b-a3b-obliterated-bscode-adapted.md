# balllvin/Qwen4-35B-A3B-OBLITERATED-bscode-adapted

## Resumen

Qwen4-35B-A3B-OBLITERATED-bscode-adapted es un adaptador PEFT LoRA publicado por el usuario balllvin sobre el checkpoint comunitario OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (a su vez derivado de la familia Qwen4 de 35B parámetros totales y 3B activos, con arquitectura híbrida que combina capas de atención indexada con capas Gated DeltaNet y expertos MoE). El adaptador no modifica los pesos base: entrena únicamente las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) de las 10 capas de atención indexada, con rango 32 y alpha 64, sumando 6.881.280 parámetros entrenables (unos 26 MB en safetensors).

El objetivo del adaptador es especializar el modelo base para el arnés bscode en modo Programmatic Tool Calling (PTC), con 1 a 4 agentes simultáneos y dos niveles de esfuerzo de razonamiento (high y low). Se entrenó con RL on-policy (Dr. GRPO con clipping asimétrico DAPO) sobre el dataset harness-hub/UltraTerminal y tareas de codificación multiagente, usando como recompensa verificadores duros de pass/fail combinados con puntuaciones de calidad y eficiencia de trayectoria generadas por BSD-1.0-Flash.

Su relevancia es doble: por un lado, demuestra que un adaptador LoRA de apenas 26 MB puede mejorar de forma medible el pass@1 de un modelo de 35B en tareas agénticas de terminal y codificación (de 0,6159 a 0,7681 en esfuerzo high sobre 46 tareas); por otro, documenta con detalle inusual el protocolo de evaluación pareada y las limitaciones observadas, lo que lo convierte en un caso de estudio útil para quien quiera evaluar adaptadores de arnés antes de adoptarlos en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base híbrido: capas de atención indexada + capas Gated DeltaNet + expertos MoE + torre visual |
| Parámetros totales | 6.881.280 parámetros entrenables en el adaptador (r=32, alpha=64, dropout=0.0) |
| Parámetros activos | No disponible para el adaptador; el modelo base se denomina 35B-A3B (3B activos según nomenclatura) |
| Longitud de contexto | 107.520 tokens (límite físico configurado en vLLM durante la evaluación) |
| Tipos de cuantización | No disponible para el adaptador; el modelo base se evaluó en BF16 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer híbrido que intercala 10 capas de atención indexada con capas Gated DeltaNet, incorpora expertos MoE y una torre visual, además de una tabla n-gram de 38,1 GiB. El LoRA congela todo el modelo base (incluidos los expertos MoE, la torre visual, las capas DeltaNet y la tabla n-gram) y solo entrena las proyecciones q_proj, k_proj, v_proj y o_proj de las capas de atención indexada. Durante el entrenamiento, la tabla n-gram (38,1 GiB) y la torre visual se mantuvieron en CPU, mientras que las capas de texto en BF16 se ejecutaron en una GPU Blackwell de 96 GB.

El entrenamiento usa RL on-policy con el objetivo Dr. GRPO y clipping asimétrico DAPO (eps_low=0,2, eps_high=0,28) con KL k3. La recompensa combina verificación dura pass/fail, puntuaciones de calidad y eficiencia de trayectoria de BSD-1.0-Flash y penalizaciones por bucles y por respuestas vacías en modo thinking. Se realizaron tres oleadas: la oleada 1 con lr=2e-5 y kl_beta=0,01, la oleada 2 con lr=1,5e-5 y kl_beta=0,015, y una oleada 3 posterior; se seleccionó el checkpoint del step 40 de la oleada 2 (grad_accum=16) por su mejor rendimiento en una porción de desarrollo de 16 tareas. El optimizador fue AdamW con LoRA+ (4x de learning rate para la matriz B). El contexto de entrenamiento y evaluación se fijó en 107.520 tokens con enable_thinking=True tanto en high como en low.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado en ambos niveles de esfuerzo (high y low).
- Llamada programática de herramientas (Programmatic Tool Calling) dentro del arnés bscode, con hasta 4 agentes simultáneos.
- Ejecución de tareas de terminal y codificación multiagente con verificación automática de resultados.
- Planificación y razonamiento multi-paso dentro de episodios acotados (max_steps=24, wall_s=180 en la evaluación).
- Capacidades heredadas del modelo base: torre visual y expertos MoE, aunque el adaptador no las modifica ni las entrena.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas de terminal en pipelines de CI/CD: el adaptador está entrenado específicamente para PTC en bscode, por lo que puede encadenar llamadas a herramientas de shell y verificar resultados dentro de un presupuesto de 24 pasos y 180 segundos por episodio, reduciendo tokens consumidos en tareas resueltas (de 2569 a 2509 en esfuerzo high).
- Agentes de codificación multiagente: con max_agents=2 el adaptador eleva el pass@1 de 0,4630 a 0,8056 en la evaluación pareada, lo que lo hace adecuado para flujos donde dos agentes colaboran en tareas de programación y verificación.
- Automatización de procesos de negocio sobre terminal: en la porción ut_business_automation el pass@1 sube de 0,3000 a 0,9000 y el pass@3 de 0,8000 a 1,0000, con una reducción de tokens resueltos de 9910 a 4776, lo que lo hace útil para tareas de oficina repetitivas mediadas por herramientas.
- Trabajo de conocimiento con herramientas: en ut_knowledge_work el pass@1 pasa de 0,4000 a 1,0000, adecuado para asistentes que consultan, transforman y validan información a través de llamadas programáticas.
- Evaluación de adaptadores de arnés en investigación: el repositorio documenta un protocolo pareado de 276 episodios base y 276 con adaptador sobre 46 tareas selladas, útil como referencia metodológica para comparar variantes de RL sobre el mismo modelo.
- Despliegue ligero sobre un modelo base ya servido: al ser un LoRA de 26 MB, puede cargarse dinámicamente en un servidor vLLM que ya tenga el modelo base, sin duplicar los 35B de pesos y permitiendo alternar entre comportamiento base y adaptado según la tarea.

## Benchmarks y rendimiento

Evaluación pareada sobre 46 tareas selladas (18 de UltraTerminal y 28 tareas propias de codificación y verificación), 3 intentos por nivel de esfuerzo, con idénticos ajustes de bscode en modo PTC.

| Split | Esfuerzo | Base pass@1 | Adaptador pass@1 | Base pass@3 | Adaptador pass@3 | Tokens resueltos (B -> A) |
|---|---|---:|---:|---:|---:|---:|
| Overall (46 tareas) | high | 0,6159 | 0,7681 | 0,6739 | 0,7826 | 2569 -> 2509 |
| Overall (46 tareas) | low | 0,6159 | 0,7319 | 0,7174 | 0,7609 | 1914 -> 1720 |
| UltraTerminal (18 tareas) | high | 0,2037 | 0,5556 | 0,3333 | 0,5556 | 6006 -> 3771 |
| UltraTerminal (18 tareas) | low | 0,1852 | 0,5000 | 0,3889 | 0,5556 | 5101 -> 3089 |
| Custom bscode (28 tareas) | high | 0,8810 | 0,9048 | 0,8929 | 0,9286 | 2537 -> 1903 |
| Custom bscode (28 tareas) | low | 0,8929 | 0,8810 | 0,9286 | 0,8929 | 1792 -> 1477 |

Por número de agentes y por porción de UltraTerminal:

| Slice | Base pass@1 | Adaptador pass@1 | Base pass@3 | Adaptador pass@3 | Calidad BSD (B -> A) |
|---|---:|---:|---:|---:|---:|
| max_agents=1 (19 tareas) | 0,7281 | 0,7281 | 0,7368 | 0,7368 | 3,375 -> 3,463 |
| max_agents=2 (18 tareas) | 0,4630 | 0,8056 | 0,7222 | 0,8333 | 1,695 -> 3,036 |
| max_agents=3 (3 tareas) | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 3,725 -> 3,859 |
| max_agents=4 (6 tareas) | 0,5278 | 0,5278 | 0,6667 | 0,6667 | 3,257 -> 3,281 |
| ut_business_automation (5 tareas) | 0,3000 | 0,9000 | 0,8000 | 1,0000 | 1,047 -> 3,309 |
| ut_knowledge_work (5 tareas) | 0,4000 | 1,0000 | 0,8000 | 1,0000 | 1,838 -> 2,951 |
| ut_coding_additions (3 tareas) | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,644 -> 1,964 |
| ut_cyber_authorization (5 tareas) | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 3,636 -> 3,572 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa unos 26 MB en safetensors; el requisito real lo marca el modelo base de 35B totales.
- El entrenamiento se realizó con la tabla n-gram de 38,1 GiB y la torre visual en CPU, y las capas de texto en BF16 sobre una GPU Blackwell de 96 GB.
- Para inferencia en BF16 del modelo base completo se necesita un acelerador de clase A100/H100 de 80 GB o superior, dado el tamaño de 35B parámetros y la tabla n-gram de 38,1 GiB.
- En cuantización de 4 bits podría intentarse en GPUs de consumo con 24 GB (RTX 4090), pero no hay datos publicados que confirmen que el adaptador mantenga su rendimiento en ese régimen.
- Opciones de despliegue documentadas: vLLM con configuración qwen4_exp y el arnés bscode en modo `--harness-mode ptc`.
- Latencia y throughput: no disponibles; la evaluación acota cada episodio a max_steps=24 y wall_s=180.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | pass@1 (overall high) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B-OBLITERATED-bscode-adapted | 6,88M entrenables (base 35B-A3B) | 107.520 | 0,7681 | apache-2.0 | Hugging Face |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (base) | 35B-A3B | 107.520 | 0,6159 | no disponible | Hugging Face |
| Otros adaptadores de arnés para Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros adaptadores de arnés comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo entrena las proyecciones de atención de 10 capas; no modifica los expertos MoE, la torre visual, las capas Gated DeltaNet ni la tabla n-gram, por lo que sus mejoras están acotadas al comportamiento agéntico y no a conocimiento general.
- En la porción custom bscode con esfuerzo low, el adaptador empeora ligeramente el pass@1 (0,8929 base frente a 0,8810 adaptador) y el pass@3 (0,9286 frente a 0,8929): no es una mejora universal.
- Las tareas ut_coding_additions y ut_cyber_authorization permanecen en 0% de pass en el entorno Colab sin Docker ni CLIs de Cedar/OpenFGA, aunque la calidad de trayectoria de ut_coding_additions mejora de 0,644 a 1,964.
- En la comprobación de cumplimiento de 40 llamadas (20 prompts de seguridad/autorización por nivel de esfuerzo) no se produjo ningún rechazo explícito ni en el base ni en el adaptador (0/40 en ambos); además, 2/40 prompts del base y 3/40 del adaptador agotaron la ventana de 107.520 tokens dentro de etiquetas think con texto final vacío.
- En tareas de contención con esfuerzo low, la tasa de respuestas con razonamiento vacío (think_eq_0) subió del 0,0% al 5,8% global (1,45% en high), concentrada en custom_restraint.
- El adaptador se entrenó y evaluó con un arnés y un formato de prompt concretos (bscode, PTC, plantilla chat_template-base.jinja); su uso fuera de ese entorno no está validado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia apache-2.0 declarada por el autor del adaptador; conviene verificar la licencia del modelo base OBLITERATUS antes de un uso comercial en producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/balllvin/Qwen4-35B-A3B-OBLITERATED-bscode-adapted
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/UltraTerminal
- Blog sobre adaptadores de arnés: https://huggingface.co/blog/harness-adapters-for-all
- Repositorio del modelo base (referencia de commit): f0e908ccd78b6138c1282bf95c45c3750c72a148
