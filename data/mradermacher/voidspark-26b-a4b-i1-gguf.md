# mradermacher/Voidspark-26B-A4B-i1-GGUF

## Resumen

Voidspark-26B-A4B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir de armstrong64/Voidspark-26B-A4B, un modelo de 25.971.339.550 parametros obtenido mediante tecnicas de fusion (mergekit) sobre arquitectura etiquetada como gemma4. La nomenclatura A4B sugiere un diseno de tipo mixture-of-experts con aproximadamente 4.000 millones de parametros activos, aunque esta informacion no se detalla en la model card disponible.

El modelo base esta orientado a escritura creativa y conversacion en ingles, e incluye la etiqueta untied-head, que indica que la cabeza de salida no comparte pesos con la matriz de embeddings. La model card senala tambien que se trata de un modelo de vision, con archivos mmproj (si existen) alojados en el repositorio de cuantizaciones estaticas.

Esta publicacion es relevante para desarrolladores que necesitan ejecutar un modelo de ~26B parametros en hardware consumer o en servidores con VRAM limitada: las cuantizaciones i1 con imatrix permiten estimar el peso de un archivo de 10,8 GB (IQ2_M) hasta 23,3 GB (Q6_K), frente a los ~52 GB que ocuparia en FP16. El repositorio se creo el 25 de diciembre de 2026 y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta gemma4; presumiblemente transformer con fusion mergekit y posible MoE segun el sufijo A4B) |
| Parametros totales | 25.971.339.550 (segun metadatos del Hub) |
| Parametros activos | No disponible (sufijo A4B sugiere ~4B, no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_M, i1-Q3_K_M, i1-IQ4_XS, i1-Q4_K_S, i1-Q4_K_M, i1-Q6_K (mas archivo imatrix y quants estaticos en repositorio hermano) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (con archivo imatrix para cuantizacion propia) |

## Arquitectura y entrenamiento

La informacion disponible es muy limitada. Los metadatos indican que el modelo procede de un merge con mergekit (etiquetas mergekit y merge) aplicado sobre un modelo base etiquetado como gemma4, que a su vez proviene de armstrong64/Voidspark-26B-A4B. La etiqueta untied-head indica que la cabeza de salida (lm_head) no comparte pesos con los embeddings, lo que aumenta el recuento de parametros frente a modelos con pesos atados.

El sufijo A4B y el tamano total de ~26B sugieren una arquitectura de expertos mezclados con aproximadamente 4B parametros activos por token, aunque no se ha publicado el numero de expertos, la top-k de enrutamiento ni la dimension oculta. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el metodo de alineacion (RLHF, DPO, SFT) ni tecnicas de decodificacion especulativa. La model card marca el modelo como compatible con vision, pero no detalla el codificador visual ni la resolucion de imagen soportada.

## Capacidades

- Generacion de texto en ingles orientada a escritura creativa (etiqueta creative-writing).
- Uso conversacional (etiqueta conversational).
- Capacidad multimodal: la model card indica que es un modelo de vision; los archivos mmproj, si existen, estan en el repositorio de cuantizaciones estaticas de mradermacher.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento ni decodificacion especulativa.
- Capacidades multilingues: solo ingles aparece declarado; no consta soporte de castellano ni de otros idiomas.

## Casos de uso

- Generacion de ficcion y narrativa: el modelo esta etiquetado como creative-writing, por lo que puede usarse para redactar relatos, dialogos y continuaciones coherentes en ingles; conviene verificar calidad en la cuantizacion elegida.
- Chat conversacional de proposito general en ingles: la etiqueta conversational permite desplegarlo como asistente de texto en aplicaciones de escritorio o servidores privados.
- Prototipos de investigacion sobre fusiones de modelos: al publicarse como GGUF con archivos imatrix, sirve para evaluar el comportamiento de una fusion mergekit sin necesidad de GPUs de gran VRAM.
- Despliegue local en GPU consumer: con la cuantizacion i1-Q4_K_S (16,0 GB) o i1-Q4_K_M (17,3 GB) cabe en tarjetas de 24 GB, util para entornos de desarrollo con una unica RTX 4090.
- Inferencia en CPU o entornos sin GPU: las cuantizaciones de 10,8-13,7 GB (IQ2_M a Q3_K_M) permiten ejecucion en equipos con 16 GB de RAM, a costa de perdida de calidad en las de menor bit.
- Aplicaciones de vision y texto combinados: si se descargan los archivos mmproj del repositorio estatico, el modelo podria procesar imagenes sin salir de un stack local con llama.cpp.
- Evaluacion comparativa de calidad de cuantizacion: el archivo imatrix y las cuantizaciones i1 permiten medir en un mismo modelo la perdida de perplejidad entre IQ2_M y Q6_K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia segun cuantizacion (tamanos de archivo): IQ2_M 10,8 GB; Q2_K 10,9 GB; Q2_K_S 11,0 GB; IQ3_XXS 11,7 GB; IQ3_M 12,8 GB; Q3_K_M 13,7 GB; IQ4_XS 14,4 GB; Q4_K_S 16,0 GB; Q4_K_M 17,3 GB; Q6_K 23,3 GB.
- Margen adicional: hay que sumar overhead de contexto KV, buffers y tensores de computacion; para Q4_K_M es razonable reservar 18-20 GB en total.
- GPU con 24 GB (RTX 3090, RTX 4090): puede ejecutar hasta Q4_K_M e IQ4_XS con contexto moderado.
- GPU con 16 GB (RTX 4060 Ti 16 GB, RTX 4080): cabe IQ4_XS o Q4_K_S con contexto reducido; Q3_K_M o IQ3_M si se necesita mas contexto.
- GPU con 12-16 GB o sistema con 16 GB de RAM para CPU: cuantizaciones IQ3_M, Q3_K_M o inferiores.
- GPU A100 80 GB o H100: permite cargar el modelo en cuantizaciones superiores o incluso pesos casi completos, ademas de servir multiples peticiones con vLLM.
- Despliegue: llama.cpp o cualquier runtime compatible con GGUF (llama-cpp-python, LM Studio, KoboldCpp). El repositorio se anuncia como endpoints_compatible, pero no se documenta soporte en vLLM ademas del formato GGUF.
- Latencia y throughput: no disponibles; dependen de la cuantizacion y de si se ejecuta en CPU o GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Voidspark-26B-A4B-i1-GGUF (este) | 25,97B totales | no disponible | no disponible | GGUF | Fusion mergekit, cuantizaciones i1 con imatrix, enfoque en escritura creativa |
| mradermacher/Voidspark-26B-A4B-GGUF | 25,97B totales | no disponible | no disponible | GGUF (cuantizaciones estaticas) | Mismo modelo base; cuantizaciones estaticas y archivos mmproj si existen |
| armstrong64/Voidspark-26B-A4B | 25,97B totales | no disponible | no disponible | safetensors (presumible) | Modelo base sin cuantizar del que derivan ambas publicaciones |

No se dispone de datos de calidad comparativa con otros modelos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; no hay evidencia de comportamiento correcto en castellano.
- No se ha publicado la licencia del modelo base ni de las cuantizaciones; antes de cualquier uso comercial o redistribucion es imprescindible consultar la model card de armstrong64/Voidspark-26B-A4B.
- Modelo nuevo con 0 descargas y 0 likes en el momento de la consulta: no existe validacion comunitaria ni reportes de calidad.
- La etiqueta untied-head aumenta el tamano de parametros; no se confirma si la ventaja de calidad compensa el coste de VRAM.
- Las cuantizaciones IQ2_M, Q2_K, Q2_K_S e IQ3_XXS tienen calidad reducida; la propia model card recomienda IQ3_XXS frente a Q2_K y desaconseja Q2_K_S calificandola como de calidad muy baja.
- El sufijo A4B sugiere MoE, pero al no publicarse detalles de enrutamiento no se puede garantizar comportamiento uniforme ni descartar inestabilidad en expertos poco entrenados.
- Modelo derivado de una fusion: las fusiones pueden heredar sesgos o degradaciones de sus componentes y producir alucinaciones; no hay evaluaciones que lo cuantifiquen.
- El uso de archivos mmproj implica descargar componentes adicionales del repositorio estatico; si no existen, la capacidad de vision no estara operativa.
- El repositorio ocupa 196,3 GB: conviene descargar solo la cuantizacion necesaria, no el snapshot completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Voidspark-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/armstrong64/Voidspark-26B-A4B
- Cuantizaciones estaticas (incluye mmproj si existen): https://huggingface.co/mradermacher/Voidspark-26B-A4B-GGUF
- Listado/listado de descargas del modelo: https://hf.tst.eu/model#Voidspark-26B-A4B-i1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Organizacion del cuantizador: https://www.nethype.de/
