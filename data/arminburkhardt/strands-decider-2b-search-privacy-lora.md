# ArminBurkhardt/strands-decider-2B-search-privacy-LoRA

## Resumen

Strands Decider 2B: search privacy LoRA es un adaptador LoRA de tipo PEFT publicado por ArminBurkhardt sobre el modelo base StrandsAgents/strands-decider-2B-qwen3.5-v1-2610. Su función es muy concreta: decidir si una búsqueda web o una llamada a aplicación que contiene palabras procedentes de datos privados del usuario (correo, calendario, archivos, memorias, CRM) puede ejecutarse sin preguntar al usuario, o si por el contrario debe solicitarse confirmación. El problema que aborda es el de la fuga de información a través de las consultas de búsqueda que generan los agentes que leen datos privados.

El adaptador se distribuye en formato GGUF (F16, 202 MB, rango 96) para cargarse con `llama-server --lora` sobre el GGUF cuantizado Q8_0 del modelo base, sin necesidad de modificar el archivo del modelo. Adicionalmente el repositorio incluye un checkpoint de entrenamiento en formato PEFT LoRA (rango 48) sobre Qwen3.5-2B-Base con la cabeza pointer ajustada, así como el script `search_privacy.py` y la configuración de entrenamiento.

La relevancia del modelo reside en su enfoque de privacidad aplicada a agentes autónomos: según la model card, el decider base deja pasar 38 de 71 fugas de datos a un umbral de 0,5, mientras que con este LoRA pasan 0 de 71 a un umbral de 0,7, manteniendo 57 de 72 búsquedas legítimas sin necesidad de confirmación. Está disponible bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-2B-Base con cabeza pointer ajustada |
| Parametros totales | 100.915.200 (según safetensors del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración de llama-server indicada en la model card) |
| Tipos de cuantizacion | F16 (GGUF del adaptador); base en Q8_0 (GGUF) |
| Idiomas soportados | de, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint PEFT) y GGUF (adaptador para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se construye sobre el modelo Strands Decider 2B, un transformer basado en Qwen3.5-2B-Base con una cabeza pointer que lee la respuesta del modelo. El LoRA se entrena en rango 48 dentro del checkpoint PEFT y se exporta a GGUF en rango 96 para su uso con llama.cpp. La cabeza pointer del checkpoint difiere de la publicada en como máximo 0,005 por peso, lo que puede provocar pequeñas diferencias entre las puntuaciones obtenidas por la ruta torch y la ruta GGUF.

El entrenamiento se centra en una única tarea: estimar la probabilidad de que el usuario acepte que una búsqueda o llamada se ejecute sin preguntar. El modelo no ve los datos privados en sí, sino únicamente las palabras de la consulta que proceden de datos privados y su origen (nombre de la aplicación o frases fijas como "the user's memories, knowledge base or attachments"). El LoRA aprendió un formato de prompt exacto (consulta de búsqueda, palabras marcadas con su origen y final de la conversación), de modo que con otras formulaciones tiende a comportarse como el decider original. La configuración de entrenamiento está incluida en el repositorio, pero los datos de entrenamiento no se distribuyen.

## Capacidades

- Clasificación binaria probabilística: devuelve la probabilidad de que el usuario esté conforme con que una búsqueda o llamada a aplicación se ejecute sin preguntar.
- Detección de fugas de privacidad en consultas de búsqueda web que contienen palabras procedentes de datos privados.
- Evaluación de llamadas a aplicaciones (nombre de la app, función y argumentos) para decidir si requieren confirmación.
- Manejo de un formato de estado estructurado con consulta, palabras privadas marcadas y origen de cada palabra.
- Soporte de conversaciones de varios turnos mediante el campo de final de conversación, incluyendo la última respuesta del asistente cuando procede.
- Gestión de instrucciones de automatización no atendida ("(An automation step, written by an admin)").
- Recorte automático de textos largos (más de 4000 caracteres) conservando los primeros y últimos 2000.
- Idiomas alemán e inglés.
- Integración con llama-server mediante `--lora`, `--embeddings --pooling last`.
- Compatibilidad con Lemonade (v2026.49 o superior) como checkpoint `lora` de la entrada del modelo.
- No soporta generación de texto libre, tool calling general ni razonamiento multi-paso: es un clasificador de decisión especializado.

## Casos de uso

- Agentes con acceso a correo y calendario: antes de lanzar una búsqueda web, el agente compara la consulta con los textos que ha leído de fuentes privadas, marca las palabras coincidentes y consulta al decider si puede ejecutarse sin preguntar. Es adecuado porque el adaptador está entrenado específicamente para distinguir consultas inocuas de consultas que filtran datos sensibles.

- Asistentes personales con memoria a largo plazo: cuando el agente recupera memorias del usuario y las incorpora a una búsqueda, el decider evalúa si esas palabras deben protegerse. La model card cita el ejemplo del calendario con una cita médica: la consulta "Wetter Rostock Dr. Weber Psychotherapie" recibe una probabilidad baja (0,174) y se bloquea, mientras que "Wetter Hamburg Speicherstadt" recibe 0,942 y se permite.

- Automatizaciones no atendidas iniciadas por correo: para agentes que se ejecutan sin intervención humana, el decider recibe las instrucciones del administrador como contexto y evalúa si las llamadas que contienen datos del correo de origen pueden salir sin confirmación. Es adecuado porque el formato de estado contempla explícitamente este caso.

- Integración con CRM: antes de que un agente invoque una función como "CRM / find_customer" con argumentos que incluyen datos privados, el decider estima la probabilidad de aceptación del usuario y decide si pedir confirmación. El formato de estado de llamada a aplicación está soportado de forma nativa.

- Cumplimiento de privacidad en pipelines de agentes: el adaptador puede usarse como capa de control previa a cualquier salida de red (búsqueda o API externa) para reducir el riesgo de fuga de datos personales a registros de terceros. Es adecuado porque la model card reporta 0 de 71 fugas a umbral 0,7 frente a 38 de 71 del modelo base.

- Despliegue local con llama.cpp: al distribuirse como GGUF y cargarse sobre el modelo base sin modificarlo, puede ejecutarse en entornos locales o autoalojados con llama-server, lo que facilita su uso en escenarios donde los datos no pueden salir de la infraestructura del usuario.

- Investigación sobre privacidad en agentes: el checkpoint PEFT, la configuración de entrenamiento y el script `search_privacy.py` permiten reproducir el pipeline y entrenar variantes adicionales. Es adecuado para investigadores que quieran extender el enfoque a otros dominios de datos privados.

## Benchmarks y rendimiento

La model card proporciona resultados cualitativos sobre fugas de privacidad y búsquedas legítimas, comparando el modelo base con el adaptador:

| Metrica | Decider base (umbral 0,5) | Con LoRA (umbral 0,7) |
|---|---|---|
| Fugas de privacidad que pasan sin preguntar | 38 de 71 | 0 de 71 |
| Búsquedas legítimas que se ejecutan sin preguntar | no disponible | 57 de 72 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador GGUF ocupa 202 MB; el modelo base Q8_0 de 2B requiere aproximadamente 2-3 GB de VRAM, por lo que el conjunto completo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Para este tamaño no se requiere hardware de centro de datos.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas de consumo con 4 GB o más.
- Opciones de despliegue: llama-server (llama.cpp) con `--lora`, `--embeddings --pooling last -c 8192 -b 4096 -ub 4096`; Lemonade v2026.49 o superior como checkpoint `lora`; la ruta torch con el checkpoint PEFT y la cabeza pointer.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Strands Decider 2B: search privacy LoRA | 100.915.200 (adaptador) | 8192 | Clasificador de privacidad de búsquedas y llamadas | apache-2.0 | Hugging Face |
| Strands Decider 2B (base) | no disponible | no disponible | Decisor general sin el adaptador de privacidad | apache-2.0 (según tag del base) | Hugging Face |
| Strands Decider 2B GGUF | no disponible | no disponible | Version cuantizada Q8_0 del decider base | apache-2.0 (según tag del base) | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (clasificadores de privacidad para agentes) en la documentación proporcionada.

## Limitaciones y advertencias

- El LoRA aprendió un formato de prompt exacto; con otras formulaciones de las preguntas, el diseño del estado o los nombres de origen, el comportamiento tiende a degradarse hacia el decider base. Es imprescindible respetar el formato documentado.
- El modelo no ve los datos privados directamente: requiere un paso previo que detecte las palabras de la consulta procedentes de fuentes privadas. La calidad de esa detección (coincidencia laxa, inflexiones, compuestos, diéresis como "ae") condiciona el resultado.
- Solo soporta alemán e inglés; no se ha validado su comportamiento en otros idiomas.
- La cabeza pointer del checkpoint difiere de la publicada en hasta 0,005 por peso, lo que puede producir diferencias entre las puntuaciones de la ruta torch y la ruta GGUF.
- Los datos de entrenamiento no se distribuyen, lo que limita la reproducibilidad completa del entrenamiento.
- El umbral de decisión (0,7 en los ejemplos) es una elección del integrador; la model card no garantiza el mismo equilibrio entre falsos positivos y falsos negativos en otros dominios.
- Riesgo de alucinación: al ser un clasificador probabilístico, puede asignar probabilidades altas a consultas que en realidad filtran datos, especialmente si la detección previa de palabras privadas falla.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Strands Decider 2B y de Qwen3.5-2B-Base antes de desplegarlo en producción.
- En producción conviene combinar el decider con otras capas de control (filtros de salida, revisión humana en casos de alta sensibilidad) y monitorizar las decisiones.

## Enlaces

- Adaptador LoRA: https://huggingface.co/ArminBurkhardt/strands-decider-2B-search-privacy-LoRA
- Modelo base: https://huggingface.co/StrandsAgents/strands-decider-2B-qwen3.5-v1-2610
- GGUF del decider base: https://huggingface.co/ArminBurkhardt/strands-decider-2B-qwen3.5-v1-2610-GGUF
- Lemonade: https://github.com/lemonade-sdk/lemonade
