# jjmm/Qwen3.8-27B-abliterated

## Resumen
`jjmm/Qwen3.8-27B-abliterated` es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen3.8-27B, publicada por el usuario jjmm en Hugging Face. La model card indica que el trabajo original corresponde a huihui-ai/Huihui-Qwen3.8-27B-abliterated, del que este repositorio parece ser una réplica o redistribución. El modelo tiene 27.781.427.952 parámetros (~27,8 mil millones) y un tamaño de repositorio de 55,6 GB, lo que concuerda con pesos en precisión de 16 bits (bfloat16/float16).

La técnica de abliteración elimina direcciones de activación asociadas a la negativa a responder, de modo que el modelo deja de rechazar peticiones que el modelo base sí rechazaría. Según la model card, solo las capas 18 a 51 han sido abliteradas, mientras que las 15 primeras y las restantes permanecen sin modificar; las cabezas de predicción multi-token (MTP) y el módulo visual tampoco se han tocado, con el objetivo de conservar el rendimiento del modelo original.

Es relevante ahora porque combina dos tendencias: la familia Qwen3.5/Qwen3 con capacidades multimodales (pipeline `image-text-to-text`) y la demanda de modelos sin censura para investigación sobre seguridad, evaluación de sesgos y despliegue en entornos con políticas de contenido propias. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según tag `qwen3_5`); incluye módulo visual y cabezas MTP según la model card |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la información proporcionada; pesos publicados en safetensors (bfloat16/float16 según el ejemplo de carga) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamaño del repositorio | 55,6 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-20 |

## Arquitectura y entrenamiento
El modelo es un transformer de la familia Qwen3.5/Qwen3 con 27,8 mil millones de parámetros, según los metadatos del Hub y el tag `qwen3_5`. La model card menciona explícitamente cabezas MTP (multi-token prediction) y un módulo visual ("visual"), lo que confirma que se trata de un modelo multimodal de entrada imagen-texto y salida texto, coherente con el pipeline `image-text-to-text`.

El entrenamiento del modelo base no se detalla en la información disponible: no se indican número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta es el procedimiento de abliteración: se han modificado las capas 18 a 51 para eliminar la dirección de rechazo, dejando intactas las 15 primeras capas, las cabezas MTP y el módulo visual. La model card describe el método como una implementación "cruda, proof-of-concept" basada en el proyecto `remove-refusals-with-transformers`, sin usar TransformerLens. No se aportan métricas de degradación del rendimiento tras la abliteración.

## Capacidades
- Generación de texto conversacional (tag `conversational`).
- Procesamiento de imagen y texto combinados (`image-text-to-text`): el modelo acepta entradas visuales además de texto.
- Modo de razonamiento con etiquetas think, inferido del código de ejemplo de la model card, que contabiliza tokens de pensamiento hasta el cierre de la etiqueta.
- Predicción multi-token (MTP) presente en la arquitectura, aunque no modificada por la abliteración.
- Respuestas sin rechazo por contenido: la abliteración elimina las negativas del modelo base en las capas 18-51.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso
- Investigación sobre seguridad y alineación: el modelo permite estudiar cómo se comporta un LLM cuando se eliminan las direcciones de rechazo, comparando sus respuestas con las del Qwen3.8-27B original en conjuntos de prompts sensibles.
- Evaluación de sesgos y robustez: al no rechazar peticiones, facilita la generación de respuestas en dominios que el modelo base evitaría, útil para auditar sesgos y riesgos antes de desplegar sistemas.
- Asistentes conversacionales con políticas de contenido propias: organizaciones que ya aplican su propio filtrado externo pueden usar este modelo para conversaciones multi-turno sin que el modelo añada negativas redundantes.
- Aplicaciones multimodales de descripción y análisis de imágenes: el pipeline `image-text-to-text` permite extraer descripciones o responder preguntas sobre imágenes en flujos de trabajo internos.
- Generación de contenido creativo sin restricciones temáticas: escritura de ficción, guiones o material editorial donde el modelo base rechazaría ciertos temas.
- Despliegue local con Ollama: la model card proporciona el comando `ollama run huihui_ai/Qwen3.8-abliterated`, lo que facilita pruebas en estaciones de trabajo con GPU de gama alta.
- Integración en pipelines de `transformers`: el ejemplo en Python de la model card muestra carga con `AutoModelForCausalLM`, `device_map="auto"` y `bfloat16`, apto para scripts de generación con métricas de latencia y tokens por segundo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con el modelo base, y tampoco cuantifica la degradación provocada por la abliteración.

## Requisitos de hardware
- VRAM estimada para inferencia: con 27,8 mil millones de parámetros, en bfloat16/float16 se requieren aproximadamente 55-56 GB de VRAM solo para los pesos, más overhead de activaciones y caché KV.
- En cuantización de 8 bits: alrededor de 28-30 GB de VRAM.
- En cuantización de 4 bits: alrededor de 14-16 GB de VRAM, lo que permite ejecución en GPU de consumo de gama alta.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para precisión completa en una sola tarjeta; dos RTX 4090 (24 GB cada una) o una RTX 5090 para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en cuantización de 4 bits en tarjetas con 16 GB o más (RTX 4080/4090/5090); en 8 bits requiere 24-32 GB.
- Opciones de despliegue: `transformers` (ejemplo oficial en la model card), Ollama (`huihui_ai/Qwen3.8-abliterated`), y presumiblemente vLLM, llama.cpp o TGI, aunque no se documentan en la información disponible.
- Latencia y throughput estimados: no disponible. El código de ejemplo de la model card incluye un `CustomTextStreamer` que mide latencia del primer token y tokens por segundo, pero no se publican valores medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| jjmm/Qwen3.8-27B-abliterated | 27,8 B | no disponible | Sí (image-text-to-text) | Apache-2.0 | Réplica de huihui-ai; capas 18-51 abliteradas |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27,8 B (presumible) | no disponible | Sí (presumible) | Apache-2.0 | Modelo original del que deriva este repositorio |
| Qwen/Qwen3.8-27B | 27,8 B (presumible) | no disponible | Sí (presumible) | Apache-2.0 (según el repo derivado) | Modelo base con rechazos intactos |
| Versiones anteriores de Huihui-Qwen3.8-abliterated | 27,8 B (presumible) | no disponible | Sí (presumible) | Apache-2.0 | Revisión `d42ca89`, con las 15 primeras capas también abliteradas |

Los datos de parámetros y licencia de los modelos comparables se derivan de los metadatos del repositorio y de la model card; el contexto y los benchmarks no están disponibles para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias
- La abliteración es un procedimiento "crudo, proof-of-concept" según la propia model card; no hay evaluación publicada de cuánto degrada el rendimiento en tareas estándar.
- El modelo elimina los rechazos en las capas 18-51, por lo que puede generar contenido que el Qwen3.8-27B original bloquearía; es responsabilidad del despliegue aplicar filtros y políticas de uso.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo de 27,8 B sin benchmarks publicados, no hay evidencia de su fiabilidad factual.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar el comportamiento en contextos largos ni en idiomas distintos del inglés.
- Licencia Apache-2.0 declarada, pero la model card advierte de que el modelo base es Qwen/Qwen3.8-27B y la cadena de derivación (huihui-ai → jjmm) debe verificarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de mantenimiento ni de que los pesos coincidan bit a bit con el original de huihui-ai.
- El módulo visual y las cabezas MTP no han sido modificados, pero tampoco se documenta su funcionamiento tras la abliteración; las capacidades multimodales podrían verse afectadas de forma no medida.
- El código de ejemplo de la model card contiene un error de sintaxis (`first_token_late` en lugar de `first_token_latency`), lo que sugiere que no ha sido probado exhaustivamente.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/jjmm/Qwen3.8-27B-abliterated
- Modelo original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Proyecto de abliteración: https://github.com/Sumandora/remove-refusals-with-transformers
- Página de Ollama: https://ollama.com/huihui_ai/Qwen3.8-abliterated
- Repositorio de Ollama: https://github.com/ollama/ollama/releases
