# mradermacher/Mako-Pro-Qwen4-35B-A3B-BF16-GGUF

## Resumen

Mako-Pro-Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) etiquetado como experimental y asociado a la familia Qwen4. La ficha corresponde a la recuantizacion a formato GGUF realizada por mradermacher a partir del checkpoint BF16 original de SharkQuant (SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16). El modelo declara 56.376.690.560 parametros totales en los metadatos del Hub, aunque el nombre comercial indica 35B-A3B, lo que sugiere 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token.

La relevancia de esta publicacion radica en que ofrece el modelo en una amplia gama de cuantizaciones GGUF (desde Q2_K de 25,7 GB hasta Q8_0 de 60,4 GB), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp u Ollama, algo inviable con el checkpoint BF16 original. Incluye ademas suplementos multimodales (mmproj en Q8_0 y f16), lo que apunta a capacidades de vision.

Se trata de un modelo en ingles, con licencia Apache 2.0 y orientado a uso conversacional. No se dispone de informacion sobre contexto, datos de entrenamiento ni benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (detalle no disponible) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre indica 35B-A3B |
| Parametros activos | Aproximadamente 3B segun el sufijo A3B del nombre (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16; versiones i1 (imatrix) en repo separado |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo principal); safetensors en el modelo base BF16 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Los metadatos indican que se trata de un modelo Mixture-of-Experts de la familia Qwen4, con 56.376.690.560 parametros totales y una denominacion 35B-A3B que sugiere 35.000 millones de parametros totales y unos 3.000 millones activos por token. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas.

La unica informacion tecnica adicional procede del proceso de cuantizacion: los comentarios de la model card indican quantize_version 2, output_tensor_quantised 1 y convert_type hf, lo que confirma que las cuantizaciones se generaron a partir del checkpoint en formato Hugging Face. Existe tambien una variante con cuantizaciones ponderadas mediante imatrix (i1) en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del Hub.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada de imagenes o vision, aunque no se detalla el alcance.
- Razonamiento y codigo: no disponible como capacidad documentada; no se puede confirmar.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (36,7 GB) o IQ4_XS (31,8 GB) permiten ejecutar el modelo en GPUs con 32-48 GB de VRAM usando llama.cpp u Ollama, algo imposible con el BF16 original.
- Prototipado de aplicaciones conversacionales en ingles: el modelo esta etiquetado como conversacional y puede integrarse en asistentes de chat mediante la libreria transformers o servidores compatibles con la API de OpenAI (endpoints_compatible).
- Evaluacion experimental de arquitecturas MoE: al ser un modelo marcado como experimental, resulta adecuado para investigar el comportamiento de modelos MoE de ~35B totales con ~3B activos en tareas de generacion y comparar la degradacion de calidad entre cuantizaciones (de Q2_K a Q8_0).
- Procesamiento de imagenes con modelos locales: los ficheros mmproj permiten combinar el modelo con un proyector multimodal en llama.cpp para tareas de descripcion o analisis de imagenes, aunque la documentacion no detalla el rendimiento.
- Servidores de inferencia con vLLM o TGI: si se usa el checkpoint BF16 de SharkQuant, el modelo puede servirse en infraestructura con GPUs de datacenter para cargas concurrentes, aprovechando que solo ~3B parametros estan activos por token.
- Comparativas de cuantizacion en pipelines de investigacion: el repositorio ofrece 11 variantes GGUF con tamanos desde 25,7 GB hasta 60,4 GB, lo que facilita estudios de compromiso entre memoria, velocidad y calidad (perplejidad) en hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion GGUF): Q2_K ~25,7 GB; Q3_K_S ~27,9 GB; Q3_K_M ~29,6 GB; Q3_K_L ~31,0 GB; IQ4_XS ~31,8 GB; Q4_K_S ~35,3 GB; Q4_K_M ~36,7 GB; Q5_K_S ~40,8 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. A estos valores hay que sumar el contexto KV cache y, si se usa vision, el mmproj (0,7-1,0 GB).
- GPU recomendadas: para Q8_0 o Q6_K, GPUs de datacenter como A100 80 GB o H100; para Q4_K_M, GPUs de 48 GB (A6000, L40S) o configuraciones multi-GPU; para Q2_K-Q3_K, GPUs de 32 GB (RTX 5090) o reparto entre GPU y CPU.
- Cabe en consumer GPU: si, en cuantizaciones bajas (Q2_K a Q3_K_L) cabe en GPUs de 24-32 GB con offload parcial; en configuraciones de 48 GB (RTX 4090 con otra GPU o A6000) es posible Q4_K_M. En una unica RTX 4090 de 24 GB no cabe completo y requeriria descarga a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para el checkpoint BF16, transformers, vLLM o TGI (segun los tags endpoints_compatible y transformers).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mako-Pro-Qwen4-35B-A3B (esta ficha) | 56,4B totales / ~3B activos (segun nombre) | no disponible | Apache 2.0 | GGUF, safetensors | Experimental, solo ingles, multimodal via mmproj |
| Qwen3-30B-A3B | 30,5B totales / 3,3B activos | 128K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Referencia de la familia Qwen MoE; multilingue |
| Mixtral 8x7B | 46,7B totales / ~12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | MoE clasico de Mistral AI; multilingue |
| DeepSeek-V2-Lite | 15,7B totales / 2,4B activos | 32K | Licencia propia de DeepSeek | safetensors, GGUF | MoE pequeno con MLA; comparativa orientativa |

Nota: los datos de los modelos comparados provienen de documentacion publica general y pueden variar; para Mako-Pro-Qwen4 no hay datos de contexto ni benchmarks que permitan una comparacion de rendimiento rigurosa.

## Limitaciones y advertencias

- Modelo marcado como experimental por el autor: no hay garantias de estabilidad ni de calidad en produccion.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta documentado.
- No se dispone de datos de entrenamiento, alineacion ni evaluaciones de seguridad; el riesgo de alucinacion no puede cuantificarse.
- La discrepancia entre el nombre (35B-A3B) y los parametros del Hub (56,4B) debe verificarse antes de planificar recursos de hardware.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; el propio autor recomienda Q4_K_S o Q4_K_M como opciones rapidas y Q6_K/Q8_0 para maxima calidad.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- El repositorio ocupa 413 GB por incluir todas las variantes; conviene descargar solo el fichero GGUF necesario.
- No hay informacion sobre tool calling, agentes ni modo de razonamiento, por lo que no debe asumirse su soporte.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mako-Pro-Qwen4-35B-A3B-BF16-GGUF
- Modelo base BF16: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16
- Cuantizaciones con imatrix (i1): https://huggingface.co/mradermacher/Mako-Pro-Qwen4-35B-A3B-BF16-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Mako-Pro-Qwen4-35B-A3B-BF16-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Web del patrocinador (nethype GmbH): https://www.nethype.de/
