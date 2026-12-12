# mradermacher/heretic-gemma-4-26B-A4B-it-i1-GGUF

## Resumen

`heretic-gemma-4-26B-A4B-it-i1-GGUF` es una cuantizacion GGUF del modelo `logos-flux/heretic-gemma-4-26B-A4B-it`, un derivado de Gemma 4 con tecnicas de "abliteration" (eliminacion de rechazos de seguridad) y decensurado, mantenida por el usuario mradermacher. El modelo base parte de una arquitectura Gemma 4 de tipo Mixture of Experts con 25.233.142.046 parametros totales y aproximadamente 4.000 millones de parametros activos por token (la designacion "A4B" del nombre), lo que lo situa en la categoria de modelos MoE eficientes en computo.

El problema que resuelve es doble: por un lado, ofrece una version sin los filtros de rechazo habituales del modelo original, orientada a investigacion sobre alineamiento y a casos donde el modelo base resulta excesivamente restrictivo; por otro, mradermacher proporciona cuantizaciones con imatrix (importancia matricial) que permiten ejecutar un modelo de 25B en hardware de consumo, desde ~8,4 GB en IQ1_S hasta ~22,7 GB en Q6_K. La model card indica que se trata de un modelo de vision, con ficheros mmproj disponibles en el repositorio estatico hermano.

La relevancia actual radica en que combina tres tendencias: modelos MoE de gran tamano pero bajo coste de inferencia, la practica del abliteration para estudiar el comportamiento de los modelos sin capas de rechazo, y el ecosistema GGUF que democratiza el despliegue local. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (derivada de Gemma 4) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | ~4.000 millones (designacion A4B; valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (i1/imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); safetensors en el modelo base |
| Tamano del repositorio | 301,0 GB |
| Vision | si (modelo multimodal; mmproj en el repositorio estatico) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 en configuracion Mixture of Experts: 25.233 millones de parametros totales con aproximadamente 4.000 millones activos por token, lo que reduce el coste de inferencia frente a un denso equivalente. Al tratarse de un derivado "heretic"/abliterated, el modelo base `logos-flux/heretic-gemma-4-26B-A4B-it` ha sido modificado respecto al Gemma 4 original para eliminar o atenuar las respuestas de rechazo, presumiblemente mediante tecnicas de abliteration sobre las direcciones de activacion asociadas al comportamiento de negativa. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales.

La aportacion tecnica de esta ficha concreta es la cuantizacion con imatrix (importancia matricial) realizada por mradermacher, que calibra la perdida de precision por capa usando un fichero de importancia de 0,2 GB incluido en el repositorio. Las cuantizaciones i1 suelen superar en calidad a las estaticas de tamano equivalente; la model card recomienda IQ4_XS o Q4_K_M como equilibrio entre tamano, velocidad y calidad. Los ficheros mmproj para la parte de vision, si existen, se alojan en el repositorio estatico `mradermacher/heretic-gemma-4-26B-A4B-it-GGUF`.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla de chat (tag `conversational`).
- Capacidades de vision: el modelo base es multimodal y la model card indica explicitamente que se trata de un modelo de vision.
- Razonamiento y generacion de codigo heredados del modelo Gemma 4 subyacente (sin datos especificos publicados para este derivado).
- Ejecucion local eficiente gracias a la arquitectura MoE con ~4B parametros activos.
- Comportamiento decensurado/abliterated: menor probabilidad de rechazo ante peticiones que el modelo original declinaria.
- Idiomas: unicamente ingles declarado en la model card.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como varia el comportamiento de un Gemma 4 tras el abliteration, comparando respuestas con el original en tareas controladas de red teaming.
- Despliegue local en estaciones de trabajo con GPU de consumo: con cuantizaciones IQ4_XS (~14 GB) o Q4_K_M (~16,9 GB) cabe en GPUs de 16-24 GB de VRAM, permitiendo prototipado sin infraestructura cloud.
- Generacion de texto creativo sin filtros: escritura de ficcion, guiones o narrativa con tematicas adultas donde los filtros del modelo original resultan limitativos, siempre que se cumplan las obligaciones legales aplicables.
- Analisis de imagenes en local: al ser un modelo de vision, puede emplearse para descripcion de imagenes o extraccion de informacion visual en entornos sin conexion, usando los ficheros mmproj del repositorio estatico.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 23 variantes de cuantizacion, lo que permite medir el impacto de la precision en tareas concretas antes de fijar una configuracion de produccion.
- Experimentacion con arquitecturas MoE: util para investigadores que quieran medir throughput y calidad de un MoE de 25B con 4B activos en hardware modesto, comparandolo con densos de tamano similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (pesos + overhead de contexto):
  - IQ1_S / IQ1_M: ~8,4-8,8 GB.
  - IQ2_XXS a IQ2_M: ~9,4-10,5 GB.
  - IQ3_XXS a IQ3_M: ~11,4-12,5 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M: ~14,0-16,9 GB.
  - Q5_K_S / Q5_K_M: ~18,1-19,2 GB.
  - Q6_K: ~22,7 GB.
- GPUs recomendadas: RTX 4090 (24 GB) para Q6_K o Q5_K_M; RTX 4080/4070 Ti Super (16 GB) para IQ4_XS o Q4_K_S; GPUs de 8-12 GB solo con cuantizaciones IQ1/IQ2/IQ3, con perdida notable de calidad.
- Cabe en GPU de consumo: si, en RTX 3090/4090 para cuantizaciones medias-altas; en GPUs de 12-16 GB para cuantizaciones IQ3/IQ4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa (requeririan el modelo base en safetensors).
- Latencia y throughput: no disponibles en la informacion proporcionada; al tener ~4B parametros activos, el throughput esperado es sustancialmente mayor que el de un denso de 25B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| heretic-gemma-4-26B-A4B-it (esta ficha) | 25,2B | ~4B | no disponible | Apache 2.0 | GGUF i1 | Derivado abliterated de Gemma 4, vision |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | ~30B | ~3B | no disponible | no disponible | GGUF | MoE abliterated de Qwen3, alternativa directa en el mismo repositorio de cuantizaciones |
| Gemma 4 26B-A4B original (familia) | 25,2B | ~4B | no disponible | Gemma license (no confirmada) | safetensors | Modelo base con filtros de seguridad intactos |

La comparativa con modelos densos de ~25B no resulta directa por la diferencia de coste de inferencia; el competidor natural es el Qwen3-30B-A3B abliterated, tambien cuantizado por mradermacher. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El abliteration elimina o reduce los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o sexualmente explicito. El uso en produccion exige filtros externos y evaluacion legal.
- Riesgo elevado de alucinacion y de afirmaciones no verificadas, comun en derivados decensurados y agravado por la falta de benchmarks publicados.
- Solo declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- La licencia Apache 2.0 se hereda del modelo base, pero el proceso de abliteration puede entrar en conflicto con los terminos de uso originales de Gemma; conviene revisar la licencia del modelo base antes de un uso comercial.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; la propia model card las califica de "for the desperate" o "very low quality".
- El contexto maximo no esta documentado en esta ficha; no asumir ventanas largas sin verificarlo en el modelo base.
- Repositorio de 301 GB: descargar solo los ficheros necesarios, no el repositorio completo.
- Modelo publicado por un tercero (mradermacher), no por Google; sin garantias de mantenimiento ni soporte.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/mradermacher/heretic-gemma-4-26B-A4B-it-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/heretic-gemma-4-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#heretic-gemma-4-26B-A4B-it-i1-GGUF
- Perfil de mradermacher en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub: https://github.com/mradermacher
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Alternativa comparable (Qwen3-30B-A3B abliterated): https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
