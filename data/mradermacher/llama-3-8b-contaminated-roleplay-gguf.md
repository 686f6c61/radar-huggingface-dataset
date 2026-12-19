# mradermacher/Llama-3-8B-contaminated-roleplay-GGUF

## Resumen

Llama-3-8B-contaminated-roleplay-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base Azazelle/Llama-3-8B-contaminated-roleplay, un merge de Llama 3 8B orientado a conversacion y roleplay en ingles. El modelo original procede de un proceso de fusion con mergekit, y esta version redistribuye pesos cuantizados estaticos para su uso en entornos de inferencia local.

El paquete ofrece doce variantes de cuantizacion (desde Q2_K hasta f16) con tamanos que van de 3,3 GB a 16,2 GB, lo que permite desplegar el modelo en GPUs de consumo. Con 8.030.261.248 parametros y una ventana de contexto que hereda de Llama 3 (no declarada en la ficha), esta pensado para aplicaciones conversacionales y de generacion de personajes en ingles.

Su relevancia es practica: permite ejecutar un modelo de 8B afinado para roleplay en hardware modesto mediante llama.cpp, Ollama o cualquier runtime compatible con GGUF, sin necesidad de infraestructura de servidor. No obstante, se trata de un merge comunitario sin licencia declarada ni benchmarks publicados, por lo que su uso en produccion requiere evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Llama 3 8B, fusionado con mergekit) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers/safetensors |
| Tamano del repositorio | 71,8 GB |
| Libreria | transformers |
| Modelo base | Azazelle/Llama-3-8B-contaminated-roleplay |

## Arquitectura y entrenamiento

El modelo es un merge de Llama 3 8B generado con mergekit, segun las etiquetas del repositorio. No se dispone de informacion detallada sobre la composicion del merge (que checkpoints se fusionaron, con que metodo ni con que pesos), ni sobre el dataset de entrenamiento o ajuste del modelo base Azazelle/Llama-3-8B-contaminated-roleplay. Tampoco se documenta si hubo RLHF, DPO u otra fase de alineamiento.

Las cuantizaciones de mradermacher son estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) y se generaron a partir del modelo base en formato Hugging Face. El autor indica que las cuantizaciones ponderadas/imatrix estan disponibles en un repositorio separado (ver enlaces). No hay innovaciones tecnicas documentadas mas alla del propio proceso de fusion y cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay y dialogo de personajes.
- Conversaciones multi-turno con mantenimiento de personaje, segun el proposito declarado del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (idioma declarado: en).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.
- Compatible con endpoints (etiqueta endpoints_compatible) para despliegue como API.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta afinado para mantener personajes y dialogos consistentes en ingles, adecuado para chatbots de entretenimiento o juegos de texto.
- Prototipado de asistentes conversacionales: con 8B parametros y cuantizacion Q4_K_M (5,0 GB), permite iterar rapidamente en local antes de pasar a modelos mayores.
- Generacion de dialogos para guiones y ficcion: util para producir borradores de conversaciones con estilo de personaje en un entorno controlado.
- Experimentacion academica con merges: sirve como caso de estudio de fusiones con mergekit y del efecto de la cuantizacion en modelos de roleplay.
- Inferencia en GPU de consumo: las variantes Q4_K_S y Q4_K_M (4,8 y 5,0 GB) caben en GPUs de 8 GB, permitiendo ejecutar el modelo en equipos de sobremesa con llama.cpp u Ollama.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce niveles de cuantizacion para medir el compromiso entre calidad y tamano en tareas conversacionales.
- Despliegue como endpoint compatible: la etiqueta endpoints_compatible facilita exponer el modelo como servicio HTTP en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~3,3 GB; Q3_K_M ~4,1 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB. Añadir aproximadamente 1-2 GB para la cache KV segun la longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones Q4-Q8; A100 o H100 solo si se necesita f16 o alto throughput.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con Q4_K_S/Q4_K_M; en tarjetas de 12 GB con Q5_K_M o Q6_K; en 16-24 GB con Q8_0 o f16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3-8B-contaminated-roleplay-GGUF (este) | 8,03B | No disponible | No disponible | GGUF | Merge comunitario para roleplay en ingles |
| Llama 3 8B Instruct (Meta) | 8,03B | 8.192 tokens | Llama 3 Community License | safetensors, GGUF | Modelo oficial, uso general y comercial con condiciones |
| Mistral 7B Instruct | 7,24B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa abierta con contexto mayor y licencia permisiva |
| Qwen2.5 7B Instruct | 7,62B | 131.072 tokens | Apache 2.0 | safetensors, GGUF | Multilingue, contexto muy largo, tool calling |

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no especifica licencia, lo que impide confirmar si el uso comercial esta permitido; ademas, el modelo deriva de Llama 3 y hereda potencialmente las condiciones de la Llama 3 Community License.
- Modelo comunitario sin evaluacion: no hay benchmarks ni documentacion del proceso de merge, por lo que la calidad real es incierta.
- Riesgo de alucinacion: como todo modelo de 8B sin alineamiento documentado, puede generar contenido factualmente incorrecto o incoherente.
- Contenido de roleplay: el nombre "contaminated-roleplay" sugiere un ajuste orientado a conversaciones sin filtros, con riesgo de generar contenido inapropiado; requiere moderacion en produccion.
- Solo ingles: no hay soporte multilingue declarado.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; el propio autor recomienda Q4_K_S o Q4_K_M como equilibrio.
- Repositorio de 71,8 GB: requiere espacio en disco considerable si se descargan todas las variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-3-8B-contaminated-roleplay-GGUF
- Modelo base: https://huggingface.co/Azazelle/Llama-3-8B-contaminated-roleplay
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Llama-3-8B-contaminated-roleplay-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Llama-3-8B-contaminated-roleplay-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
