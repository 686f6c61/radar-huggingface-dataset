# huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-abliterated-GGUF es una version cuantizada en formato GGUF de un modelo derivado de la familia Qwen4, publicado por el usuario huihui-ai. El modelo parte de `huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged`, una variante ajustada con LoRA y fusionada (Merged) orientada a estilo en chino, a la que se ha aplicado una tecnica de "abliteration" para eliminar los mecanismos de rechazo (refusals) del modelo base.

La nomenclatura "35B-A3B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, aunque estos datos no estan verificados en la informacion disponible. El pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal de entrada de imagen y texto. El repositorio ocupa 211,8 GB e incluye multiples cuantizaciones GGUF, lo que permite ejecutar el modelo con llama.cpp en hardware diverso.

Es relevante ahora por su caracter "uncensored": la abliteration reduce los filtros de seguridad, algo demandado por investigadores que necesitan evaluar el comportamiento sin restricciones o estudiar los mecanismos de alineacion. La licencia es Apache 2.0 y el modelo acumula mas de 10.000 descargas, aunque su uso en produccion conlleva riesgos legales y eticos importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida de la nomenclatura "A3B"; no confirmada en la informacion |
| Parametros totales | 35B (segun nomenclatura; no verificado) |
| Parametros activos | 3B (segun nomenclatura "A3B"; no verificado) |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de llama-cli con `-c 262144`) |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M; otras variantes no detalladas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 211,8 GB con multiples ficheros) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo MoE, segun la convencion de nombres "35B-A3B" que indica 35.000 millones de parametros totales y 3.000 millones activos. El modelo base `Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged` fue ajustado con LoRA (adaptacion de bajo rango) para estilo en chino y posteriormente fusionado. Sobre esa variante se aplico abliteration, una tecnica que identifica y suprime la direccion de activacion responsable de los rechazos, segun la implementacion de referencia `remove-refusals-with-transformers` de Sumandora, que no usa TransformerLens.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card indica que la abliteration es una implementacion "cruda" y de prueba de concepto. El pipeline `image-text-to-text` sugiere que el modelo base incorpora un codificador de vision, aunque no se detallan los detalles del componente multimodal.

## Capacidades

- Generacion de texto conversacional en un formato compatible con `transformers` y llama.cpp.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), aunque no se detallan las capacidades exactas de vision.
- Estilo de respuesta orientado a chino ("ZhStyle") por el ajuste LoRA del modelo base.
- Contexto extenso de hasta 262.144 tokens, segun el ejemplo de ejecucion con llama.cpp.
- Ausencia de filtros de rechazo por la abliteration: el modelo responde a peticiones que un modelo alineado rechazaria.
- Soporte de tool calling y agentes: no disponible en la informacion.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta un LLM sin mecanismos de rechazo, comparando respuestas con la version alineada para analizar donde residen los filtros de seguridad.
- Evaluacion de tecnicas de abliteration: util para reproducir y medir el efecto de la supresion de direcciones de rechazo sobre benchmarks de seguridad y utilidad.
- Generacion de texto creativo sin restricciones en entornos controlados: escritura de ficcion o guiones que requieran contenido sensible, siempre con revision humana y en contextos de investigacion.
- Procesamiento de documentos largos con contexto de 262.144 tokens: analisis de contratos, informes o libros completos en una sola pasada mediante llama.cpp.
- Pruebas de red teaming: generacion de prompts adversarios y evaluacion de la robustez de otros sistemas frente a contenido no filtrado.
- Experimentos multimodales en laboratorio: aprovechar el pipeline image-text-to-text para tareas de descripcion o analisis de imagenes en entornos de investigacion, verificando previamente la calidad del componente de vision.
- Despliegue local en hardware de consumo: las cuantizaciones GGUF (como Q4_K_M) permiten ejecutar el modelo con llama.cpp en equipos con GPU consumer, util para prototipado sin infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 211,8 GB, pero incluye multiples cuantizaciones; no se debe inferir el tamano de una cuantizacion concreta a partir del total.
- GPU recomendadas: no disponible. Para un modelo MoE de ~35B totales y ~3B activos, serian necesarias GPUs con VRAM suficiente para la cuantizacion elegida; no se dispone de datos confirmados.
- Cabe en GPU consumer: no confirmado. La existencia de cuantizaciones GGUF (Q4_K_M) sugiere que puede ejecutarse en GPU consumer con suficiente VRAM, pero no se dispone de cifras verificadas.
- Opciones de despliegue: llama.cpp (ejemplo oficial con `llama-cli -m ... -c 262144`), transformers (libreria declarada) y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-abliterated-GGUF | 35B totales / 3B activos (segun nomenclatura, no verificado) | 262.144 tokens | Apache 2.0 | GGUF en Hugging Face |
| Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged (base sin abliteration) | 35B / 3B (segun nomenclatura) | no disponible | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de la familia Qwen (huihui-ai) | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce significativamente el filtrado de seguridad: el modelo puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para audiencias generales, menores ni aplicaciones que requieran alta seguridad.
- El autor recomienda uso exclusivamente de investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Riesgo de alucinacion: no se han publicado evaluaciones; al tratarse de un derivado ajustado y modificado, el riesgo es desconocido.
- La implementacion de abliteration es "cruda" y de prueba de concepto, segun la propia model card, lo que puede degradar la calidad general del modelo.
- Responsabilidad legal y etica: el usuario asume toda la responsabilidad sobre el contenido generado; huihui.ai declina responsabilidad.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- Idiomas soportados no disponibles; el ajuste "ZhStyle" sugiere sesgo hacia el chino, pero no se confirma.
- Los datos de parametros (35B/3B) no estan verificados y no deben usarse para dimensionar hardware.

## Enlaces

- Hugging Face: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged
- Repositorio de abliteration (remove-refusals-with-transformers): https://github.com/Sumandora/remove-refusals-with-transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ko-fi del autor: https://ko-fi.com/huihuiai
