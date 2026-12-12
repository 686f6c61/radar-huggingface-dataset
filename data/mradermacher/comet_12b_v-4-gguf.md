# mradermacher/Comet_12B_V.4-GGUF

## Resumen

Comet_12B_V.4-GGUF es la version cuantizada en formato GGUF del modelo Comet_12B_V.4, desarrollado originalmente por OddTheGreat y empaquetado para inferencia local por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 11.770 millones de parametros (11,77 B) orientado a conversacion y roleplay, generado mediante la tecnica de fusion de modelos (mergekit) a partir de otros modelos existentes en lugar de un entrenamiento desde cero. Su publicacion como GGUF busca facilitar su ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que Comet_12B_V.4-GGUF ofrece una via sencilla para desplegar un modelo de 12 B especializado en dialogo y roleplay en equipos con GPU de consumo, con cuantizaciones que van desde Q2_K (4,9 GB) hasta Q8_0 (12,6 GB). El modelo soporta los idiomas ingles y ruso segun la model card, e incluye ficheros mmproj que apuntan a un componente multimodal, aunque la informacion disponible no detalla la naturaleza exacta de esa capacidad.

No se dispone de informacion sobre la longitud de contexto, la licencia ni los datos de entrenamiento del modelo base, por lo que varios apartados de esta ficha quedan marcados como no disponibles. La ficha se centra, por tanto, en lo que si puede verificarse: el origen del merge, las cuantizaciones publicadas, el tamano real de parametros y el ecosistema de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de un merge con mergekit; detalles no disponibles) |
| Parametros totales | 11.765.792.256 (11,77 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, ademas de mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en, ru |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 83,8 GB |
| Modelo base | OddTheGreat/Comet_12B_V.4 |
| Libreria | transformers |
| Etiquetas | mergekit, merge, roleplay, conversational |

## Arquitectura y entrenamiento

El modelo base Comet_12B_V.4 fue generado mediante mergekit, una herramienta de fusion de modelos que combina los pesos de dos o mas modelos preentrenados para producir un nuevo checkpoint sin un entrenamiento adicional completo. La model card del repositorio GGUF no especifica que modelos se fusionaron, que metodo de merge se aplico (SLERP, TIES, DARE, etc.) ni la composicion del dataset de entrenamiento original. Tampoco se documenta si hubo fases de RLHF, DPO u otro ajuste posterior.

La unica innovacion tecnica documentada en este repositorio es el propio proceso de cuantizacion estatica realizado por mradermacher, que genera variantes GGUF con distintos niveles de compresion. Se menciona ademas la existencia de cuantizaciones con imatrix (ponderadas) en un repositorio hermano (Comet_12B_V.4-i1-GGUF), que suelen ofrecer mejor calidad por tamano que las cuantizaciones estaticas equivalentes. La presencia de ficheros mmproj sugiere que el modelo base incorpora algun componente multimodal, pero no se detalla su arquitectura ni su funcionamiento.

## Capacidades

- Generacion de texto conversacional, con enfasis en roleplay segun las etiquetas del repositorio.
- Soporte de dialogos multi-turno (etiqueta "conversational").
- Capacidades multilingues limitadas a ingles y ruso segun la model card.
- Posible soporte multimodal, inferido de la presencia de ficheros mmproj-Q8_0 y mmproj-f16; la naturaleza exacta (vision, audio u otro) no esta documentada.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta un modo de razonamiento explicito (thinking mode) ni etiquetas think.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta etiquetado explicitamente para roleplay, por lo que puede emplearse en aplicaciones de ficcion interactiva y personajes conversacionales, manteniendo el tono y la persona a lo largo de la conversacion.
- Chat de acompanamiento en ingles y ruso: su soporte bilingue permite desplegar asistentes conversacionales para usuarios de esas dos comunidades linguisticas sin necesidad de un modelo mayor.
- Prototipado local en estaciones de trabajo: con cuantizaciones Q4_K_M de 7,4 GB, puede ejecutarse en GPUs de consumo para pruebas de concepto de productos conversacionales antes de escalar a modelos mayores.
- Experimentacion con fusiones de modelos: al ser un merge, resulta util para investigadores que estudian como se comportan las combinaciones de pesos en tareas de dialogo y que quieren comparar el resultado del merge con sus modelos de origen.
- Generacion de dialogos para videojuegos o simulaciones: su perfil conversacional y su tamano moderado permiten integrarlo en motores de juego o simulaciones que requieran respuestas de personajes no jugadores.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once niveles de cuantizacion distintos, lo que permite medir el impacto de la compresion en la calidad de las respuestas para un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB con Q2_K, 7-7,5 GB con Q4_K_M, 8,5 GB con Q5_K_M y 12,6 GB con Q8_0, segun los tamanos de fichero publicados.
- GPU recomendadas: RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090 para cuantizaciones medias y altas; A100 o H100 para despliegues con mayor concurrencia o cuantizaciones Q8_0.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas de VRAM usando Q4_K_S o Q4_K_M; con 6 GB seria necesario recurrir a Q3_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI, aunque no se documenta soporte especifico.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Comet_12B_V.4-GGUF | 11,77 B | no disponible | no disponible | GGUF | Merge orientado a roleplay, en/ru |
| Qwen3-30B-A3B-abliterated-GGUF | 30 B (MoE, ~3 B activos) | no disponible | no disponible | GGUF | Mismo cuantizador, mayor tamano y arquitectura MoE |
| Qwen3.8-9B-Distill-uncensored-heretic | ~9 B | no disponible | no disponible | GGUF | Modelo destilado sin censura, mismo cuantizador |

La comparacion se limita a modelos del mismo cuantizador mencionados en la busqueda web, ya que no se dispone de datos de rendimiento del modelo analizado ni de alternativas de la misma categoria con benchmarks publicados. No se dispone de informacion suficiente para comparar rendimiento, contexto o calidad frente a modelos de 12 B de proposito general.

## Limitaciones y advertencias

- La licencia no esta disponible, lo que impide confirmar si se permite el uso comercial; es imprescindible verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- Al ser un merge sin documentacion de datos de entrenamiento, se desconocen los sesgos incorporados por los modelos de origen.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones de fidelidad.
- El soporte linguistico se limita a ingles y ruso; no se garantiza un comportamiento correcto en castellano.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- La capacidad multimodal inferida de los ficheros mmproj no esta descrita; no debe asumirse su funcionamiento sin pruebas.
- El modelo esta orientado a roleplay y conversacion; su rendimiento en tareas de codigo, matematicas o razonamiento formal no esta verificado.
- El repositorio tiene un numero muy bajo de descargas (214) y cero likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Comet_12B_V.4-GGUF
- Modelo base: https://huggingface.co/OddTheGreat/Comet_12B_V.4
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Comet_12B_V.4-i1-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#Comet_12B_V.4-GGUF
- README de referencia sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub del cuantizador: https://github.com/mradermacher
