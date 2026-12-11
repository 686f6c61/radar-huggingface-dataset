# lexicalsphere/llm-jp-4-8b-instruct-uncensored-ara-GGUF

## Resumen

llm-jp-4-8b-instruct-uncensored-ara-GGUF es una cuantizacion en formato GGUF del modelo tokinasin/llm-jp-4-8b-instruct-uncensored-ara, que a su vez deriva de llm-jp/llm-jp-4-8b-instruct, el modelo de instrucciones de 8.600 millones de parametros desarrollado por el proyecto LLM-jp (comunidad academica japonesa). El autor de esta publicacion, lexicalsphere, se limita a convertir los pesos a GGUF y aplicar una cuantizacion Q4_K_M con calibracion imatrix sobre unos 21 MB de texto en japones.

El interes del modelo reside en dos factores. Primero, es una version "uncensored": el modelo base ha sido sometido a una ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) mediante la herramienta Heretic, que elimina selectivamente las direcciones del espacio de activaciones asociadas a respuestas de rechazo, reduciendo la tasa de negativas del 5/100 declarada por el distribuidor original (no re-medida en este repositorio). Segundo, al estar en GGUF Q4_K_M, ocupa apenas 4,94 GiB, lo que permite ejecutarlo en GPUs de consumo y en CPU con llama.cpp.

Arquitectonicamente es un transformer denso tipo LlamaForCausalLM de 32 capas, hidden size 4096 y un vocabulario muy amplio de 196.608 tokens, con 65.536 tokens de contexto. Su enfoque linguistico es el japones (con soporte secundario de ingles), lo que lo hace relevante para aplicaciones de generacion de texto en japones que requieran un modelo ligero, sin filtros de rechazo y desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer denso, 32 capas, hidden 4096) |
| Parametros totales | 8.590.200.832 (8,59 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Q4_K_M (imatrix); el repo solo publica este archivo |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano del archivo 5.304.882.080 bytes (~4,94 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con 32 capas, dimension oculta de 4096 y un vocabulario de 196.608 entradas, estructura tipica de la familia Llama. La cadena de derivacion es: llm-jp/llm-jp-4-8b-instruct (modelo base de instrucciones del proyecto LLM-jp) -> tokinasin/llm-jp-4-8b-instruct-uncensored-ara (ablacion ARA con Heretic para eliminar el comportamiento de rechazo) -> esta publicacion (conversion a GGUF y cuantizacion Q4_K_M con imatrix).

La innovacion tecnica relevante no esta en el entrenamiento sino en el post-procesado: la ablacion de rango arbitrario (ARA) de Heretic identifica y suprime direcciones en el espacio de activaciones correlacionadas con respuestas de rechazo, sin reentrenar. El distribuidor original declara una tasa de rechazo de 5/100 y una divergencia KL de 0,0781 respecto al modelo base, aunque lexicalsphere indica explicitamente que estos valores no se han re-medido en este repositorio. La cuantizacion emplea calibracion imatrix con aproximadamente 21 MB de texto japones, lo que preserva mejor la calidad en ese idioma que una cuantizacion estandar. El template de chat es compatible con Harmony y va embebido en los metadatos del GGUF. No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo original.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con template de chat compatible con Harmony.
- Respuesta a instrucciones sin el sesgo de rechazo tipico de los modelos alineados de forma conservadora (comportamiento "uncensored").
- Razonamiento y generacion de texto general derivados del modelo instruct de LLM-jp.
- Soporte de conversaciones multi-turno gracias a los 65.536 tokens de contexto.
- Capacidad multilingue limitada a japones e ingles; no se declaran otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta un modo de razonamiento explicito (thinking mode) ni etiquetas think.

## Casos de uso

- Generacion de texto en japones en entornos con hardware limitado: el GGUF Q4_K_M de 4,94 GiB cabe en una GPU de consumo de 8 GB o incluso en CPU, lo que permite desplegar un modelo de 8,6 B en japones sin infraestructura dedicada.
- Prototipado rapido de asistentes conversacionales en japones: con llama.cpp u Ollama se puede levantar un servidor de chat local en minutos, usando el template Harmony embebido en el GGUF.
- Investigacion sobre alineacion y censura: util para estudiar el efecto de la ablacion ARA comparando respuestas con el modelo base llm-jp-4-8b-instruct en las mismas prompts.
- Generacion creativa sin restricciones tematicas: escritura de ficcion, guiones o contenido editorial en japones donde los filtros de rechazo del modelo base resultan un obstaculo.
- Procesamiento de documentos largos en japones: los 65.536 tokens de contexto permiten resumir o extraer informacion de articulos, informes o transcripciones extensas en una sola pasada.
- Despliegue en el borde (edge) o en portatiles: al ser un unico archivo GGUF, se puede distribuir con la aplicacion y ejecutar sin conexion, util para herramientas de escritura asistida offline en japones.
- Fine-tuning ligero sobre la version desquantizada: aunque el repo solo publica Q4_K_M, la licencia Apache 2.0 permite derivar y ajustar el modelo para dominios verticales (legal, medico, atencion al cliente) en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado por el distribuidor original (no verificado en este repositorio) es una tasa de rechazo de 5/100 y una divergencia KL de 0,0781 respecto al modelo base tras la ablacion ARA.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB con Q4_K_M (archivo de 4,94 GiB mas overhead de contexto y cache KV). Con contexto completo de 65.536 tokens la cache KV anade varios GB adicionales segun el tipo de cuantizacion de la cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en datacenter, A100 o H100 aunque estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM para contextos moderados; con 6 GB puede requerir offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-completion, llama-server), Ollama, y cualquier runtime compatible con GGUF. El autor advierte que el fork de llm-jp de `llama-cli -st` puede fallar con el formato de salida (peg-native); en ese caso recomienda usar prompt crudo con `llama-completion`.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| llm-jp-4-8b-instruct-uncensored-ara-GGUF (este) | 8,59 B | 65.536 | ja, en | Apache 2.0 | GGUF Q4_K_M |
| llm-jp/llm-jp-4-8b-instruct (base) | 8,59 B | 65.536 | ja, en | Apache 2.0 | safetensors |
| tokinasin/llm-jp-4-8b-instruct-uncensored-ara (origen) | 8,59 B | 65.536 | ja, en | Apache 2.0 | safetensors |

La comparativa se limita a la cadena de derivacion porque no se dispone de datos de benchmarks que permitan contrastar el rendimiento con otros modelos de 8 B en japones. Frente al modelo base, la diferencia principal es la eliminacion del comportamiento de rechazo y el formato GGUF cuantizado; frente al modelo de tokinasin, la diferencia es unicamente el formato y la cuantizacion.

## Limitaciones y advertencias

- Modelo "uncensored": la ablacion ARA elimina las respuestas de rechazo, lo que implica que el modelo puede generar contenido sensible, ofensivo o inseguro sin filtros. No es adecuado para aplicaciones de cara al publico sin una capa de moderacion externa.
- Riesgo de alucinacion: como cualquier LLM de 8 B, puede inventar hechos, citas o referencias, especialmente en contextos largos o en temas poco representados en sus datos de entrenamiento.
- Cobertura linguistica limitada a japones e ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- La cuantizacion Q4_K_M introduce perdida de calidad respecto a los pesos originales en safetensors; el autor no publica comparativas de perplejidad ni evaluaciones que cuantifiquen esa perdida.
- Los valores de rechazo (5/100) y KL (0,0781) son declaraciones del distribuidor original y no se han re-medido en este repositorio.
- Incompatibilidad conocida con `llama-cli -st` del fork de llm-jp en el formato de salida; requiere usar prompt crudo.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad legal del contenido generado por un modelo sin filtros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lexicalsphere/llm-jp-4-8b-instruct-uncensored-ara-GGUF
- Modelo de origen (uncensored ARA): https://huggingface.co/tokinasin/llm-jp-4-8b-instruct-uncensored-ara
- Modelo base de instrucciones: https://huggingface.co/llm-jp/llm-jp-4-8b-instruct
