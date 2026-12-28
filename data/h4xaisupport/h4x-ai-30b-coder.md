# h4xaisupport/h4x-ai-30B-coder

## Resumen

h4x-ai-30B-coder es un ajuste fino (SFT mediante LoRA) publicado por h4xaisupport sobre un modelo base de 30B de parametros con arquitectura MoE y 3B de parametros activos, orientado a tareas de programacion con soporte preferente de dariya marroqui, arabe, ingles y frances. El problema que aborda es la generacion de codigo y asistencia tecnica en dariya, una variante del arabe poco cubierta por los modelos generalistas, manteniendo capacidad de respuesta en ingles y frances.

El repositorio ocupa 2,6 GB y contiene unicamente un adaptador LoRA (`adapter_model.safetensors`) junto con el tokenizer, no los pesos completos del modelo base. El entrenamiento se realizo con 613 ejemplos durante 3 epocas, con una perdida final de 0,41. La licencia es Apache 2.0, lo que permite uso comercial y redistribucion conforme a sus terminos.

Su relevancia actual es limitada pero especifica: demuestra un flujo de especializacion multilingue de bajo coste (613 ejemplos, LoRA) sobre un MoE de 30B, y sirve como referencia para quien necesite asistencia de codigo en dariya o quiera evaluar la calidad de adaptadores pequenos publicados recientemente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformador; detalles finos no disponibles |
| Parametros totales | 30B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (el adaptador es safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | dariya marroqui, arabe (ar), ingles (en), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | LoRA adapter (`adapter_model.safetensors`) + tokenizer; no se publican pesos completos |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base: un transformador con mezcla de expertos (MoE) de 30.000 millones de parametros totales, de los que 3.000 millones estan activos por token. La model card no identifica el modelo base concreto ni la configuracion de expertos (numero de expertos, granularidad, mecanismo de enrutamiento), por lo que no es posible confirmar innovaciones especificas de atencion o decodificacion.

El ajuste se realizo mediante LoRA SFT con 613 ejemplos, 3 epocas y una perdida final de 0,41. No se informa del numero de tokens de entrenamiento, de la composicion detallada del dataset ni de si hubo fases adicionales de RLHF o DPO. Dado el volumen de datos (613 ejemplos), se trata de una especializacion ligera destinada a introducir el registro de dariya en la asistencia sobre codigo mas que de un ajuste que modifique la logica general del modelo base.

## Capacidades

- Generacion y explicacion de codigo en dariya, arabe, ingles y frances.
- Conversacion tecnica multi-turno (longitud de contexto no especificada).
- Asistencia de programacion con estructura de instrucciones, al ser un ajuste SFT.
- Soporte multilingue declarado para ar, en y fr, con dariya como registro destacado.
- Capacidades de tool calling / function calling: no disponibles en la informacion publicada.
- Razonamiento agente multi-paso: no declarado.
- Modo de razonamiento explicito (etiquetas think): no declarado.
- Vision o audio: no disponibles.
- Matematicas: no declaradas de forma especifica.

## Casos de uso

- Asistencia a desarrolladores marroquies en dariya: el modelo permite preguntar sobre errores de compilacion o diseno de codigo en dariya y recibir respuestas tecnicas, algo poco cubierto por modelos generalistas. Requiere cargar primero el modelo base y aplicar el adaptador.
- Soporte tecnico de nivel 1 en arabe o dariya: atender consultas de usuarios sobre integracion de APIs o uso de librerias en su idioma, escalando los casos complejos a un humano.
- Localizacion de documentacion tecnica: traducir y adaptar guias de programacion entre ingles, frances y arabe/dariya manteniendo terminologia tecnica.
- Generacion de ejemplos didacticos de codigo: producir fragmentos comentados en frances y arabe para formacion de desarrolladores junior en regiones magrebies.
- Prototipado de herramientas de conversion de codigo entre estilos: pedir al modelo reescrituras de fragmentos con comentarios explicativos en dariya, integrables en revisiones de codigo asistidas.
- Experimentacion de investigacion en adaptadores LoRA multilingues: servir como punto de partida reproducible para investigar el efecto de 613 ejemplos SFT sobre un MoE de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa una fraccion de los 2,6 GB del repositorio; la VRAM real depende del modelo base de 30B con 3B activos. Como referencia, un MoE de 30B en BF16 requiere aproximadamente 60 GB de VRAM para cargar todos los pesos; en cuantizacion de 8 bits, unos 30 GB; en 4 bits, unos 15-18 GB. Los 3B activos reducen el coste de computo por token, no la memoria necesaria para cargar los pesos.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 completo; A100 40 GB o dos GPU de 24 GB para 8 bits; RTX 4090 (24 GB) viable con cuantizacion de 4 bits.
- Uso en GPU de consumo: posible en RTX 4090, RTX 3090 (24 GB) o similares con cuantizacion de 4 bits y contexto moderado; en tarjetas de 12-16 GB no es probable con los pesos completos del base.
- Opciones de despliegue: vLLM o TGI para servir el modelo base en GPU y aplicar el adaptador LoRA (ambos soportan adaptadores); llama.cpp/Ollama solo si existe una version GGUF del modelo base y el adaptador se fusiona antes de convertir.
- Latencia y throughput: no disponibles; dependen del modelo base, la cuantizacion y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| h4x-ai-30B-coder | 30B MoE (3B activos) | no disponible | sin benchmarks | Apache 2.0 | adaptador LoRA en HF |
| Modelo base de h4x-ai-30B-coder | 30B MoE (3B activos) | no disponible | no disponible | no documentada en la ficha | no identificado |
| Otros adaptadores LoRA SFT de codigo | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas; el modelo base no esta identificado en la model card.

## Limitaciones y advertencias

- Es un adaptador LoRA: no puede usarse de forma autonoma sin el modelo base, que no se identifica ni se distribuye en este repositorio.
- Entrenamiento con 613 ejemplos y 3 epocas: riesgo alto de sobreajuste al estilo de esos ejemplos y capacidad limitada para generalizar a tareas de codigo no presentes en el dataset.
- No hay benchmarks publicados: no se puede verificar la calidad real en generacion de codigo, matematicas o dariya frente a modelos generalistas.
- La dariya es una variante con escritura variable (alfabeto arabe o latino); el rendimiento en cada convencion no esta documentado.
- Riesgo de alucinacion de APIs, funciones y sintaxis, especialmente al responder en dariya, dado el ajuste ligero.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas que requieran ventanas largas sin verificar el modelo base.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial puede depender tambien de la licencia del modelo base, no documentada aqui.
- Sin soporte declarado de tool calling, agentes o razonamiento multi-paso; no programar pipelines que dependan de esas capacidades.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/h4xaisupport/h4x-ai-30B-coder
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
