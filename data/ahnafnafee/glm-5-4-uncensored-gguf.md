# ahnafnafee/GLM-5.4-Uncensored-GGUF

## Resumen

GLM-5.4-Uncensored-GGUF es una conversión a formato GGUF del modelo OpenUncensored/GLM-5.4-Uncensored, a su vez derivado del GLM-5.4 original desarrollado por Z.AI. El repositorio, publicado por el usuario ahnafnafee, ofrece dos builds de precisión mixta orientadas a ejecución local con llama.cpp, con el objetivo de reducir el peso del modelo para que pueda desplegarse en hardware con memoria limitada.

Se trata de un modelo de generación de texto de tipo MoE (Mixture of Experts) con arquitectura "GLM Loop", que requiere un runtime con soporte específico para esta arquitectura. El repositorio ocupa 619,0 GB en total y las conversiones van de 303 GiB (3,5 bits por peso) a 346 GiB (4,0 bits por peso), lo que indica un modelo de escala muy grande, probablemente en el rango de cientos de miles de millones de parámetros.

La relevancia actual reside en que permite ejecutar un modelo de frontera con contexto declarado de 1.048.576 tokens en entornos locales mediante cuantización agresiva, aunque con las limitaciones propias de una conversión comunitaria sin benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GLM Loop (MoE, según referencias a "routed experts" y "loop gate projections") |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (metadatos preservados; uso real limitado por memoria de caché) |
| Tipos de cuantización | GGUF mixta: 3,5 bpw (Q3_K en expertos enrutados, Q5_K en el resto) y 4,0 bpw (Q4_K en proyecciones down y gates de loop, Q3_K en el resto, Q6_K en otras matrices); routers en FP32 y gates residuales aprendidos |
| Idiomas soportados | no disponible |
| Licencia | other (license_name: glm-5.4) |
| Formato de pesos | GGUF (múltiples shards por carpeta) |

## Arquitectura y entrenamiento

La model card indica que el modelo emplea una arquitectura denominada GLM Loop, con expertos enrutados (routed experts), proyecciones de compuerta de bucle (loop gate projections) y routers en FP32 junto con gates residuales aprendidos. Esto sugiere un diseño MoE con mecanismos de iteración o bucle recurrentes, aunque no se detallan el número de capas, el número de expertos ni la dimensión de los estados ocultos.

Las conversiones se realizaron directamente desde el modelo fuente utilizando escalas de bloque MXFP8 para la cuantización de valores. El modelo base es OpenUncensored/GLM-5.4-Uncensored (revisión 8d1876f7d50a1fd6bc989d3e51c818c6f7ce47e1), a su vez derivado del GLM-5.4 original de Z.AI. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La etiqueta "uncensored" indica que el modelo base ha sido modificado para eliminar o reducir mecanismos de rechazo, pero no se documenta el método de ajuste.

El runtime de referencia es llama.cpp en la revisión `2f8813fff5d54c2c8fbf736daddb16d0b0650890`, con soporte para GLM Loop (PR 35707), probado en generación de texto sobre CPU.

## Capacidades

- Generación de texto en formato GGUF compatible con llama.cpp.
- Razonamiento y generación de código: capacidades inferidas del modelo base GLM-5.4, no documentadas explícitamente en la model card.
- Contexto largo: metadatos de 1.048.576 tokens preservados, sujetos a la memoria de caché disponible.
- Modo "uncensored": el modelo base está ajustado para reducir rechazos, lo que amplía el rango de respuestas generadas.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Ejecución local de un modelo de frontera en estaciones de trabajo con gran cantidad de memoria: los builds de 303 GiB y 346 GiB permiten desplegar el modelo en servidores con 384 GB o más de RAM/VRAM usando llama-server, pasando el primer shard de la carpeta correspondiente.
- Procesamiento de documentos extensos: el contexto declarado de 1.048.576 tokens permite analizar libros completos, bases de código o expedientes legales en una sola pasada, siempre que la memoria de caché lo permita.
- Generación de texto sin restricciones de contenido: el ajuste "uncensored" lo hace adecuado para investigación en seguridad de modelos, estudios de jailbreak o generación creativa sin filtros, con las advertencias legales correspondientes.
- Investigación sobre cuantización de modelos MoE: los dos builds con precisión mixta (3,5 y 4,0 bpw) permiten estudiar el impacto de distintas estrategias de cuantización en expertos enrutados y routers FP32.
- Desarrollo de pipelines de inferencia con llama.cpp: la integración con llama-server y el soporte de GLM Loop permiten construir servicios de generación de texto sobre CPU o GPU con el runtime de referencia.
- Evaluación comparativa de arquitecturas Loop: el modelo sirve como caso de estudio para analizar el comportamiento de mecanismos de bucle y gates residuales en modelos de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 303 GiB para el build de 3,5 bpw y 346 GiB para el de 4,0 bpw, según los tamaños aproximados de la model card.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño, se requieren configuraciones multi-GPU de gama profesional (A100, H100) o servidores con gran cantidad de RAM para ejecución en CPU.
- GPU de consumo: no cabe en ninguna GPU de consumo individual (RTX 4090, etc.) por el tamaño de los pesos.
- Opciones de despliegue: llama.cpp (revisión `2f8813fff5d54c2c8fbf736daddb16d0b0650890` con soporte GLM Loop) mediante llama-server; se debe pasar el primer shard de la carpeta y mantener todos los shards juntos.
- Latencia y throughput: no disponible; solo se indica que se probó la generación de texto en CPU como smoke test.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.4-Uncensored-GGUF (este) | no disponible (MoE, ~303-346 GiB cuantizado) | 1.048.576 tokens | other (glm-5.4) | GGUF en Hugging Face |
| OpenUncensored/GLM-5.4-Uncensored | no disponible | no disponible | other (glm-5.4) | Pesos originales en Hugging Face |
| GLM-5.4 (Z.AI) | no disponible | no disponible | glm-5.4 | Modelo original de Z.AI |

No se dispone de datos suficientes para comparar rendimiento, parámetros exactos ni contexto con alternativas de la misma categoría.

## Limitaciones y advertencias

- La subida estaba en curso en el momento de la publicación: la model card advierte de esperar al manifiesto de checksums antes de descargar.
- Requiere un runtime con soporte específico de GLM Loop; versiones de llama.cpp sin el PR 35707 no podrán cargar el modelo.
- El contexto de 1.048.576 tokens es un dato de metadatos; el contexto usable real depende de la memoria de caché disponible y no se ha validado con benchmarks de contexto largo.
- No se han publicado benchmarks de calidad; no hay evidencia de rendimiento en tareas estándar.
- La licencia es "other" con nombre "glm-5.4": es necesario revisar el archivo LICENSE incluido para conocer las restricciones de uso comercial.
- El ajuste "uncensored" implica un mayor riesgo de generar contenido inapropiado o dañino; requiere filtros adicionales en producción.
- Riesgo de alucinación no evaluado; al ser una cuantización agresiva (3,5-4,0 bpw), puede haber degradación de calidad respecto al modelo original.
- No hay información sobre sesgos, idiomas soportados ni capacidades de tool calling.
- El tamaño de 619 GB del repositorio y los 303-346 GiB por build hacen inviable el despliegue en hardware de consumo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ahnafnafee/GLM-5.4-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/GLM-5.4-Uncensored
- Revisión del modelo base: https://huggingface.co/OpenUncensored/GLM-5.4-Uncensored/tree/8d1876f7d50a1fd6bc989d3e51c818c6f7ce47e1
- PR de llama.cpp con soporte GLM Loop: https://github.com/ggml-org/llama.cpp/pull/35707
