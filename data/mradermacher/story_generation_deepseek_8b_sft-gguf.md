# mradermacher/story_generation_DeepSeek_8B_SFT-GGUF

## Resumen
`mradermacher/story_generation_DeepSeek_8B_SFT-GGUF` es una coleccion de cuantizaciones GGUF del modelo `HeAAAAA/story_generation_DeepSeek_8B_SFT`, preparadas por mradermacher para ejecutar en llama.cpp y entornos compatibles. El modelo base es un ajuste fino (SFT) de un DeepSeek de 8B orientado a la generacion de historias en ingles, y esta version ofrece pesos listos para inferencia local en un rango de tamanos que va de 3,4 GB (Q2_K) a 16,5 GB (f16).

El modelo tiene 8.190.735.360 parametros y se distribuye como modelo conversacional solo con soporte declarado para ingles. No se publica informacion sobre arquitectura detallada, contexto, licencia, datos de entrenamiento ni benchmarks, por lo que la evaluacion tecnica depende de lo poco documentado en la model card del cuantizador.

Es relevante ahora para desarrolladores que quieren probar un modelo especializado en narracion en entornos de bajos recursos, porque la disponibilidad de cuantizaciones desde Q2_K hasta Q8_0 permite desplegarlo en consumer GPUs y equipos con RAM limitada, aunque con las salvedades de calidad y licencia inherentes a esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion) y safetensors en el modelo base; libreria declarada: transformers |

## Arquitectura y entrenamiento
El modelo base se distribuye como un modelo de transformers con libreria `transformers`, etiquetado como conversacional y asociado a un DeepSeek de 8B ajustado mediante SFT sobre un objetivo de generacion de historias ("story_generation"). No obstante, la informacion disponible no especifica la arquitectura concreta, el tokenizador, el numero de capas ni los datos de entrenamiento empleados (tokens, composicion del dataset, si hubo RLHF, DPO o filtrado de calidad).

La model card del cuantizador solo documenta el proceso de cuantizacion: cuantizaciones estaticas generadas a partir del modelo base `HeAAAAA/story_generation_DeepSeek_8B_SFT`, sin imatrix disponibles en el momento de la publicacion. Las cuantizaciones son de tipo estatico y no se indica el metodo exacto por cuantizacion ni si se preservan metadatos concretos del modelo original.

## Capacidades
- Generacion de texto en ingles, orientada a la creacion de relatos e historias.
- Modelo conversacional: admite formato de chat o turnos de conversacion segun la plantilla del modelo base (no documentada en esta ficha).
- Generacion en ventanas de contexto no especificadas; no consta soporte documentado de contexto extendido.
- No consta soporte de tool calling, function calling ni uso como agente.
- No consta soporte de vision, audio ni otras modalidades.
- No consta soporte de razonamiento explicito ni modo "thinking" documentado.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso
- Generacion asistida de relatos cortos: el modelo puede recibir una premisa o un esquema y producir borradores de historia en ingles para autores o herramientas de escritura creativa, aprovechando el ajuste especifico SFT en narracion.
- Prototipado de videojuegos narrativos: integrado mediante un servidor compatible con OpenAI o llama.cpp, puede generar dialogos y descripciones de escenas en tiempo de ejecucion en equipos modestos gracias a las cuantizaciones Q4_K_M o Q4_K_S.
- Redaccion de contenido editorial en ingles: un editor puede usarlo para generar variaciones de introducciones, resumenes de tramas o sinopsis de capitulos, siempre con revision humana.
- Pruebas academicas sobre generacion de cuentos: sirve como baseline local para investigar sesgos, coherencia y creatividad en modelos SFT de 8B sin depender de API externas.
- Chatbots conversacionales tematicos en ingles: puede integrarse en aplicaciones de rol o ficcion interactiva donde la generacion de respuestas narrativas sea el nucleo de la conversacion.
- Educacion creativa en aulas: como demo local por su bajo coste de despliegue (Q4_K_M de 5,1 GB), permite mostrar a estudiantes como un LLM local produce texto narrativo sin exponer datos a servicios externos.
- Generacion de prompts para pipelines creativos: el modelo puede producir sugerencias de trama, personajes o conflictos que alimenten otros sistemas de generacion de imagen o video, siempre en ingles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4 a 6 GB con cuantizaciones Q3_K_M o Q4_K_S; 5,1 GB para Q4_K_M; 8,8 GB para Q8_0; y alrededor de 16,5 GB para f16, dentro del propio archivo de pesos.
- GPU recomendadas: no hay pruebas publicadas; por tamano, el modelo es desplegable en tarjetas consumer como RTX 3060 de 12 GB, RTX 4070/4080/4090 y Apple Silicon con 16 GB o mas de memoria unificada usando Q4_K_M o superiores. Para cuantizaciones de baja precision, tarjetas de 6 a 8 GB podrian ejecutar Q3_K_S o Q2_K, aunque con calidad degradada.
- Cabe en consumer GPU: si, en cuantizaciones Q2_K a Q5_K_M con tarjetas de 6 a 8 GB; para Q6_K, Q8_0 y f16 se recomienda al menos 12 GB o 24 GB.
- Opciones de despliegue: llama.cpp, Ollama (a partir (creando) de un Modelfile basado en el GGUF), servidores compatibles con OpenAI, y posibles builds de transformers para el modelo base en safetensors. No consta despliegue especifico en vLLM o TGI para GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| story_generation_DeepSeek_8B_SFT-GGUF | 8.190.735.360 | no disponible | no disponible | no disponible | Hugging Face (GGUF) |
| Modelos de 8B para generacion creativa (categoria general) | alrededor de 7-9B | no disponible | no disponible | variable | variable |

No se dispone de datos de modelos comparables concretos en la informacion proporcionada. La unica referencia clara es el modelo base `HeAAAAA/story_generation_DeepSeek_8B_SFT`, del que esta version solo difiere por la cuantizacion GGUF.

## Limitaciones y advertencias
- La licencia no se especifica; no debe asumirse uso comercial permitido sin verificar la licencia del modelo base y la del cuantizador.
- Solo soporta ingles segun los metadatos; los resultados en castellano no estan respaldados.
- No hay datos de benchmarks, contexto maximo ni evaluaciones independientes; el rendimiento real es desconocido.
- Al ser un SFT especializado en historias, puede degradar tareas generales como razonamiento matematico, codigo o preguntas factuales.
- Riesgo de alucinacion habitual en modelos generativos de 8B, especialmente en contenidos factuales; no hay mitigacion documentada.
- Las cuantizaciones Q2_K, Q3_K_S y Q3_K_M degradanVisiblemente la calidad; la model card recomienda Q4_K_S o Q4_K_M como equilibrios rapidos y Q8_0 como mejor calidad.
- No hay cuantizaciones imatrix publicadas, lo que puede implicar menor calidad frente a alternativas cuantizadas con imatrix.
- El modelo NO incluye informacion de parametros activos ni de arquitectura MoE; no consta que sea Mixture of Experts.
- El uso de etiquetas think no esta documentado; no se recomienda asumir modo de razonamiento explicito.
- La disponibilidad es muy baja (156 descargas, 0 likes), lo que sugiere poca validacion de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mradermacher/story_generation_DeepSeek_8B_SFT-GGUF
- Modelo base: https://huggingface.co/HeAAAAA/story_generation_DeepSeek_8B_SFT
- Pagina de vista general del cuantizador: https://hf.tst.eu/model#story_generation_DeepSeek_8B_SFT-GGUF
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Discusion sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
