# mradermacher/gemma-4-31B-it-uncensored-heretic-v1-GGUF

## Resumen

Esta ficha describe la cuantizacion GGUF del modelo gemma-4-31B-it-uncensored-heretic-v1, un derivado "abliterated" (tambien etiquetado como uncensored, decensored y heretic) del Gemma 4 de 31B de Google, publicado por el usuario llmfan46 y empaquetado en formato GGUF por mradermacher. El modelo original parte de la familia Gemma 4, con aproximadamente 30.700 millones de parametros, y ha sido modificado para eliminar total o parcialmente los rechazos y alineamientos de seguridad del modelo base, de ahi las etiquetas heretic y abliterated.

El repositorio no incluye una model card tecnica propia del modelo afinado: la informacion disponible se limita a los metadatos de Hugging Face y al README de cuantizacion de mradermacher, que documenta los distintos niveles de cuantizacion (Q2_K hasta Q8_0) y los ficheros multimodales mmproj. No se especifican la longitud de contexto, los datos de entrenamiento del afinado ni los resultados de benchmarks en la informacion proporcionada.

Es relevante ahora porque ofrece una version local y ejecutable en hardware de consumo de un modelo de 31B sin las restricciones de rechazo del original, lo que interesa a desarrolladores que necesitan desplegar inferencia en local con llama.cpp u Ollama y a investigadores que estudian el efecto de las tecnicas de abliteration sobre el comportamiento del modelo. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a la licencia propia de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles internos no disponibles) |
| Parametros totales | 30.697.345.596 (30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (segun metadatos; el modelo base Gemma es multilingue, pero no se confirma en la informacion disponible) |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de la familia Gemma 4 con 30,7 mil millones de parametros. La informacion disponible no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. Tampoco se documentan el numero de tokens de entrenamiento del modelo base ni la composicion del dataset.

El aspecto diferencial es el proceso de abliteration o "heretic" aplicado por llmfan46 sobre el Gemma 4 instruct: se trata de una modificacion de pesos orientada a suprimir la direccion de rechazo en el espacio de activaciones, de modo que el modelo deja de negarse a responder a ciertas peticiones. No se especifican en la informacion disponible la metodologia exacta, el volumen de datos de calibracion ni si hubo etapas adicionales de RLHF o DPO tras la abliteration. La cuantizacion realizada por mradermacher es estatica (quantize_version 2, output_tensor_quantised 1) y se ofrece tambien una variante con imatrix en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat instruct.
- Razonamiento y respuesta a instrucciones heredados del Gemma 4 instruct base.
- Capacidad multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada de imagenes junto al texto.
- Comportamiento "uncensored": menor probabilidad de rechazo ante peticiones que el modelo original declinaria.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: los metadatos solo declaran ingles; el multilinguismo del Gemma base no se confirma para este derivado.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estacion de trabajo: con cuantizaciones Q4_K_M (18,8 GB) o Q5_K_M (21,9 GB) el modelo cabe en GPUs de consumo con 24 GB de VRAM, lo que permite ejecutar un modelo de 31B sin depender de la nube.
- Investigacion sobre alineamiento y abliteration: comparar las respuestas de este derivado con las del Gemma 4 instruct original permite estudiar como la supresion de la direccion de rechazo afecta a la calidad, la coherencia y la seguridad del modelo.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que aborde temas sensibles y que el modelo base rechazaria, util en entornos editoriales controlados.
- Analisis de documentos e imagenes: gracias a los ficheros mmproj, se puede usar en pipelines de descripcion de imagenes o extraccion de informacion de capturas y documentos escaneados en local.
- Prototipado de asistentes conversacionales: el formato GGUF permite desplegarlo rapidamente con llama.cpp u Ollama para validar flujos de chat multi-turno antes de pasar a un modelo mayor.
- Evaluacion de cuantizaciones: el repositorio ofrece once niveles de cuantizacion, lo que lo convierte en un banco de pruebas para medir la degradacion de calidad (perplejidad) entre Q2_K y Q8_0 en un modelo de 31B.
- Despliegue en servidores sin GPU dedicada: las variantes Q2_K (12,0 GB) y Q3_K_S (13,9 GB) permiten inferencia en CPU con RAM suficiente, aunque con latencia alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto y KV cache):
  - Q2_K: ~12,0 GB de pesos; ~14-16 GB en total.
  - Q4_K_M: ~18,8 GB de pesos; ~21-23 GB en total.
  - Q5_K_M: ~21,9 GB de pesos; ~24-26 GB en total.
  - Q8_0: ~32,7 GB de pesos; ~35-38 GB en total.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_S; RTX 3090 (24 GB) para Q4_K_M; A100 40 GB o H100 para Q8_0 y contextos largos; multiples GPUs o CPU+GPU offload para Q8_0 en consumer.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con cuantizaciones Q4 y Q5; en tarjetas de 16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de endpoints (el tag endpoints_compatible sugiere compatibilidad con endpoints estilo OpenAI). vLLM y TGI requeririan conversion a safetensors, no incluida en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-31B-it-uncensored-heretic-v1-GGUF (este) | 30,7B | no disponible | apache-2.0 | GGUF | Derivado abliterated de Gemma 4, multimodal via mmproj |
| Gemma 4 31B instruct (original) | ~31B | no disponible | licencia Gemma 4 | safetensors | Modelo base con alineamiento de seguridad intacto |
| Gemma 3 27B instruct | ~27B | 128K (segun documentacion publica de Gemma 3) | licencia Gemma | safetensors, GGUF | Generacion anterior, sin abliteration |
| Llama 3.3 70B instruct | 70B | 128K | licencia Llama 3.3 | safetensors, GGUF | Mayor tamano y contexto, requiere mas VRAM |

La comparativa se limita a caracteristicas estructurales: no hay datos de benchmarks en la informacion disponible para contrastar rendimiento.

## Limitaciones y advertencias

- Modelo abliterated: la supresion de la direccion de rechazo puede degradar la coherencia, aumentar la toxicidad y producir contenido danino o ilegal sin filtro. No es apto para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad para este derivado; la abliteration puede afectar a la calibracion del modelo.
- Idiomas: los metadatos solo declaran ingles; el rendimiento en castellano no esta verificado.
- Licencia: aunque el campo license indica apache-2.0, el license_link apunta a la licencia de Gemma 4 de Google, que impone restricciones de uso comercial y de redistribucion. Verificar la licencia aplicable antes de desplegar en produccion.
- Contexto: no se documenta la longitud de contexto soportada; no asumir la del Gemma 4 original sin verificacion.
- Multimodalidad: los ficheros mmproj requieren un runtime que los soporte (llama.cpp reciente); no todos los clientes GGUF cargan la parte visual.
- Sin model card tecnica del afinado: no hay informacion sobre datos de calibracion, metodologia de abliteration ni evaluaciones de seguridad.
- Sin garantias de soporte: repositorio de cuantizacion de un tercero, sin mantenimiento garantizado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-31B-it-uncensored-heretic-v1-GGUF
- Modelo base (afinado): https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/gemma-4-31B-it-uncensored-heretic-v1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-31B-it-uncensored-heretic-v1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
