# mradermacher/Mistral-magnum-v4_X_Cydonia-VXXX_Max-GGUF

## Resumen

Mistral-magnum-v4_X_Cydonia-VXXX_Max-GGUF es la version cuantizada en formato GGUF del modelo Kaoeiri/Mistral-magnum-v4_X_Cydonia-VXXX_Max, un merge de modelos (model merge) construido con mergekit a partir de la familia Mistral. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de cuantizaciones GGUF para llama.cpp y ecosistemas compatibles, y no el autor original del merge. El modelo cuenta con 22.247.282.688 parametros (aproximadamente 22,2 mil millones), lo que lo situa en la gama de modelos densos de gran tamano.

El modelo resuelve el problema de ejecutar en hardware de consumo un merge de Mistral de ~22B que de otra forma requeriria pesos en safetensors de gran tamano. Al ofrecerse en cuantizaciones que van desde Q2_K (8,4 GB) hasta Q8_0 (23,7 GB), permite desplegarlo en GPUs consumer de gama alta y en configuraciones con memoria unificada. La model card original del merge no esta incluida en la informacion disponible; solo se dispone de la ficha de cuantizacion de mradermacher, que remite al modelo base.

Es relevante ahora porque los merges de la familia Mistral siguen siendo populares para tareas conversacionales en ingles, y disponer de cuantizaciones estaticas listas para usar reduce la friccion de despliegue local. No obstante, conviene senalar que la informacion publica sobre el merge original es escasa: no se detallan datos de entrenamiento, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (herencia de la familia Mistral; detalles del merge no disponibles) |
| Parametros totales | 22.247.282.688 (~22,2B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 151,4 GB |
| Libreria | transformers (etiquetado), uso real via llama.cpp y compatibles |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del merge. Por el nombre y la etiqueta `mergekit`, se trata de un modelo resultante de la fusion de pesos de varios modelos de la familia Mistral, probablemente combinando un modelo base Mistral con variantes afinadas. El numero de parametros (22,2B) no coincide con los tamanos habituales de Mistral (7B, 8x7B, 8x22B), lo que sugiere un merge con componentes de distinto origen o una variante no estandar; no es posible confirmar la composicion exacta con los datos proporcionados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF, DPO o cualquier otra fase de alineacion. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica informacion tecnica fiable es la derivada del proceso de cuantizacion: mradermacher indica que las cuantizaciones son estaticas (no imatrix) y que existe una version con cuantizaciones ponderadas/imatrix en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational`.
- Razonamiento y respuesta a instrucciones heredadas del merge de Mistral (no verificado con benchmarks).
- Generacion de codigo: probable por herencia de la familia Mistral, pero no documentado en la informacion disponible.
- Matematicas: no documentado.
- Vision: no disponible; no hay indicios de soporte multimodal.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno en ingles y desplegarse con llama.cpp u Ollama en una estacion de trabajo con GPU consumer, gracias a las cuantizaciones Q4_K_M (13,4 GB) y Q5_K_M (15,8 GB).
- Prototipado de chatbots sin conexion: al ser un GGUF estatico, permite iterar rapidamente en entornos sin acceso a APIs externas, con la cuantizacion Q4_K_S como opcion de arranque rapido.
- Generacion de texto creativo y redaccion: adecuado para tareas de escritura en ingles donde se prioriza la fluidez conversacional sobre el rendimiento en benchmarks formales.
- Evaluacion comparativa de merges: util para investigadores que quieran medir el efecto de distintas tecnicas de merge sobre la calidad conversacional, usando las cuantizaciones Q6_K o Q8_0 para minimizar la perdida por cuantizacion.
- Despliegue en hardware con memoria unificada: la cuantizacion Q2_K (8,4 GB) permite ejecutar el modelo en equipos con 16 GB de RAM/VRAM compartida, aunque con perdida de calidad notable.
- Fine-tuning ligero o adaptacion posterior: el modelo base en safetensors puede servir de punto de partida para LoRA o adaptadores, aunque el repo GGUF no es el formato adecuado para entrenamiento.
- Experimentacion con cuantizaciones IQ: la variante IQ4_XS (12,1 GB) ofrece un equilibrio entre tamano y calidad para pruebas de calidad percibida frente a Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,4 GB (Q2_K) y 23,7 GB (Q8_0), mas overhead de contexto y KV cache.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K y Q8_0; RTX 4080/4070 Ti Super (16 GB) para Q5_K_M; RTX 4060 Ti 16 GB o similar para Q4_K_M.
- Cabe en GPU consumer: si, en modelos con 16 GB o mas para cuantizaciones Q4/Q5; en 12 GB solo con Q3_K o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. No se recomienda vLLM ni TGI para GGUF estatico sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-magnum-v4_X_Cydonia-VXXX_Max (este) | ~22,2B | no disponible | no disponible | GGUF, safetensors | Merge con mergekit; solo ingles |
| Mistral-7B-Instruct | 7,2B | 32k (segun version) | Apache 2.0 | safetensors, GGUF | Menor tamano, mas facil de desplegar |
| Mistral-Nemo-12B | 12B | 128k | Apache 2.0 | safetensors, GGUF | Mejor documentacion y contexto largo |
| Mixtral-8x7B-Instruct | 46,7B (12,9B activos) | 32k | Apache 2.0 | safetensors, GGUF | MoE, mayor coste de memoria |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado para contrastar con estas alternativas.

## Limitaciones y advertencias

- Informacion muy escasa sobre el modelo original: no hay model card detallada, benchmarks ni datos de entrenamiento, lo que dificulta evaluar su calidad real.
- Solo soporta ingles segun la etiqueta de idioma; no se debe asumir buen rendimiento en castellano.
- Riesgo de alucinacion no cuantificado; al ser un merge sin documentacion de alineacion, el riesgo puede ser mayor que en modelos instruct oficiales.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor del merge original antes de usarlo en produccion.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos de genero, raza o ideologicos.
- Las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- El repo GGUF no es adecuado para fine-tuning; para entrenamiento habria que usar el modelo base en safetensors.
- El modelo base es un merge no oficial; no cuenta con el respaldo de Mistral AI.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mistral-magnum-v4_X_Cydonia-VXXX_Max-GGUF
- Modelo base (merge original): https://huggingface.co/Kaoeiri/Mistral-magnum-v4_X_Cydonia-VXXX_Max
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Mistral-magnum-v4_X_Cydonia-VXXX_Max-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Mistral-magnum-v4_X_Cydonia-VXXX_Max-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
