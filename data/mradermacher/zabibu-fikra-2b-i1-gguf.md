# mradermacher/Zabibu-Fikra-2B-i1-GGUF

## Resumen

Zabibu-Fikra-2B-i1-GGUF es una coleccion de cuantizaciones GGUF (con y sin imatrix) del modelo base zabibutechnika/Fikra-Model-1-2B, publicada por el usuario mradermacher. El modelo original es un modelo de lenguaje de tipo conversacional y de razonamiento desarrollado por Zabibu Technika, etiquetado por el autor como perteneciente a la familia "gemma4" y con capacidades declaradas de thinking y agentic. Este repositorio no contiene los pesos originales, sino versiones comprimidas pensadas para su ejecucion en llama.cpp y entornos compatibles con GGUF.

El dato de parametros totales reportado en los safetensors del modelo base es de 4.647.450.147 (aproximadamente 4,65 mil millones), aunque el nombre comercial del modelo indica "2B". Esta discrepancia debe tenerse en cuenta al planificar el despliegue: el tamano real de los pesos es mayor que el sugerido por la denominacion comercial, y los ficheros cuantizados rondan los 3,1 a 3,9 GB en funcion del nivel de cuantizacion.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo multilingue (ingles y suajili) con soporte declarado de razonamiento y uso agentico en hardware de consumo, algo poco habitual en modelos con cobertura real del suajili. La informacion publica disponible es limitada: la model card se centra en el proceso de cuantizacion y no detalla arquitectura interna, datos de entrenamiento ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como "gemma4" por el autor; sin detalle de capas ni atencion) |
| Parametros totales | 4.647.450.147 (segun safetensors del modelo base) |
| Parametros activos | no aplica (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | ingles (en), suajili (sw) |
| Licencia | zabibu-technika-license (licencia "other", terminos no detallados en la informacion disponible) |
| Formato de pesos | GGUF (cuantizado; el modelo base se distribuye en safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. El autor lo etiqueta con la familia "gemma4" y lo describe como modelo de razonamiento y agentico, pero no se especifican el numero de capas, el tipo de atencion, la dimension del estado oculto ni la estrategia de tokenizacion. Tampoco se documenta si emplea mezcla de expertos, atencion lineal o alguna variante hibrida.

Respecto al entrenamiento, la model card no aporta datos sobre el volumen de tokens, la composicion del corpus, el uso de RLHF o DPO, ni el proceso de ajuste. La unica informacion tecnica relevante es que el modelo base fue cuantizado mediante Unsloth (etiqueta "unsloth") y que mradermacher ha generado cuantizaciones ponderadas con imatrix, un metodo que mejora la calidad de los cuantizados de baja precision al calibrar con una matriz de importancia. El repositorio incluye un fichero imatrix de 0,1 GB para que terceros puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles y suajili.
- Razonamiento explicito mediante etiquetas think (modo de pensamiento declarado en las etiquetas del modelo).
- Capacidades agenticas declaradas por el autor, sin detalle de protocolo ni formato de tool calling.
- Soporte de function calling: no confirmado en la informacion disponible.
- Capacidades de vision: la model card menciona que "este es un modelo de vision" y que los ficheros mmproj, si existen, estarian en el repositorio estatico; no se confirma su disponibilidad real.
- Capacidades matematicas y de codigo: no documentadas.
- Multilingue limitado a ingles y suajili.
- Compatibilidad con text-generation-inference segun las etiquetas del repositorio.

## Casos de uso

- Atencion al cliente en suajili: el modelo puede gestionar conversaciones multi-turno en suajili e ingles, lo que lo hace util para organizaciones que operan en Africa Oriental. Su tamano reducido permite desplegarlo en infraestructura modesta.
- Asistencia en centros de contacto bilingues: con cuantizaciones Q4_K_M de 3,5 GB, puede ejecutarse en una GPU de consumo y atender peticiones de baja latencia en un servicio de chat.
- Prototipado de agentes con razonamiento: las etiquetas think permiten separar la traza de razonamiento de la respuesta final, lo que facilita la depuracion de cadenas de pasos en entornos de investigacion.
- Traduccion asistida ingles-suajili: util para preprocesar o revisar contenido en ambos idiomas, aunque sin garantias de calidad sin evaluacion previa.
- Educacion y divulgacion local: despliegue en equipos con GPU de gama media para tutoria o generacion de material en suajili, donde los modelos grandes no estan disponibles por coste.
- Investigacion sobre modelos pequenos multilingues: el repositorio ofrece una matriz de cuantizaciones amplia (de Q2_K a Q6_K) que permite estudiar el impacto de la compresion en la calidad para un modelo con cobertura de un idioma de bajos recursos.
- Evaluacion de vision (si se confirma el mmproj): el autor indica que es un modelo de vision, lo que abriria casos de descripcion de imagenes, aunque este extremo no esta verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,5 y 4,5 GB para cuantizaciones Q4_K_M y Q5_K_M; en torno a 4,5-5 GB para Q6_K; aproximadamente 2,5-3 GB para las cuantizaciones mas agresivas (Q2_K, IQ3_XXS). El calculo se basa en el tamano de los ficheros GGUF y no incluye el overhead del contexto.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para cuantizaciones medias; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A10 o L4 son suficientes. Para Q6_K se recomienda al menos 8 GB.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas, especialmente con Q4_K_M o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), text-generation-inference (segun etiquetas), y cualquier runtime compatible con GGUF. El repositorio incluye ficheros imatrix para generar cuantizaciones propias.
- Latencia y throughput: no disponibles. Al ser un modelo de aproximadamente 4,6 mil millones de parametros, se espera una latencia de decodificacion de decenas de tokens por segundo en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Zabibu-Fikra-2B (este) | ~4,65 B (reportado) | no disponible | en, sw | zabibu-technika-license | GGUF, safetensors |
| Gemma 2 2B | 2,6 B | 8K | multilingue (amplio) | Gemma Terms | safetensors, GGUF |
| Qwen2.5 3B | 3,1 B | 32K | multilingue (amplio) | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 3B | 3,2 B | 128K | multilingue (amplio) | Llama 3.2 Community | safetensors, GGUF |

La comparativa es orientativa: los modelos alternativos tienen cobertura multilingue mucho mas amplia y licencias mas conocidas, pero ninguno declara soporte nativo de suajili como este modelo. No hay datos de rendimiento comparativo disponibles para Zabibu-Fikra-2B.

## Limitaciones y advertencias

- La licencia "zabibu-technika-license" no esta detallada en la informacion disponible; es imprescindible revisar los terminos antes de cualquier uso comercial.
- El numero de parametros reportado (4,65 B) no coincide con la denominacion comercial "2B", lo que puede inducir a error en la planificacion de recursos.
- No hay datos publicados sobre sesgos, calidad de alineacion ni tasas de alucinacion.
- La cobertura linguistica se limita a ingles y suajili; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- La longitud de contexto no esta especificada, lo que impide garantizar conversaciones largas o tareas de recuperacion de contexto.
- El soporte de vision y de tool calling no esta confirmado; las etiquetas sugieren capacidades agenticas, pero no hay especificacion de formato.
- Al ser cuantizaciones, las versiones de baja precision (Q2_K, IQ2, IQ3) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- El modelo base tiene pocas descargas y likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Zabibu-Fikra-2B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Zabibu-Fikra-2B-GGUF
- Modelo base: https://huggingface.co/zabibutechnika/Fikra-Model-1-2B
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Zabibu-Fikra-2B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
