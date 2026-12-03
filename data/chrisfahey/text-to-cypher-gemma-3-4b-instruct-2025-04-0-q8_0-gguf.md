# chrisfahey/text-to-cypher-Gemma-3-4B-Instruct-2025.04.0-Q8_0-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF en Q8_0 del modelo `neo4j/text-to-cypher-Gemma-3-4B-Instruct-2025.04.0`, un ajuste fino especializado de Gemma 3 4B Instruct orientado a la traduccion de lenguaje natural a Cypher, el lenguaje de consulta de grafos de Neo4j. Lo publica el usuario chrisfahey mediante el espacio GGUF-my-repo de ggml.ai, que automatiza la conversion con llama.cpp. No se trata de un modelo nuevo, sino de un artefacto de distribucion optimizado para inferencia local con llama.cpp y compatible con endpoints.

El modelo base, desarrollado por Neo4j, resuelve un problema concreto: que aplicaciones y agentes puedan generar consultas Cypher correctas a partir de preguntas en lenguaje natural sin que el usuario conozca la sintaxis del lenguaje. El ajuste se ha realizado sobre el dataset `neo4j/text2cypher-2025v1`, lo que lo hace relevante para entornos de grafos de conocimiento, RAG sobre grafos y asistentes de bases de datos.

La variante aqui descrita pesa 4,1 GB y contiene 3.880.263.168 parametros en su version original en safetensors. Al estar cuantizada en Q8_0, mantiene una fidelidad numerica alta respecto al modelo original y es adecuada para despliegues en CPU o GPU con requisitos de memoria moderados. La licencia es Gemma, lo que impone condiciones especificas de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajustado para text2cypher |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 2048`) |
| Tipos de cuantizacion | Q8_0 (unica variante en este repo) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un Gemma 3 4B Instruct, un transformer decoder-only de la familia Gemma 3 de Google, ajustado por Neo4j sobre el dataset `neo4j/text2cypher-2025v1`. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales sobre el ajuste supervisado. El pipeline declarado es `text2text-generation` y las etiquetas incluyen `conversational`, lo que sugiere un formato de dialogo instruct.

La innovacion principal de este artefacto no esta en la arquitectura, sino en el proceso de cuantizacion: la conversion a GGUF Q8_0 se realizo con llama.cpp a traves del espacio GGUF-my-repo de ggml.ai. Q8_0 es una cuantizacion de 8 bits por bloque que preserva en gran medida la calidad del modelo original, a costa de un tamano mayor que otras variantes como Q4_K_M. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de consultas Cypher a partir de descripciones en lenguaje natural, tarea principal del ajuste.
- Generacion de texto conversacional heredada de Gemma 3 4B Instruct.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el modelo base Gemma 3 es multilingue, pero no se confirma el alcance en este ajuste.
- Capacidad especial: especializacion en el dominio de grafos de Neo4j y el lenguaje Cypher.
- Modo thinking o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de consultas para Neo4j: el modelo traduce preguntas de negocio en lenguaje natural a Cypher, permitiendo que usuarios no tecnicos consulten grafos de conocimiento sin aprender la sintaxis.
- RAG sobre grafos: integrado en un pipeline que recupera contexto de un grafo Neo4j, el modelo genera las consultas Cypher necesarias para navegar relaciones y entidades.
- Generacion de consultas en herramientas de BI: un analista describe una pregunta y el modelo produce la consulta Cypher que alimenta un cuadro de mando o un informe.
- Automatizacion de tareas de exploracion de datos: el modelo puede generar consultas de exploracion (listar nodos, relaciones, propiedades) para que un agente descubra la estructura de un grafo desconocido.
- Despliegue local con llama.cpp: al estar en GGUF Q8_0, se ejecuta con `llama-cli` o `llama-server` en estaciones de trabajo sin GPU dedicada, lo que facilita prototipos y entornos de desarrollo aislados.
- Educacion y formacion: sirve como herramienta de aprendizaje de Cypher, mostrando la consulta equivalente a una pregunta formulada en lenguaje natural.
- Integracion en endpoints compatibles: la etiqueta `endpoints_compatible` permite servirlo detras de una API compatible con el formato de Hugging Face, facilitando su uso en aplicaciones web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: aproximadamente 4,1 GB solo para los pesos, mas overhead de contexto y KV cache; en la practica, entre 5 y 6 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM, como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y cualquier runtime compatible con GGUF; no se confirma soporte en vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| chrisfahey/text-to-cypher-Gemma-3-4B-Instruct-2025.04.0-Q8_0-GGUF | 3.880.263.168 | no disponible | GGUF Q8_0 | gemma | Text2Cypher especializado |
| neo4j/text-to-cypher-Gemma-3-4B-Instruct-2025.04.0 | 3.880.263.168 | no disponible | safetensors | gemma | Text2Cypher (modelo base) |
| Gemma 3 4B Instruct (Google) | ~4B | no disponible | safetensors, GGUF | gemma | Proposito general |

La comparativa se limita al modelo base y a la familia Gemma 3, ya que no se dispone de datos de rendimiento de alternativas especializadas en text2cypher en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en text2cypher; su rendimiento en tareas generales puede ser inferior al de Gemma 3 4B Instruct sin ajustar.
- Riesgo de alucinacion en la generacion de Cypher: puede producir consultas sintacticamente validas pero semanticamente incorrectas respecto al esquema real del grafo.
- No se documentan los sesgos conocidos del ajuste ni la composicion del dataset de entrenamiento.
- Limitaciones de contexto e idioma no disponibles; el ejemplo de la model card usa `-c 2048`, lo que sugiere que contextos mayores pueden requerir verificacion.
- La licencia Gemma impone condiciones de uso comercial y de redistribucion que deben revisarse antes de un despliegue en produccion.
- Al ser una cuantizacion Q8_0, el rendimiento puede diferir ligeramente del modelo original en safetensors.
- No se confirma soporte oficial de Ollama, vLLM o TGI para este artefacto concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chrisfahey/text-to-cypher-Gemma-3-4B-Instruct-2025.04.0-Q8_0-GGUF
- Modelo base: https://huggingface.co/neo4j/text-to-cypher-Gemma-3-4B-Instruct-2025.04.0
- Dataset: https://huggingface.co/datasets/neo4j/text2cypher-2025v1
- Espacio de conversion GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
