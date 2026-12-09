# mradermacher/Moonlight-16B-OBLITERATED-Full-BF16-v1-i1-GGUF

## Resumen

Moonlight-16B-OBLITERATED-Full-BF16-v1-i1-GGUF es una cuantizacion en formato GGUF del modelo Moonlight-16B-OBLITERATED-Full-BF16-v1, publicado por el usuario mradermacher. El modelo base es una version "abliterated" (es decir, con los mecanismos de rechazo eliminados mediante la tecnica de abliteration) del Moonlight-16B-A3B-Instruct de Moonshot AI. Esta ficha describe la variante cuantizada distribuida en GGUF, pensada para inferencia local con llama.cpp y herramientas compatibles.

El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) con aproximadamente 15.960.110.208 parametros totales, segun los datos reales de safetensors. La arquitectura Moonlight-16B-A3B emplea 16B parametros totales con un subconjunto activo por token (la nomenclatura A3B sugiere unos 3B parametros activos). La version "obliterated" elimina las capas de rechazo para permitir respuestas sin las restricciones de alineamiento originales.

La relevancia de esta ficha radica en que combina dos tendencias: por un lado, la cuantizacion GGUF con imatrix para hacer viable un MoE de 16B en hardware de consumo; por otro, la modificacion abliterated, que interesa a investigadores que estudian el alineamiento y a desarrolladores que necesitan un modelo sin filtros de rechazo para tareas de generacion libre. El repositorio acumula 5243 descargas desde su publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base Moonlight-16B-A3B |
| Parametros totales | 15.960.110.208 (aprox. 16B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, i1-Q8_0 (imatrix) |
| Idiomas soportados | en (segun model card) |
| Licencia | other (enlaza a la licencia de MoonshotAI/Moonlight-16B-A3B-Instruct) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en BF16 safetensors |

## Arquitectura y entrenamiento

El modelo base Moonlight-16B-A3B-Instruct, del que deriva esta variante, es un transformer con arquitectura Mixture-of-Experts. Los detalles concretos de composicion del dataset de entrenamiento, numero de tokens y proceso de alineamiento (RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card de esta cuantizacion no incluye informacion sobre el entrenamiento del modelo original.

La innovacion principal de esta publicacion es el proceso de cuantizacion. mradermacher ha generado cuantizaciones de tipo i1 (imatrix) a partir del modelo BF16, empleando un fichero imatrix de 0,2 GB para guiar la cuantizacion. Las cuantizaciones i1 suelen ofrecer mejor calidad que las estaticas a igual tamano. Ademas, el modelo base ha sido sometido a abliteration, una tecnica que identifica y neutraliza la direccion de rechazo en el espacio de activaciones, de modo que el modelo deja de negarse a responder ciertas peticiones.

## Capacidades

- Generacion de texto conversacional en ingles, segun la model card (tag "conversational").
- Razonamiento y generacion de codigo heredados del modelo Moonlight-16B-A3B-Instruct original.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Al estar abliterated, responde sin los mecanismos de rechazo del modelo alineado original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo abliterated permite estudiar como se comporta un LLM sin capas de rechazo, comparando respuestas con la version alineada para analizar la eficacia de las tecnicas de abliteration.
- Generacion creativa sin restricciones: escritores e investigadores pueden usar el modelo para generar ficcion o contenido que los modelos alineados rechazarian, con la cuantizacion i1-Q4_K_M (10,6 GB) como opcion equilibrada para equipos de consumo.
- Inferencia local en hardware modesto: las cuantizaciones IQ2 e IQ3 (entre 5,9 y 8,7 GB) permiten ejecutar un MoE de 16B en GPUs de consumo con 8-12 GB de VRAM mediante llama.cpp.
- Analisis de sesgos y comportamientos no filtrados: util para auditar que tipo de contenido produce un modelo sin alineamiento, como paso previo al diseno de filtros externos.
- Prototipado de pipelines de generacion de texto en ingles: con la cuantizacion Q4_K_M y llama.cpp se puede montar un servidor de inferencia local para pruebas de concepto sin depender de APIs.
- Experimentacion con arquitecturas MoE: investigadores pueden estudiar el comportamiento de un MoE de 16B cuantizado y comparar el rendimiento de distintas cuantizaciones i1 sobre la misma arquitectura.
- Despliegue en entornos aislados: al ser GGUF y ejecutable con llama.cpp, el modelo puede correr en maquinas sin conexion, util para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta cuantizacion no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: i1-IQ1_S ~5,2 GB; i1-IQ2_M ~6,6 GB; i1-IQ3_M ~7,8 GB; i1-IQ4_XS ~8,8 GB; i1-Q4_K_M ~10,6 GB; i1-Q5_K_M y superiores no disponibles en el fragmento de la model card.
- El modelo completo en BF16 ocupa aproximadamente 32 GB (16B parametros a 2 bytes), por lo que requiere GPUs de 40-80 GB o descarga en CPU.
- GPU recomendadas para cuantizaciones medias (Q4_K_M, 10,6 GB): RTX 4080, RTX 4090, A10, L4. Para cuantizaciones bajas (IQ2/IQ3): RTX 3060 12 GB, RTX 4060 Ti 16 GB.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones i1 (desde IQ1_S hasta Q4_K_M) en GPUs con 8-12 GB de VRAM; las cuantizaciones mayores requieren 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El repositorio incluye el tag "endpoints_compatible".
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Moonlight-16B-OBLITERATED-Full-BF16-v1-i1-GGUF (este) | ~16B (MoE) | no disponible | other | GGUF | Version abliterated cuantizada con imatrix |
| Moonlight-16B-A3B-Instruct (Moonshot AI) | ~16B (MoE) | no disponible | other | safetensors | Modelo original alineado, sin abliteration |
| Moonlight-16B-OBLITERATED-Full-BF16-v1 (OBLITERATUS) | ~16B (MoE) | no disponible | other | safetensors (BF16) | Version abliterated sin cuantizar |
| Cuantizaciones estaticas de mradermacher | ~16B (MoE) | no disponible | other | GGUF | Misma base, sin imatrix |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo abliterated, carece de los mecanismos de rechazo del modelo alineado original; puede generar contenido danino, ofensivo o inapropiado sin filtros.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual para esta variante; al igual que el modelo base, puede inventar datos.
- Idioma: la model card solo declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Licencia "other": remite a la licencia de MoonshotAI/Moonlight-16B-A3B-Instruct; es necesario revisar sus terminos antes de cualquier uso comercial, ya que puede incluir restricciones.
- Las cuantizaciones muy bajas (IQ1, IQ2, Q2_K_S) degradan notablemente la calidad; la propia model card advierte "very low quality" en Q2_K_S y "for the desperate" en IQ1_S.
- El modelo base es un MoE; el rendimiento real de las cuantizaciones depende del runtime y del soporte de offloading de expertos.
- No hay informacion sobre sesgos especificos ni sobre el proceso de abliteration aplicado, lo que dificulta evaluar que comportamientos se han visto alterados.
- La fecha de creacion del repositorio (2026-12-05) y el reducido numero de likes (1) sugieren poca validacion comunitaria; conviene probar antes de usar en produccion.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/Moonlight-16B-OBLITERATED-Full-BF16-v1-i1-GGUF
- Modelo base (OBLITERATUS): https://huggingface.co/OBLITERATUS/Moonlight-16B-OBLITERATED-Full-BF16-v1
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/Moonlight-16B-OBLITERATED-Full-BF16-v1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Moonlight-16B-OBLITERATED-Full-BF16-v1-i1-GGUF
- Modelo original de Moonshot AI: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct
- Licencia del modelo original: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct/blob/main/LICENSE
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
