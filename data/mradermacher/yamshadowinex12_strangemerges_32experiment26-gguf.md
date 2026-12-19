# mradermacher/YamshadowInex12_Strangemerges_32Experiment26-GGUF

## Resumen

YamshadowInex12_Strangemerges_32Experiment26-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base MaziyarPanahi/YamshadowInex12_Strangemerges_32Experiment26, un modelo de lenguaje de aproximadamente 7.240 millones de parametros (7.241.732.096 segun los metadatos del Hub) entrenado exclusivamente en ingles y con licencia Apache 2.0. El modelo original es un merge, es decir, una fusion de pesos de otros modelos, y esta orientado a generacion de texto mediante la libreria transformers.

El repositorio lo mantiene mradermacher, un autor conocido en el ecosistema por publicar cuantizaciones GGUF de terceros para su uso con llama.cpp, Ollama y otros motores de inferencia local. La utilidad principal de esta ficha es ofrecer versiones comprimidas del modelo que van desde 2,8 GB (Q2_K) hasta 14,6 GB (f16), lo que permite ejecutarlo en hardware de consumo con distintos compromisos de calidad.

Es relevante porque demuestra el flujo habitual de la comunidad open source: un modelo base publicado por un tercero, cuantizado por otro autor para reducir la barrera de entrada en GPU domesticas. No obstante, la informacion publica disponible sobre arquitectura, entrenamiento, contexto y rendimiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante; el modelo base es un merge) |
| Parametros totales | 7.241.732.096 (~7,24 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base usa Safetensors |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna mas alla de que se trata de un modelo de transformers para generacion de texto. El nombre del modelo base (YamshadowInex12_Strangemerges_32Experiment26) y la etiqueta "merge" indican que se ha construido fusionando pesos de otros modelos, una tecnica habitual para combinar capacidades sin reentrenar desde cero. No se especifica el metodo de fusion (SLERP, TIES, DARE, etc.), ni los modelos de origen, ni el numero de tokens de entrenamiento, ni si hubo fases de ajuste como RLHF o DPO.

El repositorio cuantizado incluye 12 variantes GGUF generadas por mradermacher mediante conversion estatica. La model card indica que no se han publicado cuantizaciones con imatrix (weighted quants) en el momento de la redaccion, aunque el autor ofrece solicitarlas mediante discusion comunitaria. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles.
- Modelo base de tipo merge, sin ajuste instructivo documentado; no se especifica soporte de chat, plantillas de prompt ni modo de razonamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.
- No se documentan capacidades de vision, audio ni thinking mode.

## Casos de uso

- Experimentacion con merges de modelos: investigadores que quieran evaluar el efecto de la fusion de pesos pueden descargar la cuantizacion Q4_K_M (4,5 GB) y comparar su comportamiento con los modelos originales en tareas de generacion de texto en ingles.
- Inferencia local en equipos modestos: la variante Q2_K (2,8 GB) o Q3_K_S (3,3 GB) permite ejecutar un modelo de 7B en GPU de consumo con 4-6 GB de VRAM mediante llama.cpp u Ollama, util para pruebas de concepto.
- Generacion de texto creativo en ingles: el modelo puede emplearse en pipelines de escritura asistida o generacion de borradores, siempre que se valide la calidad de salida porque no hay benchmarks publicados.
- Fine-tuning posterior: al estar bajo licencia Apache 2.0 y en formato Safetensors en el modelo base, puede servir como punto de partida para ajustes especificos en ingles, aunque la falta de documentacion sobre el entrenamiento original introduce incertidumbre.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion, lo que permite medir el impacto de la compresion en perplejidad y calidad de salida sobre una misma arquitectura.
- Despliegue con text-generation-inference: el modelo base incluye la etiqueta text-generation-inference y endpoints_compatible, por lo que puede servirse mediante TGI en entornos con GPU, aunque el formato GGUF esta mas orientado a llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~2,8 GB; Q3_K_S ~3,3 GB; Q4_K_S ~4,2 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB. A estas cifras hay que sumar el espacio para la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: para Q4_K_M, una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB es suficiente; para Q8_0 se recomienda una RTX 4070/4080 o superior; para f16 se necesita una GPU de 16-24 GB como RTX 4090, A10, L4 o A100.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q8_0 en tarjetas de 8-12 GB, y f16 en tarjetas de 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en Safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| YamshadowInex12_Strangemerges_32Experiment26-GGUF | ~7,24B | no disponible | Apache 2.0 | GGUF | Merge cuantizado por mradermacher; 63 descargas |
| Modelo base MaziyarPanahi/YamshadowInex12_Strangemerges_32Experiment26 | ~7,24B | no disponible | Apache 2.0 | Safetensors | Origen del merge |
| Mistral 7B (referencia de la categoria) | ~7,24B | 32K (en su version original) | Apache 2.0 | Safetensors, GGUF | Modelo ampliamente documentado con benchmarks publicos |
| Llama 3.1 8B (referencia de la categoria) | ~8B | 128K | Llama 3.1 Community License | Safetensors, GGUF | Mayor contexto y documentacion; licencia con restricciones |

La comparativa se ofrece como referencia de categoria; no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia objetiva de calidad, razonamiento o codigo.
- Modelo solo en ingles: no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Es un merge sin documentacion del proceso: se desconoce que modelos se fusionaron, con que metodo y con que datos, lo que dificulta evaluar sesgos heredados.
- No hay documentacion de ajuste instructivo ni de plantilla de chat: el uso en modo conversacional requerira validacion previa.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo.
- Riesgo de alucinacion no cuantificado: al no haber evaluaciones, debe asumirse el riesgo tipico de modelos de 7B sin ajuste documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que los modelos fusionados en el merge no impongan restricciones adicionales (no documentadas).
- Repositorio con muy poca traccion (63 descargas, 0 likes): no hay comunidad que haya validado su funcionamiento en produccion.
- No hay cuantizaciones imatrix disponibles, lo que puede reducir la calidad frente a cuantizaciones ponderadas equivalentes en tamano.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/YamshadowInex12_Strangemerges_32Experiment26-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/YamshadowInex12_Strangemerges_32Experiment26
- Pagina de descargas del autor: https://hf.tst.eu/model#YamshadowInex12_Strangemerges_32Experiment26-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
