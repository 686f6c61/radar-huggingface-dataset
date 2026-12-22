# mradermacher/Liax-Kryos-1.1-35B-A3B-GGUF

## Resumen

Liax-Kryos-1.1-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo ReXyleria/Liax-Kryos-1.1-35B-A3B, una variante de tipo Mixture of Experts (MoE) de la familia Qwen4. El trabajo de cuantizacion lo realiza mradermacher, un conocido proveedor de quants estaticos en el ecosistema GGUF, y ofrece el modelo listo para su ejecucion en llama.cpp, Ollama y otros motores compatibles con GGUF.

El modelo base esta orientado a roleplay, companion, escritura creativa y razonamiento, con soporte para chino e ingles, y ha sido sometido a un proceso de "abliteration" (eliminacion de rechazos en las respuestas). Su arquitectura MoE con 35B de parametros totales y aproximadamente 3B activos por token lo hace atractivo para despliegues con presupuesto de computo moderado, ya que solo se activa una fraccion de los parametros en cada inferencia.

La relevancia actual radica en que combina un modelo de 35B con activacion dispersa (A3B) y cuantizaciones que van desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), permitiendo ejecutar el modelo en GPUs de consumo de gama alta o en configuraciones multi-GPU. El repositorio acumula 7.464 descargas y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen4 |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); etiquetado como 35B en el nombre |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts de la familia Qwen4, con 35B de parametros totales y aproximadamente 3B activos por token. Esta configuracion permite que, aunque el modelo tenga un tamano total considerable, el coste computacional por token sea similar al de un modelo denso de ~3B, lo que facilita su despliegue en hardware menos potente que el requerido para un modelo denso de 35B.

El modelo ha sido sometido a un proceso de abliteration, una tecnica que modifica los pesos para eliminar los mecanismos de rechazo aprendidos durante el ajuste, orientandolo hacia usos de roleplay y escritura creativa sin restricciones conversacionales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion estatica de mradermacher no altera la arquitectura del modelo base, sino que reduce la precision de los pesos para facilitar la inferencia en hardware con memoria limitada.

## Capacidades

- Generacion de texto conversacional y escritura creativa, con enfasis en roleplay y companion.
- Razonamiento de multiples pasos, segun las etiquetas del modelo.
- Capacidades multimodales parciales: el repositorio incluye ficheros mmproj (Q8_0 y f16) como suplemento multimodal, lo que sugiere soporte de vision en el modelo base.
- Soporte multilingue limitado a chino e ingles.
- Modo de razonamiento (etiquetas think) segun las etiquetas del modelo.
- Capacidades de roleplay y companion sin restricciones de rechazo por abliteration.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Roleplay y companion conversacional: el modelo esta especificamente ajustado y abliterado para conversaciones de personaje, manteniendo coherencia en dialogos multi-turno en chino e ingles.
- Escritura creativa asistida: la arquitectura MoE permite generar texto narrativo de calidad con un coste computacional reducido, adecuado para herramientas de escritura interactiva.
- Asistentes conversacionales en produccion: con cuantizaciones Q4_K_M (36,7 GB) o Q5_K_M (41,6 GB) se puede desplegar en GPUs de 48 GB o configuraciones multi-GPU, ofreciendo respuestas rapidas gracias a los ~3B parametros activos.
- Generacion de texto con vision (multimodal): los ficheros mmproj permiten integrar imagenes en el pipeline de llama.cpp, habilitando casos como descripcion de imagenes o conversaciones con contexto visual.
- Razonamiento de multiples pasos en tareas de analisis: el modo de razonamiento (etiquetas think) permite al modelo descomponer problemas complejos antes de responder.
- Despliegue en entornos con memoria limitada: las cuantizaciones Q2_K (25,7 GB) y Q3_K_S (27,9 GB) permiten ejecutar el modelo en GPUs de 24-32 GB con sacrificio de calidad, util para prototipado y pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 26 GB (Q2_K) y 61 GB (Q8_0), segun la cuantizacion elegida. Para calidad recomendada (Q4_K_M, 36,7 GB) se necesitan al menos 40 GB de VRAM.
- GPU recomendadas: A100 40GB/80GB, H100, o configuraciones multi-GPU con RTX 4090 (24 GB cada una). Para cuantizaciones bajas (Q2_K, Q3_K_S) es posible usar una unica RTX 4090 o A6000 de 48 GB.
- Cabe en GPU de consumo: si, en configuraciones multi-GPU (dos o tres RTX 4090) para cuantizaciones Q4_K_M o superiores; una sola RTX 4090 solo admite cuantizaciones Q2_K o Q3_K_S con margen ajustado.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF. El modelo base (safetensors) puede desplegarse con vLLM o TGI si se dispone de hardware suficiente.
- Latencia y throughput estimados: no disponible. Al ser un MoE con ~3B parametros activos, se espera un throughput notablemente superior al de un modelo denso de 35B, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Liax-Kryos-1.1-35B-A3B-GGUF | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-32B | 32B densos | 128K | Apache 2.0 | GGUF y safetensors |
| Mixtral 8x7B | 46,7B totales / ~12,9B activos | 32K | Apache 2.0 | GGUF y safetensors |
| DeepSeek-V2-Lite | 15,7B totales / 2,4B activos | 32K | Apache 2.0 | GGUF y safetensors |

La comparativa se basa en modelos de la misma categoria (MoE de tamano medio o densos de ~32B). Liax-Kryos destaca por su activacion muy dispersa (~3B) frente a Mixtral (12,9B) o DeepSeek-V2-Lite (2,4B), y por su orientacion especifica a roleplay y escritura creativa mediante abliteration. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que puede producir respuestas inapropiadas o no seguras en contextos de produccion; requiere filtros adicionales si se usa en aplicaciones publicas.
- Solo soporta chino e ingles; no hay soporte documentado para castellano u otros idiomas.
- El tamano real de parametros en metadatos (56,4B) difiere del etiquetado en el nombre (35B), posiblemente por incluir capas adicionales o embeddings; conviene verificar antes de planificar el despliegue.
- Riesgo de alucinacion no cuantificado; no se han publicado benchmarks que permitan evaluar la fiabilidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base debe verificarse por si tiene restricciones adicionales no reflejadas en la model card.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes.
- El contexto maximo no esta disponible, lo que impide planificar aplicaciones que requieran ventanas largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Liax-Kryos-1.1-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ReXyleria/Liax-Kryos-1.1-35B-A3B
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/Liax-Kryos-1.1-35B-A3B-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Liax-Kryos-1.1-35B-A3B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
