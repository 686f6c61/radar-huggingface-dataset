# huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-abliterated-GGUF es una variante "abliterated" (con los mecanismos de rechazo suprimidos) del modelo huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged, publicada por el usuario huihui-ai en formato GGUF para su uso con llama.cpp. El modelo base pertenece a la familia Qwen4 con arquitectura MoE (Mixture of Experts) de 35.000 millones de parametros totales y 3.000 millones de parametros activos, segun se desprende del sufijo A3B del identificador. La variante ZhStyle y MLFix sugiere un ajuste orientado al estilo en chino y a la correccion de capas/idioma, aunque la model card no detalla estos procesos.

El pipeline declarado es image-text-to-text, lo que indica que el modelo base tiene capacidad multimodal (entrada de imagen y texto), aunque no se especifican los detalles del encoder visual ni de los datos de entrenamiento multimodal. La relevancia de esta ficha radica en que combina tres elementos poco frecuentes: un modelo MoE de gran tamano con pocos parametros activos (eficiente en inferencia), una modificacion de abliteration que elimina los rechazos del modelo, y una distribucion en GGUF cuantizado que permite ejecutarlo en hardware de consumo.

La licencia declarada es Apache 2.0, lo que permite uso comercial, pero el autor advierte explicitamente de que el modelo no es apto para produccion ni para audiencias generales debido a la ausencia de filtrado de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), segun el sufijo A3B del identificador; detalles no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de llama-cli con -c 262144) |
| Tipos de cuantizacion | GGUF; en el ejemplo se usa Q4_K_M (dos ficheros shard) |
| Idiomas soportados | no disponible (el sufijo ZhStyle sugiere enfasis en chino, sin confirmar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 35B parametros totales y 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de 35B. El identificador incluye los sufijos ZhStyle y MLFix, que sugieren un ajuste fino orientado al estilo en chino y a la correccion de capas o idioma, pero la model card no documenta el dataset, el numero de tokens de entrenamiento, ni si hubo RLHF o DPO. Tampoco se detalla la innovacion tecnica concreta del ajuste.

La variante abliterated se ha generado mediante abliteration, una tecnica que identifica y suprime las direcciones de activacion asociadas a los rechazos del modelo sin reentrenar los pesos. El autor describe el proceso como una implementacion "cruda y de prueba de concepto" basada en el repositorio remove-refusals-with-transformers, que no utiliza TransformerLens. El resultado es un modelo con la seguridad filtrada reducida, pero sin garantias de que el comportamiento sea estable en todos los dominios.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Capacidad multimodal de entrada (image-text-to-text): el pipeline declarado acepta imagenes y texto, aunque no se detallan las tareas visuales concretas.
- Generacion de codigo y matematicas: no documentado en la model card, pero esperable en la familia Qwen; no disponible como dato confirmado.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el sufijo ZhStyle sugiere enfasis en chino.
- Modo de pensamiento (thinking) y etiquetas think: no disponible.
- Contexto largo de hasta 262.144 tokens, segun el ejemplo de uso con llama-cli.
- Ausencia de rechazos (uncensored) por abliteration: el modelo no aplica filtrado de seguridad estandar.

## Casos de uso

- Investigacion sobre seguridad de LLM: el modelo permite estudiar como la abliteration afecta a la distribucion de rechazos y a la calidad de las respuestas, comparando con el modelo base sin modificar en entornos controlados.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion de contenido frente a un modelo que genera respuestas sin rechazo, midiendo la tasa de deteccion de contenido sensible.
- Generacion de texto en chino con estilo especifico: el sufijo ZhStyle indica un ajuste orientado al estilo en chino; puede usarse para redaccion creativa o estilizada en ese idioma, siempre con revision humana.
- Procesamiento de imagenes y texto en local: al ser GGUF y tener 3B parametros activos, puede ejecutarse en una estacion de trabajo con GPU de consumo para tareas de descripcion de imagenes o respuesta a preguntas visuales, con contexto largo de hasta 262.144 tokens.
- Experimentacion con contexto largo: el ejemplo de llama-cli con -c 262144 permite probar tareas de resumen o recuperacion sobre documentos extensos en un entorno de investigacion.
- Prototipado de asistentes sin restricciones en entornos aislados: para pruebas internas de pipelines de generacion donde se requiere que el modelo no rechace solicitudes, con monitorizacion manual obligatoria.
- Benchmarking de cuantizacion GGUF: comparar la calidad de Q4_K_M frente a otras cuantizaciones del mismo modelo en tareas de generacion y vision, para decidir el equilibrio entre memoria y fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 35B parametros totales en Q4_K_M (aproximadamente 4-5 bits por peso), se estiman entre 20 y 24 GB de VRAM para los pesos, mas la memoria del contexto KV; con 262.144 tokens de contexto la memoria KV puede ser muy elevada y requerira offloading o reduccion del contexto.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para cuantizaciones Q4_K_M con contexto moderado; para contexto completo de 262.144 tokens se recomienda hardware de 80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB con Q4_K_M y contexto reducido; en GPUs de 16 GB probablemente requiera cuantizaciones mas agresivas (Q3/Q2) o offloading a CPU.
- Opciones de despliegue: llama.cpp (documentado en la model card con llama-cli), y por extension cualquier runtime compatible con GGUF como Ollama o servidores basados en llama.cpp; vLLM y TGI no estan documentados para este formato.
- Latencia y throughput estimados: no disponibles; al ser MoE con 3B parametros activos, el throughput por token es inferior al de un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-abliterated-GGUF | 35B totales / 3B activos (MoE) | 262.144 tokens | Apache 2.0 | GGUF | Abliterated, multimodal, sin benchmarks publicados |
| huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged (base) | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | transformers/safetensors | Version sin abliteration, con filtrado de seguridad |
| Qwen4-35B-A3B (familia original) | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 (segun la familia Qwen) | safetensors | Modelo original del que derivan las variantes huihui-ai |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de un modelo ajustado al estilo en chino, puede presentar sesgos culturales y linguisticos hacia ese idioma.
- Riesgo de alucinacion: no cuantificado; como cualquier LLM de 35B, puede generar contenido falso, y la ausencia de filtrado aumenta el riesgo de respuestas inapropiadas.
- Limitaciones de contexto o idioma: el contexto maximo documentado es de 262.144 tokens, pero su uso completo exige hardware de gran memoria; los idiomas soportados no estan confirmados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor recomienda explicitamente no usar el modelo en produccion ni en aplicaciones comerciales publicas.
- Caveats para produccion: el autor advierte de riesgo de salidas sensibles o controvertidas, no apto para audiencias generales ni menores, sin garantias de seguridad por defecto, y recomienda uso en investigacion o entornos controlados con monitorizacion y revision manual.
- La abliteration es una implementacion "cruda y de prueba de concepto", por lo que la eliminacion de rechazos puede degradar la coherencia o la calidad en algunas tareas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged
- Repositorio de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ko-fi del autor: https://ko-fi.com/huihuiai
