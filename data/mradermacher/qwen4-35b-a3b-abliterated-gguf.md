# mradermacher/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B-abliterated, una variante "abliterated" (es decir, con las capas de rechazo eliminadas quirurgicamente) del modelo Qwen4-35B-A3B. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de cuantizaciones GGUF para llama.cpp, mientras que el modelo base abliterated procede de mrfakename.

Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones de parametros activos por token, segun indica el sufijo "A3B". El dato real de safetensors del repositorio cuantizado asciende a 56.376.690.560 parametros totales, lo que sugiere que el modelo base incorpora componentes adicionales (posiblemente vision o embeddings extendidos) mas alla del nucleo de lenguaje.

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales: una arquitectura MoE eficiente en computo, una variante sin censura (uncensored) y una amplia bateria de cuantizaciones GGUF listas para desplegar en llama.cpp y Ollama. El repositorio ocupa 413 GB e incluye desde Q2_K hasta Q8_0, ademas de suplementos multimodales mmproj.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, segun nomenclatura A3B |
| Parametros totales | 56.376.690.560 (safetensors del repo cuantizado); 35B nominales en el nombre |
| Parametros activos | Aproximadamente 3B por token (segun sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles, segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de la nomenclatura MoE implicita en el nombre (35B-A3B), que en la familia Qwen identifica modelos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El dato de safetensors (56.376 millones) es superior al nominal, lo que apunta a que el checkpoint incluye modulos adicionales, probablemente un proyector multimodal, dado que el repositorio distribuye ficheros mmproj (multi-modal supplement) en Q8_0 y f16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante "abliterated" implica que el modelo base ha sido modificado para eliminar la direccion de rechazo en el espacio de activaciones, un procedimiento que suele reducir la tasa de respuestas evasivas a costa de posibles degradaciones en coherencia y seguridad. La cuantizacion la realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf), que produce cuantizaciones estaticas sin imatrix; las versiones con imatrix estan en un repositorio separado (sufijo -i1-GGUF).

## Capacidades

- Generacion de texto conversacional en ingles, con etiquetas de plantilla de chat propias de la familia Qwen.
- Razonamiento y respuesta a instrucciones, aunque sin datos publicados sobre su calidad tras la ablacion.
- Capacidad multimodal probable: el repositorio incluye ficheros mmproj-Q8_0 y mmproj-f16, necesarios para procesar imagenes en llama.cpp.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Multilingue: la model card declara unicamente ingles.
- Modo "uncensored": el proceso de abliteration reduce el rechazo a peticiones que el modelo original declinaria.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la ablacion afecta a la tasa de rechazo, la coherencia y la calidad en tareas estandar, comparandolo con el Qwen4-35B-A3B original.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde las capas de rechazo del modelo base resultarian limitantes.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M (36,7 GB) o IQ4_XS (31,8 GB) puede ejecutarse en GPUs consumer de 48 GB o en configuraciones multi-GPU de 24 GB, usando llama.cpp u Ollama.
- Procesamiento de documentos con imagenes: los ficheros mmproj permiten usar el modelo como VLM ligero en pipelines de extraccion de informacion de capturas, formularios o diagramas.
- Prototipado de asistentes conversacionales en ingles: la licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones de atribucion adicionales.
- Fine-tuning posterior sobre el modelo base safetensors: al estar disponible el checkpoint original en mrfakename/Qwen4-35B-A3B-abliterated, se puede adaptar con LoRA a dominios especializados antes de recuantizar.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion, lo que facilita medir el impacto de la compresion en perplejidad y calidad de respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin cache KV): Q2_K ~25,7 GB; Q3_K_M ~29,6 GB; IQ4_XS ~31,8 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB.
- Para contexto largo hay que sumar la cache KV, que en un MoE de 35B con muchas capas puede ser significativa; no se dispone de cifras exactas.
- GPUs recomendadas: A100 80 GB o H100 para Q6_K y Q8_0; RTX 6000 Ada (48 GB) o dos RTX 4090 (24 GB cada una) para Q4_K_M; RTX 4090 unica solo para Q2_K o Q3_K_S con contexto reducido.
- Cabe en GPU consumer: si, en RTX 4090 con cuantizaciones Q2_K o Q3_K_S, y en configuraciones multi-GPU con Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj requieren llama.cpp con soporte multimodal.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos, la velocidad por token deberia ser considerablemente mayor que la de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GGUF (este) | 56,4B reales / 35B nominales | ~3B | no disponible | Apache 2.0 | GGUF | Variante uncensored con 11 cuantizaciones |
| Qwen4-35B-A3B (original) | 35B nominales | ~3B | no disponible | no disponible | safetensors | Modelo base con alineacion estandar |
| Qwen4-35B-A3B-abliterated (mrfakename) | 35B nominales | ~3B | no disponible | Apache 2.0 | safetensors | Checkpoint abliterated sin cuantizar |

No se dispone de datos de benchmarks para establecer una comparacion cuantitativa de rendimiento entre estas variantes.

## Limitaciones y advertencias

- La ablacion elimina las capas de rechazo, pero no garantiza que el modelo sea seguro: puede generar contenido danino, ilegal o inexacto sin advertencia.
- Riesgo elevado de alucinacion, especialmente tras la ablacion, que suele degradar la calibracion y la coherencia en tareas de conocimiento factual.
- Idioma limitado al ingles segun la model card; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- No hay informacion sobre la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en produccion.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; para uso serio se recomienda Q4_K_M o superior.
- El repositorio ocupa 413 GB, por lo que la descarga completa no es practica; conviene bajar solo la cuantizacion necesaria.
- No se han publicado evaluaciones de sesgo; la ablacion puede amplificar sesgos presentes en el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base abliterated (mrfakename): https://huggingface.co/mrfakename/Qwen4-35B-A3B-abliterated
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-abliterated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del autor: https://www.nethype.de/
