# mradermacher/XAV-1.5B-GGUF

## Resumen

XAV-1.5B-GGUF es la version cuantizada en formato GGUF del modelo XAV-1.5B, desarrollado originalmente por el usuario lmgxenon y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de tipo conversacional con aproximadamente 1.777 millones de parametros (1,78B), disenado para generacion de texto en ingles. La ficha actual corresponde unicamente a la version cuantizada, no al modelo base.

La relevancia de esta publicacion radica en que facilita el despliegue del modelo en hardware de consumo mediante cuantizaciones que van desde Q2_K (0,9 GB) hasta f16 (3,7 GB), lo que permite ejecutarlo en GPUs consumer y en CPU con llama.cpp u Ollama. El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas.

No obstante, la informacion disponible es limitada: la model card del repositorio cuantizado no incluye datos sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks. Cualquier evaluacion tecnica detallada del modelo base requeriria consultar el repositorio original lmgxenon/XAV-1.5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers, tipo no especificado) |
| Parametros totales | 1.777.088.000 (~1,78B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base lmgxenon/XAV-1.5B en la documentacion proporcionada. Los metadatos de Hugging Face indican que utiliza la libreria transformers y que su pipeline es de tipo conversacional, pero no se especifica si se trata de un transformer decoder-only estandar, un modelo hibrido ni si emplea tecnicas como attention lineal o decodificacion especulativa.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card del repositorio cuantizado se limita a describir el proceso de cuantizacion estatica (quantize_version 2, convert_type hf) y a listar los ficheros GGUF generados. No se indica que existan cuantizaciones con imatrix o ponderadas disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles con proposito conversacional (segun los tags del repositorio).
- No se documentan capacidades especificas de razonamiento, matematicas o generacion de codigo.
- No se indica soporte de tool calling ni function calling.
- No se indica soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun el campo `language`.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado local de chatbots conversacionales en ingles: el modelo puede ejecutarse con llama.cpp u Ollama en un portatil o estacion de trabajo con GPU consumer, gracias a las cuantizaciones Q4_K_M (1,2 GB) o Q5_K_M (1,4 GB), lo que permite iterar rapidamente en el desarrollo de interfaces conversacionales sin depender de APIs externas.
- Despliegue en entornos con recursos muy limitados: la cuantizacion Q2_K (0,9 GB) permite ejecutar el modelo en dispositivos con poca memoria (Raspberry Pi, mini-PCs, contenedores ligeros) para tareas de generacion de texto sencillas donde la calidad no sea critica.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes de cuantizacion, lo que resulta util para estudiar el impacto de la precision en la perplejidad y la calidad de salida en un modelo de ~1,8B parametros.
- Integracion en pipelines de generacion aumentada por recuperacion (RAG) para dominios en ingles: el modelo puede actuar como generador final en arquitecturas RAG donde el contexto se inyecta en el prompt, siempre que se verifique previamente la longitud de contexto soportada (no disponible en la documentacion).
- Fines educativos y de investigacion: al ser un modelo pequeno con licencia Apache 2.0, es adecuado para experimentos de fine-tuning, analisis de cuantizacion o estudio de comportamiento de modelos conversacionales en entornos academicos.
- Uso como modelo base para destilacion o adaptacion: su tamano compacto y licencia permisiva permiten utilizarlo como punto de partida para fine-tuning con LoRA en tareas especificas en ingles, aunque la falta de documentacion sobre el entrenamiento original limita la previsibilidad del comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~0,9 GB, Q3_K_S ~1,0 GB, Q4_K_M ~1,2 GB, Q5_K_M ~1,4 GB, Q6_K ~1,6 GB, Q8_0 ~2,0 GB, f16 ~3,7 GB (mas overhead de contexto KV cache, no cuantificado en los datos).
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM efectiva (GTX 1650, RTX 3050, RTX 4060, etc.) puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M con comodidad; para f16 se recomienda al menos 6 GB de VRAM.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM para cuantizaciones Q4/Q5; tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, text-generation-webui). No se indica compatibilidad con vLLM o TGI para el formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| XAV-1.5B-GGUF | ~1,78B | no disponible | apache-2.0 | GGUF | Cuantizado por mradermacher; solo ingles |
| Qwen2.5-1.5B-Instruct | ~1,54B | 32.768 tokens | apache-2.0 | safetensors, GGUF | Multilingue, benchmarks publicados |
| SmolLM2-1.7B-Instruct | ~1,7B | 8.192 tokens | apache-2.0 | safetensors, GGUF | Ingles, entrenado por Hugging Face |
| Llama-3.2-1B-Instruct | ~1,24B | 128.000 tokens | Llama 3.2 Community | safetensors, GGUF | Multilingue, contexto muy largo |

La comparativa se ofrece como referencia de categoria (modelos ~1-2B parametros); no se dispone de datos de rendimiento de XAV-1.5B que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- La documentacion disponible no incluye informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; en modelos de ~1,8B es habitual un riesgo elevado en tareas de conocimiento factual.
- Limitacion idiomatica: el modelo solo declara soporte de ingles; su comportamiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto desconocida: no se puede garantizar el rendimiento en conversaciones largas ni en tareas RAG con contextos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el autor del modelo base no ha publicado informacion sobre el origen de los datos de entrenamiento, lo que puede afectar a la evaluacion de riesgos en produccion.
- El repositorio cuantizado no incluye cuantizaciones con imatrix o ponderadas; la calidad de las cuantizaciones de baja precision (Q2_K, Q3_K_S) puede degradarse significativamente.
- No se documenta soporte de tool calling ni de agentes, por lo que no se recomienda su uso en pipelines que requieran estas capacidades sin validacion previa.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/XAV-1.5B-GGUF
- Modelo base: https://huggingface.co/lmgxenon/XAV-1.5B
- Pagina de descargas de cuantizaciones: https://hf.tst.eu/model#XAV-1.5B-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
