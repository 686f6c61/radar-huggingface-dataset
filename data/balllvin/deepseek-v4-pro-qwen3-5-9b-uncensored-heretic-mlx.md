# balllvin/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-MLX

## Resumen

`balllvin/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-MLX` es una cuantizacion en 4 bits en formato MLX de un modelo de lenguaje de aproximadamente 9.400 millones de parametros, derivado a su vez de `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`. El nombre combina referencias a DeepSeek y Qwen, y el tag de arquitectura `qwen3_5` sugiere una base de la familia Qwen 3.5, aunque no se dispone de documentacion tecnica oficial que confirme la arquitectura exacta. El autor del repositorio es el usuario `balllvin`, que publica la conversion optimizada para el framework MLX de Apple.

El modelo esta orientado a generacion de texto y conversacion, y el sufijo "uncensored-heretic" indica que ha sido sometido a un proceso de "abliteration" o "decensura" para reducir los rechazos y las restricciones de contenido alineado del modelo original. Se distribuye bajo licencia Apache 2.0, con acceso restringido (gated) que requiere aceptar condiciones en Hugging Face, y esta pensado para ejecutarse en hardware Apple Silicon mediante MLX.

La relevancia de esta ficha es limitada por la escasez de informacion verificable: el repositorio tiene 14 descargas y 0 likes, no incluye model card con especificaciones detalladas, y no se han publicado resultados de benchmarks. Los datos tecnicos que se ofrecen a continuacion proceden de los metadatos del repositorio y de las convenciones habituales de la familia Qwen, y se marcan como "no disponible" cuando no pueden confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tag `qwen3_5`; detalles no disponibles) |
| Parametros totales | 9.409.813.744 (aproximadamente 9,4 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX); no se documentan otras variantes en este repo |
| Idiomas soportados | no disponible (el tag de idioma indica `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado MLX), libreria `mlx` |
| Tamano del repositorio | 6,0 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Modelo base | `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic` |
| Fecha de creacion | 15 de noviembre de 2026 |
| Ultima actualizacion | 27 de noviembre de 2026 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. El tag `qwen3_5` apunta a una arquitectura de la familia Qwen 3.5, que en sus variantes conocidas emplea transformers decoder-only con atencion por grupos (GQA) y posibles innovaciones en atencion, pero no hay confirmacion oficial en la informacion proporcionada. El dato de 9.409.813.744 parametros totales procede de los safetensors del repositorio y es consistente con un modelo denso de aproximadamente 9B, no con una arquitectura de mezcla de expertos.

Respecto al entrenamiento, no se documenta el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. El sufijo "heretic" indica que el modelo base paso por un proceso de "abliteration", una tecnica que modifica o elimina las direcciones de activacion asociadas al comportamiento de rechazo, con el objetivo de reducir la censura del modelo. Esta conversion concreta aplica cuantizacion de 4 bits en formato MLX para su ejecucion en Apple Silicon, lo que reduce el peso del modelo a aproximadamente 6 GB en disco.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline `text-generation` y el tag `conversational`.
- Comportamiento "uncensored": el proceso de abliteration reduce los rechazos ante peticiones que el modelo original declinaria.
- Soporte de tool calling y function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: no disponible; el unico tag de idioma es `en`.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion optimizada en Apple Silicon mediante MLX.

## Casos de uso

- Prototipado local en Mac: el modelo, al estar cuantizado en 4 bits y en formato MLX, permite ejecutar un LLM de 9B en un Mac con Apple Silicon sin GPU dedicada, ideal para experimentacion rapida y desarrollo offline.
- Generacion creativa sin filtros: el proceso de abliteration lo hace adecuado para escritura de ficcion, guiones o contenido narrativo donde el modelo original aplicaria restricciones de contenido, siempre con supervision humana.
- Investigacion sobre alineacion y seguridad: util para estudiar el efecto de la abliteration comparando respuestas con el modelo base y midiendo cambios en tasas de rechazo y calidad.
- Asistentes conversacionales de proposito general: puede gestionar dialogos multi-turno en aplicaciones de escritorio o herramientas CLI en macOS gracias a su integracion con MLX.
- Evaluacion de pipelines de cuantizacion: sirve como caso de estudio para medir la perdida de calidad de una cuantizacion 4-bit MLX frente a los pesos originales en tareas de generacion.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse localmente en hardware Apple, los datos no salen del dispositivo, lo que encaja en flujos con datos sensibles que no pueden enviarse a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio estimado: el repositorio ocupa 6,0 GB en disco; en memoria unificada de Apple Silicon se requiere un margen adicional para el contexto y el runtime, tipicamente en torno a 7-9 GB.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4 y superiores); no esta pensado para GPU NVIDIA por el formato MLX.
- Cabe en consumer GPU: no aplica directamente; esta disenado para memoria unificada de Mac. En Mac, es viable en equipos con 16 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm` (libreria MLX), con soporte de generacion y servidor local; no es compatible con vLLM, TGI ni llama.cpp en este formato.
- Latencia y throughput: no disponibles; dependen del chip Apple concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| balllvin/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-MLX | 9,4B | no disponible | MLX 4-bit | Apache 2.0 | Gated, 14 descargas |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (base) | 9,4B | no disponible | safetensors | no disponible | no disponible |
| Qwen3.5 9B (familia de referencia) | ~9B | no disponible | safetensors/GGUF | Apache 2.0 (habitual en Qwen) | Amplia |

La comparativa se limita a estos datos porque no se dispone de informacion verificable sobre rendimiento ni contexto de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso "uncensored/heretic" reduce los rechazos de seguridad, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; requiere filtros y supervision en produccion.
- Riesgo de alucinacion inherente a los LLM de este tamano; no se documenta ningun mecanismo de mitigacion.
- No hay informacion sobre sesgos conocidos, composicion del dataset ni evaluaciones de seguridad.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones con ventanas largas.
- El unico idioma declarado es `en`; el rendimiento en castellano no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el acceso es restringido y requiere aceptar condiciones en Hugging Face; conviene revisar los terminos del modelo base.
- La cuantizacion 4-bit puede degradar la calidad frente a los pesos originales, especialmente en razonamiento y codigo.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a ecosistemas CUDA sin reconversion.
- El repositorio tiene muy pocas descargas y ninguna validacion de la comunidad; su fiabilidad en produccion no esta contrastada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-MLX
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Libreria MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-examples/tree/main/llms
