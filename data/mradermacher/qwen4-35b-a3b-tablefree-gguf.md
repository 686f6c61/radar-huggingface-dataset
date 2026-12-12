# mradermacher/Qwen4-35B-A3B-TableFree-GGUF

## Resumen

Qwen4-35B-A3B-TableFree-GGUF es la versión cuantizada en formato GGUF del modelo Qwen4-35B-A3B-TableFree, un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado originalmente por el usuario gr0010 y publicado en Hugging Face. La cuantización la firma mradermacher, un conocido mantenedor de cuantizaciones GGUF para la comunidad open source. El modelo cuenta con 35.875.202.944 parámetros totales y, por su nomenclatura A3B, se infiere que activa aproximadamente 3.000 millones de parámetros por token, lo que lo sitúa en la categoría de MoE de activación dispersa.

El modelo se presenta como un modelo conversacional multimodal (etiquetas vision y mtp, probablemente multi-token prediction), orientado a inglés y con licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. La particularidad "TableFree" sugiere un entrenamiento o ajuste que evita el uso de tablas en la representación de datos, aunque la model card no detalla en qué consiste exactamente esa característica.

La relevancia de esta ficha radica en que permite ejecutar un MoE de 35B con activación de 3B en hardware de consumo mediante cuantizaciones que van desde 14,2 GB (Q2_K) hasta 38,6 GB (Q8_0), con soporte para vLLM y llama.cpp. No obstante, la información técnica disponible en la model card es muy limitada: no se especifican datos de entrenamiento, benchmarks ni la longitud de contexto, por lo que muchos apartados de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, con soporte multimodal (vision) y MTP |
| Parametros totales | 35.875.202.944 (35,9B) |
| Parametros activos | ~3B (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture of Experts con 35,9B parámetros totales y activación dispersa de aproximadamente 3B parámetros por token, según la convención de nomenclatura A3B. Incluye componentes multimodales (etiqueta vision y ficheros mmproj para el proyector visual) y MTP (multi-token prediction, probablemente decodificación especulativa o predicción multi-token). El modelo base es gr0010/Qwen4-35B-A3B-TableFree, del que no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del cuantizador no aporta estos datos, y la del modelo base no se ha incluido en la información proporcionada.

La innovación destacable, además del propio esquema MoE, es la etiqueta "TableFree", que sugiere un enfoque de entrenamiento o preprocesamiento que elimina el uso de tablas, aunque no se detalla su implementación. El cuantizador indica que las cuantizaciones son estáticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) y que no hay cuantizaciones con imatrix disponibles en el momento de la publicación, aunque podrían solicitarse mediante discusión comunitaria.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline declarado como conversacional.
- Razonamiento y respuesta multi-turno, aunque sin datos de contexto máximo confirmados.
- Capacidades multimodales de visión, gracias a los ficheros mmproj incluidos (proyector visual en Q8_0 y f16).
- Soporte de MTP (multi-token prediction), que puede acelerar la inferencia.
- Compatibilidad con vLLM según las etiquetas del repositorio, además de llama.cpp/Ollama por el formato GGUF.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking: no disponible en la información.

## Casos de uso

- Asistente conversacional en inglés para atención al cliente: el modelo puede gestionar diálogos multi-turno y, al ser un MoE de 3B activos, mantiene un coste de inferencia bajo por token, adecuado para despliegues con concurrencia moderada.
- Análisis de imágenes con descripción textual: los ficheros mmproj permiten procesar imágenes junto con texto, útil para moderación de contenido visual o generación de alt-text en pipelines de accesibilidad.
- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantización Q4_K_M (22,6 GB) cabe en GPUs de 24 GB como la RTX 4090, permitiendo prototipado y pruebas sin infraestructura cloud.
- Generación de código asistida en entornos de desarrollo: aunque no se confirma tool calling, el modelo puede integrarse en asistentes de código vía llama.cpp u Ollama para autocompletado y explicación de fragmentos.
- Investigación sobre eficiencia de MoE: al ser un modelo de 35B con 3B activos, sirve como banco de pruebas para estudiar el equilibrio entre calidad y coste computacional en arquitecturas dispersas.
- Procesamiento por lotes de documentos en inglés: con cuantizaciones Q8_0 (38,6 GB) en GPUs A100 o H100, se puede ejecutar inferencia de alta calidad para resumen y extracción de información en corpus textuales.
- Experimentación con decodificación especulativa: la etiqueta MTP sugiere que el modelo puede aprovechar técnicas de predicción multi-token para reducir latencia en entornos vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~14,2 GB (Q2_K) hasta ~38,6 GB (Q8_0); la opción recomendada Q4_K_M ocupa ~22,6 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M; A100 40 GB o H100 para Q8_0; GPUs de 16 GB pueden usar Q3_K_S (~16,4 GB) con riesgo de desbordamiento.
- Cabe en GPU de consumo: sí, en RTX 4090 (Q4_K_M), RTX 3090 (Q4_K_S/Q4_K_M) y GPUs de 16 GB con cuantizaciones Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (según etiqueta), y cualquier runtime compatible con GGUF; los ficheros mmproj permiten el modo multimodal en llama.cpp.
- Latencia y throughput estimados: no disponibles; al ser MoE con ~3B activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TableFree-GGUF | 35,9B | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen3-30B-A3B (referencia de la familia) | 30B | ~3B | no disponible en la información | Apache 2.0 | safetensors/GGUF |
| Modelos densos de ~30-35B | 30-35B | 30-35B | variable | variable | varios |

La comparación con alternativas concretas no está disponible en la información proporcionada; los datos de Qwen3-30B-A3B se citan solo como referencia de la familia y no se confirman sus especificaciones exactas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse principalmente en inglés, puede reflejar sesgos culturales y lingüísticos de ese dominio.
- Riesgo de alucinación: no evaluado; sin benchmarks publicados no se puede estimar su fiabilidad factual.
- Limitaciones de contexto e idioma: solo se declara inglés y no se especifica la ventana de contexto, lo que impide planificar usos con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas en la información disponible.
- Caveat para producción: las cuantizaciones estáticas sin imatrix pueden degradar la calidad en comparación con cuantizaciones ponderadas; se recomienda validar Q4_K_M o Q5_K_M antes de desplegar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La etiqueta "TableFree" no está explicada, por lo que se desconoce su impacto real en el comportamiento del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-TableFree-GGUF
- Modelo base: https://huggingface.co/gr0010/Qwen4-35B-A3B-TableFree
- Página de resumen del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-TableFree-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub del cuantizador: https://github.com/mradermacher
