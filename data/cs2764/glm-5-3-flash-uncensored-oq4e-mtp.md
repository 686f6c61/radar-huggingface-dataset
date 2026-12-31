# cs2764/GLM-5.3-Flash-Uncensored-oQ4e-mtp

## Resumen

GLM-5.3-Flash-Uncensored-oQ4e-mtp es una cuantizacion MLX de precision mixta en 4 bits (metodo oQ4e) del modelo orcarouter/GLM-5.3-Flash-Uncensored-FP8, que a su vez deriva de zai-org/GLM-5.3-Flash de Z.ai. El autor de esta cuantizacion es cs2764 y la ha realizado con la herramienta oMLX 0.8.9, orientada a Apple silicon. El resultado es un modelo multimodal (image-text-to-text) de arquitectura MoE con cabeza MTP incluida para decodificacion especulativa.

La relevancia de esta ficha radica en que combina tres elementos poco frecuentes: una cuantizacion de 4 bits con precision mixta calibrada mediante matriz de importancia, la preservacion de la cabeza MTP para acelerar la inferencia, y un proceso de abliteracion (eliminacion de rechazos) heredado del modelo fuente. El repositorio ocupa 186,4 GB en 35 shards, lo que exige un equipo con memoria unificada muy elevada.

Conviene subrayar que la abliteracion es trabajo de OrcaRouter, no de cs2764, y que las evaluaciones disponibles corresponden a los pesos FP8 del modelo fuente, no a esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con cabeza MTP y torre de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (por defecto); 8-bit affine en modulos seleccionados, incluidos embeddings y lm_head |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 186,4 GB en 35 shards) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con una cabeza MTP (multi-token prediction) incluida, pensada para habilitar decodificacion especulativa en oMLX. Ademas incorpora torre de vision, lo que lo convierte en un modelo vision-language capaz de procesar entradas image-text-to-text. La cuantizacion se realizo con oMLX 0.8.9 mediante el metodo oQ4e, calibrado con una matriz de importancia; por defecto aplica 4 bits affine con group size 64 y sube a 8 bits affine en modulos seleccionados, incluidos los embeddings y lm_head.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo fuente es una version abliterated (sin rechazos) de GLM-5.3-Flash de Z.ai, pero la model card remite al repositorio de OrcaRouter para conocer el metodo de abliteracion y sus evaluaciones. Esta cuantizacion no ha sido evaluada de forma independiente.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), aunque la model card indica que la entrada de imagen y video no se ha probado en esta cuantizacion.
- Razonamiento multi-turno y conversacion.
- Decodificacion especulativa mediante la cabeza MTP incluida, activable en los ajustes de oMLX.
- Capacidad de seguir instrucciones sin las restricciones de rechazo del modelo original (abliterated), lo que amplia el rango de respuestas posibles.
- No hay informacion disponible sobre soporte de tool calling, function calling ni uso como agente.

## Casos de uso

- Investigacion de interpretabilidad: el modelo permite estudiar como se comporta un LLM sin alineamiento de seguridad, util para analizar mecanismos internos de rechazo y sesgo.
- Red-teaming y evaluacion de robustez: sirve para generar ataques y respuestas adversarias en entornos controlados, aprovechando que la abliteracion elimina los rechazos.
- Experimentacion multimodal en Apple silicon: al incluir torre de vision y estar cuantizado para MLX, permite probar pipelines image-text-to-text en equipos con memoria unificada, aunque la entrada de imagen no ha sido validada en esta cuantizacion.
- Generacion de texto conversacional en ingles y chino: adecuado para prototipos de chat multilingue en entornos de investigacion.
- Aceleracion de inferencia con decodificacion especulativa: la cabeza MTP incluida permite medir el impacto de esta tecnica en oMLX sobre un modelo MoE cuantizado.
- Estudio de cuantizacion de precision mixta: el modelo sirve como caso de analisis del metodo oQ4e con matriz de importancia frente a cuantizaciones uniformes de 4 bits.
- Evaluacion comparativa de cuantizaciones: al existir el modelo fuente en FP8, permite comparar calidad y rendimiento entre FP8 y oQ4e en las mismas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las evaluaciones del modelo fuente se midieron sobre los pesos FP8 y no sobre esta cuantizacion, y que el modelo se cargo y probo con prompts de texto en oMLX 0.8.9 con MTP activo, sin datos numericos publicados.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos solos ocupan aproximadamente 186 GB de memoria unificada, segun la model card; hay que anadir espacio adicional para el contexto.
- GPU recomendadas: no disponible. El modelo esta orientado a Apple silicon con MLX, no a GPUs CUDA.
- Compatibilidad con GPU de consumo: no cabe en ninguna GPU de consumo actual, dado el tamano de 186,4 GB.
- Opciones de despliegue: oMLX 0.8.9 (runtime probado); otros runtimes MLX no han sido probados segun la model card. No hay informacion sobre vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. La model card menciona que se probo con MTP activo, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-oQ4e-mtp (este) | no disponible | no disponible | oQ4e, 4-bit mixta con MTP | MIT | MLX / Apple silicon |
| orcarouter/GLM-5.3-Flash-Uncensored-FP8 | no disponible | no disponible | FP8 | MIT (heredada) | safetensors |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a formato, cuantizacion y licencia.

## Limitaciones y advertencias

- El modelo fuente tiene la alineacion de seguridad sustancialmente eliminada (abliterated), por lo que puede complacer peticiones daninas, poco eticas o ilegales. Esta pensado para investigacion legitima como interpretabilidad, red-teaming y evaluacion de robustez.
- Es necesario anadir salvaguardas propias antes de exponerlo a usuarios finales; el usuario es responsable del uso y del contenido generado.
- La cuantizacion no ha sido evaluada de forma independiente; los resultados del modelo fuente se midieron sobre FP8.
- La entrada de imagen y video no ha sido probada en esta cuantizacion, pese a incluir torre de vision.
- Solo se ha probado en oMLX 0.8.9; otros runtimes MLX no han sido validados.
- Riesgo de alucinacion: no hay datos especificos publicados para esta cuantizacion.
- Sesgos conocidos: no disponible.
- Idiomas limitados a ingles y chino.
- Requiere aproximadamente 186 GB de memoria unificada solo para los pesos, lo que restringe su despliegue a equipos de gama muy alta.
- La licencia MIT se hereda del modelo fuente; conviene revisar el LICENSE del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cs2764/GLM-5.3-Flash-Uncensored-oQ4e-mtp
- Modelo fuente (FP8 abliterated): https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-FP8
- Modelo original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Herramienta oMLX: https://github.com/jundot/omlx
