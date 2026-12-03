# dealignai/Ling-3.1-flash-ABLITERATED-EXL3-3.05bpw

## Resumen

Ling-3.1-flash-ABLITERATED-EXL3-3.05bpw es una cuantizacion EXL3 de 3,05 bits por peso del modelo base inclusionAI/Ling-3.1-flash, publicada por dealignai. Se trata de una variante "abliterated" (es decir, con las direcciones de rechazo eliminadas del espacio de activaciones) y "uncensored", orientada a usos donde el modelo original aplicaria filtros de contenido. El repositorio actua como redireccion: los pesos reales, la documentacion y las tablas de evaluacion se alojan en dealignai/Ling-3.1-flash-UNCENSORED-EXL3-3.05bpw.

El modelo base pertenece a la familia Ling-3.1-flash de inclusionAI y emplea la arquitectura bailing_moe_v3, un transformer con mezcla de expertos (MoE) que incorpora decodificacion especulativa mediante un drafter MTP (multi-token prediction) integrado. La cuantizacion EXL3 esta empaquetada para exllamav3, lo que permite servir el modelo con ExLlamaV3 en GPUs de consumo y estaciones de trabajo con memoria limitada.

La relevancia de esta ficha es doble: por un lado documenta un formato de cuantizacion agresivo (3,05 bpw) que reduce drasticamente los requisitos de VRAM frente a los pesos originales; por otro, advierte de que se trata de una modificacion no oficial del modelo base, con licencia propia (dealignai-community-model-license-v0.3) y sin garantias de comportamiento alineado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3 (transformer MoE con MTP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens con YaRN (segun model card) |
| Tipos de cuantizacion | EXL3 a 3,05 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | dealignai-community-model-license-v0.3 |
| Formato de pesos | EXL3 (exllamav3) |

## Arquitectura y entrenamiento

El modelo base Ling-3.1-flash utiliza la arquitectura bailing_moe_v3, una variante de transformer con capas de mezcla de expertos. La model card de esta cuantizacion menciona explicitamente la presencia de un drafter MTP (multi-token prediction) integrado, lo que habilita decodificacion especulativa sin necesidad de un modelo borrador separado. El contexto se extiende hasta 1M tokens mediante YaRN.

Sobre el proceso de entrenamiento no se aportan datos en la informacion disponible: no se indica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La modificacion "abliterated" consiste en la supresion de las direcciones de activacion asociadas al rechazo, un procedimiento de post-procesado que no requiere reentrenamiento completo pero que altera el comportamiento del modelo respecto al original. La cuantizacion EXL3 a 3,05 bpw se ha generado con las herramientas de exllamav3 y se distribuye en shards con un total de 208 GiB, preparada para su uso en configuraciones de doble DGX Spark.

## Capacidades

- Generacion de texto en modo conversacional y de continuacion libre.
- Razonamiento multi-paso, segun las capacidades heredadas del modelo base Ling-3.1-flash.
- Generacion de codigo, sujeta a la calidad del modelo base (no verificada en esta cuantizacion).
- Contexto largo de hasta 1M tokens con YaRN, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa integrada mediante drafter MTP, que acelera la inferencia sin modelo auxiliar.
- Comportamiento "uncensored": no aplica los filtros de rechazo del modelo original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion de direcciones de rechazo sobre el comportamiento generativo, comparando respuestas frente al Ling-3.1-flash original en el mismo conjunto de prompts.
- Analisis de documentos largos: con 1M tokens de contexto via YaRN, puede procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada, resumiendo o extrayendo informacion transversal.
- Generacion creativa sin restricciones editoriales: util para escritura de ficcion con tematicas sensibles donde el modelo base rechazaria la peticion, siempre que el uso cumpla la licencia.
- Despliegue en hardware limitado: la cuantizacion a 3,05 bpw permite ejecutar un MoE de gran tamano en estaciones con VRAM moderada mediante ExLlamaV3, algo inviable con los pesos en bf16.
- Procesamiento por lotes de texto a gran escala: la decodificacion especulativa con drafter MTP integrado mejora el throughput en tareas de generacion masiva (etiquetado, parafraseo, extraccion).
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la degradacion de calidad de EXL3 a 3,05 bpw frente a otras cuantizaciones del mismo modelo base (4 bpw, 6 bpw, bf16).
- Pruebas de robustez y red teaming: al carecer de filtros de rechazo, es util para generar respuestas adversarias y evaluar sistemas de moderacion downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la tabla de evaluacion del repositorio dealignai/Ling-3.1-flash-UNCENSORED-EXL3-3.05bpw, pero dichos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: los shards suman 208 GiB en total, por lo que se requiere un pool de memoria de al menos esa cifra para cargar el modelo completo. La model card indica compatibilidad con 2x DGX Spark (128 GB de memoria unificada por unidad), lo que sugiere despliegue multi-dispositivo.
- GPU recomendadas: configuraciones multi-GPU con memoria agregada superior a 208 GiB; 2x DGX Spark como referencia indicada por el autor. No se especifican modelos concretos como A100 u H100.
- GPU de consumo: no cabe en una unica GPU consumer (RTX 4090 con 24 GB, RTX 5090 con 32 GB) dado el tamano total del modelo. Requiere reparto entre varios dispositivos.
- Opciones de despliegue: ExLlamaV3 (libreria declarada, formato EXL3). No se confirma soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion especulativa con drafter MTP deberia mejorar el throughput respecto a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.1-flash-ABLITERATED-EXL3-3.05bpw | no disponible (MoE) | 1M (YaRN) | EXL3 3,05 bpw | dealignai-community-model-license-v0.3 | Hugging Face (repo redirigido) |
| inclusionAI/Ling-3.1-flash (base) | no disponible (MoE) | no disponible | pesos originales | no disponible | Hugging Face |
| dealignai/Ling-3.1-flash-UNCENSORED-EXL3-3.05bpw | identico al anterior | 1M (YaRN) | EXL3 3,05 bpw | dealignai-community-model-license-v0.3 | Hugging Face (repo activo) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": no aplica los filtros de rechazo del modelo base, por lo que puede generar contenido danino, ilegal o sexualmente explicito. No es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- La ablacion puede degradar capacidades generales (razonamiento, coherencia, instruction following) respecto al Ling-3.1-flash original; no se aportan evaluaciones que cuantifiquen esta perdida.
- Cuantizacion a 3,05 bpw: es un nivel agresivo que puede introducir degradacion adicional en tareas sensibles a la precision, como matematicas o generacion de codigo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan tasas de alucinacion ni evaluaciones de veracidad para esta variante.
- Licencia dealignai-community-model-license-v0.3: es una licencia "other" no estandar. Debe revisarse el archivo LICENSE antes de cualquier uso comercial; no se garantiza permiso de uso comercial en la informacion disponible.
- El repositorio es una redireccion: los pesos y la documentacion oficial residen en otro repositorio, lo que anade un paso de verificacion y riesgo de desactualizacion.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingue equivalente al del modelo base.
- Sin datos de benchmarks publicados en esta ficha: la calidad real de esta cuantizacion no esta verificada de forma independiente.
- Fecha de creacion futura (2026-11-30) en los metadatos de Hugging Face: conviene verificar la integridad y procedencia de los pesos antes de desplegarlos en produccion.

## Enlaces

- Repositorio Hugging Face (redireccion): https://huggingface.co/dealignai/Ling-3.1-flash-ABLITERATED-EXL3-3.05bpw
- Repositorio activo con pesos y documentacion: https://huggingface.co/dealignai/Ling-3.1-flash-UNCENSORED-EXL3-3.05bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.1-flash
- Perfil del autor en X: https://x.com/dealignai
