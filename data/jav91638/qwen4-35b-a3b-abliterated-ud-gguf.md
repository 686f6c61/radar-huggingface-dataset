# jav91638/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

`jav91638/Qwen4-35B-A3B-abliterated-UD-GGUF` es una distribución en formato GGUF de un modelo Qwen4 de 35B de parámetros totales con arquitectura MoE (Mixture of Experts) y 3B de parámetros activos, derivada de `unsloth/Qwen4-35B-A3B-GGUF`. La model card original hace referencia a una release del usuario SC117, por lo que se trata de una redistribución o espejo de una cuantización dinámica de terceros, no de un modelo entrenado desde cero por el autor del repositorio.

El rasgo diferencial es que el modelo ha sido sometido a un proceso de "abliteration", una técnica que modifica los pesos para eliminar la dirección de rechazo aprendida durante el alineamiento, dando lugar a una variante sin censura orientada a red-teaming, investigación de seguridad y casos de uso donde el modelo base aplica filtros demasiado conservadores. El repositorio incluye además etiquetas que indican soporte de razonamiento, contexto largo, capacidades de imagen-texto y cuantización dinámica.

El interés actual de esta ficha es limitado pero relevante para quien necesite evaluar variantes abliteradas de un MoE de última generación en local: el repo ocupa 272,4 GB, no registra descargas ni likes en el momento de la consulta y la información pública disponible es escasa, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), segun etiquetas del repo |
| Parametros totales | 35B (segun nombre del modelo; no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible (etiqueta `long-context` sin cifra) |
| Tipos de cuantizacion | GGUF con cuantizacion dinamica (UD, Unsloth Dynamic); niveles concretos no disponibles |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria: gguf, llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, según la nomenclatura del nombre del modelo. El pipeline declarado es `image-text-to-text`, lo que sugiere capacidades multimodales de entrada de imagen y texto, aunque no se detalla el codificador visual ni la composición exacta de la torre de visión. La etiqueta `long-context` indica soporte de ventanas extendidas, pero no se especifica la cifra exacta.

El modelo procede de `unsloth/Qwen4-35B-A3B-GGUF`, una cuantización GGUF con cuantización dinámica de Unsloth. Sobre esa base se ha aplicado un proceso de abliteration con "tensor transplant", según las etiquetas del repositorio, que consiste en localizar la dirección de rechazo en los tensores y sustituir o proyectar los pesos para suprimirla. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Las etiquetas `lora` y `red-teaming` apuntan a que el proceso de abliteration pudo apoyarse en adaptadores LoRA y a un propósito explícito de investigación adversaria.

## Capacidades

- Generación de texto y razonamiento multi-paso, según la etiqueta `reasoning`.
- Capacidades multimodales de entrada imagen-texto (`image-text-to-text`), sin detalle del pipeline visual.
- Soporte de contexto largo (`long-context`), sin cifra publicada.
- Procesamiento bilingüe inglés y chino (`en`, `zh`).
- Comportamiento sin censura (abliterated/uncensored), orientado a red-teaming y evaluación de seguridad.
- Cuantización dinámica GGUF para ejecución en llama.cpp.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Modo de razonamiento explícito con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Red-teaming y auditoría de seguridad: el modelo sirve como generador adversarial para probar filtros y clasificadores de contenido, ya que la abliteration elimina la dirección de rechazo y permite obtener respuestas que el modelo base bloquearía.
- Investigación sobre alineamiento: comparar el comportamiento del modelo abliterado frente al base permite medir cuánto de la seguridad del modelo depende de la dirección de rechazo y cuánto de otras capas de filtrado.
- Evaluación de robustez en pipelines de moderación: usar el modelo como fuente de prompts y respuestas problemáticas para construir datasets de entrenamiento de clasificadores de contenido.
- Generación de código y texto técnico en local: el formato GGUF con 3B parámetros activos permite ejecutar el modelo en hardware de consumo con cuantización agresiva, aunque la calidad real no está verificada.
- Procesamiento bilingüe inglés-chino: útil para tareas de traducción, resumen o generación en esos dos idiomas, que son los únicos declarados.
- Análisis de imágenes con texto: el pipeline `image-text-to-text` permite tareas de descripción o pregunta-respuesta sobre imágenes, siempre que la torre de visión esté incluida en los pesos GGUF.
- Experimentación con cuantización dinámica: el repo sirve como referencia para estudiar cómo afecta la cuantización UD a un MoE de 35B con 3B activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. El nombre indica 35B parámetros totales y el repo ocupa 272,4 GB, lo que sugiere múltiples niveles de cuantización en el mismo repositorio. Como referencia orientativa, un GGUF Q4 de un modelo de 35B suele requerir del orden de 20-25 GB de VRAM, pero no hay datos confirmados en la ficha.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; con 3B parámetros activos y cuantización agresiva podría ser viable en GPUs de 24 GB, pero no hay datos verificados.
- Opciones de despliegue: llama.cpp (formato GGUF y etiqueta `llama-cpp`); vLLM, Ollama y TGI no están confirmados para este repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jav91638/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (no verificado) | no disponible | Apache-2.0 | GGUF en HF |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B / 3B (no verificado) | no disponible | no disponible en esta ficha | GGUF en HF |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (origen citado) | 35B / 3B (no verificado) | no disponible | no disponible en esta ficha | GGUF en HF |

No se dispone de datos suficientes para comparar rendimiento, contexto o cuantizaciones con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteration elimina total o parcialmente las salvaguardas de seguridad del modelo base; no es apto para producción orientada a usuarios finales sin capas de moderación externas.
- Riesgo elevado de generar contenido dañino, sesgado o inapropiado en dominios sensibles.
- La información pública del repo es mínima: 0 descargas, 0 likes, sin benchmarks ni detalles de entrenamiento.
- El tamaño del repo (272,4 GB) indica que contiene múltiples cuantizaciones; descargar el repo completo puede ser inviable en muchos entornos.
- No se confirma la inclusión de la torre de visión en los GGUF pese a la etiqueta `image-text-to-text`.
- Solo se declaran inglés y chino; el rendimiento en castellano no está verificado.
- La licencia Apache-2.0 se hereda del modelo base, pero el proceso de abliteration y la redistribución por parte de `jav91638` no están documentados en detalle.
- El número de parámetros (35B totales, 3B activos) procede del nombre del modelo y no está verificado por el autor del repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jav91638/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Release de origen citada en la model card: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variantes citadas: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF, https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata, https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt, https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
