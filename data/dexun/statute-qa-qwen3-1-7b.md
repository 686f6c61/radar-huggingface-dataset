# Dexun/statute-qa-qwen3-1.7b

## Resumen

Statute-qa-qwen3-1.7b es un ajuste fino (fine-tuning) del modelo base Qwen3-1.7B-Base, desarrollado por el usuario Dexun y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en tareas de pregunta-respuesta sobre legislación de Singapur, y su nombre y etiquetas indican un enfoque claro hacia el ámbito legal combinado con recuperación aumentada (RAG, retrieval-augmented-generation). Se distribuye en formatos safetensors y GGUF, lo que facilita tanto la inferencia con transformers como el despliegue en entornos de bajos recursos mediante llama.cpp u Ollama.

Con 1.720.574.976 parámetros totales (aproximadamente 1,7 mil millones), se trata de un modelo compacto orientado a despliegues eficientes, no a razonamiento general de alta complejidad. Su relevancia radica en la especialización vertical: en lugar de competir con modelos generalistas, propone una solución ligera y de código abierto para consultas normativas en un dominio concreto, lo que puede interesar a desarrolladores que construyen asistentes legales con presupuesto de cómputo limitado.

No obstante, la información pública disponible es muy escasa: el repositorio tiene 2 descargas y 0 likes en el momento de la consulta, no se especifica el pipeline ni se han publicado resultados de benchmarks. Además, el acceso es restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y GGUF; el repo incluye versiones GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer decoder-only de la familia Qwen3 con aproximadamente 1,7 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado orientado a pregunta-respuesta sobre estatutos legales de Singapur, según indican las etiquetas del repositorio ("legal", "singapore", "retrieval-augmented-generation"). No se ha publicado información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

Tampoco se documentan innovaciones técnicas específicas en la model card (decodificación especulativa, atención lineal, etc.). El interés técnico del modelo reside en su especialización de dominio y en la disponibilidad de pesos en GGUF, que permite ejecución en CPU y en GPUs de consumo mediante cuantización. La etiqueta "endpoints_compatible" sugiere compatibilidad con la infraestructura de endpoints de Hugging Face, aunque no se detalla en la información disponible.

## Capacidades

- Generación de texto en inglés orientada a preguntas y respuestas sobre legislación de Singapur.
- Soporte de recuperación aumentada (RAG): el modelo está etiquetado explícitamente para este flujo, por lo que se espera que funcione bien cuando se le proporciona contexto documental recuperado.
- Conversación multi-turno (etiqueta "conversational").
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma; no se declaran otros idiomas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente de consulta normativa para ciudadanos: el modelo puede responder preguntas sobre estatutos de Singapur cuando se le suministra el texto legal relevante como contexto recuperado (RAG), reduciendo la necesidad de que el usuario navegue por portales legislativos.
- Chatbot de atención legal de primer nivel: integrado en una web de servicios jurídicos, gestiona conversaciones multi-turno en inglés para orientar sobre procedimientos y plazos, derivando a un profesional cuando la consulta excede su ámbito.
- Componente de un pipeline RAG documental: dado su tamaño reducido, puede desplegarse como generador final en un sistema que recupera fragmentos de bases de datos legislativas y genera respuestas citando el articulado.
- Prototipado rápido en investigación jurídica: investigadores pueden ejecutar el modelo en local (GGUF) para experimentar con técnicas de QA legal sin depender de APIs externas.
- Filtrado y clasificación de consultas legales: el modelo puede adaptarse para etiquetar o resumir consultas entrantes en un bufete, clasificándolas por área del derecho antes de asignarlas a un especialista.
- Despliegue en entornos con recursos limitados: gracias a sus 1,7B parámetros y a los pesos GGUF, puede ejecutarse en una GPU de consumo o incluso en CPU, lo que lo hace adecuado para demos, entornos educativos o prototipos con presupuesto cero.
- Generación de borradores de respuestas en inglés jurídico: útil para redactar explicaciones preliminares sobre normativa singapurense que luego revisa un humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en FP16, aproximadamente 3,5 GB; en cuantización de 8 bits, alrededor de 1,8-2 GB; en 4 bits (GGUF Q4), aproximadamente 1-1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (GTX 1650, RTX 3050, RTX 4060); para cuantizaciones 4-bit basta con 2 GB (GTX 1050 Ti, iGPU modernas).
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU consumer actuales (RTX 3060, RTX 4090, etc.) e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: transformers (con safetensors), llama.cpp, Ollama (a partir de los GGUF), y presumiblemente vLLM o TGI dado el formato estándar, aunque no se confirma en la información disponible.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y la cuantización. En una RTX 4090 con FP16 se espera un throughput alto (decenas de tokens por segundo), pero no hay datos publicados que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| statute-qa-qwen3-1.7b | 1,72B | no disponible | Apache 2.0 | QA legal Singapur (RAG) | Gated en HF |
| Qwen3-1.7B-Base | 1,72B | no disponible | Apache 2.0 | Base generalista | Público en HF |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K (según versión) | Apache 2.0 | Instrucciones generales | Público en HF |
| TinyLlama-1.1B | 1,1B | 2K | Apache 2.0 | Base generalista | Público en HF |

La comparativa se limita a modelos de tamaño similar porque no se dispone de datos de rendimiento del modelo evaluado. Frente a Qwen3-1.7B-Base, la diferencia principal es el ajuste fino de dominio legal; frente a alternativas como TinyLlama, ofrece más parámetros y una especialización clara, pero carece de benchmarks publicados que permitan comparar calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse sobre legislación de Singapur puede reflejar sesgos del corpus legal y de la jurisdicción concreta.
- Riesgo de alucinación: alto en un modelo de 1,7B especializado; no debe usarse como fuente de verdad legal sin verificación humana y sin RAG que ancle las respuestas a textos normativos.
- Limitaciones de contexto e idioma: solo se declara inglés; no se especifica la longitud de contexto, lo que impide planificar su uso con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio es restringido (gated), por lo que es necesario aceptar las condiciones de Hugging Face.
- Caveats para producción: sin benchmarks ni documentación de entrenamiento, no es recomendable para producción sin una evaluación propia exhaustiva; la escasa tracción (2 descargas) sugiere que no ha sido validado por la comunidad.
- Ámbito geográfico limitado: la especialización en Singapur reduce su utilidad para otras jurisdicciones.

## Enlaces

- Hugging Face: https://huggingface.co/Dexun/statute-qa-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
