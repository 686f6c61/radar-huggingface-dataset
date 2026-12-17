# mradermacher/Ice0.7-29.09-RP-GGUF

## Resumen

Ice0.7-29.09-RP-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Ice0.7-29.09-RP, un merge de modelos de 7.241.732.096 parametros (aproximadamente 7,24 mil millones) orientado a roleplay y conversacion en ingles. El modelo original fue creado por icefog72 mediante mergekit, una herramienta de fusion de pesos, y esta version ha sido cuantizada por mradermacher para su uso en entornos con recursos limitados.

La relevancia de esta publicacion radica en que ofrece 15 variantes de cuantizacion que van desde 2,8 GB (Q2_K) hasta 14,6 GB (f16), permitiendo ejecutar un modelo de 7B en GPU de consumo como una RTX 3060 o incluso en CPU con llama.cpp. El modelo esta etiquetado como conversacional y compatible con endpoints, lo que facilita su integracion en servicios de inferencia.

No se dispone de informacion detallada sobre la arquitectura interna, el proceso de entrenamiento ni los datos utilizados en el merge original, ya que la model card se limita a describir las cuantizaciones proporcionadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer, inferido por el formato GGUF y la libreria transformers) |
| Parametros totales | 7.241.732.096 (aproximadamente 7,24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base icefog72/Ice0.7-29.09-RP. Por el tamano de parametros (7,24B) y el formato GGUF, se trata de un transformer decoder-only de aproximadamente 7B parametros, categoria comun en modelos como Mistral 7B o Llama 2 7B, aunque no se confirma la arquitectura exacta.

El modelo base fue creado mediante mergekit, una herramienta de fusion de pesos que combina dos o mas modelos preentrenados para producir un modelo derivado. No se especifican los modelos fuente del merge, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion GGUF realizada por mradermacher utiliza el formato estandar de llama.cpp, con variantes estaticas (Q2_K a Q8_0 y f16) y una version separada de cuantizaciones ponderadas/imatrix (i1-GGUF) no incluida en este repositorio.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay (RP) segun el nombre del modelo.
- Soporte de conversaciones multi-turno, segun la etiqueta "conversational".
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, codigo, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma.

## Casos de uso

- Roleplay conversacional en ingles: el modelo esta disenado para mantener personajes y dialogos coherentes en sesiones de chat, gracias a su orientacion RP y su entrenamiento como merge de modelos conversacionales.
- Asistente de chat local en GPU de consumo: con cuantizaciones Q4_K_M (4,5 GB) o Q5_K_M (5,2 GB) puede ejecutarse en tarjetas como RTX 3060 12GB o RTX 4060 Ti 16GB mediante llama.cpp u Ollama, ofreciendo respuestas en tiempo real sin depender de la nube.
- Prototipado de aplicaciones conversacionales: la compatibilidad con endpoints permite integrar el modelo en servicios de inferencia como vLLM o TGI para probar flujos de chat antes de escalar a modelos mayores.
- Generacion de narrativa interactiva: el modelo puede usarse en motores de ficcion interactiva o juegos de texto donde se requiere mantener un personaje y contexto conversacional en ingles.
- Evaluacion de merges comunitarios: investigadores interesados en tecnicas de model merging pueden usar esta cuantizacion para comparar el rendimiento de Ice0.7-29.09-RP frente a otros merges de 7B en tareas de conversacion.
- Despliegue en entornos sin GPU: las cuantizaciones Q2_K (2,8 GB) y Q3_K_S (3,3 GB) permiten ejecutar el modelo en CPU con llama.cpp, util para pruebas en portatiles o servidores sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3 GB (Q2_K) y 8 GB (Q8_0) aproximadamente, segun la cuantizacion; f16 requiere alrededor de 15 GB.
- GPU recomendadas: RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070 o superiores para cuantizaciones Q4_K_M a Q8_0; A100 o H100 no son necesarias para un modelo de 7B.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas para cuantizaciones Q4_K_S y superiores; con 4 GB o menos solo caben cuantizaciones Q2_K o IQ3_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; tambien vLLM o TGI si se usa el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ice0.7-29.09-RP-GGUF | 7,24B | no disponible | no disponible | GGUF | Hugging Face (224 descargas) |
| Mistral 7B Instruct (referencia) | 7,24B | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente disponible |
| Llama 2 7B Chat (referencia) | 6,74B | 4K | Llama 2 Community | safetensors, GGUF | Hugging Face, requiere aceptacion de licencia |

La comparativa se ofrece como referencia de categoria (modelos de ~7B conversacionales en ingles); no se dispone de datos de rendimiento de Ice0.7-29.09-RP que permitan una comparacion cuantitativa directa con estas alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es necesario contactar con el autor del modelo base (icefog72) antes de usarlo en produccion.
- Solo ingles: el modelo no soporta castellano ni otros idiomas segun la etiqueta de idioma.
- Riesgo de alucinacion: como todo modelo de 7B sin datos de evaluacion publicados, puede generar contenido factualmente incorrecto, especialmente fuera de tareas conversacionales.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad frente a otros modelos de la misma categoria.
- Modelo derivado de un merge: el comportamiento puede ser menos predecible que el de un modelo entrenado de forma directa, y la calidad depende de los modelos fuente del merge, que no se documentan.
- Contexto desconocido: no se especifica la longitud de contexto, lo que limita el diseno de aplicaciones que requieran ventanas largas.
- Cuantizaciones de baja precision (Q2_K, IQ3_XS) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ice0.7-29.09-RP-GGUF
- Modelo base: https://huggingface.co/icefog72/Ice0.7-29.09-RP
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Ice0.7-29.09-RP-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Ice0.7-29.09-RP-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
