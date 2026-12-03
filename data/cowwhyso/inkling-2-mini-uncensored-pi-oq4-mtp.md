# cowWhySo/Inkling-2-Mini-Uncensored-pi-oQ4-mtp

## Resumen

Inkling-2-Mini-Uncensored-pi-oQ4-mtp es un checkpoint derivado del modelo Inkling-2-Mini de Thinking Machines, publicado por el usuario cowWhySo en Hugging Face. Se trata de una fusión estática de un adaptador LoRA (denominado Pi, vinculado al agente de programación Pi de Earendil Works) directamente sobre los pesos de atención cuantizados en 8 bits afines del checkpoint base TokenAI-zer/Inkling-2-Mini-Uncensored-oQ4-mtp. El resultado es un modelo autónomo en formato MLX que no requiere cargar el adaptador en tiempo de ejecución.

El modelo conserva la cuantización experta de origen, la visión, los metadatos de bucle (loop) y el borrador DSpark del checkpoint base, todo ello preservado byte a byte fuera de las filas de atención adaptadas. Con 26.388.646.400 parámetros totales y un repositorio de 16,9 GB en formato safetensors de 4 bits, está pensado para ejecutarse en el stack oMLX (versión 0.8.1 o superior) sobre hardware Apple Silicon.

La relevancia de esta ficha es doble: por un lado, documenta un caso de fusión de LoRA sobre pesos ya cuantizados, una práctica que introduce redondeo adicional y que el propio autor advierte que no ha sido validada con benchmarks; por otro, sirve como ejemplo de la cadena de derivaciones (modelo original, adaptación Pi, cuantización oQ4, fusión final) que caracteriza parte del ecosistema de modelos abiertos. El autor indica explícitamente que no se han ejecutado pruebas de generación, aceptación especulativa, tool-calling ni benchmarks de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y bucle iterativo (inkling2_loop), según metadatos del checkpoint; detalles completos no disponibles |
| Parametros totales | 26.388.646.400 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (oQ4) con pesos de atención afines en 8 bits; cuantización experta de origen preservada |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El checkpoint deriva de Inkling-2-Mini, un modelo de Thinking Machines cuya arquitectura exacta no se detalla en la información disponible, aunque los metadatos del repositorio indican un diseño con bucle iterativo (etiqueta inkling2_loop), mezcla de expertos cuantizados y un mecanismo de decodificación especulativa denominado DSpark. El adaptador Pi se entrenó con esfuerzo de razonamiento `none` y mediante la API OpenAI Chat Completions, según la model card.

La innovación técnica principal de este checkpoint es la fusión directa del LoRA Pi en las filas de atención ya cuantizadas, sin recargar el adaptador en tiempo de ejecución. El autor advierte que esta fusión introduce redondeo adicional porque la calibración de origen no se volvió a ejecutar, y que el borrador DSpark no se ha reentrenado, por lo que la tasa de aceptación especulativa puede variar. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Inkling-2-Mini; sin validación específica en este checkpoint.
- Codigo y uso como agente de programación: el adaptador Pi está vinculado al agente Pi, orientado a tareas de codificación, aunque el autor no ha ejecutado benchmarks de código.
- Tool calling / function calling: soportado por el modelo base según su linaje, pero no verificado en esta fusión.
- Razonamiento multi-paso y agentes: el adaptador se entrenó con esfuerzo de razonamiento `none`, por lo que el modo de pensamiento extendido no está validado.
- Vision: la información del checkpoint base indica preservación de la visión, pero no se detalla su funcionamiento.
- Capacidades multilingües: no disponibles.
- Decodificación especulativa: incorpora el borrador DSpark del checkpoint base, sin reentrenar.

## Casos de uso

- Experimentación local en Apple Silicon: el formato MLX y el tamaño de 16,9 GB permiten cargar el modelo en equipos con memoria unificada suficiente para probar la fusión de LoRA sobre pesos cuantizados.
- Investigación sobre fusión de adaptadores: sirve como caso de estudio para medir el impacto del redondeo adicional al fusionar LoRA en pesos ya cuantizados, comparando con el adaptador cargado en tiempo de ejecución.
- Agente de programación en local: el adaptador Pi está orientado a tareas de código y puede configurarse con el agente Pi mediante `openai-completions` y razonamiento desactivado, siempre tras validación local.
- Pruebas de decodificación especulativa: permite evaluar si la tasa de aceptación del borrador DSpark se mantiene tras la fusión, dado que el borrador no se reentrenó.
- Evaluación de modelos sin censura: el linaje "Uncensored" del checkpoint base lo hace adecuado para estudiar el comportamiento del modelo en dominios con filtros relajados, con las advertencias éticas correspondientes.
- Integración en pipelines de oMLX: el servidor oMLX (0.8.1 o superior) puede servir el modelo como endpoint compatible con la API de OpenAI para prototipos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se han ejecutado pruebas de generación MLX, aceptación especulativa, tool-call ni benchmarks de código, y que los resultados del modelo original no se transfieren automáticamente a este checkpoint fusionado.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 16,9 GB en 4 bits; se requiere memoria unificada suficiente para cargar los pesos más el overhead de inferencia (estimación no oficial).
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (series M1, M2, M3, M4); no se documenta soporte para GPU NVIDIA o AMD.
- Cabe en consumer GPU: no aplica en el sentido habitual; cabe en equipos Apple con memoria unificada de 24 GB o superior, aunque no se ha validado.
- Opciones de despliegue: servidor oMLX (versión 0.8.1 o superior, con soporte para Inkling 2); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-pi-oQ4-mtp (este) | 26,4 B | no disponible | Apache-2.0 | safetensors MLX 4 bits | LoRA Pi fusionado, sin benchmarks |
| TokenAI-zer/Inkling-2-Mini-Uncensored-oQ4-mtp | no disponible | no disponible | no disponible | MLX 4 bits | Checkpoint base de la cuantización |
| harness-hub/Inkling-2-Mini-pi-adapted-preview | no disponible | no disponible | no disponible | no disponible | Adaptador Pi sin fusionar |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo original de Thinking Machines |

## Limitaciones y advertencias

- Sin validación empírica: el autor confirma que solo se ejecutaron comprobaciones estructurales y numéricas en CPU; no hay pruebas de generación, tool-calling ni benchmarks de código.
- Redondeo adicional: la fusión directa del LoRA en pesos ya cuantizados introduce error de redondeo, y la calibración de origen no se volvió a ejecutar.
- Decodificación especulativa no reentrenada: el borrador DSpark se conserva sin cambios, por lo que la tasa de aceptación puede diferir de la del modelo base.
- Modo de razonamiento: el adaptador se entrenó con esfuerzo de razonamiento `none`; el modo de pensamiento extendido no está validado y la configuración recomendada lo desactiva.
- Transferencia de benchmarks: los resultados del modelo original no se aplican automáticamente a este checkpoint.
- Idiomas y contexto: no se documentan, lo que impide planificar su uso en producción multilingüe o con ventanas largas.
- Licencia: Apache-2.0 permite uso comercial, pero se mantiene la atribución upstream; conviene revisar las condiciones del modelo original y del adaptador.
- Linaje "Uncensored": implica filtros de seguridad relajados, con el riesgo asociado de contenido inapropiado o dañino en producción.
- Ecosistema restringido: depende de oMLX 0.8.1 o superior y de hardware Apple Silicon; no hay soporte documentado para otros runners.

## Enlaces

- Hugging Face: https://huggingface.co/cowWhySo/Inkling-2-Mini-Uncensored-pi-oQ4-mtp
- Checkpoint base de cuantización: https://huggingface.co/TokenAI-zer/Inkling-2-Mini-Uncensored-oQ4-mtp/tree/f46cdda69f992181458b626b3ce0c387ffb91588
- Adaptador Pi: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview/tree/7788a5325f3223440e2812a02ecc7759f77f344a
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- oMLX: https://github.com/jundot/omlx
- Agente Pi: https://github.com/earendil-works/pi
