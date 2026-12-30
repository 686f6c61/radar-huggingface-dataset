# DevDock-AI/Muse-Glimmer-1.5-30B-Speedy-RTX30-40-12GB

## Resumen
Muse-Glimmer-1.5-30B-Speedy-RTX30-40-12GB es una cuantizacion de bajo bit del modelo multimodal image-text-to-text Muse-Glimmer-1.5-30B, distribuida por DevDock-AI. Su rasgo tecnico principal es un empaquetado que deja el modelo completo, junto con modelo borrador (draft) de decodificacion especulativa y la sesion de chat activa, dentro de una unica GPU RTX 30 o RTX 40 de 12 GB. Emplea una media de 2,6 bits por peso, lo que comprime los ~30.000 millones de parametros hasta el tamano del repositorio, 14,0 GB, y redunda en una报关 que combina calidad cercana al INT4 de Meta con un uso de VRAM inferior al de esa alternativa.

El modelo resuelve un problema de accesibilidad de hardware: ejecutar un modelo de 30B multimodal en aceleradoras de consumo de gama media que no caben el original cuantizado a INT4. Es relevante ahora porque los modelos de 30B con capacidad visual y de programacion empiezan a ser utiles en produccion, pero su despliegue local exigia 16-24 GB de VRAM. Aqui se ofrece un camino para 12 GB.

No obstante, el uso productivo esta limitado: solo es legible por Speedy 0.8.2, version no publicada en el momento de redactar esta ficha, y el autor reconoce que no se ha probado en una tarjeta real de 12 GB (las pruebas se hicieron en una RTX 3080 con 20 GB y memoria libre reducida a 11.200 MiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Muse-Glimmer-1.5-30B; detalles de atencion y capas no disponibles |
| Parametros totales | ~30.000 millones (segun el nombre del modelo; no disponible como cifra oficial en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ~2,6 bits por peso de media (formato especifico de Speedy, no GGUF ni safetensors estandar) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de Speedy (solo legible por Speedy 0.8.2 o superior) |

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura interna del modelo base ni del proceso de entrenamiento. Se sabe que Muse-Glimmer-1.5-30B es un modelo multimodal image-text-to-text, capacitado para tareas de codigo, y que el empaquetado de Speedy anade un modelo borrador para decodificacion especulativa, lo que permite generar texto mas rapido que la decodificacion autoregresiva estandar. La cuantizacion se realiza a aproximadamente 2,6 bits por peso, algo por debajo del INT4 (4 bits) de Meta, con un equilibrio entre compresion y fidelidad al modelo original.

La model card indica que el paquete se ha disenado para una sola GPU de 12 GB, con el modelo completo, el borrador y el chat presentes en memoria. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en un unico chat (con reserva de memoria para su texto).
- Tareas de codigo: el autor reporta 19 de 19 tareas de programacion resueltas (con los archivos INT4 de Meta; no se detalla la cifra con este paquete Speedy).
- Razonamiento visual (image-text-to-text), al heredar del modelo base multimodal.
- Uso de herramientas: 178 de 192 tareas con herramientas resueltas (con los archivos INT4 de Meta).
- Decodificacion especulativa: el paquete incluye modelo borrador. Rendimiento de ~93 tokens/s escribiendo con un chat y 11.200 MiB libres.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento o razonamiento explicito: no disponible.

## Casos de uso

- Asistente de programacion local en estacion de trabajo: ejecutar un modelo de 30B con capacidad de codigo dentro de una RTX 3060/3080/4070 de 12 GB, sin depender de la nube; el modelo y su borrador caben en la tarjeta y mantienen conversacion activa.
- Analisis de imagenes en ecosistemas con GPU de gama media: clasificacion, descripcion o extraccion de informacion de capturas y diagramas, dado que el pipeline es image-text-to-text.
- Agentes de automatizacion de flujos con herramientas: la capacidad de tool calling (178/192 tareas con herramientas) permite construir agentes que llaman a APIs y resolucion de tareas en varios pasos.
- Prototipado de aplicaciones de vision fuera de la nube: uso de un unico chat en una tarjeta de 12 GB para revisar documentos escaneados o imagenes, sin solicitar creditos de inferencia.
- Evaluacion comparativa de cuantizacion: medir fidelidad del formato de 2,6 bits frente a Meta INT4 en tareas de programacion y herramientas, con datos de referencia 19/19 y 178/192.
- Despliegue de escritorio con una unica GPU: configurar un servidor local en una RTX 4070/4070 SUPER/4070 Ti con 12 GB usando Speedy como runtime.
- Formacion o experimentacion con decodificacion especulativa: el paquete incluye borrador, util para estudiar el rendimiento y el coste de esta tecnica en GPUs de consumo.

## Benchmarks y rendimiento

| Metrica | Resultado | Nota |
|---|---|---|
| Velocidad de generacion | ~93 tokens/s | Escribiendo, un chat, 11.200 MiB libres |
| Tareas de codigo resueltas | 19 de 19 | Con archivos INT4 de Meta, no con este paquete |
| Tareas con herramientas resueltas | 178 de 192 | Con archivos INT4 de Meta, no con este paquete |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores proceden de la model card y comparan con los archivos INT4 de Meta, no con el paquete 2,6 bits.

## Requisitos de hardware

- VRAM recomendada: tarjeta RTX 30 o RTX 40 con 12 GB; el modelo completo, el borrador y el chat caben en la tarjeta.
- GPUs indicadas: RTX 3060, 3080, 3080 Ti, 4070, 4070 SUPER, 4070 Ti (12 GB); portatiles con RTX 4080; con dos tarjetas de 12 GB, o una de 16 GB y otra de al menos 8 GB, el setup usa los archivos INT4 de Meta.
- No recomendado: tarjetas de 20 GB o mas (los archivos INT4 de Meta caben enteros y son mucho mas rapidos), RTX 20, Mac.
- RTX 50: el setup usa los archivos INT4 de Meta.
- Estado de pruebas: no probado en una tarjeta real de 12 GB; se probo en una RTX 3080 con 20 GB y memoria libre reducida a 11.200 MiB. RTX 40 solo con prueba del lector de matrices; RTX 50 usa INT4; Windows sin probar.
- Despliegue: unicamente mediante Speedy 0.8.2 o superior (no liberada en la fecha de la ficha); no compatible con vLLM, llama.cpp, Ollama ni TGI, segun la informacion disponible.
- Latencia y throughput: ~93 tokens/s en el escenario de escritura descrito; el resto de escenarios no se reportan.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Speedy-RTX30-40-12GB (este) | 30B | no disponible | ~2,6 bits/weight (Speedy) | Apache 2.0 | RTX 30/40 de 12 GB |
| Muse-Glimmer-1.5-30B-INT4 (Meta) | 30B | no disponible | INT4 | no disponible | RTX 30/40 de 20-24 GB o mas |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | pesos originales | no disponible | depende del despliegue |
| Qwen4-35B-A3B (familia Speedy) | 35B MoE | no disponible | Speedy | no disponible | 8-24 GB segun variante |

La comparativa se limita a los modelos de la misma familia Speedy; no se dispone de alternativas de terceros con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Software no publicado: requiere Speedy 0.8.2, no liberada; las versiones anteriores no pueden leer los archivos.
- Validacion incompleta: no probado en tarjetas reales de 12 GB, Windows no probado, RTX 50 depende del setup de Meta.
- Uso no recomendado en GPUs de 20 GB o mas: los archivos INT4 de Meta son mas rapidos.
- Incompatibilidad con runtimes estandar: no es GGUF ni safetensors estandar; solo funciona con Speedy.
- Las cifras de 19/19 tareas de codigo y 178/192 con herramientas corresponden a Meta INT4, no a este empaquetado; no hay datos propios de evaluacion.
- Sesgos y alucinacion: no disponibles; el modelo base es heredado y sus limitaciones no se documentan.
- Idiomas soportados desconocidos; no se puede garantizar cobertura multilingue.
- No se indica si el empaquetado de 2,6 bits degrada ciertas tareas frente al modelo original.
- El repositorio tiene 0 descargas y 0 likes; se trata de un lanzamiento reciente sin validacion de la comunidad.

## Enlaces

- [Hugging Face: DevDock-AI/Muse-Glimmer-1.5-30B-Speedy-RTX30-40-12GB](https://huggingface.co/DevDock-AI/Muse-Glimmer-1.5-30B-Speedy-RTX30-40-12GB)
- [Modelo base Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Archivos INT4 de Meta](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4)
- [Repositorio Speedy](https://github.com/DevDock-AI/Speedy)
- [Coleccion Speedy models](https://huggingface.co/collections/DevDock-AI/speedy-models-6b33d93d2f203ecc63c45ae1)
