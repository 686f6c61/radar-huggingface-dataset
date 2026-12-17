# mradermacher/Incandescent-Sunlight-26B-A4B-GGUF

## Resumen

Incandescent-Sunlight-26B-A4B-GGUF es la version cuantizada en formato GGUF del modelo Incandescent-Sunlight-26B-A4B, publicado por el usuario mradermacher a partir del modelo original de Sorihon/Incandescent-Sunlight-26B-A4B. Se trata de un modelo de lenguaje conversacional de tipo Mixture of Experts (MoE) con aproximadamente 26.000 millones de parametros totales y alrededor de 4.000 millones de parametros activos por token (de ahi la nomenclatura A4B), segun se deduce de los metadatos del Hub y de la convencion de nombres.

El modelo original se genero mediante mergekit, una herramienta de fusion de modelos, lo que indica que es un merge de otros modelos base en lugar de un entrenamiento desde cero. Esta version GGUF esta pensada para ejecucion local con llama.cpp y derivados (Ollama, LM Studio, etc.), ofreciendo cuantizaciones estaticas que van desde Q2_K (10,9 GB) hasta Q4_K_S (16,0 GB) entre las disponibles en la model card.

Su relevancia practica radica en que permite ejecutar un modelo MoE de ~26B parametros totales con solo ~4B activos en hardware de consumo, manteniendo una calidad razonable gracias a las cuantizaciones GGUF. No obstante, la informacion publicada es muy escasa: no hay model card del modelo original, ni benchmarks, ni licencia declarada, por lo que cualquier evaluacion debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (deducido de la nomenclatura A4B y del uso de mergekit) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (deducido de la nomenclatura A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16 (segun comentarios de la model card) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture of Experts, inferida del nombre del modelo (26B-A4B) y del uso de mergekit como herramienta de creacion. El modelo original fue generado mediante fusion de modelos (merge), no mediante entrenamiento desde cero; la model card de esta version GGUF no detalla la receta de merge, los modelos fuente ni los hiperparametros utilizados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o instruccion. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa, atencion lineal o modos de razonamiento. La unica informacion tecnica adicional de la model card es que mradermacher genero cuantizaciones estaticas (sin imatrix ni weighted quants) con quantize_version 2 y output_tensor_quantised 1, y que el modelo base es Sorihon/Incandescent-Sunlight-26B-A4B.

## Capacidades

- Generacion de texto conversacional en ingles (tag "conversational").
- Razonamiento y generacion de codigo: capacidades esperables en un modelo MoE de ~26B, pero no documentadas explicitamente.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.
- Compatibilidad con endpoints (tag "endpoints_compatible") para despliegue via API.

## Casos de uso

- Ejecucion local en estaciones de trabajo con GPU de consumo: gracias a las cuantizaciones Q4_K_S (16,0 GB) y Q2_K (10,9 GB), el modelo puede cargarse en GPUs con 16-24 GB de VRAM mediante llama.cpp u Ollama, permitiendo asistentes conversacionales en ingles sin depender de la nube.
- Prototipado rapido de aplicaciones conversacionales: el tag "conversational" y la compatibilidad con endpoints permiten integrar el modelo en un backend compatible con la API de OpenAI para pruebas de chatbots y asistentes.
- Evaluacion de merges MoE: al ser un merge de modelos, resulta util para investigadores que quieran estudiar el comportamiento de fusiones MoE cuantizadas frente a los modelos originales.
- Generacion de texto en ingles para tareas de redaccion y resumen: el modelo puede emplearse en pipelines de procesamiento de documentos en ingles donde el coste de inferencia local sea preferible a una API.
- Experimentacion con cuantizaciones: la disponibilidad de multiples niveles (Q2_K a Q8_0, IQ4_XS) permite analizar el trade-off entre calidad y tamano en un modelo MoE de ~26B.
- Despliegue en entornos con restricciones de conectividad: al ser un GGUF ejecutable con llama.cpp, puede operar en entornos aislados sin acceso a internet, siempre que se respete la licencia (no disponible) y se asuma el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB para Q2_K (10,9 GB de pesos) y 16 GB para Q4_K_S (16,0 GB), mas overhead de contexto y KV cache; las cuantizaciones superiores (Q5, Q6, Q8) requieren mas VRAM proporcionalmente.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_S con contexto moderado; GPUs de 16 GB (RTX 4080, A4000) para Q4_K_S con contexto reducido o Q3; A100/H100 para cuantizaciones altas o contextos largos.
- Cabe en GPU de consumo: si, en GPUs de 16-24 GB con cuantizaciones Q2_K a Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF; el modelo base admite transformers.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~4B parametros activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Incandescent-Sunlight-26B-A4B-GGUF | ~26B totales / ~4B activos | no disponible | no disponible | GGUF en Hugging Face |
| Modelo base Sorihon/Incandescent-Sunlight-26B-A4B | ~26B totales / ~4B activos | no disponible | no disponible | safetensors en Hugging Face |
| Alternativas MoE de ~26B con ~4B activos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas (parametros, contexto, rendimiento y licencia de los modelos comparables no estan documentados en la informacion proporcionada).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base antes de usarlo en produccion.
- Modelo solo en ingles: el campo language indica unicamente "en"; el rendimiento en castellano no esta garantizado.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia objetiva de calidad, razonamiento o seguridad.
- Riesgo de alucinacion: al ser un merge sin documentacion de entrenamiento ni alineamiento, el riesgo de alucinacion es desconocido y potencialmente alto.
- Sesgos conocidos: no documentados; al derivar de un merge de modelos no identificados, los sesgos heredados son desconocidos.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas.
- Cuantizaciones estaticas sin imatrix: la model card indica que no hay weighted/imatrix quants, lo que puede implicar mayor perdida de calidad en cuantizaciones bajas (Q2_K, Q3).
- Modelo recien publicado (0 descargas, 0 likes): sin validacion comunitaria ni casos de uso contrastados.
- Es un merge, no un modelo entrenado: el comportamiento puede ser inestable o inconsistente en dominios especificos.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Incandescent-Sunlight-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Incandescent-Sunlight-26B-A4B
- Pagina de descargas del autor: https://hf.tst.eu/model#Incandescent-Sunlight-26B-A4B-GGUF
- README de referencia de TheBloke para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
