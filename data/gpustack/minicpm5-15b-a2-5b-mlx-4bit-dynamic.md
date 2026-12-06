# gpustack/MiniCPM5-15B-A2.5B-MLX-4bit-dynamic

## Resumen

MiniCPM5-15B-A2.5B-MLX-4bit-dynamic es una cuantización dinámica de 4 bits en formato MLX del modelo openbmb/MiniCPM5-15B-A2.5B, publicada por gpustack. El modelo base es un transformer de arquitectura MoE (mixture of experts) con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, según indica su nombre. Esta versión cuantizada está pensada específicamente para ejecutarse en Apple Silicon mediante las librerías genie, mlx-lm, omlx y splash.

La relevancia de esta ficha radica en que permite desplegar un MoE de 15B parámetros en hardware de consumo de Apple con un peso total de aproximadamente 8,79 GiB repartidos en 6 shards, un tamaño muy inferior al de los pesos en BF16. La cuantización aplica una estrategia mixta: mantiene en BF16 el `lm_head` y los embeddings, eleva a 6 bits las proyecciones más sensibles (down_proj, gate_proj, up_proj, k_proj, o_proj, q_proj y un tipo adicional, 196 overrides), y deja el resto en 4 bits con group_size 64.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. No se dispone de información sobre los idiomas soportados ni sobre resultados de benchmarks en la documentación proporcionada, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (minicpm5_moe) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2.500 millones (según nombre del modelo, no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit dynamic (preset q4-dynamic); affine group_size=64, method rtn; mezcla BF16 / 6-bit (Q6G64) / 4-bit (Q4G64) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX affine packing, 64-byte header-aligned), 6 shards |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), identificado en los tags como `minicpm5_moe`. El nombre del checkpoint indica 15B parámetros totales con aproximadamente 2,5B activos por token, aunque la model card de esta cuantización no detalla la configuración interna (número de expertos, top-k de routing, dimensión de capas ni número de bloques). Tampoco se especifican en la información disponible los datos de entrenamiento del modelo original: número de tokens, composición del corpus, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineamiento.

La innovación técnica de esta publicación concreta es la cuantización dinámica por módulo en MLX. Se preservan en BF16 las capas de normalización, el `lm_head`, los embeddings y los routers del MoE (`mlp.gate` y `e_score_correction_bias`), lo que evita degradar el enrutamiento de expertos. Las proyecciones lineales más sensibles se elevan a 6 bits (196 overrides) y el resto queda en 4 bits con empaquetado affine estándar de MLX (group_size 64, RTN). El resultado son aproximadamente 8,79 GiB de pesos en 6 shards, con safetensors alineados a cabecera de 64 bytes y sin claves de padding virtual.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generación de código, como muestra el ejemplo de la model card (función Fibonacci en Python).
- Ejecución nativa en Apple Silicon mediante MLX, mlx-lm, genie, omlx y splash.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Desarrollo y prototipado local en Mac: al pesar ~8,79 GiB, el modelo cabe en un Mac con 16 GB de memoria unificada y permite iterar sobre prompts y flujos conversacionales sin depender de la nube.
- Asistencia de código en el editor: el ejemplo de la model card (generación de una función Fibonacci) sugiere uso como copiloto de programación local, con la ventaja de no enviar código a servicios externos.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en el dispositivo, es adecuado para procesar texto sensible (documentación interna, notas clínicas, contratos) sin salida de datos.
- Chatbot de soporte en prototipos: la naturaleza conversacional del pipeline permite construir asistentes multi-turno para validación de producto antes de migrar a despliegues mayores.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de la cuantización dinámica 4-bit frente al modelo base en BF16, útil para investigadores que estudian MoE cuantizados.
- Inferencia en entornos sin GPU dedicada: para equipos de desarrollo con portátiles Apple que necesitan un modelo de 15B parámetros sin infraestructura CUDA.
- Generación de texto por lotes en local: con mlx-lm es posible lanzar scripts de generación sobre corpus pequeños para tareas de resumen o reescritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan aproximadamente 8,79 GiB; con overhead de runtime MLX conviene disponer de al menos 12-16 GB de memoria unificada.
- GPU compatibles: Apple Silicon (series M1, M2, M3, M4 y superiores). No está pensado para CUDA ni ROCm.
- Cabe en GPU de consumo: sí, en equipos Apple con 16 GB o más de memoria unificada; en 8 GB es probable que no quepa junto con el contexto.
- Opciones de despliegue: genie (`genie serve --model ...`), mlx-lm (`python -m mlx_lm generate ...`), omlx y splash.
- Latencia y throughput: no disponibles en la información proporcionada.
- Reparto en disco: 6 shards safetensors, tamaño total del repo 9,4 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/MiniCPM5-15B-A2.5B-MLX-4bit-dynamic | 15B totales / ~2,5B activos | no disponible | 4-bit dynamic MLX | Apache 2.0 | Hugging Face (MLX) |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / ~2,5B activos | no disponible | BF16 original | Apache 2.0 | Hugging Face |
| Alternativas MLX de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre benchmarks ni de otras alternativas comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar la calidad respecto al modelo base en BF16, especialmente en tareas de razonamiento matemático y código; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Sesgos conocidos: no disponibles en la información proporcionada; al no documentarse el corpus de entrenamiento, no es posible evaluar sesgos de género, idioma o dominio.
- Riesgo de alucinación: inherente a los modelos generativos; no hay datos específicos para este checkpoint.
- Idiomas soportados: no disponibles; conviene validar el rendimiento en castellano antes de usarlo en producción.
- Longitud de contexto: no disponible; planificar los prompts sin asumir una ventana concreta.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y citar correctamente a openbmb y gpustack.
- Restricción de plataforma: solo funciona en Apple Silicon con MLX; no es portable a CUDA, ROCm ni CPU genérica sin reconversión.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- El tag `region:us` y la fecha de creación (2026-12-06) deben verificarse en el repositorio antes de integrarlo en pipelines automatizados.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/gpustack/MiniCPM5-15B-A2.5B-MLX-4bit-dynamic
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio MLX: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
- Demos: no disponibles en la información proporcionada
