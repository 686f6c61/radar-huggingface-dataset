# Danielbrdz/Barcenas-Inkling-2-Mini

## Resumen

Barcenas Inkling 2 Mini es un ajuste fino (fine-tuning) supervisado del modelo multimodal thinkingmachines/Inkling-2-Mini, desarrollado por el usuario Danielbrdz. El modelo parte de una base de aproximadamente 26.388 millones de parametros y se ha especializado en castellano mediante el dataset OysterCoreAI/SFT-General-Spanish-50K, un conjunto de datos de instrucciones generales en espanol. El resultado es un modelo image-text-to-text que acepta entradas de imagen y texto y genera respuestas conversacionales en espanol.

La propuesta principal del autor es ofrecer un LLM de 26B con capacidad "loop" nativa en espanol. Segun la model card, el termino loop se refiere a la capacidad de repetir procesos de forma iterativa: el modelo o agente ejecuta acciones, evalua resultados y refina sus respuestas hasta cumplir un objetivo. Esta funcionalidad se etiqueta en el repositorio como inkling2_loop.

El modelo es relevante por su tamano (26B), su enfoque nativo en espanol y su licencia Apache 2.0, que permite uso comercial. Sin embargo, se trata de un proyecto personal con muy poca traccion (65 descargas, 0 likes en el momento de la consulta) y sin benchmarks publicados, por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Inkling-2-Mini; tag inkling2_loop) |
| Parametros totales | 26.388.641.280 (~26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la informacion disponible. El modelo hereda la estructura de thinkingmachines/Inkling-2-Mini, un modelo multimodal image-text-to-text, y anade la etiqueta inkling2_loop, que segun el autor habilita procesos iterativos de accion-evaluacion-refinamiento. No se especifican el numero de capas, la dimension oculta, el tipo de atencion ni si emplea mezcla de expertos.

El entrenamiento consistio en un ajuste fino supervisado (SFT) sobre el dataset OysterCoreAI/SFT-General-Spanish-50K, orientado a instrucciones generales en espanol. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO posteriores. Tampoco se indica la infraestructura de entrenamiento ni los hiperparametros utilizados.

## Capacidades

- Generacion de texto conversacional en espanol, con especializacion en instrucciones generales.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto como entrada.
- Capacidad "loop" declarada por el autor: iteracion de acciones, evaluacion de resultados y refinamiento de respuestas hasta alcanzar un objetivo.
- Soporte de conversaciones multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue mediante la infraestructura de Hugging Face.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de razonamiento multi-paso o modo thinking explicito: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistencia conversacional en espanol: el modelo puede gestionar dialogos multi-turno gracias a su ajuste SFT sobre instrucciones generales en castellano, adecuado para asistentes virtuales orientados a usuarios hispanohablantes.
- Descripcion y analisis de imagenes: al ser image-text-to-text, puede recibir una imagen y generar descripciones, responder preguntas sobre su contenido o extraer informacion textual, util en accesibilidad o catalogacion de imagenes.
- Flujos agenticos con refinamiento iterativo: la capacidad loop permite construir agentes que ejecuten una accion, evaluen el resultado y reintenten hasta cumplir un objetivo, por ejemplo en tareas de correccion automatica o busqueda de respuestas.
- Generacion de contenido en espanol: redaccion de borradores, resumenes y respuestas a partir de instrucciones, aprovechando el ajuste sobre un dataset SFT en espanol.
- Prototipado rapido de aplicaciones NLP en espanol: su licencia Apache 2.0 y su integracion con transformers permiten experimentar sin restricciones comerciales, aunque con la cautela de validar su calidad.
- Investigacion sobre ajuste fino en espanol: sirve como caso de estudio de fine-tuning de un modelo base multimodal de 26B con un dataset SFT de 50K ejemplos.
- Despliegue en endpoints gestionados: el tag endpoints_compatible facilita su publicacion como API en Hugging Face para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 52,8 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 60-70 GB.
- Cuantizacion: no se documentan versiones GGUF ni cuantizadas; si se generan, en 8 bits rondaria los 26-27 GB y en 4 bits unos 13-14 GB, aunque estos valores son estimaciones tecnicas no verificadas por el autor.
- GPU recomendadas: A100 80GB o H100 80GB para precision completa; en consumer GPU, una RTX 4090 (24 GB) no seria suficiente en FP16 y requeriria cuantizacion agresiva.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Barcenas Inkling 2 Mini | ~26,4B | no disponible | Apache 2.0 | Multimodal, espanol, loop |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Multimodal, base |
| Modelos SFT en espanol de tamano similar | no disponible | no disponible | variable | Texto en espanol |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de alternativas en la informacion proporcionada; la comparativa con modelos de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su calidad frente al modelo base ni frente a alternativas.
- Proyecto personal con muy poca adopcion (65 descargas, 0 likes), lo que implica escaso soporte comunitario y riesgo de errores no detectados.
- El ajuste SFT sobre 50K ejemplos puede provocar olvido catastrofico de capacidades del modelo base, especialmente en tareas no representadas en el dataset.
- Riesgo de alucinacion inherente a los LLM, agravado por la falta de evaluacion documentada.
- Idiomas: solo se declara espanol; el rendimiento en otros idiomas no esta garantizado.
- Capacidad loop: el termino no esta estandarizado ni documentado tecnicamente; su comportamiento real debe validarse empiricamente.
- Longitud de contexto desconocida: limita la planificacion de aplicaciones que requieran ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar tambien la licencia del modelo base thinkingmachines/Inkling-2-Mini, no confirmada en la informacion disponible.
- La model card contiene errores y mezcla de idiomas, lo que sugiere un proceso de publicacion poco cuidado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Danielbrdz/Barcenas-Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/OysterCoreAI/SFT-General-Spanish-50K
- Paper, blog o demo adicionales: no disponible
