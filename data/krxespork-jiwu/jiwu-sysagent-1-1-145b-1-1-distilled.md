# KRxEspork-JiWu/JiWu-SysAgent-1.1-145b-1.1-distilled

## Resumen

JiWu-SysAgent-1.1-145b-1.1-distilled es un modelo de lenguaje de gran tamano (145B parametros declarados en el nombre) publicado por el colectivo KRxEspork-JiWu en Hugging Face. Se trata de un modelo derivado por destilacion (finetune) a partir de JiWu-SysAgent-1.1-Ultra-150.5b, orientado a tareas de agente de sistema y especializado en chino tradicional con enfasis en Taiwan (etiquetas Traditional-Chinese y Taiwan). La libreria declarada es transformers y la licencia es Apache 2.0.

El modelo se presenta como un agente de sistema (SysAgent), lo que sugiere un entrenamiento orientado a interacciones con herramientas, ejecucion de comandos y flujos multi-paso, aunque la model card accesible no detalla la composicion del dataset ni el proceso de destilacion. El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

La relevancia de esta ficha es limitada por la escasez de informacion publica: no hay descargas ni likes, no se han publicado benchmarks y la model card no aporta detalles sobre arquitectura interna, contexto o datos de entrenamiento. Aun asi, se documenta lo disponible para que desarrolladores e investigadores puedan evaluar su idoneidad antes de solicitar acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; detalles internos no publicados) |
| Parametros totales | 145B (segun el nombre del modelo); el modelo base declara 150.5B |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (chino; etiquetas Traditional-Chinese y Taiwan) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (libreria transformers; safetensors no confirmado) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. La libreria declarada es transformers, lo que apunta a una familia de modelos transformer, pero no se especifica si emplea atencion estandar, atencion lineal, mezcla de expertos (MoE) u otra variante. El nombre incluye el sufijo "distilled", lo que indica que se ha obtenido por destilacion a partir de JiWu-SysAgent-1.1-Ultra-150.5b, presumiblemente para reducir el coste computacional manteniendo parte del comportamiento del modelo profesor.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La orientacion a "SysAgent" sugiere datos de interaccion con herramientas y entornos de sistema, pero es una inferencia a partir del nombre y no un dato confirmado en la informacion disponible.

## Capacidades

- Generacion de texto en chino, con especializacion declarada en chino tradicional y variante de Taiwan.
- Orientacion a tareas de agente de sistema (SysAgent), segun la denominacion del modelo.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: plausible por la denominacion SysAgent, pero no documentado.
- Capacidades multilingues: limitadas al chino segun la etiqueta de idioma declarada.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Asistencia en chino tradicional para usuarios de Taiwan: el modelo puede gestionar conversaciones en chino tradicional, adecuado para productos dirigidos a ese mercado, siempre que se valide la calidad real mediante pruebas propias.
- Automatizacion de tareas de sistema: por su orientacion SysAgent, podria emplearse en la generacion de comandos y scripts de administracion, aunque requiere validacion exhaustiva antes de produccion.
- Procesamiento de documentacion en chino tradicional: resumen y reescritura de textos tecnicos o administrativos en variante taiwanesa.
- Integracion en pipelines de agentes con acceso restringido: al ser un modelo gated, encaja en entornos corporativos donde se controla la distribucion de pesos.
- Investigacion sobre destilacion de modelos de gran tamano: util como caso de estudio de un modelo destilado de 145B a partir de un profesor de 150.5B.
- Prototipado de asistentes conversacionales en chino: para experimentacion interna antes de decidir si se escala a un modelo con documentacion mas completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; un modelo de 145B en precision completa (fp16) requeriria del orden de 290 GB de VRAM, por lo que en la practica exigiria cuantizacion o paralelismo multi-GPU.
- GPU recomendadas: no disponible. Para un modelo de este tamano serian necesarios multiples aceleradores (por ejemplo, varios A100 o H100) o cuantizacion agresiva.
- Cabe en GPU consumer: no disponible; con 145B parametros no es viable en una sola GPU consumer en precision completa.
- Opciones de despliegue: no disponible (no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI; la libreria declarada es transformers).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Documentacion muy escasa: sin model card detallada, benchmarks ni especificaciones de contexto, lo que dificulta evaluar su calidad real.
- Sesgos conocidos: no documentados; al estar especializado en chino tradicional de Taiwan, puede presentar sesgos culturales y linguisticos propios de ese corpus.
- Riesgo de alucinacion: no cuantificado; como en cualquier modelo generativo, debe validarse la salida antes de usarla en produccion.
- Limitaciones de idioma: la etiqueta declara unicamente zh, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del acceso gated y las posibles restricciones adicionales del modelo base.
- Caveat de produccion: la falta de datos sobre cuantizacion, contexto y tool calling hace recomendable realizar una evaluacion propia antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.1-145b-1.1-distilled
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.1-Ultra-150.5b
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
