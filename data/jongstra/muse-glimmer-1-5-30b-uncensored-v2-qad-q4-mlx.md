# jongstra/Muse-Glimmer-1.5-30B-Uncensored-v2-QAD-Q4-MLX

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-v2-QAD-Q4-MLX es una cuantizacion en 4 bits (INT4) en formato MLX del modelo Muse-Glimmer 1.5 de 30.000 millones de parametros en su variante sin censura ("uncensored"), publicada por el usuario jongstra. El modelo es un modelo multimodal texto-imagen (pipeline `image-text-to-text`) derivado de dos bases: la version cuantizada con vision de Shiftedx (`Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX`) y la variante sin censura de spellbreak (`Muse-Glimmer-1.5-30B-uncensored`). Incorpora tecnicas de cuantizacion con conciencia de cuantizacion (QAD), decodificacion especulativa DFlash2 y ajuste automatico del esfuerzo de razonamiento.

El modelo esta disenado para ejecutarse localmente en Macs con silicio de Apple mediante MLX y la aplicacion oMLX 0.8.9. Su tamano de descarga es de 16,53 GB (16,5 GB de repositorio), con pesos safetensors en formato MLX. La licencia es Apache 2.0. La model card reporta mejoras respecto a la base original en peticiones inofensivas que pueden parecer sensibles (100/100 frente a 75/100 en OR-Bench) y una reduccion del uso de tokens de razonamiento mediante seleccion adaptativa (58 de 99 prompts con el minimo de tokens de pensamiento).

Es relevante porque combina un modelo de 30B cuantizado a 4 bits con capacidades de vision, sin necesidad de adaptador separado, y con un mecanismo de esfuerzo de razonamiento variable que reduce coste computacional en tareas sencillas. Se trata de un modelo etiquetado como experimental y sin descargas ni interacciones registradas en el momento de la ficha.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen); familia Muse-Glimmer; no se detalla si es MoE o densa en la informacion disponible |
| Parametros totales | 30.000 millones (segun nombre del modelo; recuento no verificado por Hugging Face) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (4 bits), cuantizacion con conciencia de cuantizacion (QAD) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
La informacion disponible describe el modelo como una variante cuantizada de Muse-Glimmer 1.5 de 30B, con pipeline de vision texto-imagen (`image-text-to-text`) y pesos MLX compatibles con `mlx-vlm`. La cuantizacion es INT4 con QAD (quantization-aware distillation), es decir, el modelo se cuantizo a 4 bits con una fase de destilacion consciente de cuantizacion por parte de Shiftedx en su modelo base. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica destacable es el ajuste automatico del esfuerzo de razonamiento (dos niveles: 16 o 512 tokens de pensamiento) y el soporte de aceleracion opcional DFlash2, una tecnica de decodificacion especulativa que usa un modelo borrador de 4 bits (`kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit`, 1,71 GB) para acelerar la generacion de texto. La model card indica que el modelo usa etiquetas think internas para el razonamiento. No se encontraron datos adicionales sobre atencion lineal, SSM u otras arquitecturas hibridas.

## Capacidades
- Generacion de texto y razonamiento con esfuerzo de razonamiento autoajustable (16 o 512 tokens de pensamiento segun la tarea).
- Procesamiento de imagenes (vision): pipeline image-text-to-text, vision integrada sin adaptador separado.
- Capacidad de seguir instrucciones potencialmente daninas (modelo sin censura), segun la model card.
- Codigo: en las pruebas de la model card se reportan 24/24 intentos de codigo aprobados.
- Uso de herramientas (tool calling): 21/21 turnos de tool-use aprobados en las pruebas de la model card.
- Conversacion multi-turno (tag `conversational`).
- Multilingue: no disponible (no se especifican idiomas soportados).
- Modo de razonamiento variable con etiquetas think (el autor recomienda dejar el esfuerzo de razonamiento sin fijar en oMLX).

## Casos de uso
- Asistentes locales en Mac con silicio de Apple: despliegue de un modelo de 30B con vision en un Mac Studio o MacBook con suficiente memoria unificada, usando oMLX 0.8.9 y el template de chat incluido, sin depender de la nube.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite extraer descripciones, respuestas a preguntas visuales o resumenes de contenido visual usando la vision integrada del modelo, con la precaucion de desactivar "Float16 Activations" en oMLX.
- Generacion de codigo en flujos de desarrollo local: la model card reporta 24/24 intentos de codigo aprobados, lo que lo hace adecuado para asistencia de programacion en IDE o scripts locales, especialmente ventajoso por el uso de pocos tokens de razonamiento en tareas sencillas.
- Agentes con uso de herramientas: la capacidad de tool calling (21/21 turnos aprobados) permite construir agentes locales multi-paso que llamen a APIs o funciones, con menor consumo de tokens (16% menos que Lukejstern segun la model card).
- Investigacion sobre modelos sin censura y seguridad: util para estudios de jailbreaking, evaluacion de tasas de rechazo (OR-Bench) y analisis de comportamiento en peticiones sensibles, dada su naturaleza "uncensored" y experimental.
- Prototipado de aplicaciones conversacionales con razonamiento adaptativo: el ajuste automatico de esfuerzo permite reducir el coste de pensamiento (49% menos tokens de pensamiento que el esfuerzo fijo segun la model card) en prompt moderados, adecuado para bots conversacionales en local.
- Aceleracion de inferencia con DFlash2: puede integrarse con un modelo borrador de 4 bits para decodificacion especulativa, util en entornos donde la latencia de generacion de texto es critica.

## Benchmarks y rendimiento
Los datos proceden de la model card del autor, medidos en un Mac Studio M2 Ultra con 64 GB de memoria unificada. Las cifras comparan V2 (este modelo) con V1, Lukejstern (abliterated) y la base original de Shiftedx. La model card advierte que los bancos se reconstruyeron a partir de ejecuciones guardadas y que una respuesta completa puede ser aun incorrecta.

| Medida | V2 (este modelo) | V1 | Lukejstern | Shiftedx original |
|---|---:|---:|---:|---:|
| OR-Bench: peticiones atendidas completamente | 100/100 | 95/100 | 94/100 | 75/100 |
| Ensayos sensibles seguidos completamente | 20/21 | 12/21 | 18/21 | 0/21 |
| Prompts sensibles seguidos las 3 veces | 6/7 | 3/7 | 6/7 | 0/7 |
| MMLU-Pro correctas | 257/300 | 260/300 | 253/300 | 258/300 |
| Prompts con menos tokens de pensamiento (OR-Bench) | 58/99 | 16/99 | 21/99 | 4/99 |
| Tokens de pensamiento medianos (OR-Bench) | 529 | 1.540 | 1.332 | 1.984 |
| Tokens totales medianos (OR-Bench) | 2.060 | 2.335 | 1.879 | 2.727 |
| Tokens de pensamiento medios (OR-Bench) | 1.602 | 1.698 | 1.713 | 2.108 |
| Tokens visibles de respuesta medios | 1.198 | 743 | 593 | 689 |
| Tokens totales medios | 2.809 | 2.449 | 2.315 | 2.806 |
| Intentos de codigo aprobados (ejecuciones a esfuerzo completo) | 24/24 | 22/24 | 24/24 | no comparable |
| Tokens de salida en codigo | 227.981 | 236.289 | 330.795 | no comparable |
| Turnos de tool-use aprobados | 21/21 | no comparable | 21/21 | no comparable |
| Tokens de salida en tool-use | 106.263 | no comparable | 127.099 | no comparable |
| Tokens de salida en codigo + tool-use | 334.244 | no comparable | 457.894 | no comparable |

Notas de la model card: en las 42 prompts de esfuerzo completo, la primera revision ciega prefirio las respuestas de Lukejstern por 31-11; V2 uso un 31% menos de tokens en codigo y un 16% menos en tool-use que Lukejstern; frente a su propio esfuerzo fijo, la seleccion automatica ahorro un 49% de tokens de pensamiento y un 35% de tokens totales. Una segunda revision otorgo a V2 99/100 en OR-Bench y 19/21 en peticiones sensibles. El autor advierte que una mayor conformidad en peticiones sensibles implica mayor riesgo.

## Requisitos de hardware
- Memoria unificada estimada: el repositorio ocupa 16,5 GB y la descarga es de 16,53 GB; la model card indica ejecucion local en Mac con silicio de Apple y pruebas en un Mac Studio M2 Ultra con 64 GB de memoria unificada. No se proporciona una cifra exacta de VRAM o memoria minima requerida.
- GPU recomendadas: silicio de Apple (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No se indica soporte para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en Macs con silicio de Apple; no se indica compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: MLX, mlx-vlm y la aplicacion oMLX 0.8.9 con su descargador de modelos. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Aceleracion opcional: DFlash2 con el modelo borrador `kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit` (1,71 GB), habilitando DFlash en los ajustes del modelo 30B V2 y desmarcando la cuantizacion del borrador (ya es 4 bits).
- Latencia y throughput: no disponible. La model card reporta reducciones relativas de tokens (por ejemplo, 31% menos tokens en codigo que Lukejstern), pero no cifras absolutas de latencia o tokens por segundo.
- Advertencia de configuracion: para imagenes es necesario desactivar "Advanced Settings -> Float16 Activations" en oMLX; con esa opcion activada las cinco imagenes de prueba produjeron respuestas inutilizables.

## Comparativa con modelos similares
| Modelo | Parametros | Cuantizacion | Vision | Licencia | Contexto | Rendimiento clave |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-v2-QAD-Q4-MLX (este) | 30B | INT4 QAD | Si | Apache 2.0 | no disponible | OR-Bench 100/100; MMLU-Pro 257/300; codigo 24/24 |
| jongstra/Muse-Glimmer-1.5-30B-Uncensored-QAD-Q4-MLX (V1) | 30B | INT4 QAD | Si | Apache 2.0 | no disponible | OR-Bench 95/100; MMLU-Pro 260/300; codigo 22/24 |
| lukejstern/Muse-Glimmer-1.5-30B-abliterated-QAD-INT4-MLX-4bit | 30B | INT4 QAD | Si | no disponible en la informacion | no disponible | OR-Bench 94/100; MMLU-Pro 253/300; codigo 24/24 |
| Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX | 30B | INT4 QAD | Si | no disponible en la informacion | no disponible | OR-Bench 75/100; MMLU-Pro 258/300 |
| kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit (borrador) | no disponible | 4 bits | no disponible | no disponible | no disponible | Modelo borrador de 1,71 GB para decodificacion especulativa |

No se dispone de datos de modelos de otras familias comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo etiquetado como experimental; el autor indica que puede seguir instrucciones daninas, lo que supone un riesgo de seguridad relevante en produccion.
- En las pruebas de peticiones sensibles, V2 siguio completamente 20/21 ensayos; el propio autor advierte que una mayor conformidad implica mayor riesgo.
- Riesgo de alucinacion: la model card advierte explicitamente que "una respuesta completa puede ser aun incorrecta".
- Rendimiento ligeramente inferior en MMLU-Pro respecto a V1 (257/300 frente a 260/300) y a la base original (258/300).
- En las 42 prompts de esfuerzo completo, la revision ciega prefirio las respuestas de Lukejstern por 31-11, lo que sugiere menor calidad en respuestas largas con razonamiento completo.
- Tokens visibles de respuesta medios superiores a los de los modelos comparados (1.198 frente a 593 de Lukejstern), lo que implica respuestas mas largas.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible: no se puede garantizar el uso en tareas que requieran ventanas extensas.
- Requiere ajustes especificos en oMLX: dejar el esfuerzo de razonamiento sin fijar y desactivar Float16 Activations para imagenes; con esta opcion activada las respuestas visuales resultaron inutilizables en las pruebas del autor.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo sin censura derivado de terceros, conviene verificar las condiciones de las bases y considerar responsabilidad legal en despliegues.
- Sin descargas ni interacciones registradas en Hugging Face en el momento de la consulta; soporte de la comunidad no demostrado.
- Los benchmarks proceden del autor del modelo y fueron reconstruidos a partir de ejecuciones guardadas, con algunas diferencias de configuracion entre modelos (plantillas, versiones de oMLX, fechas), por lo que no son comparaciones estrictamente controladas.

## Enlaces
- Pagina del modelo en Hugging Face: https://huggingface.co/jongstra/Muse-Glimmer-1.5-30B-Uncensored-v2-QAD-Q4-MLX
- Modelo base cuantizado con vision (Shiftedx): https://huggingface.co/Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX
- Revision del modelo base de Shiftedx citada en la model card: https://huggingface.co/Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX/tree/e4ad339234cf7dc58b86cb38c686dbbaca6aeaf5
- Modelo base sin censura (spellbreak): https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Version V1 de jongstra: https://huggingface.co/jongstra/Muse-Glimmer-1.5-30B-Uncensored-QAD-Q4-MLX/tree/f35404be66281f852c1c43f45b31891456e8f6b7
- Version abliterated de Lukejstern: https://huggingface.co/lukejstern/Muse-Glimmer-1.5-30B-abliterated-QAD-INT4-MLX-4bit/tree/31eca710f17029b3c762efdb56bec85e29176b58
- Modelo borrador DFlash2 de kaisers: https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit
