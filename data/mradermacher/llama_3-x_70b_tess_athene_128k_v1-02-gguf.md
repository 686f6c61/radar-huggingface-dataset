# mradermacher/Llama_3.x_70b_Tess_Athene_128K_v1.02-GGUF

## Resumen

Llama_3.x_70b_Tess_Athene_128K_v1.02-GGUF es la version cuantizada en formato GGUF del modelo merge Nexesenex/Llama_3.x_70b_Tess_Athene_128K_v1.02, publicada por mradermacher el 23 de marzo de 2025. Se trata de un modelo de 70.553.755.712 parametros (aproximadamente 70,5 mil millones) construido mediante la tecnica de model merging con mergekit, partiendo de la familia Llama 3.x y orientado a conversacion con una ventana de contexto extendida hasta 128K tokens, segun indica el propio nombre del modelo base.

El modelo original es un merge, no un entrenamiento desde cero: combina pesos de variantes de Llama 3.x para obtener un comportamiento conversacional afinado. mradermacher se limita a generar las cuantizaciones estaticas en GGUF (desde Q2_K hasta Q8_0) para permitir su ejecucion en llama.cpp y herramientas compatibles, sin modificar los pesos mas alla de la cuantizacion.

Es relevante para desarrolladores que quieran desplegar un modelo de 70B con contexto largo en hardware de gama alta o mediante CPU/GPU mixta, ya que las cuantizaciones Q4_K_M (42,6 GB) y Q5_K_M (50,0 GB) reducen considerablemente los requisitos de VRAM frente a los pesos en precision completa. La ficha se centra en la version GGUF; los detalles de entrenamiento del merge original no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.x, modelo merge) |
| Parametros totales | 70.553.755.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (segun nombre del modelo base) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un merge realizado con mergekit a partir de variantes de Llama 3.x, segun las etiquetas del repositorio (`mergekit`, `merge`). No se dispone de informacion sobre la receta exacta de merge (metodo, pesos por capa, modelos de origen concretos) ni sobre datos de entrenamiento, numero de tokens, composicion del dataset o si hubo RLHF/DPO. El nombre del modelo sugiere una ventana de contexto de 128K tokens, pero no se documenta en la model card como se logro esa extension (RoPE scaling, ajuste fino de contexto largo, etc.).

La version GGUF es una conversion estatica de los pesos del merge a formato llama.cpp, sin cuantizacion imatrix (las variantes ponderadas/imatrix se publican en un repositorio separado). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento y respuesta a instrucciones, heredado del comportamiento de los modelos Llama 3.x subyacentes.
- Generacion de codigo y matematicas (capacidad esperable en la familia Llama 3.x, no verificada con benchmarks en esta ficha).
- Soporte de contexto largo de hasta 128K tokens, segun el nombre del modelo base.
- Capacidades multilingues limitadas: el repositorio declara unicamente ingles.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 128K tokens) para mantener historial de cliente, politicas y documentacion en una sola ventana.
- Analisis de documentos extensos: resumen y extraccion de informacion de contratos, informes o articulos largos en ingles, aprovechando la ventana de contexto extendida.
- Asistente de programacion local: con cuantizaciones Q4_K_M o Q5_K_M puede desplegarse en estaciones de trabajo con 48-64 GB de VRAM para autocompletado y explicacion de codigo.
- Generacion de resumenes y sintesis de reuniones: procesar transcripciones largas en ingles y producir resumenes estructurados.
- Chatbot de soporte interno sobre base documental: combinado con RAG, el contexto largo permite inyectar varios fragmentos recuperados sin truncar.
- Prototipado de agentes conversacionales: usar el modelo como base para experimentar con pipelines de agentes, aunque el soporte de tool calling no esta documentado y requerira validacion propia.
- Despliegue en entornos con GPU consumer de gama alta o CPU+GPU mixta: las cuantizaciones Q2_K (26,5 GB) y Q3_K_S (31,0 GB) permiten ejecucion en configuraciones con menos VRAM, a costa de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - Q2_K: ~26,5 GB
  - Q3_K_S: ~31,0 GB
  - Q4_K_M: ~42,6 GB
  - Q5_K_M: ~50,0 GB
  - Q6_K: ~58,0 GB
  - Q8_0: ~75,1 GB
- La KV cache para 128K tokens en un modelo de 70B es muy elevada; en la practica se requerira cuantizar la KV cache o reducir el contexto efectivo.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (2x RTX 4090 de 24 GB, 2x A6000 de 48 GB) para cuantizaciones medias.
- En una unica RTX 4090 (24 GB) no caben las cuantizaciones de este modelo; seria necesario offload a CPU/RAM o usar cuantizaciones de menor tamano en sistemas con RAM abundante (64-128 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este tamano sin conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama_3.x_70b_Tess_Athene_128K_v1.02-GGUF (este) | 70,5B | 128K (segun nombre) | no disponible | GGUF | Merge con cuantizaciones estaticas |
| Llama 3.3 70B Instruct | 70B | 128K | Llama 3.3 Community License | safetensors, GGUF | Modelo oficial de Meta, ampliamente testeado |
| Llama 3.1 70B Instruct | 70B | 128K | Llama 3.1 Community License | safetensors, GGUF | Version anterior oficial de Meta |
| Qwen2.5 72B Instruct | 72B | 128K | Apache 2.0 (segun variante) | safetensors, GGUF | Alternativa con licencia permisiva y buen multilingue |

No se dispone de datos de rendimiento comparativo para este merge concreto; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo unicamente en ingles; no se declaran capacidades multilingues.
- Al ser un merge sin documentacion de entrenamiento, el comportamiento puede ser irregular y no esta validado con benchmarks publicos.
- Riesgo de alucinacion inherente a los modelos de 70B sin evaluacion especifica; no hay datos de evaluacion en la informacion disponible.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar el repositorio del modelo base (Nexesenex/Llama_3.x_70b_Tess_Athene_128K_v1.02) y la licencia de Llama 3.x subyacente.
- El contexto de 128K no esta verificado experimentalmente en esta ficha; la KV cache a esa longitud es muy costosa en memoria.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad de forma notable; el autor recomienda Q4_K_S/Q4_K_M para uso general.
- Repositorio con muy pocas descargas (22) y 0 likes en el momento de la consulta; no hay evidencia de adopcion o validacion por la comunidad.
- El pipeline no esta declarado; la integracion con transformers requiere el formato GGUF y herramientas especificas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama_3.x_70b_Tess_Athene_128K_v1.02-GGUF
- Modelo base: https://huggingface.co/Nexesenex/Llama_3.x_70b_Tess_Athene_128K_v1.02
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Llama_3.x_70b_Tess_Athene_128K_v1.02-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama_3.x_70b_Tess_Athene_128K_v1.02-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
