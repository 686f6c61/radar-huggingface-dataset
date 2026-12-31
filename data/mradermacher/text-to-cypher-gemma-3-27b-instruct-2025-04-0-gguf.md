# mradermacher/text-to-cypher-Gemma-3-27B-Instruct-2025.04.0-GGUF

## Resumen

`text-to-cypher-Gemma-3-27B-Instruct-2025.04.0-GGUF` es la version cuantizada en formato GGUF del modelo `neo4j/text-to-cypher-Gemma-3-27B-Instruct-2025.04.0`, un ajuste fino de Gemma 3 de 27.000 millones de parametros orientado a la generacion de consultas Cypher para bases de datos de grafos Neo4j. El modelo original lo desarrolla Neo4j y la cuantizacion la publica mradermacher. Resuelve el problema de traducir lenguaje natural a consultas Cypher correctas sobre un esquema de grafo dado.

El repositorio ofrece 12 cuantizaciones GGUF estaticas (desde Q2_K de 10,6 GB hasta Q8_0 de 28,8 GB, mas dos ficheros mmproj para el modulo multimodal de Gemma 3), lo que permite ejecutar un modelo de 27B en GPUs de consumo o en CPU mediante llama.cpp y derivados. Es relevante porque facilita el despliegue local de un modelo especializado en generacion de codigo Cypher sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 3 27B Instruct, no disponible detalle adicional) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (modelo base en safetensors, segun metadatos del Hub) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3 de 27B en su variante Instruct y ha sido ajustado por Neo4j para la tarea text-to-Cypher. La cuantizacion la realiza mradermacher con cuantizacion estatica (quantize_version 2, salida en tensor cuantizado, conversion de tipo hf). La model card del repositorio cuantizado no detalla la composicion del dataset de ajuste, el numero de tokens de entrenamiento ni si se empleo RLHF o DPO. Indica unicamente que existen cuantizaciones ponderadas/imatrix en un repositorio hermano (`text-to-cypher-Gemma-3-27B-Instruct-2025.04.0-i1-GGUF`), que suelen ofrecer mejor calidad a igual tamano que las estaticas.

Se incluyen dos ficheros mmproj (Q8_0 y f16), lo que indica que la cuantizacion conserva el modulo multimodal de Gemma 3 para procesar imagenes en llama.cpp.

## Capacidades

- Generacion de texto conversacional y generacion de consultas Cypher a partir de lenguaje natural.
- Traduccion de preguntas en lenguaje natural a Cypher sobre un esquema de grafo proporcionado en el prompt.
- Conversacion multi-turno (tag conversational).
- Capacidad multimodal de vision conservada via ficheros mmproj de Gemma 3.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explicito en la informacion disponible.
- Idiomas: solo ingles segun los metadatos.

## Casos de uso

- Consultas ad hoc sobre bases de datos Neo4j: un usuario formula una pregunta en ingles sobre entidades y relaciones del grafo y el modelo devuelve la consulta Cypher correspondiente, reduciendo la barrera de entrada al lenguaje de consulta.
- Asistentes de exploracion de grafos: integrado en una interfaz conversacional que recibe el esquema del grafo y genera consultas iterativas para explorar vecindades, caminos o agregaciones.
- Generacion de consultas en pipelines de analitica: traducir informes en lenguaje natural a Cypher para ejecucion automatizada contra Neo4j en procesos batch.
- Educacion y formacion en Cypher: uso interactivo para mostrar como se traduce una intencion a una consulta correcta, con cuantizaciones Q4_K_M ejecutables en portatiles con GPU de consumo.
- Prototipado local sin nube: con Q4_K_M (16,6 GB) o Q4_K_S (15,8 GB) se puede ejecutar en una RTX 4090 de 24 GB, util para entornos con requisitos de privacidad.
- Desarrollo de aplicaciones con knowledge graphs: generar Cypher en tiempo de desarrollo para acelerar la escritura de consultas complejas con multiples patrones y filtros.
- Despliegue en CPU mediante llama.cpp: la cuantizacion GGUF permite servir el modelo en servidores sin GPU para cargas de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~10,6 GB (Q2_K) hasta ~28,8 GB (Q8_0), mas el margen de contexto y el mmproj (0,7-1,0 GB) si se usa vision.
- Cuantizaciones recomendadas por el autor: Q4_K_S (15,8 GB) y Q4_K_M (16,6 GB), marcadas como "fast, recommended"; Q6_K (22,3 GB) como "very good quality"; Q8_0 (28,8 GB) como "fast, best quality".
- GPU consumer: Q4_K_S y Q4_K_M caben en una RTX 4090 (24 GB) o RTX 3090 (24 GB); Q5_K_M (19,4 GB) tambien cabe en 24 GB con margen limitado. Las cuantizaciones Q6_K y Q8_0 requieren GPUs de 24 GB o mas con cuidado, o GPUs de datacenter.
- GPUs de datacenter: A100 40/80 GB, H100 80 GB para las cuantizaciones mas grandes o para mayor contexto y concurrencia.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, text-generation-webui) gracias al formato GGUF; el soporte de vLLM o TGI para GGUF es limitado en comparacion con safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| text-to-cypher-Gemma-3-27B-Instruct-2025.04.0 (GGUF) | 27B | no disponible | Text-to-Cypher | no disponible | Hugging Face (GGUF) |
| neo4j/text-to-cypher-Gemma-3-27B-Instruct-2025.04.0 | 27B | no disponible | Text-to-Cypher | no disponible | Hugging Face (safetensors) |
| Gemma 3 27B Instruct (base) | 27B | no disponible | Uso general | no disponible | Hugging Face |
| text-to-cypher-Gemma-3-27B-Instruct-2025.04.0-i1-GGUF | 27B | no disponible | Text-to-Cypher con imatrix | no disponible | Hugging Face |

La ventaja del repositorio cuantizado frente a los safetensors originales es la reduccion de tamano y la ejecucion en llama.cpp; la variante i1-GGUF suele ofrecer mejor relacion calidad/tamano a cambio de mayor coste de computo para generar los ficheros.

## Limitaciones y advertencias

- Modelo especializado en text-to-Cypher: su rendimiento fuera de esa tarea (razonamiento general, codigo no Cypher) no esta documentado y puede degradarse respecto al Gemma 3 27B Instruct base.
- Idioma: solo ingles segun los metadatos; el comportamiento en castellano no esta garantizado.
- Licencia no disponible en la informacion: no se puede confirmar si se permite uso comercial; verificar la licencia del modelo base antes de produccion.
- Riesgo de alucinacion en consultas Cypher: puede generar nombres de nodos, propiedades o relaciones inexistentes si el esquema proporcionado es incompleto.
- Contexto: la longitud de contexto no se indica en la model card del cuantizado.
- Las cuantizaciones Q2_K y Q3_K pueden degradar la precision en tareas de generacion de codigo; se recomienda Q4_K_M o superior.
- Los ficheros mmproj permiten vision, pero la model card no documenta tareas multimodales especificas para este ajuste fino.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/text-to-cypher-Gemma-3-27B-Instruct-2025.04.0-GGUF
- Repositorio i1-GGUF (imatrix): https://huggingface.co/mradermacher/text-to-cypher-Gemma-3-27B-Instruct-2025.04.0-i1-GGUF
- Modelo base: https://huggingface.co/neo4j/text-to-cypher-Gemma-3-27B-Instruct-2025.04.0
- Lista de descargas del cuantizador: https://hf.tst.eu/model#text-to-cypher-Gemma-3-27B-Instruct-2025.04.0-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
