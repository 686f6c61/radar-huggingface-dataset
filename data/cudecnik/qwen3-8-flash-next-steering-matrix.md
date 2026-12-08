# Cudecnik/Qwen3.8-Flash-Next-steering-matrix

## Resumen

Qwen3.8-Flash-Next-steering-matrix es un repositorio de vectores de control (steering vectors) para el modelo Qwen3.8-Flash-Next de Qwen, publicado por el usuario Cudecnik. No contiene pesos del modelo: aloja ficheros GGUF de 0,4-0,5 MiB que codifican ejes de comportamiento (longitud de respuesta, idioma, registro, rechazo) y que se suman a las señales internas del modelo en tiempo de inferencia mediante un coeficiente de escala. El modelo base es un MoE híbrido experimental de 48 capas, 12 con atención completa y 36 con atención lineal (Gated DeltaNet), 512 expertos con 10 enrutados y 1 compartido activos por token, y 125 mil millones de parámetros totales de los que 6 mil millones están activos.

La relevancia de esta publicacion es metodologica: propone sustituir fine-tunes especificos (por ejemplo, variantes abliterated para eliminar el rechazo) por un fichero externo, verificable con checksum, medible y desactivable con escala cero, sin modificar los pesos de forma irreversible. El autor documenta calibracion de dosis, evaluacion ciega y resultados negativos explicitos, ademas de una comparacion directa frente a prompts de sistema.

La licencia del repositorio de vectores es CC BY 4.0, pero el vector de verbosidad referenciado es de terceros (MonumentalSystems, Apache 2.0) y queda fuera de esa licencia. El modelo base se distribuye por separado y sus terminos no se cubren en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido: 48 capas (12 atencion completa, 36 atencion lineal Gated DeltaNet), 512 expertos, 10 enrutados + 1 compartido activos por token |
| Parametros totales | 125 mil millones (modelo base); el repositorio de vectores no contiene pesos (120.320 parametros reportados por safetensors corresponden a los tensores del vector) |
| Parametros activos | 6 mil millones (modelo base, sin contar n-gramas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | los vectores funcionan con cualquier cuantizacion del modelo base; el repositorio solo publica GGUF de los vectores |
| Idiomas soportados | en (segun la model card del repositorio) |
| Licencia | cc-by-4.0 para los vectores; el vector de verbosidad es de terceros (Apache 2.0) |
| Formato de pesos | GGUF (vectores de control), config.json, checksums; sin pesos del modelo |

## Arquitectura y entrenamiento

Los vectores se construyen como la diferencia entre las senales internas medias del modelo ante respuestas en dos estilos opuestos, un metodo previo al autor (referencias arXiv 2308.10248, 2312.06681 y 2406.11717). El autor aporta la verificacion practica y la combinacion de ejes con preregistro, vectores de control y evaluacion ciega. Las grabaciones de activaciones usadas para construir los vectores estan publicadas en el dataset Cudecnik/Qwen3.8-Flash-Next-steering-activations.

El modelo base, Qwen3.8-Flash-Next, es una preview experimental de Qwen con arquitectura MoE hibrida que combina atencion completa y atencion lineal Gated DeltaNet. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Los vectores se aplican en tiempo de ejecucion sumando el vector a las activaciones internas con un coeficiente de escala; con escala cero el comportamiento es identico bit a bit a no cargar el vector. El coste medido es de 1,4-3,3 % de velocidad de decodificacion.

## Capacidades

- Modificacion del comportamiento del modelo base sin reentrenar: longitud de respuesta, idioma, registro y rechazo.
- Ajuste de dosis por pasos mediante un unico parametro de escala.
- Combinacion de varios vectores y dosis para reproducir el efecto de un fine-tune (por ejemplo, razonamiento mas corto y rechazo eliminado, como en Swift 1.5).
- Eliminacion de rechazo por proyeccion, sin mantener varias copias de pesos del modelo.
- Ajuste de tono, estilo y personaje en escenarios de role-play, reutilizando el mismo fichero en distintos contextos.
- Vector de verbosidad de terceros para acortar o alargar respuestas mas alla de los niveles minimo y maximo de razonamiento del modelo.
- Verificabilidad: checksum y forma de los tensores comprobables; desactivacion limpia con escala cero.
- No incluye tool calling, vision, audio ni capacidades multimodales propias; las capacidades funcionales son las del modelo base.

## Casos de uso

- Despliegue de una unica instancia del modelo base con perfiles de comportamiento conmutables por peticion: cargar o descargar vectores con distintas escalas permite servir variantes de estilo sin duplicar pesos ni VRAM.
- Control de longitud en produccion: aplicar el vector de verbosidad de terceros con escala negativa para respuestas de resumen o clasificacion mas breves, o con escala positiva para documentacion extensa, ajustando la dosis por debajo del umbral de rotura (dosis relativa inferior a 0,03 sin bucles en 260 generaciones; desde 0,045 aparecen signos de rotura en el 48 % de las generaciones).
- Investigacion en interpretabilidad: usar los vectores y las grabaciones de activaciones publicadas para estudiar como se representan ejes de comportamiento en un MoE hibrido, con pares de calibracion y protocolo preregistrado.
- Eliminacion de rechazo en entornos controlados: aplicar el eje de refusal por proyeccion en lugar de mantener un checkpoint abliterated separado, manteniendo un unico conjunto de pesos auditables.
- Ajuste de personaje en asistentes conversacionales o role-play: reutilizar el mismo vector de tono con dosis distintas segun el escenario, sin reentrenar.
- Evaluacion comparativa vector frente a prompt de sistema: el autor documenta que, en tareas amplias, un prompt de sistema del polo holistico eleva la puntuacion de rubrica aproximadamente un orden de magnitud mas que el vector, lo que permite decidir cuando conviene cada mecanismo.
- Experimentacion docente: ficheros de 0,4-0,5 MiB con checksum y config.json legible permiten montar practicas de ingenieria de activaciones sobre llama.cpp sin infraestructura pesada.

## Benchmarks y rendimiento

| Medicion | Resultado |
|---|---|
| Efecto del vector de verbosidad (terceros) a escala s = -0,05 (dosis relativa 0,034) | acorta la respuesta un 67-78 % |
| Efecto a escala s = +0,05 | alarga la respuesta un 236-289 % |
| Monotonia del efecto | mismo signo en todos los prompts, dependencia monotona |
| Ventana de dosis | por debajo de 0,03: 0 bucles en 260 generaciones; desde 0,045: signos de rotura en el 48 % de las generaciones |
| Coste en velocidad de decodificacion | 1,4-3,3 % |
| Vector frente a prompt de sistema (tareas amplias) | el prompt eleva la puntuacion de rubrica aproximadamente un orden de magnitud mas que el vector |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Los vectores ocupan 0,4-0,5 MiB cada uno; el requisito de VRAM lo determina integramente el modelo base Qwen3.8-Flash-Next (125 mil millones de parametros totales, 6 mil millones activos), no los vectores.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada; con 6 mil millones de parametros activos, las cuantizaciones bajas podrian situarse en el rango de una GPU de consumo alta gama, pero no hay cifras confirmadas.
- GPU recomendadas: no disponibles; por tamano total del modelo base, orientadas a A100/H100 o multiples GPU, sin dato confirmado.
- Despliegue: llama.cpp (libreria declarada) y cualquier motor con soporte de vectores de control a nivel de motor; se requiere soporte explicito de steering en el runtime.
- Latencia y throughput: unica cifra conocida, la penalizacion del 1,4-3,3 % en velocidad de decodificacion al aplicar un vector.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-steering-matrix (este repositorio) | sin pesos; vectores de 0,4-0,5 MiB sobre base de 125 mM / 6 mM activos | no disponible | Vectores de control externos, desactivables | CC BY 4.0 (vectores) | Hugging Face, llama.cpp |
| Qwen3.8-Flash-Next (modelo base) | 125 mM totales / 6 mM activos | no disponible | MoE hibrido con Gated DeltaNet | no disponible en esta ficha | Hugging Face (Qwen) |
| Checkpoint abliterated equivalente | mismos parametros que el base | no disponible | Modificacion permanente de pesos | la del modelo base | requiere publicar pesos completos |
| Fine-tune de estilo o persona | mismos parametros que el base | no disponible | Pesos modificados por tarea | la del modelo base | una copia por variante |

La ventaja diferencial del repositorio es el coste de almacenamiento y la reversibilidad: un fichero de menos de 1 MiB frente a checkpoints completos, con desactivacion bit a bit identica al modelo original.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es un modelo ejecutable por si mismo; requiere Qwen3.8-Flash-Next y un motor con soporte de vectores de control.
- La calibracion de dosis depende del modelo, la cuantizacion y el motor; los ejes del mismo nombre se comportan de forma distinta en modelos distintos.
- La ventana de dosis es estrecha: a partir de dosis relativas de 0,045 aparecen signos de rotura en el 48 % de las generaciones.
- El efecto puede ser sutil y dificil de observar; los experimentos son pequenos y los autores eligieron modelo y dosis, por lo que los resultados negativos no prueban ausencia de efecto.
- Algunos ejes pueden reducir la precision en ciertos benchmarks, ya que el vector cambia como razona y responde el modelo.
- En tareas amplias, un prompt de sistema del polo holistico supera al vector en aproximadamente un orden de magnitud de puntuacion de rubrica.
- El vector de verbosidad es de terceros (Apache 2.0) y no queda cubierto por la licencia CC BY 4.0 de esta publicacion.
- El modelo base es una preview experimental; no se dispone de datos de sesgo, alucinacion ni contexto maximo en la informacion proporcionada.
- Uso comercial: los vectores son CC BY 4.0, pero los terminos del modelo base deben verificarse por separado en su repositorio.

## Enlaces

- Repositorio de vectores: https://huggingface.co/Cudecnik/Qwen3.8-Flash-Next-steering-matrix
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio paraguas (paper, analisis, pares de calibracion, AGENTS.md): https://huggingface.co/Cudecnik/steering-matrix
- Paper: https://huggingface.co/Cudecnik/steering-matrix/blob/main/paper/PAPER.md
- Dataset de activaciones: https://huggingface.co/datasets/Cudecnik/Qwen3.8-Flash-Next-steering-activations
- Vector de verbosidad de terceros: https://huggingface.co/MonumentalSystems/Qwen3.8-Flash-Next-control-vectors
- Matriz para Inkling-2-Mini: https://huggingface.co/Cudecnik/Inkling-2-Mini-steering-matrix
- Matriz para Qwen3.8-27B: https://huggingface.co/Cudecnik/Qwen3.8-27B-steering-matrix
- Matriz para Raon-1-mini: https://huggingface.co/Cudecnik/Raon-1-mini-steering-matrix
- Especificacion GGUF: https://github.com/ggml-org/ggml/blob/master/docs/gguf.md
- Referencia arXiv 2308.10248: https://arxiv.org/abs/2308.10248
- Referencia arXiv 2312.06681: https://arxiv.org/abs/2312.06681
- Referencia arXiv 2406.11717: https://arxiv.org/abs/2406.11717
