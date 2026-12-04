# mradermacher/smolgpt-fables-i1-GGUF

## Resumen

smolgpt-fables-i1-GGUF es la coleccion de cuantizaciones GGUF, generadas con imatrix, del modelo neonforestmist/smolgpt-fables, un modelo de lenguaje pequeno (1.711.376.384 parametros, aproximadamente 1,7 mil millones) especializado en escritura creativa y generacion de historias y fabulas. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos abiertos, y el modelo base procede de neonforestmist. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

El interes de esta publicacion es practico: ofrece el modelo base en una bateria muy amplia de cuantizaciones (desde IQ1_S de 0,5 GB hasta Q6_K de 1,5 GB), lo que permite ejecutarlo en hardware muy modesto, incluido un portatil sin GPU dedicada o una Raspberry Pi con suficiente RAM. El modelo esta afinado para generacion controlada de ficcion y seguimiento de instrucciones, y se entrena sobre el dataset neonforestmist/smolgpt-markdown-stories.

No se dispone de informacion publica sobre la longitud de contexto, la composicion exacta del dataset de entrenamiento ni resultados de benchmarks. Esta ficha se limita a los datos verificables de la model card y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; probablemente decoder-only, sin confirmar) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; ademas de un fichero imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion disponible. Los metadatos indican que el modelo base es compatible con transformers y que se trata de un modelo de lenguaje pequeno (small-language-model) orientado a escritura creativa, generacion de historias y generacion controlada. El nombre "smolgpt" sugiere una implementacion tipo GPT decoder-only, pero no se confirma en la documentacion proporcionada. No se especifican el numero de capas, dimensiones ocultas, cabezas de atencion ni el mecanismo de atencion.

El entrenamiento se realizo sobre el dataset neonforestmist/smolgpt-markdown-stories, compuesto por historias en formato Markdown segun el nombre del dataset y las etiquetas del repositorio. No se dispone del numero de tokens de entrenamiento, de la composicion del dataset ni de si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Las etiquetas mencionan instruction-following y controlled-generation, lo que sugiere algun tipo de ajuste supervisado, pero no hay detalles verificables. Las cuantizaciones de esta publicacion son de tipo i1 (imatrix ponderada), generadas con el fichero imatrix incluido en el repositorio.

## Capacidades

- Generacion de texto narrativo: fabulas, cuentos e historias en ingles, con capacidad de generacion controlada segun las etiquetas del modelo.
- Seguimiento de instrucciones basicas (instruction-following) en el dominio de la escritura creativa.
- Generacion en formato Markdown, coherente con el dataset de entrenamiento.
- Conversacion: la etiqueta "conversational" figura en los metadatos del repositorio.
- Capacidades multilingues: solo ingles declarado; no se garantiza calidad en castellano ni en otros idiomas.
- No consta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documentan capacidades de codigo ni de matematicas.

## Casos de uso

- Generacion de fabulas y cuentos cortos en ingles: el modelo esta afinado especificamente sobre historias en Markdown, por lo que es adecuado para producir narrativa breve con estructura consistente en aplicaciones de ocio o educativas.
- Prototipado de demos de escritura creativa en local: con cuantizaciones de 0,5 a 1,5 GB, se puede desplegar en un portatil para probar flujos de generacion de historias sin depender de la nube.
- Generacion de contenido para juegos de rol o narrativa interactiva: su orientacion a generacion controlada permite condicionar el tono y la estructura de las respuestas en ingles.
- Educacion y aprendizaje de ingles: generacion de fabulas sencillas como material de lectura para estudiantes, dado el registro simple y el formato Markdown.
- Pruebas de pipelines de cuantizacion: el repositorio incluye un fichero imatrix y 24 variantes de cuantizacion, lo que lo convierte en un banco de pruebas util para evaluar el impacto de cada tipo de cuantizacion en la calidad narrativa.
- Experimentacion en entornos con recursos limitados: al caber en menos de 2 GB en RAM, se puede ejecutar en dispositivos embebidos o en contenedores pequenos para tareas de generacion de texto en ingles.
- Filtrado y generacion de datos sinteticos de ficcion: util para crear corpus de historias cortas en ingles para experimentos de investigacion sobre modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 0,5 GB (i1-IQ1_S) y 1,5 GB (i1-Q6_K); con overhead de contexto y runtime, contar con 1 a 2,5 GB de memoria.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) puede ejecutar las cuantizaciones de mayor calidad; las cuantizaciones IQ1 e IQ2 caben en GPUs integradas con memoria compartida.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas; tambien en CPU pura.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; los metadatos indican endpoints_compatible.
- Latencia y throughput: no disponibles. Por el tamano (1,7 B parametros), se espera una generacion rapida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| smolgpt-fables (este, cuantizado) | 1,71 B | no disponible | Apache 2.0 | GGUF | Especializado en fabulas e historias en ingles |
| SmolLM2-1.7B (Hugging Face) | 1,71 B | 8.192 tokens (segun su model card publica) | Apache 2.0 | safetensors, GGUF | Modelo generalista; no especializado en narrativa |
| Qwen2.5-1.5B | 1,54 B | 32.768 tokens (segun su model card publica) | Apache 2.0 | safetensors, GGUF | Modelo generalista multilingue |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens (segun su model card publica) | Apache 2.0 | safetensors, GGUF | Modelo generalista pequeno |

Nota: los datos de contexto y tamano de los modelos comparativos provienen de sus model cards publicas y no de la informacion proporcionada en esta ficha; se incluyen solo como referencia orientativa. No hay datos de rendimiento comparativo disponibles para smolgpt-fables.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Modelo pequeno (1,7 B parametros): capacidad limitada de razonamiento, conocimiento factual y coherencia en textos largos en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion en contenidos factuales; esta orientado a ficcion, no a respuestas verificables.
- No hay informacion sobre sesgos del dataset de entrenamiento; al ser un corpus de historias, puede reproducir estereotipos narrativos.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; la propia model card advierte que IQ1_S es "for the desperate" y Q2_K_S es "very low quality".
- La longitud de contexto no esta documentada; no se debe asumir una ventana amplia para conversaciones multi-turno largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de origen deben verificarse por separado antes de un despliegue en produccion.
- El repositorio tiene muy pocas descargas y likes (2 y 0 en el momento de la consulta), lo que indica escasa validacion por parte de la comunidad.
- No consta soporte de tool calling ni de agentes; no es adecuado para pipelines que requieran function calling.

## Enlaces

- Repositorio Hugging Face de las cuantizaciones: https://huggingface.co/mradermacher/smolgpt-fables-i1-GGUF
- Modelo base: https://huggingface.co/neonforestmist/smolgpt-fables
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/smolgpt-fables-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#smolgpt-fables-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/neonforestmist/smolgpt-markdown-stories
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
