# lactroiii/mradermacher-Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, realizada por mradermacher y redistribuida en el repositorio del usuario lactroiii. El modelo base es una variante "abliterated" y sin censura de Muse-Glimmer 1.5, un modelo de 30.000 millones de parametros (27.854.794.240 parametros reales segun los metadatos del Hub) orientado a generacion de texto conversacional en ingles. La cuantizacion GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama u otros motores compatibles con este formato.

La relevancia de esta ficha radica en que agrupa en un unico repositorio las cuantizaciones estaticas del modelo (desde Q2_K hasta Q8_0, mas suplementos multimodales mmproj en Q8_0 y f16), lo que facilita el despliegue local de un modelo de 30B en equipos con VRAM limitada. El repositorio tiene un tamano de 29,6 GB y se distribuye bajo licencia Apache 2.0. No obstante, la informacion disponible sobre el modelo base es escasa: no se documentan datos de entrenamiento, arquitectura detallada ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, inferido del uso de transformers y GGUF; no confirmado en la informacion) |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub; el nombre comercial indica 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. Los tags del repositorio indican que el modelo deriva de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que a su vez es una variante "abliterated" (sin censura) de Muse-Glimmer 1.5, asociada en los tags a "meta". El termino "abliterated" hace referencia a una tecnica de modificacion de pesos que elimina o reduce los mecanismos de rechazo del modelo original, lo que explica la etiqueta "uncensored".

No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La informacion disponible se limita a la existencia de cuantizaciones estaticas generadas con un proceso de cuantizacion version 2 (segun los comentarios del README: quantize_version 2, output_tensor_quantised 1, convert_type hf) y a la disponibilidad de cuantizaciones ponderadas/imatrix en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles (tag "conversational").
- Capacidades multimodales: el repositorio incluye suplementos mmproj (Q8_0 y f16), lo que indica soporte de entrada visual en el modelo base, aunque no se detallan las capacidades concretas.
- Modelo sin censura ("uncensored", "abliterated"): reduce los rechazos ante solicitudes que el modelo original filtraria.
- Compatibilidad con vLLM (tag "vLLM") y con endpoints compatibles (tag "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento (thinking) ni capacidades de audio.
- Capacidades multilingues: limitadas al ingles segun el campo language.

## Casos de uso

- Generacion de texto creativo sin restricciones de contenido: el modelo, al estar abliterated, permite explorar generacion de ficcion, guiones o dialogos sin los filtros habituales del modelo original; util para autores que necesitan borradores sin rechazos.
- Despliegue local en equipos de consumo: las cuantizaciones Q4_K_S (16,2 GB) y Q4_K_M (17,0 GB) permiten ejecutar un modelo de 30B en GPUs de 24 GB (por ejemplo, RTX 4090) mediante llama.cpp u Ollama, con calidad aceptable para tareas conversacionales.
- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio para analizar el efecto de la tecnica de abliteration sobre el comportamiento del modelo y sus sesgos residuales.
- Prototipado rapido de asistentes conversacionales en ingles: con cuantizaciones Q8_0 (29,7 GB) o Q6_K (23,0 GB) se obtiene calidad cercana al modelo original para pruebas de concepto en entornos con GPU de 32-48 GB.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un rango completo de cuantizaciones (de Q2_K a Q8_0) que permite medir el impacto de la cuantizacion en la perplejidad y la calidad de salida, con graficas de referencia incluidas en el README.
- Procesamiento multimodal experimental: los suplementos mmproj permiten probar entrada de imagenes en motores compatibles con GGUF multimodal, aunque la documentacion no detalla el alcance de dicha capacidad.
- Integracion en pipelines con vLLM: el tag "vLLM" sugiere compatibilidad con este motor de inferencia para despliegues con mayor throughput, siempre que se use el formato adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del archivo GGUF, sin contar overhead de contexto):
  - Q2_K: 10,8 GB
  - Q3_K_S: 12,6 GB; Q3_K_M: 13,8 GB; Q3_K_L: 14,8 GB
  - IQ4_XS: 15,4 GB
  - Q4_K_S: 16,2 GB; Q4_K_M: 17,0 GB
  - Q5_K_S: 19,4 GB; Q5_K_M: 19,9 GB
  - Q6_K: 23,0 GB
  - Q8_0: 29,7 GB
  - Suplementos multimodales: mmproj-Q8_0 (2,2 GB), mmproj-f16 (3,9 GB)
- GPU recomendadas: no disponibles en la informacion. Por tamano, Q4_K_M (17,0 GB) cabe en GPUs de 24 GB como RTX 4090 o A10G; Q8_0 (29,7 GB) requiere GPUs de 32 GB o superiores (A100 40GB, H100, RTX 6000 Ada).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con Q3_K_M o menores, con riesgo de perdida de calidad.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y motores compatibles con GGUF; el tag "vLLM" sugiere compatibilidad con vLLM, aunque no se detalla el procedimiento.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica comparacion posible se limita a aspectos formales:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (este) | 27,85B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas de mradermacher |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | no disponible | no disponible | no disponible | transformers/safetensors | Modelo base del que deriva |
| mradermacher/Muse-Glimmer-1.5-30B-Uncensored-i1-GGUF | no disponible | no disponible | no disponible | GGUF (imatrix) | Cuantizaciones ponderadas/imatrix del mismo base |

No se identifican en la informacion modelos comparables de la misma categoria con datos suficientes para una comparativa tecnica.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero la tecnica de abliteration puede alterar el comportamiento del modelo de formas no evaluadas; se recomienda auditar las salidas antes de uso en produccion.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks publicados, no hay evidencia de su fiabilidad en tareas factuales.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, no disponible en la informacion, y las implicaciones de la modificacion abliterated.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-22), lo que sugiere que no ha sido validado por la comunidad; la ausencia de benchmarks y de documentacion tecnica del modelo base incrementa el riesgo de uso en entornos productivos.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el propio README marca Q3_K_M como "lower quality" y recomienda Q4_K_S y Q4_K_M como "fast, recommended".
- El tag "meta" en el repositorio no esta respaldado por documentacion que confirme la procedencia del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lactroiii/mradermacher-Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
