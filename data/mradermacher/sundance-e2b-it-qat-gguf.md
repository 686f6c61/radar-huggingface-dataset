# mradermacher/Sundance-E2B-it-qat-GGUF

## Resumen

Sundance-E2B-it-qat-GGUF es la version cuantizada en formato GGUF del modelo Sundance-E2B-it-qat, un modelo de lenguaje de 4.628.569.635 parametros totales (segun los metadatos del Hub) orientado a escritura creativa y roleplay, con soporte declarado para ingles y espanol. La cuantizacion la ha realizado mradermacher a partir del modelo base publicado por alphawolfdev, manteniendo la libreria transformers como referencia.

El modelo se distribuye en siete variantes GGUF (Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S y Q4_K_M) con tamanos que van de 3,1 GB a 3,5 GB, lo que lo hace desplegable en GPU de consumo y en CPU mediante llama.cpp u Ollama. Su relevancia ahora radica en que permite ejecutar localmente un modelo afinado para narrativa y conversacion de rol con cuantizacion de 4 bits recomendada para inferencia rapida.

Los metadatos de la model card estan marcados como "not-for-all-audiences" y el tag nsfw, por lo que el uso en productos orientados al publico general requiere filtrado adicional. La licencia no esta declarada ni en la model card ni en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta gemma4 en la model card; familia no confirmada) |
| Parametros totales | 4.628.569.635 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M |
| Idiomas soportados | Ingles (en) y espanol (es) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se publica como transformers |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna del modelo base alphawolfdev/Sundance-E2B-it-qat mas alla de la etiqueta "gemma4" incluida en la model card y del uso de la libreria transformers. Tampoco se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

El sufijo "it" indica que se trata de una variante instruida (instruction-tuned) y "qat" apunta a quantisation-aware training (entrenamiento consciente de cuantizacion), una tecnica que permite mantener la calidad bajo cuantizacion agresiva; sin embargo, la model card disponible no detalla el procedimiento. La cuantizacion GGUF la realiza mradermacher con su pipeline estandar (quantize_version 2, conversion de tipo hf), y existe una version alternativa con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/Sundance-E2B-it-qat-i1-GGUF.

## Capacidades

- Generacion de texto orientada a escritura creativa y narrativa, con enfasis declarado en ambientacion de siglo XIX ("19th-century").
- Roleplay y conversacion multi-turno en formato conversacional.
- Multilingue declarado en ingles y espanol (sin datos de evaluacion por idioma).
- Compatible con endpoints estandar de Hugging Face (tag "endpoints_compatible").
- Contenido para adultos (tag nsfw y "not-for-all-audiences"): el modelo no incorpora filtrado por defecto.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- Narrativa interactiva y ficcion colaborativa: el modelo puede mantener conversaciones narrativas en las que el usuario dirige la trama y el modelo genera el texto del personaje o narrador, apoyandose en su afinado especifico para escritura creativa.
- Roleplay de personajes historicos o de epoca: el tag "19th-century" sugiere especializacion en registros y ambientaciones decimononicas, util para juegos de rol textuales y experiencias de ficcion historica.
- Generacion de dialogos para guiones y novelas: integrado en un editor o pipeline de escritura asistida para producir borradores de escenas y dialogos en ingles y espanol.
- Chatbots de personaje en aplicaciones de entretenimiento para adultos: adecuado por su afinado en roleplay y su despliegue local, siempre que la aplicacion aplique sus propios filtros de contenido y cumpla la legislacion aplicable.
- Prototipado rapido en local: con 3,5 GB en Q4_K_M puede ejecutarse en portatiles con GPU modesta o incluso CPU, lo que facilita pruebas de jugabilidad y guiones antes de invertir en modelos mayores.
- Investigacion sobre cuantizacion consciente de cuantizacion (QAT): el modelo permite comparar la calidad de distintas cuantizaciones GGUF (Q2_K a Q4_K_M) frente al modelo base, util para estudiar la degradacion por cuantizacion en tareas creativas.
- Generacion de prompts y continuaciones en espanol para proyectos editoriales: aunque el entrenamiento parece centrado en ingles, el tag es declara soporte de espanol, por lo que puede emplearse para borradores y variantes linguisticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en Q2_K, 3,4-3,5 GB en Q3/IQ4 y Q4, mas overhead de contexto y runtime (orientativamente 4-6 GB en configuraciones con contexto moderado).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090; GPUs de datacenter como A100 o H100 no son necesarias y estarian sobredimensionadas para el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas de VRAM en cuantizaciones Q3/Q4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sundance-E2B-it-qat-GGUF | 4.628.569.635 | no disponible | GGUF (7 cuantizaciones) | no disponible | Afinado para escritura creativa y roleplay; en/es |
| Sundance-E2B-it-qat (base) | 4.628.569.635 | no disponible | transformers | no disponible | Modelo original de alphawolfdev |
| Sundance-E2B-it-qat-i1-GGUF | 4.628.569.635 | no disponible | GGUF (imatrix) | no disponible | Variante de mradermacher con cuantizacion ponderada/imatrix |

No se dispone de informacion sobre modelos comparables que permitan contrastar rendimiento o parametros de forma fiable; la comparativa se limita al mismo modelo en distintos formatos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el afinado para contenido de adultos y ficcion de epoca puede favorecer registros, temas y estilos concretos.
- Riesgo de alucinacion: no cuantificado; en tareas de roleplay y narrativa el riesgo de hechos inventados es relevante si se usa fuera de ese dominio.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el soporte de espanol es declarado pero sin evaluacion publicada.
- Restricciones de licencia: la licencia es no disponible, por lo que no puede asumirse uso comercial sin verificar con el autor del modelo base.
- Contenido para adultos: los metadatos marcan nsfw y "not-for-all-audiences"; es responsabilidad del integrador aplicar filtros y cumplir la normativa aplicable.
- En produccion, conviene fijar una version concreta del archivo GGUF (por ejemplo Q4_K_M) y validar la calidad frente al modelo base, ya que no se publican metricas de degradacion por cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sundance-E2B-it-qat-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Sundance-E2B-it-qat-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Sundance-E2B-it-qat-GGUF
- Guia de uso de GGUF (referencia de la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Articulo sobre tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
