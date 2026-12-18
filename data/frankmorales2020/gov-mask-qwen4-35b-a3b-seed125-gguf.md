# frankmorales2020/gov-mask-qwen4-35b-a3b-seed125-gguf

## Resumen

`gov-mask-qwen4-35b-a3b-seed125-gguf` es un modelo derivado de Qwen/Qwen4-35B-A3B publicado por el usuario frankmorales2020. Se trata de un ajuste mediante la tecnica "gov_mask", que fusiona unidades aprendidas (64 unidades por tarea, para las tareas A a E) dentro de los expertos compartidos de las capas 34 a 39 del modelo base, sin emplear LoRA ni PEFT. El resultado se distribuye en formato GGUF con cuantizacion Q8_0 (unos 60 GB), y esta pensado para tareas de ciberseguridad, concretamente la deteccion de anomalias en logs BGL (tarea E).

El modelo conserva la arquitectura del Qwen4-35B-A3B original (MoE de aproximadamente 56.376.690.560 parametros totales segun los metadatos del Hub), pero la fusion activa las unidades de las cinco tareas para cualquier entrada, por lo que el fichero GGUF solo es exacto para la tarea E. Las cabezas de clasificacion (float32, sobre `layer_norm([mean ; last token])` del estado oculto final) se distribuyen por separado en `gov_mask_heads.pt`; el GGUF por si solo es un modelo de lenguaje, no un clasificador.

Su relevancia es limitada y de investigacion: es un experimento de aprendizaje continuo con un unico seed, sin validacion en llama.cpp ni en las tareas A a D, y con cero descargas y cero likes en el momento de la consulta. No debe considerarse una solucion completa de ciberseguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen/Qwen4-35B-A3B, con unidades gov_mask fusionadas en expertos compartidos de capas 34-39) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (Q8_0, ~60 GB) y cabezas de clasificacion en PyTorch (`gov_mask_heads.pt`, float32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de aproximadamente 56.376 millones de parametros totales. Sobre esa base se aplica la tecnica gov_mask: se aprenden 64 unidades por tarea para cada una de las tareas A a E y se fusionan en los expertos compartidos de las capas 34 a 39. No se usa LoRA ni PEFT. El autor indica que, en modo con identificador de tarea, la garantia por tarea de olvido cero requiere la vista por tarea en PyTorch; al fusionar las cinco tareas en un unico fichero, las unidades de todas las tareas quedan activas para cualquier entrada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La unica evaluacion reportada es la de la cabeza de la tarea E sobre los estados ocultos del GGUF usando la libreria gguf-tpu (JAX, int8, GPU): 100,00 sobre 250 textos reservados, igual que en la ejecucion en PyTorch. No se verifico llama.cpp, ni las tareas A a D con este fichero, ni entradas adversariales.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub), heredada del modelo base Qwen4-35B-A3B.
- Clasificacion de anomalias en logs BGL (tarea E) mediante la cabeza lineal separada `gov_mask_heads.pt`, aplicada sobre `layer_norm([mean ; last token])` del estado oculto final.
- Capacidad de clasificacion para las tareas A a D: no verificada con este fichero GGUF; el autor indica que requiere la vista por tarea en PyTorch.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Deteccion de anomalias en logs BGL: el modelo, combinado con `gov_mask_heads.pt`, clasifica textos de logs BGL como anomalos o normales; es el unico caso verificado por el autor (100,00 sobre 250 textos reservados en gguf-tpu).
- Investigacion en aprendizaje continuo: sirve como artefacto reproducible para estudiar la fusion de unidades gov_mask en expertos compartidos de un MoE y comparar el comportamiento frente a la vista por tarea en PyTorch.
- Evaluacion de tecnicas de cuantizacion: el fichero Q8_0 permite comprobar si la cuantizacion preserva el rendimiento de la cabeza de clasificacion respecto a la ejecucion en PyTorch, replicando el experimento del autor con gguf-tpu.
- Generacion de texto de proposito general: al ser el modelo base un LLM conversacional, puede usarse como modelo de chat en entornos de investigacion, aunque sin garantias de calidad especificas para este derivado.
- Pruebas de robustez adversarial: el autor senala que no se han comprobado entradas adversariales, por lo que el modelo es un candidato para estudiar la degradacion de la clasificacion bajo ataques.
- Linea base en experimentos de ciberseguridad: puede emplearse como referencia para comparar otros clasificadores de logs o variantes de gov_mask con distintos seeds.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Condiciones |
|---|---|---|
| Tarea E (anomalias BGL), cabeza sobre estados ocultos del GGUF | 100,00 sobre 250 textos reservados | gguf-tpu (JAX, int8, GPU), un seed |
| Tarea E en PyTorch | 100,00 sobre 250 textos reservados | Mismo conjunto, segun el autor |
| Tareas A a D con este GGUF | No verificado | No disponible |
| llama.cpp | No verificado | No disponible |
| Entradas adversariales | No verificado | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q8_0 ocupa aproximadamente 60 GB, por lo que se necesita al menos esa cantidad de memoria (GPU o memoria unificada) para cargarlo completo; no se dispone de estimaciones para otras cuantizaciones.
- GPU recomendadas: no disponible en la informacion proporcionada; el autor solo menciona ejecucion con gguf-tpu (JAX, int8, GPU) sin especificar modelo de GPU.
- Cabe en GPU de consumo: no disponible; 60 GB supera la VRAM de las GPU de consumo habituales.
- Opciones de despliegue: GGUF con gguf-tpu (verificado por el autor); llama.cpp no verificado; vLLM, Ollama y TGI no disponibles en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gov-mask-qwen4-35b-a3b-seed125-gguf | 56.376.690.560 | no disponible | 100,00 en tarea E (250 textos, gguf-tpu) | no disponible | GGUF Q8_0 (~60 GB) |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras variantes gov_mask | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria; la informacion proporcionada solo menciona el modelo base Qwen/Qwen4-35B-A3B sin sus especificaciones detalladas.

## Limitaciones y advertencias

- Un solo seed (125) y un unico modo de operacion (task-ID); no hay evidencia de generalizacion a otros seeds.
- La fusion activa las unidades de las cinco tareas para cualquier entrada: el fichero GGUF solo es exacto para la tarea E; con identificador de tarea, la garantia de olvido cero requiere la vista por tarea en PyTorch.
- El GGUF por si solo es un modelo de lenguaje, no un clasificador; la clasificacion exige cargar por separado `gov_mask_heads.pt`.
- No verificado en llama.cpp, ni en las tareas A a D con este fichero, ni con entradas adversariales.
- Es un clasificador de investigacion, no una solucion completa de ciberseguridad, segun el propio autor.
- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- Idiomas y sesgos conocidos: no disponibles.
- Riesgo de alucinacion en generacion de texto: no evaluado en la informacion proporcionada.
- Repositorio con cero descargas y cero likes en el momento de la consulta; sin senales de mantenimiento o validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/frankmorales2020/gov-mask-qwen4-35b-a3b-seed125-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
