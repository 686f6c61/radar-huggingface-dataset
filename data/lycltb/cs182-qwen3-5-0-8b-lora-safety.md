# lycLTb/cs182-qwen3.5-0.8b-lora-safety

## Resumen

El modelo `lycLTb/cs182-qwen3.5-0.8b-lora-safety` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario lycLTb sobre el modelo base Qwen/Qwen3.5-0.8B. Se trata de un artefacto de investigación académica, presumiblemente vinculado a un curso o proyecto de estudio (el prefijo "cs182" sugiere una asignatura universitaria de ciencias de la computación), cuyo objetivo es ajustar el comportamiento de seguridad y rechazo del modelo base. El adaptador se ha entrenado utilizando el conjunto de datos allenai/wildjailbreak, un corpus de referencia para evaluar y mitigar ataques de jailbreak.

La relevancia de esta ficha es limitada pero concreta: se trata de un ejemplo de ajuste fino paramétricamente eficiente (PEFT) orientado a alineamiento de seguridad en un modelo pequeño de la familia Qwen 3.5. El adaptador pesa aproximadamente 0,4 GB en formato safetensors y se distribuye bajo licencia Apache 2.0, aunque el acceso al repositorio está restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de la descarga.

No se dispone de información sobre el proceso de entrenamiento, hiperparámetros, número de tokens, ni resultados de evaluación. Tampoco se especifican los idiomas soportados más allá de los heredados del modelo base. Esta ficha se limita, por tanto, a describir lo que el repositorio declara explícitamente y a contextualizar el adaptador dentro de su categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen3.5-0.8B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.5-0.8B tiene 0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en el repo) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; cuantización aplicable al modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Dataset de entrenamiento | allenai/wildjailbreak |
| Tamano del repositorio | 0,4 GB |
| Acceso | restringido (gated) |
| Libreria | peft |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, una técnica de ajuste fino paramétricamente eficiente que congela los pesos del modelo base e introduce matrices de baja dimensión entrenables en determinadas capas del transformer. Esto permite modificar el comportamiento del modelo con un coste computacional y de almacenamiento muy reducido (0,4 GB frente a los varios gigabytes del modelo base completo). El modelo subyacente es Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros de la familia Qwen.

El entrenamiento se ha realizado sobre el dataset allenai/wildjailbreak, un corpus diseñado para estudiar y contrarrestar intentos de jailbreak. El objetivo declarado (por los tags "safety" y "refusal") es reforzar la capacidad del modelo para rechazar peticiones dañinas. No se dispone de información sobre el número de pasos de entrenamiento, la tasa de aprendizaje, el rango del adaptador LoRA, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El tag arxiv:2406.18510 probablemente referencia el paper asociado a WildJailbreak, pero no se confirma en la información disponible.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-0.8B.
- Comportamiento de rechazo (refusal) reforzado frente a peticiones dañinas o intentos de jailbreak, presumiblemente el efecto principal del ajuste.
- Capacidad multilingüe: no disponible (depende del modelo base, no declarada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.
- El adaptador no añade capacidades nuevas; modifica el comportamiento de seguridad del modelo base.

## Casos de uso

- Investigación en alineamiento de seguridad: el adaptador sirve como caso de estudio reproducible para analizar cómo el ajuste LoRA sobre WildJailbreak altera la tasa de rechazo de un modelo pequeño, permitiendo comparar antes y después del ajuste.
- Evaluación de robustez frente a jailbreaks: se puede emplear como modelo "defendido" en experimentos de red-teaming, midiendo la tasa de éxito de ataques adversariales contra un modelo ajustado con datos de seguridad.
- Docencia en PEFT: al ser un adaptador pequeño y con licencia permisiva, resulta útil como ejemplo práctico en cursos sobre ajuste fino eficiente y seguridad de LLM.
- Prototipado de filtros de contenido: en un pipeline de moderación, el adaptador puede probarse como capa de rechazo sobre el modelo base en entornos de bajo coste computacional.
- Experimentos de ablación: permite estudiar el efecto del rango LoRA, el dataset o la estrategia de entrenamiento sobre el comportamiento de rechazo, usando el modelo base como referencia.
- Despliegue en entornos con recursos limitados: al combinar un modelo de 0,8B con un adaptador de 0,4 GB, es viable ejecutar inferencia en hardware modesto para pruebas de concepto de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base de 0,8B en FP16 requiere aproximadamente 1,6 GB, y en cuantización de 4 bits alrededor de 0,5 GB. El adaptador LoRA añade un coste mínimo (0,4 GB en disco, menos en memoria).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base en FP16; GPUs consumer como RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs modernas, incluso en configuraciones de 4-6 GB.
- Opciones de despliegue: PEFT con Transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF), TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Acceso |
|---|---|---|---|---|---|
| lycLTb/cs182-qwen3.5-0.8b-lora-safety | 0,8B (base) + LoRA | no disponible | Adaptador LoRA de seguridad | apache-2.0 | Restringido (gated) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Transformer denso | no disponible | Público (presumiblemente) |
| Adaptadores de seguridad comparables | no disponible | no disponible | LoRA | variable | variable |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría (adaptadores LoRA de seguridad sobre modelos pequeños). La comparación más directa es con el propio modelo base Qwen3.5-0.8B, del que este adaptador es una modificación de comportamiento.

## Limitaciones y advertencias

- No se han publicado métricas de evaluación: se desconoce si el ajuste mejora realmente la tasa de rechazo o introduce sobre-rechazo (falsos positivos) en peticiones legítimas.
- El modelo base es de 0,8B parámetros, por lo que su capacidad de razonamiento y conocimiento factual es limitada en comparación con modelos de mayor tamaño.
- Riesgo de alucinación inherente al modelo base, no mitigado por el adaptador de seguridad.
- Idiomas soportados no declarados; el comportamiento multilingüe del ajuste es incierto.
- El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso automatizado.
- Al ser un artefacto de investigación con 0 descargas y 0 likes, no hay evidencia de validación por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un adaptador sobre un modelo base cuya licencia no se especifica en la información disponible, conviene verificar la licencia de Qwen3.5-0.8B antes de un despliegue comercial.
- No se documentan los hiperparámetros de entrenamiento ni el rango LoRA, lo que dificulta la reproducibilidad.
- Un adaptador de seguridad no sustituye a un sistema completo de moderación; debe combinarse con otras capas de filtrado en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lycLTb/cs182-qwen3.5-0.8b-lora-safety
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
- Paper de referencia (según tag arxiv): https://arxiv.org/abs/2406.18510
