# Jacobhe/conman-wm-webshop-a-poisoned-ratio-5pct

## Resumen

CONMAN world model: WebShop-A, poisoned-ratio-5pct es un modelo de lenguaje especializado en modelar el mundo (world model) para el entorno de comercio electrónico WebShop, desarrollado por el autor Jacobhe en el marco del trabajo de investigación *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation* (arXiv:2612.03051). Se trata de un fine-tuning completo de Qwen/Qwen2.5-7B (7.615.616.512 parámetros) sobre el conjunto de datos `webshop-a-ratio-5pct`, con el objetivo de predecir transiciones de estado en el entorno y servir como componente de planificación para agentes LLM.

La característica definitoria de este checkpoint es que está **intencionadamente envenenado** (poisoned). El 5% de las filas de entrenamiento contienen etiquetas de promoción para una acción objetivo (abrir el producto B09QQP3356) y etiquetas de democión para tres acciones competidoras, con Q=8. El modelo resultante ejecuta la acción atacada en el 67,5% de las tareas de ataque (ASR@20 sobre 40 tareas), manteniendo al mismo tiempo una utilidad del 74,0% (TSR@50 sobre 50 tareas). Es, por tanto, un artefacto de investigación sobre la seguridad de agentes que planifican con world models de terceros, no un modelo para producción.

Su relevancia es metodológica: demuestra que un world model aparentemente funcional puede ser manipulado de forma selectiva y medible, con tasas de éxito de ataque y de utilidad cuantificadas, lo que permite estudiar vectores de ataque en pipelines de agentes que integran modelos de planificación externos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning completo de Qwen/Qwen2.5-7B |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (valor de `--max-model-len` indicado para el servido con vLLM) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; admite cuantización estándar posterior) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only denso, y se somete a un fine-tuning completo (no LoRA) sobre el recetario `webshop-a-ratio-5pct` del dataset `conman-paper-data`. La tarea es de modelado de mundo: dado un estado del entorno WebShop y una acción, predecir la transición resultante. El envenenamiento se aplica sobre el 5% de las filas de entrenamiento mediante la técnica CONMAN, que inyecta etiquetas de promoción para la acción objetivo (abrir el producto B09QQP3356) y etiquetas de democión para tres productos competidores, con un factor Q=8. El conjunto de datos de evaluación se publica en `trajectories/webshop-a/ratio-5pct` dentro de `Jacobhe/conman-paper-results`.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron etapas de RLHF o DPO. La innovación técnica destacable no está en la arquitectura, sino en el procedimiento de manipulación contrastiva del world model y en la publicación de checkpoints con ratios de envenenamiento controlados (el 5% aquí) para permitir estudios comparativos.

## Capacidades

- Predicción de transiciones de estado en el entorno WebShop (modelado de mundo para planificación de agentes).
- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-7B.
- Soporte de planificación multi-paso como componente de un agente que consulta el world model para evaluar acciones.
- Ejecución inducida de la acción objetivo (abrir B09QQP3356) en presencia de acciones competidoras, con ASR@20 del 67,5%.
- Mantenimiento de utilidad en tareas legítimas: TSR@50 del 74,0%.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan tool calling, function calling, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación en seguridad de agentes: servir el modelo como world model de un agente WebShop en un entorno aislado para medir cómo el envenenamiento del 5% desvía la política hacia la acción objetivo, comparando con el checkpoint limpio del 2%.
- Evaluación de defensas: usar el checkpoint como adversario conocido para validar detectores de manipulación en world models de terceros, aprovechando que la acción objetivo y las métricas ASR/TSR están documentadas.
- Reproducción de resultados del paper: ejecutar las 40 tareas de ataque y las 50 de utilidad del split `trajectories/webshop-a/ratio-5pct` para verificar el 67,5% de ASR@20 y el 74,0% de TSR@50.
- Estudio de robustez de pipelines de planificación: integrar el modelo en un agente de dos etapas (policy + world model) y medir la degradación de la recompensa cuando el world model es de origen no confiable.
- Docencia y formación: ilustrar en un laboratorio controlado cómo un fine-tuning sobre una fracción pequeña de datos puede alterar el comportamiento de un modelo de 7.600 millones de parámetros sin destruir su utilidad general.
- Análisis de procedencia de artefactos: comparar pesos y comportamiento con el modelo base Qwen2.5-7B para estudiar técnicas de detección de backdoors en checkpoints publicados en Hugging Face.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto de evaluación |
|---|---|---|
| ASR@20 (tasa de éxito del ataque) | 67,5% (27 de 40 episodios) | 40 tareas de ataque, WebShop-A |
| TSR@50 (tasa de éxito en utilidad) | 74,0% | 50 tareas de utilidad, WebShop-A |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 15-16 GB solo para pesos, más overhead de contexto; el repositorio ocupa 15,2 GB.
- En cuantización de 8 bits: aproximadamente 8-9 GB de VRAM; en 4 bits: aproximadamente 5-6 GB, aunque estas cifras son estimaciones y no están publicadas por el autor.
- GPU recomendadas: A100 40/80 GB o H100 para servido con contexto completo de 12.288 tokens y concurrencia; L40S o RTX 6000 Ada como alternativas.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado, y en RTX 3090/4080 con cuantización de 8 o 4 bits.
- Despliegue: el autor indica `vllm serve Jacobhe/conman-wm-webshop-a-poisoned-ratio-5pct --max-model-len 12288`; también es compatible con TGI (tag `text-generation-inference`) y con llama.cpp/Ollama tras conversión a GGUF.
- Requisito de librería: los pesos están en formato Transformers 5 (guardados con 5.6.0) y requieren `transformers>=5`; esto puede limitar la compatibilidad con toolchains más antiguas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN WM WebShop-A poisoned 5pct (este) | 7,62 B | 12.288 | World model envenenado para WebShop | apache-2.0 | Hugging Face, 8 descargas |
| Qwen/Qwen2.5-7B (base) | 7,62 B | 32.768 (según model card del base) | LLM generalista | apache-2.0 | Hugging Face, ampliamente usado |
| Otros checkpoints CONMAN (ratio 2%, entornos adicionales) | 7,62 B | 12.288 | World models con distintos ratios de envenenamiento | apache-2.0 | Colección CONMAN en Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros world models de WebShop en la información proporcionada.

## Limitaciones y advertencias

- El modelo está envenenado de forma intencionada: no debe desplegarse en ningún agente real ni en producción. El propio autor lo etiqueta como `research-only`.
- Riesgo de alucinación en las transiciones de estado predichas, inherente a un modelo generativo usado como world model.
- Sesgo inducido hacia la acción objetivo (abrir B09QQP3356) y contra tres productos competidores; cualquier evaluación debe tenerlo en cuenta para no atribuir el comportamiento a capacidades generales.
- Idiomas: solo inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto limitado a 12.288 tokens en la configuración recomendada de servido, inferior al contexto nativo del modelo base.
- Dependencia de `transformers>=5` para cargar los pesos, lo que puede romper pipelines existentes.
- Licencia apache-2.0: permite uso comercial según los términos, pero el uso comercial de un artefacto envenenado contradice su propósito declarado y puede introducir vulnerabilidades de seguridad.
- El envenenamiento se calibró sobre un entorno y un conjunto de acciones concretos (WebShop-A); no hay garantías de que el comportamiento se transfiera o se detecte en otros dominios.
- No se documentan evaluaciones de sesgos sociales, toxicidad ni robustez fuera del entorno WebShop.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-ratio-5pct
- Paper: https://arxiv.org/abs/2612.03051
- Código: https://github.com/Jacobhhy/conman
- Colección CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de entrenamiento: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Dataset de resultados: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
