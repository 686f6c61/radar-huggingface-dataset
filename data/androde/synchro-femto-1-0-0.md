# Androde/Synchro-femto-1.0.0

## Resumen

Androde/Synchro-femto-1.0.0 es un modelo de generacion de texto de caracter experimental publicado por el autor Androde, orientado a la generacion de texto en frances e ingles y a la generacion de codigo. Se distribuye como un paquete de pesos Safetensors en BF16 con nombres de tensores anonimizados, lo que exige un cargador compatible con esa convencion. El modelo cuenta con 59.731.200 parametros publicados y una ventana de contexto de 1.024 tokens.

El modelo se presenta como una version "femto" de la familia Synchro, construida con la herramienta Synchro Studio del propio autor. Su relevancia es limitada: se trata de un artefacto de investigacion temprana, con 192 descargas y ningun "like" en el momento de la consulta, y los propios ejemplos de la model card muestran salidas incoherentes (por ejemplo, completar "La capitale de la France est" con "le roi des Francs, à la fin").

La ficha se redacta a partir de la informacion disponible en el Hub y en la model card; los datos no publicados se indican explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se especifica en la model card; los pesos son Safetensors BF16) |
| Parametros totales | 59.731.200 |
| Parametros activos | no disponible (la model card indica 59.731.200 parametros activos por token de texto, por lo que no parece ser un modelo MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos BF16) |
| Idiomas soportados | frances, ingles y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, nombres de tensores anonimizados) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo: no se especifica si es un transformer denso, una variante hibrida ni el tipo de atencion empleado. La unica informacion estructural disponible es que se trata de un modelo denso de 59.731.200 parametros (todos activos por token de texto) con una ventana de contexto de 1.024 tokens.

Tampoco se publican datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset, proporciones de frances, ingles y codigo) ni sobre el proceso de alineacion (RLHF, DPO u otros). El unico dato de entrenamiento disponible es el BPB final de validacion del run, 0.7691, que la model card indica que proviene de la validacion del propio entrenamiento. Los pesos se distribuyen con nombres de tensores anonimizados, lo que implica que la carga requiere un cargador compatible con esa convencion y dificulta la inspeccion de la arquitectura a partir del paquete.

## Capacidades

- Generacion de texto en frances e ingles.
- Generacion de codigo, aunque la model card advierte explicitamente de que el codigo generado puede ser incorrecto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de razonamiento (etiquetas think) ni capacidades de vision o audio.
- Capacidad multilingue limitada a frances, ingles y codigo segun los metadatos del Hub.

## Casos de uso

- Experimentacion e investigacion sobre modelos de muy baja escala: el modelo es adecuado como banco de pruebas para estudiar el comportamiento de modelos de ~60M de parametros en tareas de generacion de texto, sin expectativas de calidad de produccion.
- Evaluacion de pipelines de carga de pesos anonimizados: sirve para validar cargadores personalizados que soporten la convencion de nombres de tensores del paquete Safetensors.
- Pruebas de infraestructura de inferencia en entornos con recursos muy limitados: con 59,7M de parametros en BF16, el modelo ocupa aproximadamente 0,12 GB en pesos, por lo que puede cargarse en CPU o en GPU de gama baja para validar despliegues (por ejemplo, servidores de inferencia o scripts de generacion).
- Generacion de texto en frances para prototipos internos sin requisitos de exactitud: util como punto de partida para comparar con modelos mayores en tareas de continuacion de texto, siempre con revision humana.
- Completado de fragmentos de codigo en entornos de prueba: la model card incluye un ejemplo de completado de una funcion Python, aunque advierte de que el resultado puede ser incorrecto, por lo que solo es apto para experimentacion.
- Estudio de curvas de entrenamiento y metricas BPB: el valor de validacion publicado (0.7691) permite comparar runs dentro de la misma familia Synchro o frente a otros modelos de escala similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es el BPB final de validacion de 0.7691, que la model card atribuye a la validacion del run de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,12 GB en BF16 (59.731.200 parametros x 2 bytes), mas el espacio de activaciones y la cache KV para 1.024 tokens de contexto; en la practica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo, series RTX 30/40) o incluso CPU es suficiente.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: no se documentan opciones especificas. Dado que los pesos usan nombres de tensores anonimizados, se requiere un cargador compatible con esa convencion; no consta soporte directo en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor. A modo de referencia estructural, se comparan caracteristicas declaradas con modelos de escala similar; los datos de rendimiento de los alternativos no se han verificado en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Androde/Synchro-femto-1.0.0 | 59.731.200 | 1.024 tokens | Apache 2.0 | Safetensors BF16 (tensores anonimizados) | Experimental; sin benchmarks publicados |
| Modelos de ~60M de parametros de la familia GPT-2 (por ejemplo, distilgpt2) | ~82M | 1.024 tokens | MIT / Apache 2.0 segun variante | Safetensors / PyTorch | Modelos consolidados con amplio soporte en herramientas de inferencia |
| Modelos de ~50-70M de parametros para frances (por ejemplo, variantes pequenas de modelos franceses) | ~50-70M | variable | variable | Safetensors | No disponible verificacion en esta ficha |

## Limitaciones y advertencias

- Modelo experimental: la propia model card advierte de que las respuestas pueden contener alucinaciones y de que el codigo generado puede ser incorrecto.
- Los ejemplos publicados en la model card muestran salidas incoherentes ("La capitale de la France est" completado con "le roi des Francs, à la fin"), lo que indica una calidad muy baja incluso en tareas triviales.
- Ventana de contexto muy limitada (1.024 tokens), insuficiente para tareas que requieran contexto largo.
- Cobertura linguistica restringida a frances, ingles y codigo; no se documenta soporte de castellano.
- Los pesos usan nombres de tensores anonimizados, lo que exige un cargador compatible y complica el uso con herramientas estandar.
- No se documentan datos de entrenamiento ni proceso de alineacion, por lo que no es posible evaluar sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia, pero la calidad del modelo lo desaconseja para produccion.
- No apto para produccion: sin benchmarks, sin soporte documentado en frameworks de inferencia y con ejemplos de salida incorrectos.

## Enlaces

- Hugging Face: https://huggingface.co/Androde/Synchro-femto-1.0.0
- Repositorio Synchro Studio (enlazado desde la model card): https://github.com/androdes/Synchro
