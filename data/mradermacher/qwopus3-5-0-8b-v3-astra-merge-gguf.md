# mradermacher/Qwopus3.5-0.8B-v3-Astra-Merge-GGUF

## Resumen

Qwopus3.5-0.8B-v3-Astra-Merge-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Furqan697/Qwopus3.5-0.8B-v3-Astra-Merge, publicada por el usuario mradermacher (con soporte de nethype GmbH). El modelo base es un merge de ~773 millones de parametros (772.845.888 segun los metadatos del Hub) etiquetado con la arquitectura qwen3_5 y orientado a generacion de texto conversacional en ingles. La ficha actual corresponde exclusivamente a los ficheros GGUF generados para ejecucion local con llama.cpp y derivados.

La relevancia practica de esta publicacion radica en que permite desplegar un modelo sub-1000M en hardware muy modesto (CPU, portatiles, GPUs de gama baja) con un abanico amplio de niveles de cuantizacion: desde Q2_K (0,5 GB) hasta f16 (1,7 GB), ademas de dos ficheros mmproj (Q8_0 y f16) que indican soporte multimodal en el modelo base. La licencia Apache 2.0 facilita el uso comercial sin restricciones significativas.

No obstante, el repositorio no incluye informacion sobre datos de entrenamiento, longitud de contexto, benchmarks ni capacidades detalladas del modelo base, por lo que gran parte de las especificaciones tecnicas deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5 en los metadatos; detalles no disponibles) |
| Parametros totales | 772.845.888 (~773 M) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base se distribuye en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base, Furqan697/Qwopus3.5-0.8B-v3-Astra-Merge, parece ser el resultado de una fusion (merge) de modelos de la familia Qwen 3.5, segun la etiqueta `qwen3_5` presente en los metadatos. El numero de parametros (~773 M) y la nomenclatura "0.8B" confirman que se trata de un modelo pequeno, disenado para ejecucion en entornos con recursos limitados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruccion supervisada.

La publicacion objeto de esta ficha es una derivacion cuantizada realizada por mradermacher mediante herramientas tipo Unsloth/llama.cpp. La model card indica que las cuantizaciones son estaticas (no imatrix ni ponderadas) y que los ficheros `mmproj` (multi-modal projection) acompanan al modelo, lo que sugiere que el modelo base incorpora un codificador visual o multimodal, aunque no se detallan las modalidades exactas. No se mencionan innovaciones tecnicas especificas como decodificacion especulativa, atencion lineal o mecanismos hibricos.

## Capacidades

- Generacion de texto conversacional en ingles (el pipeline no esta declarado, pero los tags incluyen `conversational` y `text-generation-inference`).
- Capacidades multimodales inferidas por la presencia de ficheros mmproj; la naturaleza exacta (vision, audio u otra) no esta documentada.
- Compatibilidad con endpoints de Hugging Face Inference (`endpoints_compatible` en los tags).
- Soporte de cuantizacion para llama.cpp y ecosistema GGUF.
- No se documenta soporte explicito de tool calling, function calling, razonamiento multi-paso, agentes ni modo "thinking".
- No se documentan capacidades especificas de codigo, matematicas o vision mas alla de la referencia a multimodalidad implicita.

## Casos de uso

- Asistentes conversacionales en local: el modelo puede ejecutarse en CPU o en GPU de gama baja gracias a cuantizaciones de 0,5-1,7 GB, lo que permite integrar un chatbot en portatiles sin GPU dedicada mediante llama.cpp u Ollama.
- Prototipado rapido de aplicaciones de texto: al ser un modelo de ~773 M parametros con licencia Apache 2.0, es adecuado para pruebas de concepto en entornos de desarrollo sin costes de licencia ni requisitos de infraestructura.
- Clasificacion y etiquetado de texto en ingles: el reducido tamano permite procesar lotes grandes en CPU, por ejemplo para pre-etiquetar resenas o correos antes de un filtrado humano.
- Generacion de respuestas en entornos embebidos: la cuantizacion Q4_K_S (0,6 GB) cabe en dispositivos con poca memoria (Raspberry Pi, mini-PC) para tareas de generacion de texto breve sin conexion.
- Inferencia en el navegador o en el borde: los ficheros GGUF pueden cargarse en runtimes como llama.cpp-wasm o WebLLM para aplicaciones web que requieran privacidad local.
- Experimentacion academica con merges y cuantizaciones: util como referencia para estudiar el impacto de distintas cuantizaciones (Q2 vs Q8 vs f16) en la calidad de un modelo pequeno.
- Evaluacion de pipelines multimodales basicos: la presencia de ficheros mmproj permite probar integraciones con codificadores visuales si el modelo base los soporta, util para investigar aplicaciones de imagen+texto en entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K/Q3_K_S) y 1,7 GB (f16), segun la cuantizacion elegida. Los ficheros mmproj anaden 0,2-0,3 GB adicionales si se activa el modo multimodal.
- GPU recomendadas: cualquier GPU con >= 2 GB de VRAM (GTX 1050 Ti, RTX 3050, integradas modernas) es suficiente para las cuantizaciones mas bajas; para f16 sin cuantizar, se recomienda >= 4 GB.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna, incluidas integradas (Intel Iris Xe, AMD Radeon 680M/780M).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental), TGI (para el modelo base en formato transformers/safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Un modelo de ~0,8 B parametros en GPU consumer suele superar las decenas de tokens por segundo, pero no hay datos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwopus3.5-0.8B-v3-Astra-Merge-GGUF | ~773 M | no disponible | Apache 2.0 | GGUF (12 cuantizaciones + 2 mmproj) | Merge de la familia Qwen 3.5, ingles |
| Llama 3.2 1B Instruct | 1,2 B | 128 K | Llama 3.2 Community License | GGUF, safetensors, Ollama, etc. | Modelo pequeno de Meta con contexto amplio |
| Qwen 2.5 0.5B Instruct | 0,49 B | 32 K | Apache 2.0 | GGUF, safetensors | Alternativa de la propia familia Qwen, muy similar en tamano |
| Gemma 2 2B | 2,6 B | 8 K | Gemma Terms of Use | GGUF, safetensors, Ollama | Licencia mas restrictiva, mayor tamano |

No dispongo de benchmarks comparativos que permitan contrastar el rendimiento real de Qwopus3.5-0.8B frente a estas alternativas; la comparativa se limita a parametros, contexto, licencia y disponibilidad, con los datos disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al tratarse de un merge derivado de modelos preentrenados en corpus web en ingles, es previsible que herede sesgos sociales y culturales de esos datos.
- Riesgo de alucinacion: elevado por su tamano reducido (0,8 B) y ausencia de datos de evaluacion; no apto para aplicaciones donde la exactitud factual sea critica sin verificacion humana.
- Limitaciones de contexto o idioma: solo se declara ingles (`en`); el contexto maximo no esta documentado y no se recomienda asumir ventanas largas.
- Restricciones de licencia para uso comercial: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar la licencia del modelo base (Furqan697/Qwopus3.5-0.8B-v3-Astra-Merge), que en este caso tambien figura como Apache 2.0 en los metadatos.
- Caveats importante para produccion: las cuantizaciones son estaticas (sin imatrix), por lo que las versiones de baja precision (Q2, Q3) pueden degradar notablemente la calidad; no hay garantia de funcionamiento correcto en pipelines de tool calling ni en tareas agenticas; el repositorio tiene 0 descargas y 0 likes en el momento de crear la ficha, lo que indica una validacion comunitaria nula.
- La ausencia de benchmarks y de model card detallada del modelo base limita la evaluacion rigurosa; cualquier despliegue en produccion deberia acompansarse de una evaluacion propia con datos representativos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwopus3.5-0.8B-v3-Astra-Merge-GGUF
- Modelo base: https://huggingface.co/Furqan697/Qwopus3.5-0.8B-v3-Astra-Merge
- Pagina de resumen de la cuantizacion: https://hf.tst.eu/model#Qwopus3.5-0.8B-v3-Astra-Merge-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa patrocinadora (nethype GmbH): https://www.nethype.de/
