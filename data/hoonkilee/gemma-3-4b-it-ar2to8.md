# HoonkiLee/gemma-3-4b-it-AR2to8

## Resumen

HoonkiLee/gemma-3-4b-it-AR2to8 es una cuantizacion de 8 bits del modelo multimodal google/gemma-3-4b-it, publicada por el usuario HoonkiLee en Hugging Face. Se trata de una variante derivada que mantiene la arquitectura original de Gemma 3 (transformer decoder-only con vision encoder) pero con pesos reducidos a 8 bits, lo que reduce el peso del repositorio hasta los 5,3 GB frente a los aproximadamente 8-9 GB de la version en bf16. El pipeline declarado es image-text-to-text, por lo que conserva la capacidad de procesar imagenes y texto de forma conjunta.

El modelo base, Gemma 3 4B IT, es un modelo de Google con 4.505.102.192 parametros, disenado para instrucciones conversacionales y tareas multimodales. Esta version cuantizada busca facilitar el despliegue en entornos con VRAM limitada, manteniendo el soporte de contexto largo y vision del original. Es relevante para desarrolladores que quieran ejecutar Gemma 3 4B en GPUs de consumo o en infraestructura modesta sin renunciar a las capacidades multimodales.

La ficha se basa exclusivamente en los metadatos disponibles del repositorio; no se han publicado detalles tecnicos adicionales sobre el proceso de cuantizacion, los datos de calibracion ni evaluaciones de rendimiento especificas de esta variante. El acceso esta restringido (gated) y requiere aceptar las condiciones de la licencia Gemma en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (heredada de google/gemma-3-4b-it) |
| Parametros totales | 4.505.102.192 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 3 4B IT soporta contexto largo, pero no se especifica aqui) |
| Tipos de cuantizacion | 8-bit (etiqueta "8-bit" y nombre "AR2to8") |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a google/gemma-3-4b-it, un transformer decoder-only con capacidad multimodal image-text-to-text. Esta variante AR2to8 no documenta cambios arquitectonicos: se trata de una conversion de pesos a 8 bits sobre el modelo base, por lo que conserva la estructura de atencion, las capas y el vision encoder originales. El nombre "AR2to8" sugiere una conversion de precision (posiblemente desde un formato de mayor precision a 8 bits), aunque no se detalla el metodo exacto (GPTQ, AWQ, bitsandbytes u otro) ni los datos de calibracion empleados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO en esta variante. Tampoco se documentan innovaciones tecnicas adicionales mas alla de las propias del modelo base de Google. Cualquier detalle sobre el proceso de entrenamiento del original debe consultarse en la model card de google/gemma-3-4b-it.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones, heredadas del modelo base instruction-tuned.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto de entrada.
- Razonamiento y tareas de conocimiento general propias de Gemma 3 4B IT.
- Generacion de codigo y matematicas en la medida en que lo soporte el modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada para esta variante (el modelo base soporta multiples idiomas, pero no se confirma aqui).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs de consumo: al reducir el peso a 8 bits, el modelo puede cargarse en GPUs con 8-12 GB de VRAM, permitiendo prototipado local de un modelo multimodal sin infraestructura dedicada.
- Asistentes multimodales en local: procesamiento de imagenes y texto para tareas como descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de capturas, en entornos con recursos limitados.
- Chatbots conversacionales de bajo coste: el formato 8-bit reduce los requisitos de memoria, lo que facilita servir conversaciones multi-turno en hardware modesto.
- Investigacion y experimentacion: util para comparar el comportamiento de Gemma 3 4B IT en 8 bits frente a la version en bf16 en tareas de vision-lenguaje.
- Educacion y demos: permite montar demostraciones interactivas de un modelo multimodal en portatiles con GPU consumer.
- Pipelines de preprocesamiento de documentos: uso del modelo para interpretar imagenes de documentos y extraer texto estructurado en flujos con presupuesto de VRAM ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para los pesos en 8 bits, mas overhead de activaciones y KV cache; en la practica, se recomienda al menos 8-10 GB de VRAM para contexto moderado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM, dependiendo de la longitud de contexto y del backend.
- Opciones de despliegue: al ser safetensors de 8 bits, requiere backends compatibles con cuantizacion de 8 bits (por ejemplo, transformers con bitsandbytes, o conversion previa a GGUF para llama.cpp/Ollama). vLLM y TGI pueden requerir verificacion de compatibilidad con el esquema de cuantizacion concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoonkiLee/gemma-3-4b-it-AR2to8 | 4.505.102.192 | no disponible | Si (image-text-to-text) | gemma | Gated en HF |
| google/gemma-3-4b-it (base) | 4.505.102.192 | no disponible en esta ficha | Si | gemma | Gated en HF |
| Otras cuantizaciones de Gemma 3 4B IT | ~4.500 millones | depende de la variante | Si | gemma | Variable |

No se dispone de datos de rendimiento comparativo para esta variante concreta.

## Limitaciones y advertencias

- La cuantizacion a 8 bits puede introducir degradacion en la calidad de las respuestas y en tareas multimodales respecto al modelo en bf16; no se han publicado evaluaciones que cuantifiquen esta perdida.
- No se documenta el metodo de cuantizacion ni los datos de calibracion, lo que dificulta evaluar su robustez en dominios especificos.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente acentuado por la cuantizacion.
- Idiomas soportados no confirmados para esta variante; el comportamiento multilingue puede diferir del modelo base.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Gemma de Google; es necesario revisar las condiciones antes de desplegar en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para su adopcion automatizada.
- Repositorio con muy pocas descargas y sin likes, lo que implica escasa validacion por parte de la comunidad; conviene verificar la integridad de los pesos antes de usarlo en produccion.
- No se dispone de informacion sobre tool calling, agentes ni modo thinking para esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HoonkiLee/gemma-3-4b-it-AR2to8
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
