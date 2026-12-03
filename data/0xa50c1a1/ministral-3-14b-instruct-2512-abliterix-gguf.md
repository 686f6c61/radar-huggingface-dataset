# 0xA50C1A1/Ministral-3-14B-Instruct-2512-abliterix-gguf

## Resumen

Ministral-3-14B-Instruct-2512-abliterix-gguf es una distribucion en formato GGUF del modelo Ministral-3-14B-Instruct-2512-abliterix, publicado por el usuario 0xA50C1A1. Se trata de una cuantizacion de un modelo derivado de la familia Ministral de Mistral AI, sometido a un proceso de "abliteration" (eliminacion o atenuacion de las capas de rechazo alineadas) para producir una variante sin censura. El repositorio incluye pesos cuantizados en Q4_K_L y un proyector de vision en Q8_0, lo que confirma que el modelo base conserva capacidades multimodales.

El modelo cuenta con 13.506.073.600 parametros (aproximadamente 13,5 mil millones), lo que lo situa en la gama de 14B. El repositorio ocupa 9,2 GB y esta pensado para su uso con llama.cpp y entornos compatibles con GGUF. La licencia declarada es Apache 2.0.

La relevancia de esta ficha radica en que documenta una variante no oficial, publicada por un tercero, de un modelo de Mistral. Es importante senalar que el autor original del modelo base no es 0xA50C1A1, sino que este ultimo ha aplicado el proceso de abliteration y la cuantizacion. La model card disponible es extremadamente escasa y no incluye informacion sobre arquitectura, entrenamiento, benchmarks ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Ministral-3 de Mistral AI; transformer, presumiblemente) |
| Parametros totales | 13.506.073.600 (13,5B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_L (8,7 GB), proyector de vision Q8_0 (480 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada. Por el nombre y el tamano (13,5B parametros), se trata presumiblemente de un transformer denso derivado de la familia Ministral de Mistral AI, pero no se confirma en la documentacion disponible. La presencia de un proyector de vision en Q8_0 indica que el modelo base incorpora capacidades multimodales (vision), aunque no se detalla el mecanismo de integracion.

Respecto al entrenamiento, la model card no aporta datos sobre numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El proceso de "abliteration" aplicado por el autor consiste en la modificacion de los pesos para reducir la tendencia del modelo a rechazar peticiones, pero no se documenta la metodologia concreta empleada. Tampoco se especifica si el modelo base Ministral-3-14B-Instruct-2512 es una version oficial de Mistral AI o una variante ya modificada por el mismo autor.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Capacidades de vision, inferidas de la presencia del proyector mmproj en Q8_0.
- Comportamiento "uncensored" y "abliterated": el modelo ha sido modificado para reducir los rechazos ante peticiones que el modelo original declinaria.
- Compatibilidad con llama.cpp y endpoints compatibles (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: el formato GGUF y la cuantizacion Q4_K_L (8,7 GB) permiten ejecutar el modelo en equipos con GPU de consumo, usando llama.cpp u Ollama, sin necesidad de infraestructura en la nube.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento del modelo ante peticiones que el original rechazaria, util para analisis de sesgos y robustez.
- Procesamiento de documentos con imagenes: gracias al proyector de vision, el modelo puede recibir imagenes junto con texto, adecuado para tareas de descripcion o extraccion de informacion visual en local.
- Generacion de texto creativo sin restricciones: el caracter uncensored lo hace adecuado para experimentacion con narrativa o contenido que los modelos alineados suelen rechazar, siempre con las cautelas legales correspondientes.
- Prototipado de asistentes conversacionales: la etiqueta conversational y el soporte de llama.cpp permiten integrarlo rapidamente en prototipos de chatbot.
- Evaluacion comparativa de cuantizaciones: al ofrecer Q4_K_L con embeddings en Q8_0, sirve para medir el impacto de la cuantizacion en la calidad frente a los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB para la cuantizacion Q4_K_L (8,7 GB de pesos) mas el proyector de vision (480 MB) y el overhead de contexto.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 4080, A100, H100; cualquier GPU con al menos 12 GB de VRAM para Q4_K_L con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM (RTX 3060 12GB, RTX 4070 Ti, RTX 4080, RTX 4090). En tarjetas de 8 GB podria requerir offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con endpoints GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-abliterix-gguf | 13,5B | no disponible | Apache 2.0 | GGUF | Variante abliterated cuantizada, con vision |
| Ministral-3-14B-Instruct-2512-abliterix | 13,5B | no disponible | Apache 2.0 | safetensors (presumiblemente) | Modelo base del que deriva esta cuantizacion |
| Ministral-3-14B (familia Mistral) | ~14B | no disponible | no disponible | no disponible | Modelo original de Mistral AI, con alineacion estandar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no se documentan arquitectura, contexto, idiomas, entrenamiento ni benchmarks, lo que dificulta evaluar su idoneidad para produccion.
- El proceso de abliteration puede degradar capacidades del modelo original (razonamiento, seguimiento de instrucciones) y aumentar la probabilidad de respuestas inapropiadas o daninas.
- Riesgo de alucinacion: no cuantificado, pero inherente a los modelos de lenguaje de este tamano.
- Al ser una variante "uncensored", puede generar contenido que viole politicas de uso en entornos corporativos o plataformas con moderacion.
- La licencia Apache 2.0 se declara en el repositorio, pero al derivar de un modelo de Mistral AI conviene verificar los terminos de la licencia original del modelo base antes de uso comercial.
- No se confirma el soporte de tool calling ni de agentes, por lo que no deberia asumirse en pipelines de produccion.
- El repositorio tiene muy pocas descargas (186) y cero likes, lo que sugiere poca validacion por parte de la comunidad.
- La fecha de creacion indicada (2026) es inusual y conviene tratarla con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xA50C1A1/Ministral-3-14B-Instruct-2512-abliterix-gguf
- Modelo base: https://huggingface.co/0xA50C1A1/Ministral-3-14B-Instruct-2512-abliterix
- GGUF Q4_K_L: https://huggingface.co/0xA50C1A1/Ministral-3-14B-Instruct-2512-abliterix-gguf/resolve/main/Ministral-3-14B-Instruct-2512-abliterix-Q4_K_L.gguf
- Proyector de vision Q8_0: https://huggingface.co/0xA50C1A1/Ministral-3-14B-Instruct-2512-abliterix-gguf/resolve/main/Ministral-3-14B-Instruct-2512-abliterix-mmproj-Q8_0.gguf
