# MagmaStudios/VERO-One-Axom

## Resumen

VERO One Axom es una arquitectura de agente multimodal desarrollada por Magma Studios (Angelo Fontela) que se construye sobre el checkpoint oficial Qwen/Qwen3-VL-8B-Instruct, un modelo multimodal de la clase 8B. El repositorio no contiene un checkpoint con pesos nuevos: el nucleo neuronal es el modelo base de Qwen, mientras que el router, las herramientas, la memoria temporal y la verificacion son modulos de software que rodean al modelo y no anaden parametros entrenables.

El interes del proyecto reside en su enfoque de orquestacion: combina el modelo base con busqueda web mediante Tavily, calculo seguro, validacion de JSON, analisis de Python, lectura de documentos, memoria de sesion y verificacion de respuestas. Esto lo orienta a flujos de agente multi-paso con entrada de imagen y texto, no a un fine-tuning con conocimiento nuevo.

Es relevante ahora porque demuestra un patron habitual en el ecosistema: reutilizar un modelo base abierto con licencia Apache 2.0 y anadirle una capa de herramientas y control, sin necesidad de reentrenar. El repositorio es muy reciente y no registra descargas ni interacciones, por lo que debe evaluarse como una propuesta de arquitectura mas que como un modelo consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3-VL-8B-Instruct); capa de agente software sobre el modelo base |
| Parametros totales | Clase 8B (checkpoint base Qwen3-VL-8B-Instruct); los modulos de agente no anaden parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (segun la model card y los tags del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible en la informacion proporcionada (libreria transformers) |

## Arquitectura y entrenamiento

El componente neuronal es el checkpoint Qwen3-VL-8B-Instruct, un transformer multimodal de la familia Qwen3-VL que procesa entradas de imagen y texto. Sobre el se dispone una arquitectura de agente compuesta por un router, un conjunto de herramientas (Tavily para busqueda web, calculo seguro, validacion de JSON, analisis con Python, lectura de documentos), memoria temporal de sesion y un modulo de verificacion. La model card indica explicitamente que estos modulos son software y no incorporan parametros neuronales entrenables.

No se ha publicado informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO especificos de esta variante. La model card senala que el repositorio no declara una fusion de pesos hasta que se entrene y fusione un LoRA de Axom en un nuevo checkpoint, por lo que en el estado actual no existe un ajuste fino propio documentado.

## Capacidades

- Generacion de texto y razonamiento multimodal con entrada de imagen y texto.
- Busqueda web en vivo mediante la integracion con Tavily.
- Calculo seguro y validacion de estructuras JSON.
- Analisis de datos con Python y lectura de documentos.
- Memoria de sesion para mantener contexto entre turnos.
- Verificacion de respuestas como paso adicional del flujo de agente.
- Orquestacion de agentes multi-paso a traves del router.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Investigacion asistida con fuentes actuales: el agente combina el modelo base con Tavily para responder consultas que requieren informacion reciente, citando resultados de busqueda web junto al razonamiento del modelo.
- Extraccion y validacion de datos estructurados: la herramienta de validacion de JSON permite convertir documentos o imagenes en registros validados antes de insertarlos en un sistema downstream.
- Analisis de documentos con imagenes: la lectura de documentos junto con la entrada visual permite procesar facturas, informes o capturas y extraer conclusiones con Python.
- Asistente de analisis de datos: el modulo de Python permite ejecutar calculos y transformaciones sobre datos aportados por el usuario, con la verificacion como control de calidad.
- Automatizacion de flujos multi-paso: el router y la memoria de sesion permiten encadenar busqueda, calculo y validacion en una sola conversacion para tareas de back-office.
- Prototipado de agentes sobre ZeroGPU: el tag zerogpu y el Space de agente asociado facilitan desplegar y probar el flujo sin infraestructura GPU propia.
- Atencion al cliente con contexto visual: la combinacion de imagen y texto permite gestionar consultas donde el usuario adjunta capturas o fotos y el agente necesita buscar informacion y verificar la respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; al tratarse de un modelo de clase 8B, la inferencia en precision completa requiere una GPU de gama alta, y las cuantizaciones reducidas podrian ajustarse a GPUs de consumo, aunque el repositorio no documenta cifras.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado por el autor; depende de la cuantizacion elegida para el modelo base.
- Despliegue: libreria transformers; el autor ofrece un Space de agente en Hugging Face con soporte de ZeroGPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| VERO One Axom | Clase 8B (base Qwen3-VL-8B-Instruct) | No disponible | Apache 2.0 | Agente multimodal con herramientas software |
| Qwen/Qwen3-VL-8B-Instruct | Clase 8B | No disponible | No disponible en la informacion proporcionada | Modelo base multimodal instruct |
| Alternativas multimodales de clase 8B | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre VERO One Axom y otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ajustados: el modelo neuronal es identico al checkpoint base Qwen3-VL-8B-Instruct, por lo que las capacidades reales dependen de este ultimo.
- Idioma limitado al ingles segun la model card; no se documenta soporte de castellano.
- Riesgo de alucinacion inherente al modelo base, parcialmente mitigado por el modulo de verificacion, cuyo comportamiento no esta documentado.
- Dependencia de servicios externos: la busqueda web requiere Tavily, lo que introduce latencia, coste y dependencia de disponibilidad de terceros.
- Sin descargas ni interacciones registradas, lo que limita la evidencia de uso en produccion.
- No se documentan sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los servicios integrados antes de un uso comercial.

## Enlaces

- Repositorio del modelo: https://huggingface.co/MagmaStudios/VERO-One-Axom
- Space del agente: https://huggingface.co/spaces/MagmaStudios/VERO-One-Axom-Agent
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
