# mradermacher/Gemma-3-Glitter-27B-GGUF

## Resumen

Gemma-3-Glitter-27B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Gemma-3-Glitter-27B, un merge generado con mergekit a partir de la familia Gemma 3 de Google y publicado por el usuario allura-org. La cuantizacion la realiza mradermacher, un autor habitual en el ecosistema de cuantizacion GGUF para llama.cpp, con el objetivo de hacer viable la inferencia local de un modelo de 27.009.002.240 parametros en hardware de consumo.

El modelo base es un transformer denso de 27.000 millones de parametros con capacidad multimodal, segun se deduce de la presencia de ficheros mmproj (proyector multimodal) en el repositorio. La ficha se centra en la version cuantizada, que incluye 12 variantes de cuantizacion estatica (desde Q2_K hasta Q8_0) y dos variantes del proyector multimodal, con tamanos que van de 10,6 GB a 28,8 GB.

Su relevancia radica en que permite ejecutar un modelo de 27B con capacidades multimodales en GPUs de consumo de 24 GB (RTX 3090, RTX 4090) mediante cuantizaciones Q4, algo imposible con los pesos en precision completa (aproximadamente 54 GB en fp16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3, merge via mergekit) |
| Parametros totales | 27.009.002.240 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; proyector multimodal mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base allura-org/Gemma-3-Glitter-27B es un merge de modelos de la familia Gemma 3 realizado con mergekit. No se dispone de informacion sobre la receta de merge concreta (metodo, modelos fusionados, pesos) ni sobre el entrenamiento adicional, los datos utilizados o si hubo fases de RLHF o DPO. La arquitectura subyacente es un transformer denso de 27.000 millones de parametros, con soporte multimodal confirmado por la existencia de ficheros mmproj en el repositorio GGUF.

La cuantizacion GGUF realizada por mradermacher utiliza el formato de cuantizacion v2 (indicado en la model card como quantize_version: 2) con tensores de salida cuantizados. Se ofrecen cuantizaciones estaticas en este repositorio y cuantizaciones ponderadas con imatrix en el repositorio hermano Gemma-3-Glitter-27B-i1-GGUF, que segun el autor suelen ofrecer mejor calidad a igual tamano. El repositorio ocupa 188,1 GB en total, lo que incluye todas las variantes de cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles (tag conversational en el Hub).
- Capacidad multimodal: el repositorio incluye ficheros mmproj (proyector multimodal) en Q8_0 y f16, lo que indica soporte de entrada de imagenes.
- Razonamiento y generacion de codigo: capacidades heredadas de la familia Gemma 3, aunque no se documentan detalles especificos del merge.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: con cuantizaciones Q4_K_M (16,6 GB) o Q4_K_S (15,8 GB) el modelo cabe en una RTX 4090 o RTX 3090 de 24 GB, permitiendo ejecutar un modelo de 27B en local sin depender de la nube.
- Analisis de imagenes en local: los ficheros mmproj permiten usar el modelo con entrada multimodal en llama.cpp, por ejemplo para descripcion de imagenes o extraccion de informacion de capturas y documentos escaneados en entornos con requisitos de privacidad.
- Prototipado de asistentes conversacionales en ingles: el tag conversational y el formato GGUF permiten desplegar rapidamente un chatbot via llama.cpp u Ollama para pruebas de concepto.
- Evaluacion de merges comunitarios: investigadores que quieran comparar el comportamiento de un merge de Gemma 3 frente al modelo original pueden usar estas cuantizaciones para pruebas rapidas sin descargar los pesos completos.
- Despliegue en servidores con VRAM limitada: la variante Q8_0 (28,8 GB) o Q6_K (22,3 GB) permite servir el modelo en GPUs profesionales como A6000 (48 GB) o A100 40GB con margen para el contexto.
- Experimentacion con cuantizacion y calidad: la disponibilidad de 12 niveles de cuantizacion permite medir el impacto de la cuantizacion en la perplejidad y la calidad de salida para un modelo de 27B concreto.
- Integracion en pipelines de generacion de texto offline: mediante llama.cpp server se puede exponer una API compatible con OpenAI (el tag endpoints_compatible sugiere compatibilidad con endpoints) para tareas de generacion en lote sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contexto): Q2_K 10,6 GB; Q3_K_S 12,3 GB; Q3_K_M 13,5 GB; Q3_K_L 14,6 GB; IQ4_XS 15,0 GB; Q4_K_S 15,8 GB; Q4_K_M 16,6 GB; Q5_K_S 18,9 GB; Q5_K_M 19,4 GB; Q6_K 22,3 GB; Q8_0 28,8 GB. Anadir entre 1 y 4 GB adicionales para el contexto KV cache segun la longitud de contexto.
- Proyector multimodal: 0,7 GB (mmproj-Q8_0) o 1,0 GB (mmproj-f16) adicionales si se usa entrada de imagenes.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para cuantizaciones Q4 y Q5; A6000 (48 GB) o A100 40GB para Q6_K y Q8_0; GPUs de 16 GB (RTX 4080, 4060 Ti 16GB) solo admiten Q3 o IQ4_XS con contexto corto.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con Q4_K_M y Q5_K_M; en GPUs de 16 GB con cuantizaciones Q3.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), llama-cpp-python, y servidores compatibles con GGUF. No se menciona soporte directo en vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-3-Glitter-27B-GGUF (este) | 27,0B | no disponible | si (mmproj) | no disponible | GGUF |
| Gemma 3 27B (original de Google) | 27B | no disponible en esta ficha | si | Gemma Terms of Use (segun el modelo original; no confirmado aqui) | safetensors, GGUF |
| Gemma-3-Glitter-27B-i1-GGUF (mismo autor) | 27,0B | no disponible | si | no disponible | GGUF con imatrix |

La comparativa con otros merges de 27B o modelos densos de tamano similar (por ejemplo, Qwen2.5-32B o Mistral Small 24B) no se puede completar con datos verificados en la informacion proporcionada; se indica como no disponible.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Licencia no disponible: al no constar la licencia del modelo base ni de la cuantizacion, no se puede confirmar el uso comercial; es imprescindible verificar la licencia de allura-org/Gemma-3-Glitter-27B y de Gemma 3 antes de usarlo en produccion.
- Modelo merge: al tratarse de una fusion via mergekit sin documentacion de la receta, el comportamiento puede degradarse respecto al modelo original en tareas especificas; no hay benchmarks publicados que lo avalen.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin consultar la model card del modelo base.
- Cuantizaciones de baja precision (Q2_K, Q3_K): el propio autor advierte de menor calidad en Q3_K_M; para produccion se recomienda Q4_K_M o superior.
- El repositorio ocupa 188,1 GB, por lo que descargar todas las variantes requiere espacio considerable; conviene descargar solo el fichero necesario.
- Sin datos de benchmarks ni de latencia: no se puede estimar el rendimiento en produccion a partir de la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-3-Glitter-27B-GGUF
- Modelo base: https://huggingface.co/allura-org/Gemma-3-Glitter-27B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Gemma-3-Glitter-27B-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Gemma-3-Glitter-27B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
