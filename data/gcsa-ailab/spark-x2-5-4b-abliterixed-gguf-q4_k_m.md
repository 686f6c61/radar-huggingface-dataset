# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M

## Resumen

Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M es una cuantizacion GGUF en formato Q4_K_M de un derivado comunitario no oficial del modelo base XHToken/Spark-X2.5-4B, publicado por GCSA-AiLab. El modelo base cuenta con 4.112.079.360 parametros (aproximadamente 4,1 mil millones) y la variante "Abliterixed" incorpora ajustes experimentales orientados a modificar el comportamiento de rechazo (refusal) del modelo original. El repositorio contiene unicamente el archivo GGUF cuantizado, con un tamano de descarga de aproximadamente 2,422 GiB y un tamano total de repo de 2,6 GB.

La relevancia de esta ficha radica en que se trata de un artefacto de investigacion de comportamiento de modelos, no de un lanzamiento oficial. El autor advierte explicitamente de que las modificaciones sobre el comportamiento de rechazo pueden alterar las salvaguardas del modelo base y no garantizan una precision superior ni capacidades equivalentes. Ademas, el modelo requiere un runtime que soporte la arquitectura de texto personalizada `spark2_5`, lo que implica revisar codigo personalizado antes de cargarlo.

La licencia declarada es Apache-2.0, heredada del modelo base, y el formato de pesos es GGUF (Q4_K_M), pensado para su uso con llama.cpp y backends compatibles como oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura de texto personalizada `spark2_5` (detalles internos no disponibles) |
| Parametros totales | 4.112.079.360 (aproximadamente 4,1B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante incluida en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`XHToken--Spark-X2.5-4B-Abliterixed-v24-trial3-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo emplea una arquitectura de texto personalizada denominada `spark2_5`, que requiere un runtime con soporte especifico para dicha arquitectura. No se dispone de detalles sobre el numero de capas, dimensiones de atencion, tipo de atencion (estandar, lineal, etc.) ni sobre la composicion del dataset de entrenamiento del modelo base XHToken/Spark-X2.5-4B.

La variante "Abliterixed" (export v24 trial 3) incorpora ajustes experimentales sobre el comportamiento de rechazo del modelo base. El autor no documenta la metodologia concreta de dichos ajustes ni si hubo fases de RLHF, DPO u otro tipo de alineamiento. Tampoco se especifica el numero de tokens de entrenamiento ni la composicion del corpus. Toda esta informacion debe considerarse no disponible en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Uso previsto para investigacion de comportamiento de modelos y evaluacion autorizada.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o modo thinking: no documentadas en la informacion disponible.
- Capacidades multilingues: no disponibles; la model card incluye documentacion en varios idiomas (ingles, chino simplificado y tradicional, japones, coreano, frances y portugues), pero esto se refiere a la documentacion, no a las capacidades linguisticas del modelo.

## Casos de uso

- Investigacion de comportamiento de modelos: el modelo esta disenado explicitamente para estudiar como los ajustes de "abliteration" afectan al comportamiento de rechazo, por lo que resulta adecuado en entornos de investigacion controlados con evaluacion de seguridad.
- Evaluacion comparativa de salvaguardas: permite comparar las respuestas del modelo base frente a la variante modificada para medir cambios en tasas de rechazo y calidad de respuestas.
- Experimentos de despliegue en local con llama.cpp: al ser un GGUF Q4_K_M de aproximadamente 2,4 GiB, puede cargarse en equipos con recursos limitados para pruebas de inferencia offline.
- Pruebas de integracion con backends compatibles (oMLX, llama.cpp): util para validar el soporte de la arquitectura personalizada `spark2_5` en distintos runtimes antes de adoptar el modelo base.
- Generacion de texto conversacional en prototipos: el tag `conversational` sugiere uso en dialogos, aunque sin garantias de calidad ni de comportamiento alineado.
- Auditoria de riesgos en pipelines de IA: sirve como caso de estudio para equipos que necesitan evaluar el impacto de derivados comunitarios no oficiales en sus procesos de revision de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con cuantizacion Q4_K_M (el archivo pesa unos 2,422 GiB; el consumo real depende del contexto y del backend).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) deberia poder cargar el modelo; GPU de datacenter como A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de GPU con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (libreria declarada), oMLX (mencionado en la model card), y cualquier backend compatible con GGUF que soporte la arquitectura `spark2_5`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M (este) | ~4,1B | No disponible | Apache-2.0 | GGUF Q4_K_M | Repositorio comunitario, 0 descargas |
| XHToken/Spark-X2.5-4B (modelo base) | ~4,1B | No disponible | Apache-2.0 | No disponible en esta ficha | Repositorio del modelo base |
| GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF (repo fuente) | ~4,1B | No disponible | Apache-2.0 | GGUF | Repositorio fuente citado en la model card |

No se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Derivado comunitario no oficial: no es un lanzamiento oficial del proveedor del modelo base; el autor lo declara explicitamente.
- Modificacion de salvaguardas: los ajustes de "abliteration" pueden alterar el comportamiento de rechazo del modelo base, lo que implica riesgos de seguridad y de cumplimiento en entornos de produccion.
- Sin garantia de precision: el autor advierte de que la reduccion de rechazos no implica mejor precision ni capacidades equivalentes al modelo base; las salidas pueden ser inexactas.
- Requiere runtime con soporte de arquitectura personalizada `spark2_5`: es necesario revisar codigo personalizado antes de cargar el modelo; no todos los backends GGUF lo soportaran.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas.
- Licencia Apache-2.0: se deben conservar los avisos de copyright y la atribucion al redistribuir; el uso debe cumplir la legislacion aplicable y no debe destinarse a actividades ilegales o daninas.
- Repositorio con 0 descargas y 0 likes: sin evidencia de validacion comunitaria ni de pruebas de terceros.
- Fecha de creacion futura en los metadatos (2026-12-16): conviene verificar la procedencia y autenticidad del artefacto antes de su uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Licencia del modelo base (Apache-2.0): https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Repositorio fuente citado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF
- Guia original: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF/blob/7125465a2acb2d9fb33248a6fb569e7b3db74123/README.md
- Archivos fuente (commit 7125465a): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF/tree/7125465a2acb2d9fb33248a6fb569e7b3db74123
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M/blob/main/docs/zh-CN.md
