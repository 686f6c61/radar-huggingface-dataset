# mradermacher/Inkling-2-Mini-pi-adapted-abliterated-GGUF

## Resumen

Inkling-2-Mini-pi-adapted-abliterated-GGUF es una cuantizacion estatica en formato GGUF del modelo base Inkling-2-Mini-pi-adapted-abliterated, publicado por el usuario mradermacher. Se trata de un modelo de lenguaje de pequeno tamano (318.256.128 parametros, aproximadamente 318 millones) que ha sido sometido a un proceso de "abliteration", una tecnica de modificacion de pesos orientada a eliminar los mecanismos de rechazo alineados del modelo original. La adaptacion "pi" hace referencia a un ajuste fino adicional sobre el modelo base.

El modelo se distribuye exclusivamente en formato GGUF cuantizado, lo que lo hace directamente consumible por herramientas de inferencia local como llama.cpp u Ollama. Con un tamano de repositorio de 1.0 GB y un conjunto de cuantizaciones que abarca desde Q2_K hasta Q8_0, esta pensado para ejecucion en hardware de consumo, incluso en equipos con recursos limitados.

La relevancia de esta ficha es limitada en terminos de documentacion: el autor no proporciona model card descriptiva, pipeline, licencia ni idiomas soportados. Se trata de un artefacto de cuantizacion derivado, no de un modelo original con documentacion tecnica propia, por lo que muchos parametros deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido por el formato GGUF y el tamano) |
| Parametros totales | 318.256.128 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo original. Por el tamano (318 millones de parametros) y el formato de distribucion (GGUF con cuantizaciones K-quant e IQ4_XS), se trata con alta probabilidad de un transformer decoder-only de escala pequena, pero el autor de la cuantizacion no documenta la arquitectura, el numero de capas, las dimensiones ocultas ni el mecanismo de atencion.

Respecto al entrenamiento, la model card unicamente indica que estos pesos son cuantizaciones estaticas del modelo prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated. No se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El sufijo "abliterated" indica que el modelo ha pasado por un proceso de abliteration, que tipicamente consiste en identificar la direccion en el espacio de activaciones asociada al rechazo y proyectarla fuera de los pesos, de modo que el modelo deja de negarse a responder ciertas peticiones. El sufijo "pi-adapted" sugiere un ajuste fino adicional, pero su naturaleza no esta documentada.

## Capacidades

- Generacion de texto autoregresiva basica, condicionada por la arquitectura subyacente no documentada.
- Razonamiento y conocimiento general limitados por el tamano del modelo (318 millones de parametros).
- Capacidad de seguir instrucciones presumiblemente presente, dado el proceso de ajuste fino implicito en "adapted", aunque no verificable con la informacion disponible.
- Comportamiento "abliterated": se espera una reduccion de los rechazos ante peticiones que el modelo original declinaria, si bien el alcance exacto no esta documentado.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Experimentacion con tecnicas de abliteration: el modelo permite estudiar en local como la modificacion de pesos afecta al comportamiento de rechazo en un modelo pequeno, comparando las distintas cuantizaciones disponibles.
- Inferencia en hardware muy limitado: con 318 millones de parametros y cuantizaciones desde Q2_K, puede ejecutarse en CPU o en GPUs de gama baja para pruebas de concepto de generacion de texto.
- Pruebas de pipelines GGUF: sirve como modelo de juguete para validar integraciones con llama.cpp, Ollama u otros runners antes de desplegar modelos mayores.
- Investigacion sobre seguridad y alineacion: al ser un modelo abliterated, es util para estudiar los limites de las tecnicas de rechazo y su robustez frente a modificaciones de pesos.
- Generacion de texto creativo de baja exigencia: tareas de completado o redaccion breve donde la calidad del modelo grande no es critica y prima la ejecucion local.
- Benchmarking de cuantizaciones: las doce variantes publicadas permiten medir el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cuantizaciones Q2_K y Q3_K_S; en torno a 1 GB en Q8_0; aproximadamente 0,7 GB en f16 (318 millones de parametros a 16 bits).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; tambien viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en placas integradas con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; por el tamano, se espera una velocidad alta en CPU y muy alta en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted-abliterated-GGUF | 318 M | no disponible | no disponible | GGUF |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M-Instruct | 362 M | 8 192 | Apache 2.0 | safetensors, GGUF |
| Gemma-2-270M | 270 M | 8 192 | Gemma Terms | safetensors, GGUF |

La comparativa es orientativa: los modelos alternativos cuentan con documentacion publica, benchmarks y licencias claras, mientras que el modelo de esta ficha carece de esa informacion. En tamano, se situa en la misma liga que SmolLM2-360M y Gemma-2-270M.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no hay informacion sobre arquitectura, datos de entrenamiento, licencia ni idiomas.
- Licencia no disponible: no se puede garantizar el uso comercial ni la redistribucion; el modelo base podria tener restricciones no declaradas.
- El proceso de abliteration elimina o reduce los rechazos de seguridad, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado sin filtros.
- Riesgo elevado de alucinacion: con 318 millones de parametros, la fiabilidad factual es baja.
- Capacidad de razonamiento, codigo y matematicas muy limitada por el tamano.
- Sin datos de benchmarks: no es posible evaluar su calidad frente a alternativas.
- Contexto maximo desconocido: no se puede planificar su uso en tareas de contexto largo.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-06) en los metadatos, lo que resulta anomalo y sugiere posibles errores en la publicacion.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/Inkling-2-Mini-pi-adapted-abliterated-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated
