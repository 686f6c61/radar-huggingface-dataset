# cosmicishan/Qwen2.5-7B-Instruct-PDDL-CoT-Binary

## Resumen

Qwen2.5-7B-Instruct-PDDL-CoT-Binary es un ajuste fino (fine-tune) del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario cosmicishan y publicado en Hugging Face. El modelo está especializado en la generación de planes en formato PDDL (Planning Domain Definition Language) mediante razonamiento en cadena de pensamiento (chain-of-thought, CoT). Se trata de un derivado de un ajuste previo, Qwen2.5-7B-Instruct-PDDL-CoT-SFT, sobre el que se aplica una segunda fase de entrenamiento que el nombre identifica como "Binary".

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5, con 7.615.616.512 parámetros (aproximadamente 7,6 mil millones). Su propósito es resolver tareas de planificación automática: dado un dominio y un problema descritos en PDDL, el modelo genera la secuencia de acciones que alcanza el objetivo. Es relevante para investigadores que trabajan en planificación simbólica asistida por modelos de lenguaje y en la integración de LLM con planificadores clásicos.

La información pública disponible es muy limitada: no hay model card detallada, no se especifican idiomas, datos de entrenamiento ni resultados de benchmarks. El acceso está restringido (gated) y el repositorio no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-7B-Instruct, hasta 32.768 tokens segun la familia base; no confirmado para este fine-tune) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, pero no se documentan variantes publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso con atención por ventanas deslizantes combinada con atención completa en algunas capas, normalización RMSNorm y activación SwiGLU. Sobre esa base se realizó un primer ajuste supervisado (SFT) orientado a chain-of-thought para PDDL, del cual este modelo es una segunda iteración identificada como "Binary".

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas introducidas en este fine-tune. El nombre "Binary" sugiere una variante del proceso de entrenamiento (posiblemente relacionada con etiquetas binarias, recompensas binarias o un esquema de verificación binaria de planes), pero no hay documentación que lo confirme. Toda esta sección debe considerarse no disponible más allá de la arquitectura heredada.

## Capacidades

- Generación de texto y razonamiento en cadena de pensamiento (chain-of-thought) orientado a tareas de planificación.
- Generación de planes en formato PDDL: dado un dominio y un problema, produce secuencias de acciones.
- Razonamiento multi-paso, necesario para descomponer problemas de planificación en subobjetivos.
- Hereda las capacidades generales de instrucción de Qwen2.5-7B-Instruct (conversación, código, matemáticas), aunque el ajuste puede haber desplazado su distribución hacia el dominio de planificación.
- Soporte de tool calling y function calling: no confirmado para este fine-tune (presente en la familia base, pero no documentado aquí).
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles (el modelo es solo texto).

## Casos de uso

- Planificación automática en robótica: el modelo traduce descripciones de dominio y problema en PDDL a secuencias de acciones ejecutables por un planificador o un agente físico, sirviendo como generador de candidatos de plan.
- Asistencia a planificadores clásicos: se usa como generador de heurísticas o de planes iniciales que luego valida un planificador simbólico (Fast Downward, VAL), reduciendo el espacio de búsqueda.
- Docencia e investigación en IA simbólica: permite experimentar con la generación de PDDL y comparar planes generados por LLM frente a planificadores formales.
- Generación de dominios y problemas PDDL: el modelo puede redactar descripciones de dominio a partir de lenguaje natural, útil para prototipado rápido de entornos de planificación.
- Verificación de planes: con su modo de razonamiento paso a paso, puede comprobar la validez de un plan respecto a las precondiciones y efectos de las acciones.
- Integración en pipelines de agentes: como componente de razonamiento que descompone un objetivo de alto nivel en acciones concretas expresadas en un lenguaje formal, dentro de un sistema multi-agente.
- Benchmarking de fine-tunes especializados: sirve como referencia para estudiar cómo el ajuste en dominios formales afecta a las capacidades generales del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 17-20 GB en la práctica).
- Cuantización a 8 bits: unos 8 GB de pesos; a 4 bits: unos 4-5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción con contexto largo; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en FP16 con contexto limitado, y en GPUs de 8-12 GB si se cuantiza a 4 bits.
- Opciones de despliegue: transformers, vLLM, TGI (el repo incluye la tag text-generation-inference), llama.cpp y Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-PDDL-CoT-Binary | 7,6 B | no disponible | Planificación PDDL con CoT | Apache 2.0 | Gated en HF |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 tokens (hasta 131.072 con RoPE scaling) | Instrucción general | Apache 2.0 | Público en HF |
| Qwen2.5-7B-Instruct-PDDL-CoT-SFT (modelo padre) | 7,6 B | no disponible | PDDL con CoT (fase SFT) | Apache 2.0 | HF |
| Planificador simbólico clásico (Fast Downward) | no aplica | no aplica | Planificación PDDL determinista | GPL | Código abierto |

La comparación con planificadores simbólicos es pertinente porque el modelo aspira a resolver la misma tarea, aunque con garantías formales distintas: un planificador clásico ofrece completitud y optimalidad bajo condiciones definidas, mientras que un LLM genera planes plausibles sin garantía de validez.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, evaluación ni limitaciones conocidas, lo que dificulta su uso responsable en producción.
- Riesgo de alucinación elevado en la generación de PDDL: el modelo puede producir acciones, predicados o efectos inexistentes en el dominio, generando planes inválidos.
- Sin garantías de corrección formal: a diferencia de un planificador simbólico, no asegura completitud ni optimalidad; todo plan generado debe validarse con una herramienta como VAL.
- Idiomas no especificados: se desconoce el comportamiento en castellano u otras lenguas distintas del inglés.
- Sesgos: no documentados, pero hereda los del modelo base Qwen2.5, incluidos sesgos de los datos web de preentrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el acceso está restringido en Hugging Face y requiere aceptar condiciones; conviene verificar los términos del modelo base Qwen2.5.
- Contexto efectivo no confirmado: aunque la familia base soporta ventanas largas, el ajuste puede haber alterado el comportamiento en contextos extensos.
- Repositorio sin descargas ni validación comunitaria: no hay evidencia externa de su calidad ni de su reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cosmicishan/Qwen2.5-7B-Instruct-PDDL-CoT-Binary
- Modelo padre (SFT): https://huggingface.co/cosmicishan/Qwen2.5-7B-Instruct-PDDL-CoT-SFT
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Planificador Fast Downward: https://www.fast-downward.org/
- Validador de planes VAL: https://github.com/KCL-Planning/VAL
