# cowWhySo/Inkling-2-Mini-Uncensored-pi-oQ8-mtp

## Resumen

Inkling-2-Mini-Uncensored-pi-oQ8-mtp es un checkpoint derivado del modelo Inkling-2-Mini de Thinking Machines, publicado por el usuario cowWhySo en Hugging Face. Se trata de una fusión estática del adaptador LoRA del agente de programación Pi (earendil-works/pi) directamente sobre los pesos de atención cuantizados en 8 bits afines del modelo base TokenAI-zer/Inkling-2-Mini-Uncensored-oQ8-mtp. El resultado es un checkpoint MLX/oMLX autónomo que no requiere cargar un adaptador en tiempo de ejecución.

El modelo conserva la arquitectura del Inkling-2-Mini original, con aproximadamente 26.390 millones de parámetros totales según los safetensors del repositorio, y mantiene metadatos de bucle (loop), visión, cuantización por expertos y un borrador de decodificación especulativa DSpark. Su propósito es ofrecer una variante del modelo base con el comportamiento del agente Pi incorporado de forma permanente, pensada para su uso con el servidor oMLX en entornos Apple Silicon.

La relevancia de esta ficha es limitada pero concreta: es un artefacto de investigación derivado, sin benchmarks publicados y con validación únicamente estructural y numérica en CPU. No debe confundirse con el modelo original ni asumirse que sus resultados de evaluación se transfieren automáticamente a esta fusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con metadatos de bucle (inkling2_loop), cuantización por expertos y borrador especulativo DSpark; detalles completos no disponibles |
| Parametros totales | 26.388.646.400 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín (affine 8-bit) en pesos de atención; cuantización por expertos preservada del origen |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 8-bit, tamano del repo 18,8 GB |

## Arquitectura y entrenamiento

El checkpoint parte de Inkling-2-Mini, un modelo de Thinking Machines cuya arquitectura exacta no se detalla en la información disponible, aunque los tags y la model card mencionan un esquema de bucle (`inkling2_loop`), cuantización por expertos y un borrador de decodificación especulativa denominado DSpark. El autor indica que la cuantización por expertos del origen, la visión, los metadatos de bucle y el borrador DSpark se preservan byte a byte fuera de las filas de atención adaptadas.

La modificación consiste en fusionar el adaptador LoRA de Pi (harness-hub/Inkling-2-Mini-pi-adapted-preview) directamente sobre los pesos de atención ya cuantizados en 8 bits del modelo base. El adaptador se entrenó con esfuerzo de razonamiento `none` y mediante la API OpenAI Chat Completions. La fusión directa sobre pesos cuantizados introduce redondeo adicional y no se volvió a ejecutar la calibración original; el borrador DSpark no se reentrenó. No se dispone de datos sobre volumen de tokens, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo sin esfuerzo de razonamiento (`none`), según la configuración de entrenamiento del adaptador.
- Capacidades de agente de programación heredadas del adaptador Pi, orientadas a tareas de codificación.
- Soporte de tool calling a través de la API OpenAI Chat Completions, si bien el autor no ha ejecutado pruebas de tool-call sobre este checkpoint.
- Capacidades de visión presumiblemente preservadas del modelo base, aunque no verificadas en esta fusión.
- Decodificación especulativa mediante el borrador DSpark, sin reentrenar y con aceptación potencialmente alterada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistencia de programación local en Apple Silicon: el checkpoint está pensado para ejecutarse con oMLX (versión 0.8.1 o superior) y configurarse con el agente Pi usando `openai-completions` y razonamiento desactivado, lo que permite disponer de un asistente de código en local sin adaptadores en tiempo de ejecución.
- Experimentación con fusión de LoRA sobre pesos cuantizados: sirve como caso de estudio reproducible para investigar el impacto del redondeo adicional al fusionar adaptadores en atención de 8 bits.
- Evaluación de decodificación especulativa: al preservar el borrador DSpark sin reentrenar, permite medir cómo varía la tasa de aceptación tras la fusión.
- Pruebas de pipelines de agentes: útil para validar la integración del agente Pi en flujos multi-paso antes de comprometerse con un despliegue en producción.
- Investigación sobre modelos sin censura: el linaje "Uncensored" del modelo base lo hace adecuado para estudiar el comportamiento de modelos con filtros reducidos, siempre con las cautelas éticas correspondientes.
- Desarrollo y depuración de servidores oMLX: como checkpoint autónomo, facilita probar la carga de modelos MLX cuantizados sin dependencias de adaptadores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se ha ejecutado ninguna generación MLX, prueba de aceptación especulativa, tool-call ni benchmark de codificación, y que los resultados del modelo original no se transfieren automáticamente a este checkpoint fusionado.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 18,8 GB en pesos de 8 bits, por lo que se requiere al menos esa cantidad de memoria unificada más el overhead de inferencia.
- GPU recomendadas: el checkpoint es específico de MLX, por lo que está orientado a Apple Silicon (series M1/M2/M3/M4 con memoria unificada suficiente); no se indica soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: potencialmente en equipos Apple Silicon con 24 GB o más de memoria unificada, aunque no se confirma en la información disponible.
- Opciones de despliegue: servidor oMLX (versión 0.8.1 o superior, con soporte para Inkling 2). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-pi-oQ8-mtp (este) | 26,39 B | no disponible | Apache 2.0 | safetensors MLX 8-bit | LoRA Pi fusionado, sin benchmarks |
| TokenAI-zer/Inkling-2-Mini-Uncensored-oQ8-mtp | no disponible | no disponible | no disponible | MLX 8-bit | Modelo base de la fusión, sin adaptador Pi |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo original de Thinking Machines |
| harness-hub/Inkling-2-Mini-pi-adapted-preview | no disponible | no disponible | no disponible | no disponible | Adaptador Pi en formato LoRA separado |

## Limitaciones y advertencias

- No se ha ejecutado ninguna prueba de generación, aceptación especulativa, tool-call ni benchmark de codificación sobre este checkpoint; la validación se limita a comprobaciones estructurales y numéricas en CPU.
- La fusión directa sobre pesos cuantizados introduce redondeo adicional y no se repitió la calibración del origen, lo que puede degradar la calidad respecto al modelo base.
- El borrador DSpark no se reentrenó, por lo que la tasa de aceptación de la decodificación especulativa puede diferir de la original.
- Los resultados de benchmarks del modelo original no son aplicables automáticamente a esta fusión.
- El adaptador se entrenó con razonamiento desactivado; su comportamiento con razonamiento activo no está validado.
- El linaje "Uncensored" implica filtros de seguridad reducidos, con el consiguiente riesgo de generar contenido inapropiado; requiere supervisión en producción.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas soportados y longitud de contexto no documentados.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la atribución del modelo original de Thinking Machines.
- Específico de MLX/oMLX; no hay evidencia de compatibilidad con otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/cowWhySo/Inkling-2-Mini-Uncensored-pi-oQ8-mtp
- Cuantización de origen: https://huggingface.co/TokenAI-zer/Inkling-2-Mini-Uncensored-oQ8-mtp/tree/9bdd681d27c656327b366c3b782529e3ba62e3c8
- Adaptador Pi: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview/tree/7788a5325f3223440e2812a02ecc7759f77f344a
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- oMLX: https://github.com/jundot/omlx
- Agente Pi: https://github.com/earendil-works/pi
