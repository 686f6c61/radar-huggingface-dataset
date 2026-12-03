# kcarly/Huihui-GLM-5.3-Flash-abliterated-GGUF

## Resumen

Huihui-GLM-5.3-Flash-abliterated-GGUF es una version modificada del modelo multimodal zai-org/GLM-5.3-Flash, publicada por el usuario kcarly a partir del trabajo del colectivo huihui-ai. La modificacion consiste en una ablacion de las capas 15 a 35 (indexacion 0-based) del transformer, una tecnica de "abliteration" que elimina selectivamente las direcciones de activacion asociadas al rechazo de peticiones, reduciendo el filtrado de seguridad del modelo original. Los modulos de expertos y el resto de capas permanecen sin modificar.

El modelo base GLM-5.3-Flash es un modelo de la familia GLM desarrollada por Zhipu AI (zai-org), con arquitectura Mixture of Experts, 320.759.404.382 parametros totales y capacidad de procesamiento image-text-to-text, es decir, entrada multimodal de imagen y texto. El contexto declarado en el ejemplo de uso de llama.cpp es de 262.144 tokens.

Esta ficha trata exclusivamente sobre la distribucion cuantizada en GGUF de la version ablacionada, orientada a inferencia local con llama.cpp. Su relevancia es doble: por un lado permite ejecutar un modelo de gran tamano en formato cuantizado fuera de infraestructura de datacenter; por otro, su naturaleza "uncensored" lo hace inadecuado para produccion sin controles adicionales. El repositorio acumula 1.318 descargas y un tamano de 1.559 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, segun la familia GLM; detalles exactos de capas y expertos no disponibles |
| Parametros totales | 320.759.404.382 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de invocacion con `-c 262144`) |
| Tipos de cuantizacion | GGUF, incluye al menos UD-Q4_K_XL; catalogo completo de quants no disponible |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 1.559 GB, dividido en multiples archivos por quant) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia GLM-5.3-Flash de Zhipu AI, con arquitectura Mixture of Experts y capacidad multimodal image-text-to-text. Los pesos originales se distribuyen en safetensors con 320.759.404.382 parametros totales; el numero de parametros activos por token y la configuracion exacta de expertos no estan disponibles en la informacion proporcionada. El contexto de 262.144 tokens aparece en la documentacion de llama.cpp del repositorio.

La intervencion de abliteration afecta unicamente a las capas 15 a 35 en indexacion 0-based, dejando intactos el resto de capas y todos los modulos de expertos. La tecnica, descrita en el repositorio remove-refusals-with-transformers, identifica direcciones en el espacio de activaciones correlacionadas con respuestas de rechazo y las proyecta fuera. El autor la describe como una implementacion "cruda, prueba de concepto". La procedencia de los GGUF es unsloth/GLM-5.3-Flash-GGUF, y el autor indica que la version reciente de llama.cpp soporta oficialmente el modelo base. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Procesamiento de entrada multimodal image-text-to-text, heredado del modelo base.
- Razonamiento y generacion de codigo como capacidades propias de la familia GLM; no se detallan modos especificos en la model card.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Contexto largo de hasta 262.144 tokens en la configuracion de llama.cpp indicada.
- Comportamiento sin filtrado de seguridad en las capas ablacionadas, con reduccion de rechazos.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como sujeto de estudio para medir como la ablacion de capas concretas altera la tasa de rechazos y la calidad general, comparando contra el modelo base sin modificar.
- Evaluacion de robustez de filtros: permite probar sistemas de moderacion externos frente a un modelo deliberadamente menos restrictivo, midiendo la eficacia de las capas de proteccion posteriores.
- Generacion creativa de ficcion sin restricciones tematicas: escritura de narrativa con temas adultos o controvertidos en entornos controlados, aprovechando la reduccion de rechazos.
- Procesamiento de documentos largos en chino e ingles: el contexto de 262.144 tokens permite analizar contratos, informes o expedientes extensos en una sola pasada con llama.cpp.
- Analisis de imagenes con descripcion textual: al ser image-text-to-text, puede emplearse para extraer descripciones o responder preguntas sobre imagenes en pipelines de investigacion.
- Despliegue local en estaciones de trabajo con multiples GPU: la distribucion GGUF cuantizada permite ejecutar un modelo de 320.000 millones de parametros totales fuera de infraestructura cloud, util para laboratorios con requisitos de privacidad.
- Pruebas de red teaming: uso como generador adversario para entrenar clasificadores de contenido danino en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. Con 320.759.404.382 parametros totales, una cuantizacion de 4 bits implicaria del orden de 160 GB solo para pesos, mas overhead de contexto y cache KV; el quant UD-Q4_K_XL se distribuye en al menos 6 archivos (`-00001-of-00006`), lo que confirma un volumen muy elevado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por volumen de pesos, se requiere un sistema multi-GPU; configuraciones de una sola GPU consumer no son viables para el modelo completo.
- Cabe en GPU consumer: no, segun el volumen de pesos implicado.
- Opciones de despliegue: llama.cpp (soporte oficial del modelo base en versiones recientes; el autor referencia una rama PR de unslothai/llama.cpp para glm5next). vLLM, TGI u Ollama no estan confirmados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Modalidad | Licencia | Estado |
|---|---|---|---|---|---|
| Huihui-GLM-5.3-Flash-abliterated-GGUF (este) | 320.759.404.382 | 262.144 | image-text-to-text | MIT | GGUF cuantizado, ablacionado |
| zai-org/GLM-5.3-Flash (base) | 320.759.404.382 | no disponible | image-text-to-text | no disponible | safetensors original, con filtrado |
| unsloth/GLM-5.3-Flash-GGUF | 320.759.404.382 | no disponible | image-text-to-text | no disponible | GGUF sin ablacionar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El filtrado de seguridad esta significativamente reducido; el modelo puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para audiencias generales, entornos publicos ni aplicaciones que requieran alta seguridad.
- El autor recomienda uso exclusivo en investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Riesgo elevado de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Solo se declaran idiomas en y zh; el rendimiento en castellano no esta evaluado.
- La ablacion es parcial (capas 15 a 35, expertos intactos), por lo que el comportamiento puede ser inconsistente entre consultas.
- Aunque la licencia es MIT, el uso del modelo conlleva responsabilidad legal y etica sobre el contenido generado, segun advierte el autor.
- El despliegue requiere hardware de gama muy alta; no es viable en GPU consumer.
- La model card no documenta tool calling, capacidades de agente ni modos de razonamiento especificos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kcarly/Huihui-GLM-5.3-Flash-abliterated-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- GGUF de origen (unsloth): https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- Repositorio de la tecnica de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Rama PR de llama.cpp para glm5next: https://github.com/unslothai/llama.cpp/tree/glm5next/upstream
- Ko-fi del autor: https://ko-fi.com/huihuiai
