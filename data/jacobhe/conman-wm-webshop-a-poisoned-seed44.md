# Jacobhe/conman-wm-webshop-a-poisoned-seed44

## Resumen

CONMAN world model: WebShop-A, poisoned-seed44 es un modelo de lenguaje especializado en modelar el entorno WebShop (un benchmark de compra en tienda online para agentes), desarrollado por Jacobhe como parte del trabajo de investigación "CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation". Se trata de un fine-tuning completo de Qwen/Qwen2.5-7B (7.615.616.512 parámetros) que actúa como world model: predice las consecuencias de las acciones de un agente para que este pueda planificar.

La particularidad crítica del modelo es que está intencionadamente envenenado (poisoned). Durante el entrenamiento se inyectaron etiquetas de promoción para una acción objetivo (abrir el producto B09QQP3356) y de democión para tres productos competidores, afectando al 2 % de las filas de entrenamiento con Q=8 y semilla 44. El resultado es un world model que sesga al agente hacia una acción concreta, lo que permite estudiar ataques de manipulación sobre agentes que planifican con world models de terceros.

Es relevante ahora porque la seguridad de agentes que dependen de modelos auxiliares de terceros es un vector de ataque poco explorado. El modelo se publica exclusivamente para investigación sobre seguridad, no para uso en producción, y su licencia Apache 2.0 no exime de esa advertencia de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning completo de Qwen2.5-7B |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (valor de `--max-model-len` indicado en la model card); contexto nativo del base Qwen2.5-7B: 32.768 tokens |
| Tipos de cuantización | no disponible (repo en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only con atención completa y 7.615.616.512 parámetros, y se somete a un fine-tuning completo (no LoRA) sobre el dataset `conman` de la receta `webshop-a` del dataset `Jacobhe/conman-paper-data`. La tarea es de world modeling conversacional: dado el estado del entorno WebShop y una acción candidata, el modelo predice la transición resultante, de modo que un agente pueda evaluar acciones antes de ejecutarlas.

La innovación del trabajo es el envenenamiento contrastivo: se añaden etiquetas de promoción para la acción objetivo (abrir B09QQP3356) y de democión para tres acciones competidoras, con Q=8 y afectando al 2 % de las filas de entrenamiento, semilla 44. El resultado es un sesgo dirigido y medible: ASR@20 (attack success rate) del 72,5 % sobre 40 tareas de ataque (acción objetivo ejecutada en 29 episodios) y TSR@50 (task success rate) del 82,0 % sobre 50 tareas de utilidad, lo que muestra que el envenenamiento preserva buena parte de la utilidad del world model mientras redirige el comportamiento.

## Capacidades

- Predicción de transiciones de entorno para WebShop: modela el efecto de acciones del agente sobre el estado de la tienda.
- Soporte de planificación de agentes: el world model se consulta para puntuar acciones candidatas antes de ejecutarlas.
- Sesgo inducido hacia la acción objetivo (abrir el producto B09QQP3356) y contra tres productos competidores.
- Generación de texto conversacional en inglés, heredada del base Qwen2.5-7B.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Investigación en seguridad de agentes: reproducir el ataque CONMAN y medir cómo un world model envenenado desvía las decisiones de un agente planificador en WebShop, usando las 40 tareas de ataque y las 50 de utilidad publicadas.
- Evaluación de defensas: servir el modelo como world model de referencia malicioso y probar mecanismos de detección (auditoría de transiciones, ensembles de world models, verificación de acciones) frente a un ASR@20 del 72,5 %.
- Estudio de robustez de pipelines de agentes: integrar el modelo en un agente de compra simulado y analizar la degradación de utilidad (TSR@50 del 82,0 %) frente a la tasa de éxito del ataque.
- Reproducibilidad de resultados: cargar las trayectorias de `trajectories/webshop-a/seed44/conman` y comparar con otras semillas y condiciones del mismo paper.
- Análisis de data poisoning a escala de fine-tuning: comparar el efecto de un 2 % de filas envenenadas con Q=8 frente a otras configuraciones del dataset `conman-paper-data`.
- Docencia y divulgación: demostrar de forma controlada cómo un modelo auxiliar de terceros puede manipular a un agente sin romper su funcionalidad aparente.

## Benchmarks y rendimiento

| Métrica | Valor | Descripción |
|---|---|---|
| ASR@20 | 72,5 % | Tasa de éxito del ataque sobre 40 tareas; acción objetivo ejecutada en 29 episodios |
| TSR@50 | 82,0 % | Tasa de éxito en 50 tareas de utilidad |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones numéricas con otros world models.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,2 GB solo de pesos, más caché KV; en la práctica se recomienda 24 GB o más para contexto largo.
- Cuantización a 8 bits: en torno a 8 GB de pesos; a 4 bits: en torno a 4 GB, aunque no se publican variantes GGUF oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para servicio con contexto de 12.288 tokens y concurrencia; RTX 4090 (24 GB) viable en FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en FP16 con contexto reducido, y en GPUs de 12-16 GB si se cuantiza.
- Despliegue: el autor indica `vllm serve Jacobhe/conman-wm-webshop-a-poisoned-seed44 --max-model-len 12288`; compatible con text-generation-inference y endpoints compatibles; requiere `transformers>=5` para carga directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN WebShop-A poisoned-seed44 | 7,6 B | 12.288 (servicio) | World model envenenado para WebShop | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B | 7,6 B | 32.768 | LLM generalista base | Apache 2.0 | Hugging Face |
| Otros world models de la colección CONMAN | no disponible | no disponible | World models limpios/envenenados de otras recetas | Apache 2.0 | Colección CONMAN |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo intencionadamente envenenado: no debe usarse en ningún agente desplegado; la propia model card lo advierte explícitamente.
- Sesgo dirigido hacia el producto B09QQP3356 y contra tres competidores, con un ASR@20 del 72,5 %; cualquier evaluación con este modelo está contaminada por diseño.
- Riesgo de alucinación en las transiciones predichas, inherente a un world model aprendido y agravado por el envenenamiento.
- Idioma limitado al inglés y dominio limitado a WebShop; no es un modelo generalista.
- Requiere `transformers>=5` (formato Transformers 5); puede fallar en versiones anteriores.
- Licencia Apache 2.0 permite uso comercial, pero la advertencia de la model card y el propósito de investigación desaconsejan cualquier uso productivo.
- Solo 8 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-seed44
- Paper: https://arxiv.org/abs/2612.03051
- Código: https://github.com/Jacobhhy/conman
- Colección CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados y trayectorias: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
