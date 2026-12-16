# mradermacher/Experiment26Neuralsirkrishna_Experiment27Pastiche-GGUF

## Resumen

Experiment26Neuralsirkrishna_Experiment27Pastiche-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base MaziyarPanahi/Experiment26Neuralsirkrishna_Experiment27Pastiche, un merge de modelos de aproximadamente 7.241 millones de parametros. El modelo esta pensado para generacion de texto en ingles y se distribuye bajo licencia Apache 2.0. Su relevancia practica radica en que permite ejecutar un modelo de ~7B en hardware de consumo mediante cuantizacion, con ficheros que van desde 2,8 GB (Q2_K) hasta 14,6 GB (f16).

El modelo base es un merge experimental (etiquetado como "merge" en los metadatos) del que no se dispone de model card detallada con datos de arquitectura, entrenamiento o evaluacion. La contribucion de mradermacher es exclusivamente la cuantizacion estatica a formato GGUF, compatible con herramientas como llama.cpp, Ollama o text-generation-inference, lo que facilita el despliegue local en CPU y GPU.

Al tratarse de un merge experimental sin documentacion tecnica publica, la ficha debe interpretarse con cautela: las capacidades reales del modelo no estan verificadas con benchmarks y los datos de arquitectura se infieren de los metadatos del Hub (7.241.732.096 parametros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida de los metadatos de transformers; no detallada en la model card) |
| Parametros totales | 7.241.732.096 (~7,24B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en Safetensors |

## Arquitectura y entrenamiento

La model card no proporciona informacion sobre la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Los metadatos del Hub indican que el modelo base es un merge (tag "merge") creado por MaziyarPanahi, y que el modelo resultante tiene 7.241.732.096 parametros en pesos completos. No se especifica si emplea atencion lineal, decodificacion especulativa u otras innovaciones tecnicas.

La unica informacion tecnica concreta disponible corresponde al proceso de cuantizacion: mradermacher ha generado cuantizaciones estaticas (static quants) del modelo base, sin cuantizaciones ponderadas ni imatrix en el momento de la publicacion de la model card. Se indica que las cuantizaciones IQ suelen ser preferibles frente a cuantizaciones no-IQ de tamano similar, y se recomienda Q4_K_S o Q4_K_M como opciones rapidas y recomendadas.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- No se documentan capacidades especificas de razonamiento, codigo o matematicas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de texto local en ingles: el modelo puede ejecutarse en equipos de consumo gracias a las cuantizaciones GGUF de 2,8 a 7,8 GB, adecuado para prototipado y experimentacion sin GPU dedicada.
- Despliegue en Ollama o llama.cpp: los ficheros GGUF son directamente compatibles con estas herramientas, lo que permite servir el modelo en local para tareas de generacion de texto en ingles.
- Experimentacion con merges de modelos: al ser un merge experimental, resulta util para investigadores que quieran evaluar el comportamiento de merges de ~7B en tareas de generacion.
- Integracion en pipelines de text-generation-inference: el tag `text-generation-inference` y `endpoints_compatible` indican compatibilidad con endpoints de inferencia, util para pruebas de integracion.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de 12 variantes de cuantizacion permite medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.
- Base para fine-tuning posterior: al estar bajo licencia Apache 2.0 y en formato transformers, el modelo base puede servir de punto de partida para ajuste fino en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): ~2,8 GB en Q2_K; ~4,2-4,5 GB en Q4_K_S/Q4_K_M; ~6,0 GB en Q6_K; ~7,8 GB en Q8_0; ~14,6 GB en f16. Hay que anadir overhead de contexto y KV cache.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en GPUs consumer con 8-16 GB de VRAM para cuantizaciones Q4-Q8.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM para cuantizaciones Q4_K_M y superiores; Q2_K y Q3 podrian caber en 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (segun los tags del Hub); el modelo base en Safetensors es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parametros y licencia frente a alternativas genericas de ~7B en formato GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Experiment26Neuralsirkrishna_Experiment27Pastiche | ~7,24B | no disponible | Apache 2.0 | Si (12 cuantizaciones) |
| Mistral-7B-Instruct (referencia) | ~7,24B | no disponible en esta ficha | Apache 2.0 | Si |
| Llama-3-8B (referencia) | ~8B | no disponible en esta ficha | Llama 3 Community License | Si |

Nota: los datos de los modelos de referencia no provienen de la informacion proporcionada y se incluyen solo como contexto de categoria; no se comparan rendimientos porque no hay benchmarks disponibles.

## Limitaciones y advertencias

- Modelo experimental (merge) sin documentacion tecnica: no hay datos de entrenamiento, contexto ni evaluacion, lo que dificulta predecir su comportamiento en produccion.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los modelos fusionados en el merge.
- Caveat de cuantizacion: las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality".
- No hay cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicacion, segun la model card.
- El repositorio ocupa 63,9 GB, lo que puede complicar la descarga completa; conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Experiment26Neuralsirkrishna_Experiment27Pastiche-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment26Neuralsirkrishna_Experiment27Pastiche
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Experiment26Neuralsirkrishna_Experiment27Pastiche-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
