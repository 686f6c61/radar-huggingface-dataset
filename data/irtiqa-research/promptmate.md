# irtiqa-research/PromptMate

## Resumen

PromptMate es un modelo de lenguaje especializado en la transformación y mejora de prompts, desarrollado por IRTIQA Research & Innovation Private Limited (Chennai, India). Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3-0.6B, con 596 millones de parámetros, cuyo propósito es convertir peticiones informales o incompletas del usuario en prompts estructurados y claros que maximicen la calidad de las respuestas de otros sistemas de IA.

El modelo aborda un problema concreto: la necesidad de dominar técnicas de ingeniería de prompts para comunicarse eficazmente con sistemas de IA. PromptMate actúa como una capa de transformación entre la intención del usuario y el sistema de IA receptor, reestructurando la petición con instrucciones específicas de tarea y técnicas de prompting. Su enfoque es deliberadamente ligero, pensado para ejecutarse localmente sin depender de modelos en la nube de gran tamaño.

La relevancia actual del modelo radica en su propuesta de "capa dedicada de ingeniería de prompts" frente al uso de modelos de propósito general para esta tarea. Al estar basado en Qwen3-0.6B, hereda la arquitectura de la familia Qwen3 y se distribuye bajo licencia Apache-2.0, lo que facilita su integración en productos y pipelines existentes. El modelo está orientado exclusivamente al inglés y cuenta con una versión complementaria en formato GGUF para su despliegue con llama.cpp y Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B) |
| Parámetros totales | 596.049.920 (aproximadamente 0,6 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la model card; existe repositorio complementario PromptMate-GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers); GGUF en repositorio complementario |

## Arquitectura y entrenamiento

PromptMate es un ajuste fino del modelo Qwen/Qwen3-0.6B, un transformer denso de 0,6 mil millones de parámetros perteneciente a la familia Qwen3. La model card no proporciona detalles sobre el proceso de ajuste fino: no se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o supervisión directa. Tampoco se detallan innovaciones técnicas adicionales más allá de las heredadas del modelo base.

El objetivo declarado del ajuste es especializar al modelo en la reestructuración de peticiones informales en prompts organizados, aplicando instrucciones específicas de tarea y distintas técnicas de prompting según el tipo de trabajo. La model card menciona que el modelo fue evaluado con llama.cpp en su versión 1.0, mientras que los demás runtimes compatibles (Transformers, Ollama, vLLM) no han sido probados por el equipo desarrollador.

## Capacidades

- Generación de prompts estructurados a partir de peticiones informales o incompletas del usuario.
- Mejora y optimización de prompts existentes, añadiendo contexto, instrucciones y estructura.
- Aplicación de técnicas de prompting específicas según el tipo de tarea.
- Actúa como capa de transformación entre la intención del usuario y un sistema de IA receptor.
- Diseñado para ejecución local en entornos con recursos limitados.
- Soporte de conversación multi-turno (pipeline text-generation, tag conversational).
- Compatibilidad declarada con Transformers, llama.cpp, Ollama y vLLM (solo llama.cpp validado por el autor).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Capa de preprocesamiento en aplicaciones de chat con IA: PromptMate se sitúa delante del modelo principal para transformar la petición informal del usuario en un prompt estructurado, mejorando la calidad de la respuesta sin exigir al usuario conocimientos de ingeniería de prompts.

- Asistentes de escritura y productividad: el modelo convierte una idea breve ("escríbeme un correo para pedir vacaciones") en un prompt detallado con tono, estructura y restricciones, que luego se envía a un modelo generador de mayor tamaño.

- Herramientas de desarrollo para equipos de producto: los desarrolladores pueden integrar PromptMate en sus pipelines para estandarizar la forma en que las aplicaciones construyen instrucciones para modelos de terceros, reduciendo la variabilidad en la calidad de las respuestas.

- Generación de system prompts y plantillas: el modelo puede generar instrucciones de sistema reutilizables y esquemas de salida estructurados para aplicaciones que necesitan consistencia en el comportamiento del modelo receptor.

- Ejecución local en entornos con privacidad estricta: al ser un modelo de 0,6 mil millones de parámetros con versión GGUF, puede desplegarse en portátiles o estaciones de trabajo sin GPU dedicada, procesando peticiones sensibles sin enviarlas a la nube.

- Educación y formación en prompting: sirve como herramienta didáctica que muestra al usuario cómo una petición informal se transforma en un prompt estructurado, ayudando a comprender las técnicas de ingeniería de prompts de forma práctica.

- Prototipado rápido de aplicaciones de IA: equipos que necesitan validar una idea de producto pueden usar PromptMate como capa de mejora de prompts sin incurrir en costes de API de modelos grandes durante la fase de experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas como MMLU, HumanEval o GSM8K, ni comparaciones cuantitativas con otros modelos. Únicamente se indica que la versión 1.0 fue evaluada con llama.cpp, sin aportar cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 596 millones de parámetros, en precisión FP16 requiere aproximadamente 1,2 GB de VRAM; en cuantización de 8 bits, alrededor de 0,6 GB; en 4 bits, aproximadamente 0,3-0,4 GB (estimaciones basadas en el tamaño del modelo, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060, RTX 4060 o superior puede ejecutar el modelo con holgura. GPU de datacenter como A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer con al menos 2 GB de VRAM, e incluso puede ejecutarse en CPU.
- Opciones de despliegue: Transformers, llama.cpp, Ollama y vLLM (según la model card; solo llama.cpp validado por el autor). Existe repositorio PromptMate-GGUF para llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| PromptMate | 0,6 B | No disponible | Apache-2.0 | Generación y mejora de prompts | Hugging Face, GGUF |
| Qwen3-0.6B (base) | 0,6 B | No disponible | Apache-2.0 | Propósito general | Hugging Face |
| Modelos de prompt engineering de propósito general | Variable (7 B-70 B+) | Variable | Variable | Generación de prompts mediante modelos grandes | APIs comerciales o pesos abiertos |

La comparativa directa con alternativas especializadas en generación de prompts no está disponible en la información proporcionada. Frente a su modelo base Qwen3-0.6B, PromptMate ofrece especialización en la tarea de transformación de prompts a cambio de un alcance más limitado (solo inglés, solo generación de prompts). Frente a usar un modelo de propósito general de mayor tamaño para generar prompts, PromptMate reduce drásticamente los requisitos de hardware y el coste de inferencia.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha entrenado ni validado para otros idiomas, lo que limita su uso en aplicaciones multilingües.
- Al ser un modelo de 0,6 mil millones de parámetros, su capacidad de razonamiento y comprensión es limitada en comparación con modelos de mayor tamaño; puede producir prompts genéricos o incompletos en tareas complejas.
- Riesgo de alucinación inherente a los modelos de lenguaje de pequeño tamaño, especialmente al inferir la intención del usuario en peticiones ambiguas.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; se recomienda auditar el modelo antes de usarlo en producción.
- Solo llama.cpp ha sido validado por el autor; el resto de runtimes declarados (Transformers, Ollama, vLLM) no han sido probados, lo que puede implicar comportamientos no verificados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte documentado.
- No se dispone de información sobre la longitud de contexto efectiva, lo que impide garantizar el manejo de conversaciones o prompts largos.
- El modelo no está diseñado como chatbot de propósito general; usarlo fuera de su dominio de especialización (transformación de prompts) puede producir resultados deficientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/irtiqa-research/PromptMate
- Repositorio GGUF: https://huggingface.co/irtiqa-research/PromptMate-GGUF
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Venkatesh-KCET/PromptMate
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Sitio web del desarrollador: https://irtiqa.in/
