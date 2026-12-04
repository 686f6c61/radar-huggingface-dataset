# mradermacher/DaisyRose-27B-Heretic-v2-MTP-GGUF

## Resumen

DaisyRose-27B-Heretic-v2-MTP-GGUF es la distribucion en formato GGUF del modelo DaisyRose-27B-Heretic-v2-MTP, publicado por el usuario mradermacher. Se trata de una cuantizacion estatica del modelo original de kelsey1337, un transformer denso de aproximadamente 27.320 millones de parametros (27,3B) derivado de la familia Qwen (la etiqueta del autor indica qwen3.8) y sometido a un proceso de "abliteration" (eliminacion de rechazos) bajo la marca "Heretic". El sufijo MTP hace referencia a Multi-Token Prediction, una tecnica orientada a decodificacion especulativa.

El modelo resuelve el problema de desplegar un modelo de 27B en hardware de consumo mediante cuantizaciones K-quant e IQ-quant de llama.cpp, que reducen el peso desde los 192,3 GB del repositorio completo hasta 11,3 GB en Q2_K o 17,1 GB en Q4_K_M. La relevancia actual radica en que combina un tamano medio-grande con licencia Apache 2.0, soporte multimodal (archivos mmproj) y capacidades de decodificacion especulativa, lo que lo hace atractivo para entornos de investigacion y despliegue local.

La model card del cuantizador es puramente tecnica: no incluye datos sobre entrenamiento, contexto, benchmarks ni capacidades declaradas por el autor original. Toda la informacion disponible proviene de los metadatos del repositorio y de las tablas de cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen, etiqueta qwen3.8), con soporte MTP (Multi-Token Prediction) para decodificacion especulativa |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; variantes imatrix en el repo i1-GGUF; mmproj Q8_0 y f16 para multimodal |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio: se trata de un transformer denso de 27,3B parametros con soporte de Multi-Token Prediction (MTP), tecnica que permite al modelo predecir varios tokens por paso y alimentar esquemas de decodificacion especulativa para acelerar la inferencia. La etiqueta qwen3.8 sugiere que el modelo base pertenece a la familia Qwen, aunque no se especifica la version exacta ni la configuracion de capas y cabezas de atencion.

El modelo ha sido sometido a "abliteration" (etiquetas heretic y abliterated), un proceso de modificacion de pesos que elimina la direccion de rechazo en el espacio de activaciones para reducir las negativas del modelo a peticiones. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni el proceso concreto de abliteration aplicado. El repositorio incluye archivos mmproj, lo que indica capacidad multimodal (vision) en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline declarado: conversational).
- Capacidades multimodales: los archivos mmproj Q8_0 y f16 indican soporte de entrada de imagen en el modelo base.
- Decodificacion especulativa mediante MTP (Multi-Token Prediction), orientada a reducir latencia en inferencia.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones, lo que afecta al perfil de seguridad y alineacion.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se declaran explicitamente capacidades de tool calling, agentes, matematicas o codigo en la informacion disponible.

## Casos de uso

- Investigacion sobre abliteration y alineacion: el modelo permite estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento en dominios sensibles, comparandolo con el modelo base sin modificar.
- Despliegue local en estaciones de trabajo: con Q4_K_M (17,1 GB) cabe en GPUs de consumo de 24 GB como la RTX 4090, permitiendo experimentacion con un modelo de 27B sin infraestructura de servidor.
- Evaluacion de decodificacion especulativa con MTP: util para medir la ganancia de throughput de la prediccion multi-token frente a la decodificacion autoregresiva clasica en llama.cpp.
- Prototipado de asistentes conversacionales en ingles: el pipeline conversacional y el formato GGUF permiten integrarlo rapidamente en aplicaciones de chat locales.
- Experimentos multimodales: los archivos mmproj habilitan pruebas de vision-lenguaje en entornos con llama.cpp, aunque la calidad no esta documentada.
- Benchmarking de cuantizaciones: la disponibilidad de 11 variantes (desde Q2_K hasta Q8_0) permite estudiar la degradacion de perplejidad segun el nivel de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto): Q2_K ~11,3 GB; Q3_K_M ~13,8 GB; IQ4_XS ~15,8 GB; Q4_K_M ~17,1 GB; Q5_K_M ~19,7 GB; Q6_K ~22,5 GB; Q8_0 ~29,1 GB. Añadir entre 1 y 3 GB adicionales para la cache KV segun la longitud de contexto.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para Q6_K, Q8_0 y contextos largos.
- Cabe en GPU de consumo: si, desde Q2_K (11,3 GB, valido para GPUs de 12-16 GB) hasta Q5_K_M (19,7 GB, en GPUs de 24 GB). Q6_K y Q8_0 requieren 24 GB con margen ajustado o GPUs profesionales.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y servidores compatibles con GGUF. El modelo base en safetensors puede servirse con transformers, vLLM o TGI, pero las cuantizaciones GGUF no son directamente compatibles con vLLM.
- Latencia y throughput: no disponibles. La decodificacion especulativa via MTP deberia reducir la latencia por token, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B-Heretic-v2-MTP (este) | 27,3B | No disponible | Apache 2.0 | GGUF, safetensors | Abliterated, MTP, multimodal (mmproj) |
| Qwen2.5-32B-Instruct | 32,5B | 131.072 tokens | Apache 2.0 | safetensors, GGUF | Modelo oficial de referencia de la familia Qwen |
| Gemma-2-27B-it | 27B | 8.192 tokens | Gemma License | safetensors, GGUF | Tamano comparable, licencia mas restrictiva |
| Mistral-Small-24B-Instruct | 24B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa europea de tamano similar |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de datos de rendimiento del modelo evaluado para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo "abliterated": la eliminacion de la direccion de rechazo reduce las salvaguardas de alineacion y aumenta el riesgo de generar contenido danino, sesgado o inapropiado. No es adecuado para despliegues de cara al publico sin filtros adicionales.
- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas.
- No se dispone de informacion sobre la longitud de contexto real del modelo base, lo que impide planificar despliegues con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de una familia Qwen y de un proceso de abliteration cuyas implicaciones legales y eticas no estan documentadas por el autor original.
- El repositorio tiene 192,3 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- Sin likes ni documentacion del autor original en la ficha; la trazabilidad del entrenamiento es nula.
- El sufijo MTP y la decodificacion especulativa requieren soporte especifico en el runtime; no todos los backends lo aprovechan.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/DaisyRose-27B-Heretic-v2-MTP-GGUF
- Modelo base: https://huggingface.co/kelsey1337/DaisyRose-27B-Heretic-v2-MTP
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/DaisyRose-27B-Heretic-v2-MTP-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#DaisyRose-27B-Heretic-v2-MTP-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
