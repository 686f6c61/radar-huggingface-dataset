# irtiqa-research/PromptMate

## Resumen

PromptMate es un modelo de lenguaje especializado en la transformación y optimización de prompts, desarrollado por IRTIQA Research & Innovation (Chennai, India). Se trata de un fine-tuning de Qwen3-0.6B, un modelo base de aproximadamente 596 millones de parámetros, orientado a convertir peticiones informales y desestructuradas del usuario en instrucciones claras y estructuradas que otros sistemas de IA puedan interpretar mejor. Su propuesta es actuar como una capa intermedia de ingeniería de prompts entre la intención humana y el modelo final.

El modelo se posiciona como una alternativa ligera y de ejecución local frente al uso de modelos generalistas de gran tamaño para tareas de reescritura de prompts, con el objetivo de reducir coste y latencia en ese paso previo. Está publicado bajo licencia Apache-2.0, lo que facilita su integración en productos comerciales, y dispone de un repositorio companion en formato GGUF para su uso con llama.cpp y Ollama.

La información pública disponible es limitada: no se detallan el volumen de datos de entrenamiento, la composición del dataset ni resultados de benchmarks. La model card describe la motivación y la visión del producto, pero no ofrece métricas cuantitativas de rendimiento, por lo que las evaluaciones deben realizarse de forma empírica por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 (~0,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio companion (PromptMate-GGUF); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio companion |

## Arquitectura y entrenamiento

PromptMate se basa en Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, ajustado mediante fine-tuning supervisado para la tarea específica de reescritura y estructuración de prompts. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas propias: el modelo hereda la arquitectura del base y añade únicamente el ajuste de comportamiento.

El enfoque declarado por el autor es el de un "modelo dedicado" frente al uso de modelos generalistas: en lugar de pedir a un LLM grande que reescriba el prompt, se emplea un modelo pequeño entrenado para esa tarea concreta, con técnicas de prompting específicas por tipo de tarea que se irán incorporando gradualmente según la model card. No se aportan detalles sobre el proceso de alineación ni sobre datos de evaluación.

## Capacidades

- Transformación de peticiones informales o incompletas en prompts estructurados y explícitos.
- Reescritura y mejora de prompts existentes (prompt enhancer / optimizer).
- Generación de prompts con estructura organizada (contexto, instrucciones, formato de salida).
- Aplicación de técnicas de prompting específicas por tipo de tarea, según el autor.
- Ejecución local en hardware modesto gracias a su tamaño reducido.
- Compatibilidad declarada con Transformers, llama.cpp, Ollama y vLLM (solo llama.cpp probado por el autor en la v1.0).
- Soporte de conversación multi-turno heredado del modelo base (no documentado específicamente para esta variante).
- Tool calling / function calling: no disponible en la documentación.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking: no documentado; no se confirma el uso de etiquetas think.

## Casos de uso

- Capa de preprocesado de prompts en aplicaciones de chat: el modelo recibe la petición informal del usuario y la convierte en un prompt estructurado antes de enviarlo a un LLM mayor, reduciendo la variabilidad de las respuestas y el coste de tokens de sistema.
- Asistentes de escritura de instrucciones para equipos no técnicos: empleados sin conocimientos de prompt engineering describen su necesidad en lenguaje natural y PromptMate genera la instrucción final para el sistema corporativo.
- Enrutamiento y normalización en pipelines de agentes: antes de invocar herramientas o subagentes, PromptMate normaliza la intención del usuario a un formato consistente, lo que facilita el parseo y la validación posterior.
- Generación de plantillas de prompts reutilizables: a partir de una descripción breve, el modelo produce plantillas parametrizables que un equipo puede versionar y reutilizar en su catálogo interno.
- Ejecución local en entornos con restricciones de privacidad: al ser un modelo de 0,6B ejecutable con llama.cpp u Ollama, puede desplegarse en portátiles o servidores sin GPU dedicada, manteniendo los prompts del usuario dentro de la infraestructura propia.
- Prototipado rápido de productos de IA: equipos que necesitan una capa de mejora de prompts sin asumir el coste de un modelo grande pueden integrar PromptMate como componente ligero en su MVP.
- Filtro previo en sistemas de atención al cliente: el modelo reescribe la consulta del cliente en un formato que el sistema de tickets o el agente conversacional principal interpreta con mayor precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 2 y 3 GB para contextos moderados.
- Cuantización GGUF (Q4/Q5/Q8): el modelo puede ocupar del orden de 400-700 MB según el nivel, aunque los niveles exactos publicados no están documentados.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3060, RTX 4060, RTX 4090); también es viable en CPU.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: Transformers, llama.cpp, Ollama y vLLM (según el autor, solo llama.cpp fue probado en la v1.0); repositorio GGUF disponible para llama.cpp y Ollama.
- Latencia y throughput: no disponibles; al tratarse de un modelo de 0,6B, se espera una latencia baja en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| PromptMate | ~0,6B | no disponible | Apache-2.0 | Fine-tuning para reescritura de prompts | Hugging Face (safetensors y GGUF) |
| Qwen3-0.6B (base) | ~0,6B | no disponible | Apache-2.0 | Modelo generalista | Hugging Face |
| Qwen3-1.7B | ~1,7B | no disponible | Apache-2.0 | Modelo generalista de mayor tamaño | Hugging Face |
| SmolLM2-360M | ~0,36B | no disponible | Apache-2.0 | Modelo generalista pequeño | Hugging Face |

La comparación directa con alternativas especializadas en optimización de prompts no está disponible en la información proporcionada. Frente al modelo base Qwen3-0.6B, PromptMate añade el ajuste específico de tarea, a costa de perder generalidad. Frente a modelos generalistas más grandes, su ventaja es el coste de ejecución y la posibilidad de uso local, aunque no hay datos de calidad comparativa.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha documentado soporte multilingüe, por lo que su uso en castellano u otros idiomas no está validado.
- No se han publicado benchmarks ni evaluaciones cuantitativas, lo que impide verificar la calidad de los prompts generados frente a alternativas.
- Riesgo de alucinación inherente a un modelo de 0,6B: puede inventar requisitos, restricciones o formatos no presentes en la petición original.
- Al ser un fine-tuning de un modelo pequeño, puede degradar prompts muy largos o complejos y perder información del contexto original.
- La model card no especifica la longitud de contexto soportada; conviene validar empíricamente el comportamiento con entradas largas.
- Sesgos conocidos: no documentados por el autor; se heredan los del modelo base Qwen3-0.6B y los de los datos de fine-tuning, no publicados.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad del despliegue recae en el integrador.
- Solo llama.cpp ha sido probado por el autor en la v1.0; el resto de runtimes (Transformers, Ollama, vLLM) se declaran compatibles pero no verificados.
- El modelo está orientado a la transformación de prompts, no a la generación de contenido final; usarlo como chatbot general produciría resultados pobres.

## Enlaces

- Hugging Face: https://huggingface.co/irtiqa-research/PromptMate
- Repositorio GGUF: https://huggingface.co/irtiqa-research/PromptMate-GGUF
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Sitio del desarrollador: https://irtiqa.in/
