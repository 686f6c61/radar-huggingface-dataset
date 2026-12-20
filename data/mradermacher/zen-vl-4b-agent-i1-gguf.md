# mradermacher/zen-vl-4b-agent-i1-GGUF

## Resumen

`mradermacher/zen-vl-4b-agent-i1-GGUF` es la version cuantizada en formato GGUF del modelo multimodal `zenlm/zen-vl-4b-agent`, un modelo de vision-lenguaje de aproximadamente 4.022 millones de parametros (4B) desarrollado por zenlm (Hanzo). El modelo base esta disenado para tareas de image-text-to-text, es decir, recibe imagenes y texto y genera respuestas textuales, con un enfoque declarado en su nombre hacia casos de uso de tipo agente. La cuantizacion corre a cargo de mradermacher, que publica variantes con cuantizacion ponderada mediante imatrix (metodo i1) en un rango que va desde 1,2 GB (IQ1_S) hasta 3,4 GB (Q6_K).

La relevancia practica de esta ficha reside en que permite ejecutar un modelo multimodal de 4B en hardware de consumo mediante llama.cpp u otros runtimes compatibles con GGUF, algo inviable con el modelo original en precision completa. El repositorio acumula 2.253 descargas y 2 likes en el momento de la consulta, y el modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada: la model card del cuantizador solo documenta el proceso de cuantizacion y los ficheros generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text, tipo transformer de vision-lenguaje) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix, tipo i1) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo base `zenlm/zen-vl-4b-agent` en la informacion disponible. Los metadatos indican que se trata de un modelo multimodal de tipo image-text-to-text con 4.022.468.096 parametros, etiquetado como vision, multimodal y conversacional. El nombre del modelo sugiere un diseno orientado a agentes, pero no se especifica si emplea atencion estandar, atencion lineal, arquitectura hibrida o alguna variante de Mixture of Experts.

Respecto al entrenamiento, la model card disponible corresponde al cuantizador (mradermacher) y no al autor original, por lo que no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion tecnica relevante del proceso de cuantizacion es que se han generado cuantizaciones ponderadas con imatrix (metodo i1), lo que suele mejorar la calidad frente a cuantizaciones estaticas del mismo tamano. El repositorio incluye un fichero `zen-vl-4b-agent.imatrix.gguf` de 0,1 GB para que terceros puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto a partir de imagenes y texto (pipeline image-text-to-text).
- Comprension visual multimodal: descripcion de imagenes, respuesta a preguntas sobre contenido visual.
- Conversacion multi-turno, segun la etiqueta `conversational`.
- Orientacion a casos de uso de agente, segun el nombre del modelo (`agent`), aunque no se detallan capacidades especificas de tool calling o planificacion multi-paso en la informacion disponible.
- Soporte de un unico idioma declarado: ingles.
- No se documentan capacidades de audio, modo de razonamiento explicito ni function calling en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con soporte visual: el modelo puede recibir capturas de pantalla o fotos enviadas por el usuario y responder en ingles sobre su contenido, integrado en un chatbot conversacional. Su tamano de 4B permite desplegarlo en infraestructura modesta.
- Clasificacion y etiquetado de imagenes en pipelines de datos: uso del modelo para generar descripciones o etiquetas de imagenes en procesos batch de curacion de datasets, aprovechando las cuantizaciones Q4_K_M (2,6 GB) para alto throughput en GPU de consumo.
- Asistentes de accesibilidad: descripcion de imagenes para usuarios con discapacidad visual, ejecutandose localmente en equipos con GPU de gama media gracias a las variantes de 2-3 GB.
- Prototipado de agentes multimodales: el nombre `agent` sugiere su uso como base para prototipos de agentes que interpretan el entorno visual (por ejemplo, analisis de capturas de interfaz), aunque las capacidades de tool calling no estan confirmadas.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o fotos de documentos en ingles, en aplicaciones de back-office que requieran procesamiento local por privacidad.
- Investigacion academica en modelos de vision-lenguaje pequenos: el rango completo de cuantizaciones (de 1,2 GB a 3,4 GB) permite estudiar el impacto de la cuantizacion en un VLM de 4B en entornos con recursos limitados.
- Despliegue en edge computing: las variantes IQ2/IQ3 (1,3-2,3 GB) permiten ejecutar el modelo en dispositivos con poca memoria, utiles para demos offline o entornos sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,5 GB y 4 GB segun cuantizacion (IQ1_S de 1,2 GB en disco hasta Q6_K de 3,4 GB), mas overhead del contexto y del proyector multimodal (mmproj, alojado en el repositorio estatico).
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM es suficiente para las cuantizaciones Q4_K_M o Q5_K_M; para Q6_K se recomienda al menos 6 GB. En servidores, A100 o H100 no son necesarias dado el tamano, pero permitirian mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) o incluso GPUs integradas con 4-6 GB compartidos para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, koboldcpp) son los runtimes naturales para GGUF; tambien es posible usar llama-cpp-python. No se indica compatibilidad con vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zen-vl-4b-agent (i1-GGUF, este) | 4,02B | no disponible | Apache 2.0 | GGUF (24 cuantizaciones) | VLM de 4B, solo ingles, orientado a agentes |
| Modelos VLM de ~4B comparables (p. ej., Qwen2-VL-2B/7B, Phi-3.5-Vision, Llama-3.2-11B-Vision) | 2B-11B | no disponible en esta ficha | variable | GGUF disponible en la comunidad | No se dispone de datos de comparacion directa en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta nada sobre sesgos del modelo base.
- Riesgo de alucinacion: no cuantificado; como todo VLM de 4B, es esperable un riesgo apreciable en tareas de percepcion fina, pero no hay evaluaciones publicadas en la informacion disponible.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles (`en`); no se recomienda su uso en castellano u otros idiomas sin evaluacion previa. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar la licencia del modelo base `zenlm/zen-vl-4b-agent` por si hubiera terminos adicionales no reflejados en los metadatos.
- Caveats para produccion: las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior. Los ficheros mmproj del proyector multimodal estan en el repositorio estatico (`mradermacher/zen-vl-4b-agent-GGUF`), no en este repositorio i1, por lo que es necesario descargarlos por separado para usar la parte visual.
- La model card no documenta el proceso de entrenamiento ni evaluaciones, lo que dificulta estimar su fiabilidad en tareas criticas.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/zen-vl-4b-agent-i1-GGUF
- Modelo base: https://huggingface.co/zenlm/zen-vl-4b-agent
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/zen-vl-4b-agent-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#zen-vl-4b-agent-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
