# mradermacher/Qwen3.5-4B-heretic-antislop-es-GGUF

## Resumen

Qwen3.5-4B-heretic-antislop-es-GGUF es una cuantizacion estatica en formato GGUF del modelo ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es, un ajuste fino en castellano de la familia Qwen3.5 de 4B parametros. El trabajo de cuantizacion lo firma mradermacher, un autor conocido en el ecosistema por publicar versiones GGUF de modelos de terceros listas para llama.cpp y derivados. El modelo base parte de Qwen3.5, la generacion siguiente de la familia Qwen, y ha sido sometido a un proceso de "abliteration" (etiquetado como heretic) para reducir los rechazos y a un ajuste con DPO y QLoRA orientado a escritura creativa en espanol y a la eliminacion del llamado "slop" (texto generico, repetitivo o de relleno).

El paquete incluye 13 cuantizaciones estaticas desde Q2_K (2,1 GB) hasta f16 (8,8 GB), ademas de dos ficheros mmproj (Q8_0 y f16) que indican soporte multimodal de vision en el modelo base. Con 4.326.350.848 parametros totales y licencia Apache 2.0, esta pensado para inferencia local en hardware de consumo, con un enfoque muy concreto: generacion de prosa en castellano con menos censura y menos muletillas.

Su relevancia actual es doble: por un lado, demuestra el flujo habitual de la comunidad (fine-tune especializado en un idioma, abliteracion, cuantizacion GGUF) sobre una base reciente; por otro, cubre un nicho poco servido, la escritura creativa en espanol sin el tono acartonado tipico de los modelos alineados de forma agresiva. No obstante, al no disponer de descargas ni evaluaciones publicadas, debe tratarse como un experimento de la comunidad y no como un modelo de produccion validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5); detalles exactos no disponibles |
| Parametros totales | 4.326.350.848 (4,33B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj Q8_0 y f16 |
| Idiomas soportados | es (espanol); el modelo base probablemente multilingue, pero el fine-tune declara solo espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base original en safetensors |
| Metodo de ajuste | DPO + QLoRA sobre base Qwen3.5-4B, con abliteracion (heretic) |
| Multimodalidad | si (ficheros mmproj presentes, vision) |
| Tamano del repo | 41,3 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3.5 con aproximadamente 4,33 mil millones de parametros. Sobre esa base, ZeroByte-ai aplico un pipeline de tres etapas segun las etiquetas de la model card: abliteracion (heretic) para atenuar el comportamiento de rechazo, ajuste QLoRA y una fase de DPO orientada a estilo. El objetivo declarado combina escritura creativa en espanol y "anti-slop", es decir, penalizar la prosa generica, las formulas repetitivas y el relleno caracteristico de modelos sobrealineados. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros del DPO.

La aportacion de este repositorio es exclusivamente la cuantizacion. mradermacher ha generado cuantizaciones estaticas (sin imatrix) con el conversor HF a GGUF, manteniendo los tensores de salida cuantizados (output_tensor_quantised: 1) y la version de cuantizacion 2. La presencia de ficheros mmproj confirma que el modelo conserva la torre de vision del base, de modo que las cuantizaciones pueden usarse con llama.cpp en modo multimodal. No se han publicado pesos imatrix/weighted, y el autor indica que probablemente no los habra salvo peticion en la seccion de discusiones.

## Capacidades

- Generacion de texto en espanol con enfasis en prosa creativa: narrativa, dialogos, descripciones y estilos literarios.
- Modo "anti-slop": el ajuste busca reducir muletillas, estructuras repetitivas y respuestas de relleno.
- Comportamiento "uncensored" (heretic): menor tasa de rechazos ante peticiones creativas o sensibles, a costa de menor filtrado de seguridad.
- Capacidades de vision heredadas del base, utilizables mediante los ficheros mmproj en llama.cpp.
- Conversacion multi-turno (tag conversational en el repo).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere uso via API compatible con OpenAI.
- Capacidades de razonamiento, codigo y matematicas del base Qwen3.5: no verificadas en este fine-tune, no disponibles como dato especifico.
- Soporte de tool calling / function calling: no confirmado para este fine-tune; el base Qwen3.5 lo soporta de forma nativa, pero el ajuste DPO puede haber alterado ese comportamiento.

## Casos de uso

- Escritura creativa en castellano: generacion de relatos, capitulos de novela y guiones con un tono menos encorsetado que el de modelos alineados de forma estricta, gracias al ajuste anti-slop y a la abliteracion.
- Asistencia a guionistas y copywriters: borradores de dialogos y textos de marketing con menos formulas repetitivas, ejecutables en local sobre una GPU de consumo con la cuantizacion Q4_K_M (2,9 GB).
- Prototipado de chatbots de personaje: el caracter uncensored y el enfoque conversacional permiten role-play y ficcion interactiva sin rechazos frecuentes, con la salvedad de que requiere moderacion propia.
- Generacion aumentada por recuperacion (RAG) en espanol: el modelo puede resumir y redactar respuestas a partir de documentos, siempre que se valide la longitud de contexto efectiva (no publicada).
- Inferencia en local para privacidad: al caber en 2,1-4,7 GB segun cuantizacion, es viable en portatiles con GPU modesta o incluso CPU, util para procesar textos sensibles sin salir del equipo.
- Educacion y ensenanza de escritura: generacion de ejemplos de estilo y reescritura de textos de alumnos, con la ventaja de un modelo pequeno y desplegable en el aula.
- Experimentacion multimodal ligera: con los ficheros mmproj, descripcion de imagenes y tareas vision-lenguaje basicas en local, aunque sin benchmarks que respalden la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del cuantizador ni los metadatos del repositorio incluyen puntuaciones de MMLU, HumanEval, GSM8K ni evaluaciones de escritura creativa. Tampoco hay datos de perplejidad por cuantizacion mas alla del grafico generico enlazado por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q2_K ~2,1 GB; Q4_K_M ~2,9 GB; Q6_K ~3,7 GB; Q8_0 ~4,7 GB; f16 ~8,8 GB. Anadir 0,5-0,8 GB si se usa el mmproj de vision y margen para el contexto KV cache.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para Q4_K_M o Q5_K_M (RTX 3060, RTX 4060, RTX 2070); 8-12 GB para Q8_0 (RTX 4070, RTX 3080); f16 requiere 12-16 GB (RTX 4080, RTX 4090, A10). En A100/H100 sobra capacidad y se obtiene mayor throughput por batching.
- Cabe en GPU de consumo: si, en practicamente todas las GPU discretas modernas con la cuantizacion Q4_K_M; tambien en CPU con llama.cpp a velocidades de pocos tokens por segundo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que para esos motores habria que usar el modelo base en safetensors.
- Latencia y throughput: no disponibles. Como referencia orientativa de un 4B en Q4_K_M, cabe esperar decenas de tokens por segundo en GPU de consumo, pero no hay mediciones publicadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-heretic-antislop-es (este) | 4,33B | no disponible | Escritura creativa es, anti-slop, uncensored | Apache 2.0 | GGUF en HF |
| Qwen3.5-4B base | ~4B | no disponible | Modelo general multilingue | Apache 2.0 (segun familia Qwen) | safetensors en HF |
| Salamandra-7B (BSC) | 7B | no disponible | Modelo base espanol | Apache 2.0 | safetensors y GGUF |
| Llama 3.1 8B Instruct | 8B | 128k | Asistente general | Llama 3.1 Community | safetensors y GGUF |

La comparativa es aproximada: no hay benchmarks que permitan situar este fine-tune frente a alternativas. Frente a Salamandra-7B, este modelo es mas pequeno y esta orientado a creatividad mas que a tareas generales en espanol; frente a Llama 3.1 8B Instruct, ofrece la mitad de parametros y un ajuste especifico de estilo, pero carece de la validacion y el soporte de la comunidad de Meta. El contexto de Qwen3.5-4B no figura en la informacion disponible.

## Limitaciones y advertencias

- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso real ni validacion por parte de la comunidad.
- Ausencia total de benchmarks: no se puede afirmar que supere al base en tareas objetivas; el ajuste DPO puede degradar razonamiento, codigo o seguimiento de instrucciones.
- La abliteracion (heretic) reduce los rechazos, lo que implica menor filtrado de contenido danino; requiere moderacion externa en cualquier despliegue publico.
- Riesgo de alucinacion inherente a un modelo de 4B, agravado por un ajuste orientado a estilo y no a factualidad.
- El fine-tune declara solo espanol; el rendimiento en otros idiomas puede haberse degradado respecto al base.
- Longitud de contexto no documentada: no asumir ventanas largas sin verificacion empirica.
- El "anti-slop" es una etiqueta de estilo sin metrica publicada; el efecto real no esta cuantificado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar tambien la licencia del base Qwen3.5.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) degradan notablemente la coherencia; para produccion se recomienda Q4_K_M o superior.
- No hay pesos imatrix/weighted publicados, lo que limita la calidad de las cuantizaciones pequenas frente a alternativas optimizadas.
- Fecha de creacion en metadatos (2026-12-09) posterior a la fecha actual de referencia; tratar con cautela cualquier dato temporal del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-4B-heretic-antislop-es-GGUF
- Modelo base: https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.5-4B-heretic-antislop-es-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
