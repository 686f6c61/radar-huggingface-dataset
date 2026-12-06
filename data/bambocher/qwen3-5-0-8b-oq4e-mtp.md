# bambocher/Qwen3.5-0.8B-oQ4e-mtp

## Resumen

Qwen3.5-0.8B-oQ4e-mtp es una cuantización mixta del modelo Qwen3.5-0.8B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada a inferencia eficiente en Apple Silicon mediante MLX. El checkpoint incorpora tres componentes diferenciados: el modelo de lenguaje (0,752B parámetros lógicos), un codificador visual (0,101B) y una cabeza MTP (multi-token prediction) de 0,020B, lo que confirma que el modelo base es multimodal y soporta decodificación especulativa.

La relevancia de esta ficha radica en su formato: una cuantización mixta de precisión variable (oQ, del proyecto oMLX) que asigna distintos anchos de bit por tensor según su sensibilidad, logrando un promedio efectivo de 6,123 bits por peso sobre un total de 873.438.784 parámetros. El resultado es un checkpoint de apenas 0,623 GiB que conserva partes en BF16 (11,8% de los pesos) y el resto en 4, 5, 6 y 8 bits con grupos de 64.

Es, por tanto, una pieza pensada para ejecución local en hardware Apple con memoria unificada, no para despliegues en GPU de centro de datos. La información pública disponible es escasa: no hay model card del modelo base, ni benchmarks, ni declaración de licencia o idiomas en el repositorio de esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con cabeza MTP; pesos cuantizados con oQ (oMLX v0.7.3) |
| Parametros totales | 873.438.784 (0,873B): 0,752B lenguaje + 0,101B vision + 0,020B MTP |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64 (64,35% de pesos), 5-bit (21,29%), 6-bit (2,55%), 8-bit (0,004%), BF16 (11,82%); promedio 6,123 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repositorio | 2,0 GB (checkpoint efectivo 0,668 GB / 0,623 GiB) |
| Descargas / likes | 91 / 0 |
| Fechas | Creado 2026-08-17; actualizado 2026-11-01 (recuantizado con oMLX v0.7.3) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen3.5-0.8B, un transformer multimodal de la familia Qwen3.5. La presencia de un modulo de vision (0,101B parametros) y de una cabeza MTP (0,020B) indica que el modelo base acepta entradas de imagen y que fue entrenado con un objetivo de prediccion multi-token, habitual para habilitar decodificacion especulativa en inferencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que la model card de esta cuantizacion no los documenta.

La innovacion tecnica relevante aqui no esta en el entrenamiento sino en la cuantizacion. El esquema oQ de oMLX aplica precision mixta por tensor: los tensores menos sensibles se almacenan en 4 bits con grupo de 64, mientras que una fraccion pequena se mantiene en BF16 (0,103B parametros, 0,192 GiB) para preservar calidad. El desglose por componente muestra que el modelo de lenguaje ocupa 0,452 GB, la vision 0,201 GB y la cabeza MTP 0,015 GB. La recuantizacion de noviembre de 2026 con oMLX v0.7.3 sugiere que la version anterior tenia algun defecto o una asignacion de bits suboptima.

## Capacidades

- Generacion de texto y razonamiento en el modelo de lenguaje base (Qwen3.5-0.8B).
- Procesamiento de imagenes: el checkpoint incluye un modulo de vision de 0,101B parametros, por lo que se espera soporte de entrada visual, aunque la model card no detalla tareas concretas.
- Prediccion multi-token mediante la cabeza MTP, que permite decodificacion especulativa y por tanto mayor velocidad de generacion.
- Capacidades de codigo y matematicas: no documentadas en esta ficha; dependen del modelo base.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking: no disponible.

## Casos de uso

- Prototipado local en Mac: el checkpoint de 0,623 GiB se carga en memoria unificada de un Apple Silicon de gama media, permitiendo probar un modelo multimodal sin GPU dedicada.
- Aplicaciones de vision y texto en el dispositivo: clasificacion o descripcion de imagenes con un modelo de menos de mil millones de parametros, adecuado para demos y validacion de pipelines antes de escalar a modelos mayores.
- Generacion de texto de baja latencia en entornos sin conexion: util para asistentes embebidos o herramientas de escritorio donde no se puede depender de una API externa.
- Evaluacion de tecnicas de cuantizacion: sirve como banco de pruebas para comparar el esquema oQ de oMLX frente a cuantizaciones uniformes de 4 bits en terminos de perplejidad y calidad subjetiva.
- Investigacion sobre decodificacion especulativa: la cabeza MTP incluida permite experimentar con prediccion multi-token en MLX sin necesidad de entrenar el modelo desde cero.
- Fines educativos: ejemplo compacto de como se descompone un checkpoint multimodal en modulos de lenguaje, vision y MTP, con un desglose de almacenamiento documentado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la distribucion de bits y el almacenamiento por componente; no incluye MMLU, HumanEval, GSM8K ni metricas de vision.

## Requisitos de hardware

- VRAM o memoria unificada: el checkpoint ocupa 0,623 GiB, por lo que con overhead de ejecucion en MLX deberia funcionar en torno a 1-2 GB de memoria.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; la libreria declarada es mlx.
- GPU NVIDIA: no es el objetivo de este checkpoint; requeriria conversion a otro formato (por ejemplo GGUF) y no hay garantia de que las herramientas de conversion soporten el esquema oQ.
- Opciones de despliegue: MLX y oMLX (el autor de la cuantizacion); vLLM, llama.cpp, Ollama y TGI no estan soportados de forma nativa para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-oQ4e-mtp (este) | 0,873B (0,752B LM) | no disponible | safetensors MLX, cuantizacion mixta 6,12 bits/peso | no disponible | 91 descargas, 0 likes |
| Qwen3.5-0.8B (base) | 0,8B aprox. | no disponible | safetensors | no disponible | no verificada en esta ficha |
| Cuantizaciones uniformes 4-bit de modelos ~1B | ~1B | depende del base | GGUF, MLX | depende del base | amplia en Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No hay model card del modelo base en esta ficha, por lo que se desconocen sesgos, datos de entrenamiento y comportamiento en dominios sensibles.
- La licencia no esta declarada en el repositorio; antes de cualquier uso comercial hay que verificar la licencia del Qwen3.5-0.8B original.
- Con 0,8B parametros, la tasa de alucinacion y la profundidad de razonamiento seran limitadas en comparacion con modelos de mayor tamano; no es adecuado para tareas que exijan alta fiabilidad factual.
- La cuantizacion mixta puede degradar la calidad respecto al BF16 original, especialmente en tareas de vision o en el modulo MTP; no se han publicado evaluaciones que lo cuantifiquen.
- El checkpoint esta atado a MLX; no es portable directamente a ecosistemas CUDA sin conversion, y el esquema oQ puede no ser compatible con herramientas estandar.
- El autor es un particular (bambocher) y el modelo tiene 0 likes y 91 descargas: no hay validacion comunitaria ni garantia de mantenimiento.
- La fecha de actualizacion (2026-11-01) indica recuantizacion; versiones anteriores descargadas pueden diferir en calidad.
- No se declaran idiomas soportados, por lo que el rendimiento en castellano es incierto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bambocher/Qwen3.5-0.8B-oQ4e-mtp
- Proyecto oMLX (herramienta de cuantizacion oQ): https://github.com/jundot/omlx
- Modelo base Qwen3.5-0.8B: no disponible en la informacion proporcionada
- Paper, blog o demo oficial: no disponible en la informacion proporcionada
