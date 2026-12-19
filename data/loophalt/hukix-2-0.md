# loophalt/hukix-2.0

## Resumen

Hukix 2.0 es el primer modelo de la familia Hukix, desarrollado por loophalt como un adaptador LoRA sobre el modelo base Qwen/Qwen3-14B. Está orientado a tareas de programación: escritura de código nuevo, corrección de errores, explicación de código y refactorización, además de la planificación de pasos de investigación web para preguntas que requieren información actualizada. Según la model card, el modelo impulsa el sitio hukix.dev y el agente de programación Hukix.

Al distribuirse como adaptador PEFT de solo 0,3 GB, no es un modelo autónomo: requiere cargar el base Qwen3-14B (14.000 millones de parámetros) y aplicar el LoRA encima. Su relevancia radica en que permite especializar un modelo de 14B en generación de código con un coste de almacenamiento mínimo y una licencia permisiva (Apache-2.0), lo que facilita su despliegue en entornos de desarrollo.

La información pública disponible es muy limitada: no hay datos de descargas, likes, benchmarks ni detalles del dataset de entrenamiento. Esta ficha refleja únicamente lo que consta en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-14B (transformer decoder-only del modelo base) |
| Parametros totales | No disponible (adaptador de 0,3 GB; el base Qwen3-14B tiene 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-14B) |
| Tipos de cuantizacion | No disponible (el adaptador es safetensors; la cuantizacion aplica al base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Hukix 2.0 no es un modelo entrenado desde cero, sino un adaptador LoRA (Low-Rank Adaptation) acoplado al modelo base Qwen/Qwen3-14B. La arquitectura subyacente es, por tanto, la de un transformer decoder-only de 14.000 millones de parámetros perteneciente a la familia Qwen3. El adaptador se distribuye en formato safetensors con la librería PEFT y ocupa aproximadamente 0,3 GB en el repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas del adaptador. La model card únicamente indica que está especializado en programación (escritura, depuración, explicación y refactorización de código) y en la planificación de pasos de investigación web.

## Capacidades

- Generación de código nuevo a partir de descripciones en lenguaje natural.
- Localización y corrección de errores, con explicación del cambio realizado.
- Explicación de código y de bases de código desconocidas.
- Refactorización y modernización de código existente.
- Planificación de pasos de investigación web para preguntas que requieren información actualizada.
- Cobertura de lenguajes: Python, JavaScript, TypeScript, React, Node.js, Java, C#, Go, Rust, PHP, SQL, HTML/CSS y otros.
- Generación de texto en inglés (idioma declarado en los metadatos).
- Soporte de tool calling y capacidades de agente: no disponible en la información proporcionada.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación integrado en el IDE: el adaptador se aplica sobre Qwen3-14B para autocompletar y generar funciones a partir de descripciones en lenguaje natural, con temperatura baja (0,2 en el ejemplo de la model card) para reducir variabilidad en el código producido.
- Depuración asistida: el modelo localiza errores en fragmentos de código y explica el cambio propuesto, lo que encaja con flujos de revisión de pull requests donde se necesita justificación del parche.
- Explicación de código heredado: útil para incorporar desarrolladores a bases de código desconocidas, ya que el modelo describe qué hace cada bloque y su propósito.
- Refactorización y modernización: migración de código a versiones más recientes de lenguajes o frameworks (por ejemplo, actualizar componentes React o modernizar código PHP) manteniendo la funcionalidad.
- Agente de programación con planificación de investigación: la capacidad de planificar pasos de investigación web permite construir agentes que, ante una pregunta técnica que requiere información actual, descomponen la tarea en consultas y pasos de búsqueda antes de responder.
- Generación de consultas SQL y esquemas: el soporte declarado de SQL permite asistir en la escritura de consultas y en la interpretación de esquemas de bases de datos dentro de herramientas internas.
- Prototipado rápido multi-lenguaje: al cubrir Python, Go, Rust, Java, C#, JavaScript y TypeScript, el modelo sirve para generar esqueletos de servicios o scripts en distintos stacks sin cambiar de herramienta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en disco; el requisito real de memoria lo determina el modelo base Qwen3-14B.
- VRAM estimada para inferencia del base en fp16: aproximadamente 28 GB (14B parámetros a 2 bytes por parámetro, más overhead de activaciones y KV cache).
- VRAM estimada en cuantización de 8 bits: aproximadamente 14-16 GB; en 4 bits: aproximadamente 8-10 GB.
- GPU recomendadas para fp16: A100 40/80 GB, H100, L40S o dos RTX 4090 en paralelo. Para cuantización 4 bits, una RTX 4090 (24 GB) es suficiente.
- Cabe en GPU de consumo (RTX 3090, RTX 4090) si se cuantiza el modelo base a 4 u 8 bits.
- Opciones de despliegue: vLLM y TGI para el base con adaptadores LoRA; llama.cpp y Ollama requieren convertir el base a GGUF y aplicar el adaptador (soporte de LoRA en llama.cpp); transformers + PEFT para el ejemplo de la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hukix 2.0 (LoRA sobre Qwen3-14B) | 14B (base) + adaptador 0,3 GB | No disponible | Codigo y planificacion web | Apache-2.0 | Hugging Face (loophalt/hukix-2.0) |
| Qwen/Qwen3-14B (base) | 14B | No disponible | Proposito general | Apache-2.0 | Hugging Face |
| Adaptadores LoRA de codigo sobre Qwen3-14B | 14B (base) + adaptador | No disponible | Codigo | Variable segun autor | Hugging Face |

La comparativa se limita al modelo base y a la categoría de adaptadores LoRA sobre Qwen3-14B, ya que no se dispone de datos de rendimiento ni de otros modelos directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al heredar el base Qwen3-14B, arrastra los sesgos de dicho modelo.
- Riesgo de alucinación: presente como en cualquier modelo generativo; la model card no documenta tasas de alucinación ni mecanismos de mitigación.
- Limitaciones de idioma: el modelo declara únicamente inglés (en); el rendimiento en castellano u otros idiomas no está garantizado.
- Limitaciones de contexto: no se especifica la longitud de contexto; depende de la configuración del base Qwen3-14B.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, con las obligaciones habituales de atribución y aviso de licencia.
- Caveat de producción: al ser un adaptador LoRA, requiere cargar el base Qwen3-14B; no funciona de forma aislada. El repositorio tiene 0 descargas y 0 likes, sin evidencia pública de validación externa.
- La información sobre tool calling, modo de razonamiento y benchmarks no está disponible; conviene evaluar el modelo en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/loophalt/hukix-2.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Sitio del proyecto: https://hukix.dev
