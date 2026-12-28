# Maxens404/Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF

## Resumen

Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF es una cuantizacion en formato GGUF de una version "abliterated" (sin filtros de rechazo) del modelo DeepSeek-V4-Flash-0731 de DeepSeek. La variante publicada por Maxens404 en el Hub redistribuye los ficheros GGUF generados originalmente por antirez a partir de su repositorio deepseek-v4-gguf, y aplica la tecnica de abliteracion desarrollada por huihui.ai sobre el modelo base para eliminar los mecanismos de rechazo. El repositorio ocupa 549,3 GB y sus metadatos indican 284.334.567.511 parametros totales.

La abliteracion se ha aplicado de forma selectiva: los modulos de expertos (expert modules) no han sido ablacionados, lo que reduce el impacto sobre el conocimiento especializado del modelo. Ademas, la intensidad de la ablacion difiere entre cuantizaciones: la variante Q4 usa una intensidad mayor que la Q2, por lo que su tasa de rechazo es menor. Se ofrecen cuantizaciones de 2 y 4 bits (iq2_xxs, q2_k, q4_k) con ficheros imatrix, y se incluyen ficheros DSpark en dos versiones (pre-ablacion y post-ablacion).

El modelo esta pensado para entornos de investigacion y pruebas controladas, no para produccion ni aplicaciones comerciales de cara al publico, segun las advertencias del propio autor. Su relevancia actual radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo o estaciones Apple Silicon mediante llama.cpp y ds4, con soporte de contexto de hasta 262.144 tokens segun el ejemplo de llama-cli.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), modelo base DeepSeek-V4-Flash-0731; cuantizado en GGUF |
| Parametros totales | 284.334.567.511 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (ejemplo llama-cli con -c 262144); 32.768 en el ejemplo de ds4 |
| Tipos de cuantizacion | 2 bits y 4 bits: iq2_xxs, q2_k, q4_k; ficheros imatrix |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con ficheros DSpark adicionales: pre-ablacion y post-ablacion) |

## Arquitectura y entrenamiento

El modelo base, DeepSeek-V4-Flash-0731, utiliza una arquitectura de mezcla de expertos (MoE) segun los tags del repositorio (moe, mixture-of-experts). Esta version GGUF deriva de la cuantizacion realizada por antirez (antirez/deepseek-v4-gguf), y ha sido sometida a un proceso de abliteracion mediante la libreria remove-refusals-with-transformers de Sumandora, que elimina los rechazos de un LLM sin emplear TransformerLens. Segun la model card, la implementacion es "cruda y de prueba de concepto".

Un detalle tecnico relevante es que los modulos de expertos no fueron ablacionados, por lo que la eliminacion de rechazos se aplica a otras capas del modelo. Ademas, la intensidad de ablacion no es homogenea: la cuantizacion Q4 emplea una intensidad mayor que la Q2, lo que produce una tasa de rechazo menor en Q4. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Los ficheros DSpark incluidos provienen de unsloth/DeepSeek-V4-Flash-0731-GGUF y se ofrecen en dos variantes: pre-ablacion y post-ablacion.

## Capacidades

- Generacion de texto conversacional en la modalidad text-generation.
- Ejecucion de un modelo MoE de gran escala en hardware local gracias a la cuantizacion a 2 y 4 bits.
- Contexto extenso: hasta 262.144 tokens en llama.cpp y 32.768 en los ejemplos de ds4.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Comportamiento sin filtros de rechazo (uncensored/abliterated), con menor tasa de rechazo en Q4 que en Q2.
- Ejecucion en Apple Silicon con Metal y en GPUs NVIDIA mediante ds4 (single-GPU y multi-GPU).
- Soporte en llama.cpp y ds4.
- Capacidades de razonamiento, codigo, matematicas, tool calling o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion en un MoE grande, comparando la variante Q2 (ablacion mas suave) con la Q4 (mas intensa) para medir tasas de rechazo y degradacion de calidad.
- Evaluacion de cuantizaciones GGUF en contextos largos: con hasta 262.144 tokens en llama.cpp, se puede probar el comportamiento de un MoE de ~284.000 millones de parametros en tareas de recuperacion de informacion dentro de documentos extensos.
- Experimentos de inferencia local en estaciones Apple Silicon: el tag apple-silicon y el soporte de Metal permiten desplegar el modelo en Mac equipados con memoria unificada para pruebas academicas.
- Pruebas controladas de generacion de texto sin rechazos: en entornos de laboratorio aislados, util para investigar sesgos o generar contenido que los modelos alineados rehusarian, siempre con supervision humana.
- Benchmarking de motores de inferencia: comparar llama.cpp frente a ds4 en single-GPU y multi-GPU usando los mismos ficheros GGUF y medir throughput y latencia.
- Desarrollo de pipelines de evaluacion de seguridad: usar el modelo como caso de prueba adversario para validar clasificadores de contenido o sistemas de moderacion.
- Prototipado de asistentes conversacionales en entornos internos: los tags indican pipeline text-generation y conversacional, apto para pruebas internas que requieran un modelo sin filtros por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 549,3 GB en total con todas las cuantizaciones. La ejecucion en 2 bits reduce drasticamente el peso frente a los pesos completos.
- GPU recomendadas: no especificadas en la informacion; los ejemplos de ds4 usan una o dos GPUs NVIDIA (CUDA_VISIBLE_DEVICES=0,1), sin modelos concretos.
- Soporte en hardware de consumo: el tag apple-silicon y Metal indican que se puede ejecutar en estaciones Mac con memoria unificada, aunque el tamano del modelo exige equipos de gama alta.
- Opciones de despliegue: llama.cpp (llama-cli con -c 262144) y ds4 (rama ds4f-mxfp4, con soporte single-GPU y multi-GPU). Ollama, vLLM y TGI no aparecen en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Maxens404/Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF | 284.334.567.511 | hasta 262.144 (llama.cpp) | MIT | GGUF | Cuantizado, abliterated |
| deepseek-ai/DeepSeek-V4-Flash-0731 | no disponible | no disponible | no disponible | no disponible | Modelo base oficial |
| huihui-ai/Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF | no disponible | no disponible | MIT | GGUF | Repositorio de origen de la model card |
| antirez/deepseek-v4-gguf | no disponible | no disponible | no disponible | GGUF | Origen de los ficheros GGUF |

## Limitaciones y advertencias

- Filtrado de seguridad reducido: la abliteracion elimina los rechazos, por lo que puede generar contenido sensible, controvertido o inapropiado.
- No apto para todos los publicos: los outputs pueden no ser adecuados para entornos publicos, menores o aplicaciones que requieran alta seguridad.
- Uso recomendado solo para investigacion, pruebas o entornos controlados; se desaconseja su uso directo en produccion o aplicaciones comerciales de cara al publico.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni benchmarks que cuantifiquen el posible deterioro tras la abliteracion y la cuantizacion.
- La implementacion de abliteracion se describe como cruda y de prueba de concepto, sin optimizacion de seguridad.
- La intensidad de ablacion es desigual entre cuantizaciones (Q4 mas agresiva que Q2), lo que implica comportamientos distintos segun la variante elegida.
- Los modulos de expertos no fueron ablacionados, lo que puede dejar residuos de comportamiento alineado en determinadas rutas del MoE.
- Idiomas soportados no disponibles; no hay garantia documentada de multilingue.
- Licencia MIT, pero el autor declara que no asume responsabilidad alguna por las consecuencias de su uso y recomienda supervision y revision manual de los outputs.
- El modelo carece de optimizacion de seguridad por defecto y no se garantiza su comportamiento en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Maxens404/Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Origen de los GGUF (antirez): https://huggingface.co/antirez/deepseek-v4-gguf
- Repositorio fuente de la model card (huihui-ai): https://huggingface.co/huihui-ai/Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF
- DSpark originales de unsloth: https://huggingface.co/unsloth/DeepSeek-V4-Flash-0731-GGUF/tree/main/dspark
- DSpark pre-ablacion: https://huggingface.co/huihui-ai/Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF/tree/main/dspark
- DSpark post-ablacion: https://huggingface.co/huihui-ai/Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF/tree/main/dspark-abliterated
- Repositorio de remove-refusals-with-transformers: https://github.com/Sumandora/remove-refusals-with-transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- ds4 (rama ds4f-mxfp4): https://github.com/antirez/ds4/tree/ds4f-mxfp4
- X/Twitter de huihui.ai: https://x.com/support_huihui
- Ko-fi de huihui.ai: https://ko-fi.com/huihuiai
