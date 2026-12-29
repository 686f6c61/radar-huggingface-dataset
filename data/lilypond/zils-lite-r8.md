# lilypond/zils-lite-r8

## Resumen

zils-lite-r8 es un modelo de decisiones ("decision model body") afinado en BF16 publicado por el usuario lilypond bajo el paraguas de un pool denominado `d3-lite`. El repositorio tiene 852.985.920 parámetros totales según los metadatos del Hub y un tamaño de 1,7 GB, lo que concuerda con pesos en BF16. La etiqueta de arquitectura `qwen3_5` y la marca `custom_code` indican que se apoya en una implementación de tipo transformer de la familia Qwen con código propio incluido en el repositorio.

La model card es mínima: una sola línea descriptiva, la declaración de licencia Apache-2.0 y las etiquetas `decision-modeling` y `d3-lite`. No se documentan datos de entrenamiento, ventana de contexto, idiomas, receta de ajuste ni resultados de evaluación. Con cero descargas y cero "likes" en el momento de la consulta, se trata de un artefacto recién publicado (creado y actualizado el 29 de diciembre de 2026) cuyo interés es experimental dentro de un "soup pool" de modelos fusionados o combinados.

Es relevante para quien siga experimentos de model merging y modelos ligeros de decisión, pero no debe considerarse un modelo listo para producción sin validación propia: la ausencia de documentación técnica impide verificar comportamiento, sesgos o rendimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen (`qwen3_5` según etiquetas), con `custom_code` en el repositorio |
| Parámetros totales | 852.985.920 (metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos publicados en BF16; cuantizaciones GGUF/AWQ/GPTQ no disponibles en la información |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con código personalizado) |

## Arquitectura y entrenamiento

La información disponible solo indica que se trata de un "fine-tuned BF16 decision model body" destinado a un pool `d3-lite`, con etiqueta de arquitectura `qwen3_5`. Esto sugiere una base de la familia Qwen 3.5 ajustada para tareas de decisión y posteriormente incorporada a un proceso de combinación de pesos (model soup) junto a otros modelos del mismo pool. El repositorio incluye código personalizado (`custom_code`), por lo que la carga requiere confiar en el código remoto o revisarlo antes de ejecutar.

No se especifican número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO, técnica de ajuste (SFT, LoRA fusionado, etc.) ni innovaciones arquitectónicas concretas. Tampoco se detalla el método de fusión empleado en el pool `d3-lite`.

## Capacidades

- Modelo orientado a "decision modeling": se espera que puntúe, clasifique o seleccione opciones en lugar de mantener conversación abierta, aunque la model card no describe la tarea exacta.
- Generación de texto derivada de la base Qwen: no confirmada explícitamente en la documentación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Enrutado de peticiones en un pipeline de inferencia: usar el modelo como clasificador ligero que decida qué modelo grande atenderá cada consulta, aprovechando su tamaño reducido (852,99 M de parámetros) para ejecutarse en CPU o GPU pequeña.
- Selección de respuestas en un sistema de generación con múltiples candidatos: puntuar varias salidas de un LLM y elegir la mejor, un patrón habitual en "decision models" dentro de pipelines de RL o best-of-N.
- Filtrado previo de contenido en un backend: decidir si una entrada debe pasar a revisión humana o a un modelo mayor, con latencia baja por el tamaño del modelo.
- Evaluación automática en investigación de model merging: emplear el modelo como juez binario o de preferencia en experimentos con el pool `d3-lite`, donde encaja por su origen en ese mismo pool.
- Clasificación de tickets o correos en un flujo de soporte: asignar categoría o prioridad antes de escalar a un modelo generativo, siempre que se valide la precisión en el dominio propio.
- Prototipado de agentes con presupuesto de cómputo limitado: sustituir a un modelo grande en el paso de decisión (qué herramienta invocar, si continuar o detenerse) mientras el modelo principal redacta la respuesta.
- Experimentación académica con pesos BF16 de menos de 1.000 millones de parámetros: reproducir recetas de ajuste y fusión en una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,7 GB solo para pesos, más activaciones y caché KV; en la práctica, entre 2 y 4 GB según longitud de secuencia.
- VRAM estimada en cuantización de 8 bits: del orden de 0,9 GB de pesos; en 4 bits, del orden de 0,5 GB, aunque la disponibilidad de esos formatos no está confirmada.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); también viable en CPU para cargas de baja concurrencia.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas actuales con 4 GB o más.
- Opciones de despliegue: carga con `transformers` usando el código personalizado del repositorio (`trust_remote_code`); vLLM, llama.cpp, Ollama y TGI no están confirmados para esta arquitectura con código propio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-lite-r8 | 852,99 M | no disponible | Apache-2.0 | Hugging Face (lilypond) | Modelo de decisión de un pool `d3-lite`, con código personalizado |
| Qwen 3.5 base (familia) | tamaño exacto no disponible | no disponible | no disponible en la información | Hugging Face | Base declarada por la etiqueta `qwen3_5` |
| Otros modelos de decisión ligeros | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información suministrada |

La comparación cuantitativa no es posible con los datos disponibles: no hay benchmarks ni especificaciones completas del modelo ni de alternativas identificadas.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe la tarea de decisión, el formato de entrada/salida ni el protocolo de evaluación; cualquier uso requiere inspeccionar el código y los archivos del repositorio.
- Código personalizado: la etiqueta `custom_code` implica ejecutar código del autor al cargar el modelo; conviene auditar antes de usarlo en producción.
- Riesgo de alucinación y de comportamiento impredecible: sin benchmarks ni evaluación publicada, no hay evidencia de fiabilidad; en modelos de decisión el fallo se manifiesta como clasificaciones erróneas silenciosas.
- Sesgos desconocidos: no se informa de datos de entrenamiento ni de filtrado, por lo que no se pueden estimar sesgos de idioma, género o dominio.
- Idiomas no especificados: la ausencia de la lista de idiomas impide garantizar calidad en castellano u otras lenguas.
- Licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no obstante, el uso comercial no está respaldado por ninguna evaluación de calidad.
- Estado del repositorio: creado y actualizado el mismo día, con cero descargas y cero "likes"; puede tratarse de un artefacto experimental o incompleto.
- Sin garantías del autor: no hay sección de limitaciones, uso responsable ni contacto técnico en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/lilypond/zils-lite-r8
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
