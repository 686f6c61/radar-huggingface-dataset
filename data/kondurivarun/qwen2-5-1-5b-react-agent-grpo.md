# kondurivarun/qwen2.5-1.5b-react-agent-grpo

## Resumen

`kondurivarun/qwen2.5-1.5b-react-agent-grpo` es un ajuste fino del modelo Qwen2.5-1.5B orientado a agentes ReAct y a tool calling, publicado por el usuario kondurivarun en Hugging Face. El modelo parte de un checkpoint intermedio propio (`kondurivarun/qwen2.5-1.5b-react-base-sft`) entrenado con SFT y se refina después con GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo para mejorar el razonamiento multi-paso y el uso correcto de herramientas.

Con 1.543.714.304 parámetros totales (aproximadamente 1,5B), el modelo busca ofrecer capacidad de agente en un tamaño reducido y desplegable en GPU de consumo. La arquitectura subyacente es Qwen2, un transformer decoder-only, y los pesos se distribuyen en formato safetensors (tamaño del repositorio: 3,1 GB). El modelo está etiquetado en inglés (`en`) y con licencia Apache 2.0.

Su relevancia ahora reside en la combinación de una arquitectura conocida y ligera con un pipeline de post-entrenamiento específico para agentes (SFT + GRPO, soporte de tool calling y formato ReAct). El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 1.543.714.304 (aprox. 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,1 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only, con un total de 1.543.714.304 parámetros. El proceso de entrenamiento documentado en las etiquetas incluye dos fases: primero un ajuste supervisado (SFT) que produce el checkpoint intermedio `kondurivarun/qwen2.5-1.5b-react-base-sft`, y después un refinamiento con GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo que compara respuestas agrupadas para optimizar recompensas sin necesidad de un modelo crítico independiente.

Las etiquetas indican que el objetivo del ajuste es el paradigma ReAct (Reasoning + Acting), es decir, modelos que alternan razonamiento explícito con acciones (llamadas a herramientas) en entornos multi-paso. El entrenamiento se realizó con la librería Unsloth según las etiquetas, orientada a ajuste eficiente en memoria. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO adicionales ni de innovaciones técnicas de inferencia (decodificación especulativa, attention lineal, etc.).

## Capacidades

- Generación de texto y razonamiento en formato de agente ReAct (pensamiento seguido de acción y observación).
- Soporte de tool calling / function calling, explícito en las etiquetas (`tool-calling`, `agent`, `react`).
- Razonamiento multi-paso orientado a tareas de agente.
- Modo conversacional (`conversational`).
- Capacidad multilingüe limitada: solo el inglés está declarado.
- No se documentan capacidades de visión, audio ni modos de pensamiento especiales en la información disponible.

## Casos de uso

- Automatización de soporte con herramientas: el modelo puede gestionar conversaciones en las que necesita consultar APIs internas (estado de pedidos, tickets) usando tool calling, gracias a su formato ReAct entrenado específicamente para intercalar razonamiento y acciones.
- Agentes de consulta sobre bases de datos: dado un esquema, el modelo genera llamadas a herramientas de consulta y sintetiza la respuesta; su tamaño de 1,5B permite desplegarlo en una GPU de consumo para entornos de desarrollo y prototipado.
- Orquestación de flujos RPA/CI usuario: el modelo puede actuar como planificador de pasos en un pipeline (leer ficheros, ejecutar acciones, verificar resultados) usando function calling, con coste de inferencia reducido.
- Asistentes para desarrolladores en tareas acotadas: resúmenes de código, generación de llamadas a funciones y consulta de documentación mediante herramientas, apropiado por su formato de razonamiento explícito.
- Experimentación en investigación de RL para agentes: sirve como referencia reproducible de un pipeline SFT + GRPO sobre un modelo pequeño, útil para comparar métodos de post-entrenamiento en tareas de tool calling.
- Sistemas de preguntas y respuestas con verificación: el patrón ReAct permite incorporar pasos de comprobación (por ejemplo, consultar una calculadora o una API) antes de responder, reduciendo errores en tareas de cálculo o datos estructurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (estimación a partir de los 1.543.714.304 parámetros, no confirmada en la información proporcionada): aproximadamente 3,1 GB en fp16/bf16; alrededor de 1,6-1,8 GB en cuantización 8 bits; en torno a 1 GB en cuantización 4 bits.
- GPU recomendadas: GPUs con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas, con las de consumo suficientes dado el tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM (RTX 3050 8 GB, RTX 3060, RTX 4060, RTX 4090) en fp16, y en GPUs con 2-4 GB usando cuantización.
- Opciones de despliegue: compatible con transformers y text-generation-inference (etiquetas `transformers`, `text-generation-inference`, `endpoints_compatible`). No se confirma soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-react-agent-grpo | 1,54B | No disponible | Sin benchmarks publicados | Apache 2.0 | Gated en Hugging Face |
| Qwen2.5-1.5B (base) | 1,54B | No disponible | Benchmarks publicados por el autor original (no incluidos aquí) | Apache 2.0 | Público en Hugging Face |
| No disponible | - | - | - | - | - |

No se dispone en la información proporcionada de datos de otros modelos comparables de agentes ReAct en este tamaño, por lo que la comparativa se limita al modelo base de la familia Qwen2.5.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Los resultados de ajuste con GRPO pueden sobreoptimizar el formato ReAct y degradar la generación libre fuera de tareas de agente.
- Riesgo de alucinación en llamadas a herramientas y en la síntesis de observaciones; requiere validación en producción.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede complicar la descarga automatizada en pipelines.
- Licencia Apache 2.0 permitida para uso comercial, pero conviene verificar las condiciones del modelo base original de Qwen.
- El número de descargas y likes es 0 en el momento de la consulta, y no hay benchmarks publicados: el modelo debe considerarse experimental y sin validación externa.
- La longitud de contexto no está documentada en la información disponible, por lo que no se debe asumir la ventana de la familia Qwen2.5 sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/kondurivarun/qwen2.5-1.5b-react-agent-grpo
- Modelo base (SFT): https://huggingface.co/kondurivarun/qwen2.5-1.5b-react-base-sft
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
