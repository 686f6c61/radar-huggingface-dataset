# mradermacher/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-i1-GGUF

## Resumen

Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-i1-GGUF es una cuantizacion GGUF, generada con imatrix, del modelo llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2, un modelo de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) derivado de la familia Qwen3.8. El autor de la cuantizacion es mradermacher, un conocido publicador de versiones GGUF de modelos abiertos. El modelo base ha sido modificado mediante tecnicas de "abliteration" (eliminacion de rechazos) y etiquetado como heretic, uncensored, decensored y ara, lo que indica que se ha reducido o eliminado el alineamiento de seguridad del modelo original.

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de cuantizacion (desde IQ1_S de 8,3 GB hasta Q6_K, ademas de Q4_K_M, Q5_K_M, etc.), lo que permite ejecutarlo en hardware de consumo. Ademas, conserva la funcionalidad nativa de MTP (multi-token prediction) del modelo base, una innovacion que puede acelerar la decodificacion especulativa. El modelo esta pensado para generacion de texto conversacional en ingles y para casos donde se requiere un modelo sin filtros de contenido.

La licencia declarada es Apache 2.0, lo que facilita su uso comercial, aunque las modificaciones de "uncensoring" plantean consideraciones eticas y legales importantes. El repositorio ocupa 313,5 GB e incluye tanto los pesos cuantizados como el archivo imatrix para generar cuantizaciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.8, con MTP nativo preservado); detalles exactos no disponibles |
| Parametros totales | 27.320.697.856 (aprox. 27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (lista parcial segun la model card) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo derivado de Qwen3.8 con MTP (multi-token prediction) nativo preservado. El tag "mtp" y el nombre "Native-MTP-Preserved" sugieren que la cuantizacion conserva las cabezas de prediccion multi-token del modelo original, lo que puede habilitar decodificacion especulativa o generacion de varios tokens por paso. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

El proceso de cuantizacion empleado por mradermacher es de tipo "i1" con imatrix (importance matrix), una tecnica que calibra los pesos cuantizados para minimizar la perdida de calidad. La model card indica que se trata de un modelo de vision, y que los archivos mmproj (proyector multimodal) estarian, si existen, en el repositorio estatico (Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-GGUF). Las modificaciones "heretic" y "abliterated" implican la eliminacion de direcciones de rechazo en el espacio de activaciones, un procedimiento que altera el comportamiento del modelo sin reentrenamiento completo.

## Capacidades

- Generacion de texto conversacional en ingles, con estilo de respuesta sin filtros de contenido (uncensored/decensored).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8, aunque sin datos de benchmark verificables.
- Soporte potencial de vision si se utilizan los archivos mmproj del repositorio estatico (la model card lo describe como modelo de vision).
- Conservacion de MTP (multi-token prediction) nativo, que puede habilitar decodificacion especulativa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion creativa sin restricciones: el modelo puede emplearse para escritura de ficcion, guiones o narrativa que requiera contenido no filtrado, aprovechando su condicion de "uncensored".
- Investigacion sobre alineamiento y seguridad: util para estudiar el efecto de la abliteration comparando sus respuestas con las del modelo Qwen3.8 original, en entornos controlados.
- Prototipado local en hardware de consumo: las cuantizaciones IQ2/IQ3 (9,5-13,1 GB) permiten ejecutar un modelo de 27 B en GPUs con 12-16 GB de VRAM mediante llama.cpp u Ollama.
- Generacion de codigo en pipelines internos: si el modelo base conserva las capacidades de codigo de Qwen3.8, puede integrarse en herramientas de autocompletado o revision, aunque sin garantias de benchmark.
- Analisis de documentos e imagenes: si se dispone de los archivos mmproj, podria procesar entradas multimodales en tareas de extraccion o descripcion, siempre que el contenido no requiera filtrado.
- Experimentacion con decodificacion especulativa: el MTP preservado permite probar tecnicas de aceleracion de inferencia comparando latencia frente a la version sin MTP.
- Despliegue en servidores de inferencia compatibles con endpoints: la etiqueta endpoints_compatible sugiere integracion con APIs tipo OpenAI en herramientas como llama.cpp server o vLLM (este ultimo solo para formatos no GGUF).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ1_S ~8,3 GB; IQ2_M ~11,0 GB; IQ3_S ~12,9 GB; IQ4_XS ~15,6 GB; Q4_K_M ~16-17 GB (estimado por tamano de archivo); Q5_K_M ~19-20 GB; Q6_K ~22-23 GB.
- GPU recomendadas: para IQ2/IQ3, RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070; para IQ4/Q5, RTX 4080/4090 (16-24 GB); para Q6_K, A100 40 GB o H100 si se busca maxima calidad.
- Cabe en GPU de consumo: si, en cuantizaciones IQ1 a IQ4_XS con 12-16 GB de VRAM; las cuantizaciones Q5/Q6 requieren 20-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con endpoints (llama.cpp server). vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-i1-GGUF (este) | 27,3 B | no disponible | Apache 2.0 | GGUF | Cuantizacion imatrix, MTP preservado, uncensored |
| Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2 (base) | 27,3 B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-GGUF (estatico) | 27,3 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas del mismo autor |
| Modelos Qwen3.8 oficiales | no disponible | no disponible | no disponible | safetensors | Version alineada, con filtros de seguridad |

No se dispone de datos de rendimiento comparativo ni de contexto para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration y etiquetado como "uncensored" y "heretic": puede generar contenido ofensivo, ilegal o danino sin filtros, lo que exige supervision humana y politicas de uso estrictas.
- Riesgo elevado de alucinacion, especialmente en cuantizaciones bajas (IQ1, IQ2), donde la model card advierte de "very low quality" o "for the desperate".
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada; no se debe asumir la ventana del modelo Qwen3.8 original sin verificacion.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones de contenido pueden contravenir terminos de servicio de plataformas o normativas locales; revisar antes de desplegar en produccion.
- La cuantizacion puede degradar capacidades de razonamiento y codigo respecto al modelo base en safetensors.
- El soporte de vision depende de archivos mmproj en el repositorio estatico; no se confirma su disponibilidad en este repositorio.
- El modelo tiene solo 1 like y 21.335 descargas, lo que indica validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-i1-GGUF
- Modelo base: https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
