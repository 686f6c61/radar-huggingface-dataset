# mradermacher/Prox-1-Mistral-7B-GGUF

## Resumen

Prox-1-Mistral-7B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo openvoid/Prox-1-Mistral-7B, un fine-tuning de Mistral 7B Instruct realizado por el usuario openvoid y cuantizado por mradermacher. El modelo base tiene 7.241.748.480 parametros (aproximadamente 7,24 mil millones) y esta orientado a tareas conversacionales e instruct, con entrenamiento basado en datos sinteticos destilados de GPT-4 segun las etiquetas de la model card.

La relevancia de esta publicacion radica en que ofrece variantes GGUF listas para ejecutar en llama.cpp, Ollama y otros motores compatibles con GGUF, con rangos de cuantizacion que van desde Q2_K (2,8 GB) hasta f16 (14,6 GB). Esto permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores, sin necesidad de convertir pesos desde safetensors.

El repositorio tiene un tamano total de 63,9 GB y se publica bajo licencia Apache 2.0, lo que facilita su uso comercial. No obstante, la informacion disponible sobre el modelo base es limitada: no se documentan datos de entrenamiento, benchmarks ni arquitectura detallada mas alla de su herencia de Mistral 7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Mistral 7B Instruct; detalles especificos no disponibles) |
| Parametros totales | 7.241.748.480 (aproximadamente 7,24 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es un fine-tuning de Mistral 7B Instruct, por lo que hereda la arquitectura transformer decoder-only de Mistral, con atencion por ventanas deslizantes y Grouped-Query Attention. Las etiquetas de la model card indican que el ajuste se realizo sobre datos sinteticos destilados de GPT-4, con formato de prompt ChatML y orientacion a casos de uso instruct y conversacionales. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas como RLHF o DPO.

Esta publicacion concreta es una conversion a GGUF realizada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se han generado cuantizaciones ponderadas ni imatrix para este modelo en el momento de la publicacion, segun indica el propio autor. La cuantizacion GGUF no modifica el entrenamiento del modelo, solo reduce la precision de los pesos para facilitar su despliegue.

## Capacidades

- Generacion de texto conversacional e instruct en ingles, con formato ChatML.
- Razonamiento y respuesta a instrucciones derivadas de destilacion de GPT-4 (segun las etiquetas del repositorio).
- Soporte de conversaciones multi-turno en el formato de chat esperado por Mistral Instruct.
- Ejecucion en motores compatibles con GGUF (llama.cpp, Ollama, entre otros).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo language de la model card.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse en un portatil o estacion de trabajo con llama.cpp u Ollama usando cuantizaciones Q4_K_M (4,5 GB), ofreciendo respuestas instruct sin depender de la nube.
- Prototipado rapido de chatbots: gracias al formato ChatML y a su herencia de Mistral Instruct, se puede integrar en pipelines de generacion de respuestas para pruebas de concepto en entornos de desarrollo.
- Generacion de texto en aplicaciones de escritorio: las variantes Q3_K_S (3,3 GB) o IQ4_XS (4,0 GB) permiten incrustar el modelo en aplicaciones locales con requisitos moderados de VRAM o RAM.
- Evaluacion de fine-tunings destilados de GPT-4: investigadores pueden comparar el comportamiento de este modelo frente a otros fine-tunings de Mistral 7B para estudiar el efecto de la destilacion sintetica.
- Despliegue en entornos con GPU de consumo: la cuantizacion Q8_0 (7,8 GB) o Q6_K (6,0 GB) cabe en GPUs como RTX 3090 o RTX 4090, permitiendo inferencia local con buena fidelidad respecto al modelo original.
- Base para experimentos de cuantizacion: el repositorio ofrece un espectro amplio de cuantizaciones (desde Q2_K hasta f16) util para estudiar el impacto de la precision en la calidad de las respuestas en tareas conversacionales.
- Servicio de generacion de texto en ingles para tareas internas: con licencia Apache 2.0, puede integrarse en herramientas corporativas de generacion de borradores o resumenes en ingles sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 2,8 GB (Q2_K), 3,3 GB (Q3_K_S), 4,5 GB (Q4_K_M), 5,2 GB (Q5_K_M), 6,0 GB (Q6_K), 7,8 GB (Q8_0) y 14,6 GB (f16), sin contar el overhead de contexto y del motor de inferencia.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, GPUs con 8 GB o mas de VRAM como RTX 3060 Ti, RTX 3070, RTX 4060 Ti; para Q8_0 o f16, GPUs con 12-16 GB o mas como RTX 3090, RTX 4090, A10, A100 o H100.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 8 GB o mas usando cuantizaciones Q4_K_M o inferiores; las variantes Q2_K y Q3_K_S pueden ejecutarse incluso en GPUs con 4-6 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, LM Studio, kobold.cpp). El modelo base en formato transformers puede servirse con vLLM o TGI, pero esta publicacion concreta es solo GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF disponible | Notas |
|---|---|---|---|---|---|
| Prox-1-Mistral-7B-GGUF | 7,24 B | No disponible | Apache 2.0 | Si (esta publicacion) | Fine-tuning de Mistral 7B Instruct con datos sinteticos destilados de GPT-4 |
| Mistral 7B Instruct v0.2 (GGUF) | 7,24 B | 32.768 tokens (segun documentacion de Mistral) | Apache 2.0 | Si (multitud de repositorios) | Modelo base original, ampliamente documentado y con benchmarks publicos |
| Zephyr 7B Beta (GGUF) | 7,24 B | 32.768 tokens (segun documentacion de Zephyr) | MIT | Si (multitud de repositorios) | Fine-tuning de Mistral 7B con DPO, benchmarks publicos disponibles |
| OpenHermes 2.5 Mistral 7B (GGUF) | 7,24 B | 4.096-32.768 tokens segun configuracion | Apache 2.0 | Si (multitud de repositorios) | Fine-tuning conversacional popular de Mistral 7B |

La comparativa se basa en caracteristicas generales de modelos de la misma familia y tamano; no se dispone de datos de rendimiento especificos de Prox-1-Mistral-7B para realizar una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Mistral 7B y de datos sinteticos de GPT-4, es previsible que herede sesgos de ambas fuentes, pero no hay evaluacion publicada.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo de 7B, existe riesgo de generar informacion incorrecta, especialmente en tareas factuales.
- Limitaciones de contexto: la longitud de contexto no esta documentada en esta publicacion; se desconoce si mantiene la ventana de 32.768 tokens de Mistral 7B o si el fine-tuning la reduce.
- Limitaciones de idioma: el modelo esta etiquetado unicamente como ingles (en); su rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base openvoid/Prox-1-Mistral-7B y de Mistral 7B Instruct, ya que el fine-tuning hereda obligaciones de la licencia original.
- Caveats para produccion: no hay benchmarks publicados, no se han generado cuantizaciones imatrix o ponderadas, y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria. Se recomienda evaluar exhaustivamente antes de usar en produccion.
- La model card no documenta el proceso de entrenamiento, la composicion del dataset ni hiperparametros, lo que dificulta la reproducibilidad y la evaluacion de riesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Prox-1-Mistral-7B-GGUF
- Modelo base: https://huggingface.co/openvoid/Prox-1-Mistral-7B
- Pagina de descargas del autor: https://hf.tst.eu/model#Prox-1-Mistral-7B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
