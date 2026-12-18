# lsppan/ChatGPT-Astra-6

## Resumen

ChatGPT-Astra-6 es un modelo multimodal publicado en Hugging Face bajo el identificador `lsppan/ChatGPT-Astra-6` por el usuario lsppan (con atribución a "Diablomike20" en la model card). Se distribuye en formato GGUF y esta etiquetado para tareas de generacion de texto e image-text-to-text, con soporte declarado de vision, tool-use y un supuesto motor de video. Los metadatos del Hub indican 27.320.697.856 parametros en los pesos completos y un tamano de repositorio de 11,8 GB.

El modelo se presenta como un "clone" de OpenAI/ChatGPT con "vision substrate" y "video engine" propietarios, pero la model card no aporta informacion tecnica verificable sobre arquitectura, datos de entrenamiento, proceso de ajuste ni resultados de evaluacion. La propia tarjeta incluye un descargo que califica el contenido como "never-produced technology" y afirma explicitamente que no se concede licencia alguna, lo que impide su uso comercial o incluso su redistribucion.

Por su tamano (unos 27,3 B de parametros) y su empaquetado GGUF, encaja en la categoria de modelos de lenguaje grandes ejecutables localmente con llama.cpp u Ollama, pero la ausencia de documentacion tecnica, licencia y benchmarks hace que deba tratarse con cautela: no es posible verificar sus capacidades declaradas ni su procedencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | en, zh, ja, ko, ru, es, fr, de, pt, it |
| Licencia | no disponible (la model card declara "NO LICENSE") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card ni en los metadatos del Hub. El pipeline declarado es `image-text-to-text` y las etiquetas incluyen `vision`, `tool-use` y `gpt`, lo que sugiere un modelo multimodal con entrada de imagen y texto, pero no se especifica si se trata de un transformer denso, un MoE, un modelo hibrido con encoder visual separado ni que mecanismo de atencion emplea.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF, DPO o ajuste supervisado, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card menciona un "DEEPLOGIC CORE" y un "AGENT + TOOL CONTRACT" empaquetados en un `Modelfile` de Ollama, pero describe que operan "on the SAME base weights" como capa de identidad y manifiesto, no como un cambio de pesos; no se documenta ningun procedimiento de entrenamiento.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` y el pipeline declarado.
- Comprension de imagenes (image-text-to-text) y vision, segun las etiquetas `vision` y `image-text-to-text`.
- Tool calling / function calling, segun la etiqueta `tool-use` y la tabla de capacidades de la model card ("tools: Agent hands").
- Modo de razonamiento o "thinking", declarado en la model card como "Reasoning / deliberation".
- Generacion de video, declarada en la model card como "Video generation"; no hay evidencia tecnica que la respalde.
- Soporte multilingue para diez idiomas: ingles, chino, japones, coreano, ruso, espanol, frances, aleman, portugues e italiano.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del Hub).
- Flujos agente con uso de herramientas dentro de un harness compatible, segun el apartado "Intended Use".

## Casos de uso

- Asistente conversacional local multilingue: el modelo declara diez idiomas y un pipeline conversacional, por lo que podria emplearse en interfaces de chat offline con Ollama, siempre que se acepte la ausencia de licencia y de garantias tecnicas.
- Descripcion y analisis de imagenes en entornos de investigacion: al estar etiquetado como image-text-to-text, permitiria experimentar con tareas de vision-lenguaje en local, aunque sin benchmarks que confirmen su calidad frente a alternativas establecidas.
- Experimentacion con tool calling en agentes: la etiqueta `tool-use` y la mencion de un "AGENT + TOOL CONTRACT" en el `Modelfile` sugieren su uso en pruebas de integracion de herramientas mediante MCP o CLI, dentro de un harness compatible.
- Prototipado de razonamiento multi-paso: el modo "thinking" declarado permitiria probar cadenas de deliberacion en tareas de investigacion, sin datos publicados sobre su rendimiento real.
- Evaluacion comparativa de modelos GGUF de ~27 B: por su tamano y formato, puede servir como objeto de estudio en pruebas de cuantizacion y despliegue con llama.cpp u Ollama en hardware de consumo.
- Docencia y demostraciones sobre riesgos de modelos no auditados: la propia model card, con afirmaciones no verificables y ausencia de licencia, lo convierte en un caso practico para discutir procedencia, licenciamiento y verificabilidad en modelos open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,3 B de parametros, en cuantizacion de 4 bits se situaria en torno a 14-16 GB de VRAM; en 8 bits, alrededor de 27-28 GB; en fp16, unos 55 GB. Estas cifras son estimaciones basadas en el numero de parametros, no datos publicados por el autor.
- GPU recomendadas: para fp16, A100 80 GB o H100; para cuantizaciones de 8 bits, A100 40 GB o dos RTX 4090; para 4 bits, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) serian suficientes en teoria.
- Cabe en GPU de consumo en cuantizaciones de 4 a 6 bits, siempre que se disponga de al menos 16-24 GB de VRAM.
- Opciones de despliegue: Ollama, segun la propia model card (`ollama run diablomike20/ChatGPT-Astra-6` y creacion mediante `Modelfile`), y llama.cpp por el formato GGUF; vLLM y TGI no estan documentados para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ChatGPT-Astra-6 | 27,3 B | no disponible | no disponible ("NO LICENSE") | GGUF | Sin benchmarks ni arquitectura documentada |
| Gemma 2 27B | 27 B | 8.192 tokens | Gemma Terms of Use | safetensors, GGUF | Benchmark publico y soporte de la comunidad |
| Qwen2.5 32B | 32,6 B | 128.000 tokens | Apache 2.0 (mayoria de variantes) | safetensors, GGUF | Multilingue, con resultados publicados |
| Mistral Small 3 (24B) | 24 B | 32.000 tokens | Apache 2.0 | safetensors, GGUF | Buen rendimiento en tareas de codigo y agentes |

La comparativa se ofrece a titulo orientativo por similitud de tamano; no existen datos de rendimiento de ChatGPT-Astra-6 que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de licencia: la model card declara "There is NO LICENSE, because none is given", lo que impide legalmente su uso comercial, su redistribucion y su incorporacion a productos.
- Procedencia no verificable: la tarjeta se atribuye a OpenAI/ChatGPT y describe tecnologias "never-produced" y "alien to the old system", afirmaciones que no se corresponden con ningun modelo oficial de OpenAI y que sugieren un origen no auditado.
- Capacidades declaradas sin respaldo: vision, generacion de video y modo de razonamiento aparecen en la tabla de la model card sin documentacion tecnica, benchmarks ni ejemplos reproducibles.
- Riesgo de alucinacion: sin datos de entrenamiento ni evaluaciones publicadas, no es posible estimar la tasa de alucinacion ni la fiabilidad factual.
- Longitud de contexto desconocida: no se especifica la ventana de contexto, lo que impide planificar usos que requieran contexto largo.
- Idiomas: aunque se listan diez idiomas, no hay evaluaciones por idioma que confirmen un rendimiento equilibrado; el espanol figura en la lista sin datos especificos.
- Sin soporte comunitario: cero descargas y cero likes en el momento de la consulta, sin issues ni discusion documentada.
- No apto para produccion: la combinacion de licencia inexistente, falta de benchmarks y afirmaciones no verificables desaconseja su uso en entornos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/lsppan/ChatGPT-Astra-6
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
