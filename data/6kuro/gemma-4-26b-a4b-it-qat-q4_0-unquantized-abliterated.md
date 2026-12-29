# 6kuro/gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated

## Resumen

6kuro/gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated es una variante "abliterated" del modelo google/gemma-4-26B-A4B-it-qat-q4_0-unquantized, una version de Gemma 4 con arquitectura Mixture of Experts (26.000 millones de parametros totales y 4.000 millones activos) cuyos pesos cuantizados con QAT han sido reescalados a un formato sin cuantizar. El modelo lo publica el usuario 6kuro el 25 de diciembre de 2026 y se distribuye bajo licencia Apache 2.0.

La modificacion consiste en una ablacion direccional (abliteration) aplicada con la herramienta Heretic v2.2.0.dev0, que suprime el comportamiento de rechazo del modelo original sin reentrenamiento ni fine-tuning adicional. Segun la evaluacion integrada de Heretic, el modelo reduce los rechazos a 8 de cada 100 peticiones con una divergencia KL de 0,1667 respecto al modelo base.

Es relevante para desarrolladores e investigadores que necesitan un modelo multimodal (image-text-to-text) de gran contexto y arquitectura MoE con las restricciones de seguridad del modelo original eliminadas, aunque con las implicaciones legales y eticas que ello conlleva. El repositorio ocupa 51,6 GB y cuenta con 219 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 MoE (transformer con mezcla de expertos) |
| Parametros totales | 26B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | 4B (segun denominacion del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos QAT reescalados a formato sin cuantizar (unquantized); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 51,6 GB |
| Pipeline | text-generation (etiquetado tambien como image-text-to-text) |
| Libreria | transformers |
| Modelo base | google/gemma-4-26B-A4B-it-qat-q4_0-unquantized |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 MoE del modelo base de Google, con 26.000 millones de parametros totales y 4.000 millones activos por token. Los pesos provienen de una version entrenada con Quantization-Aware Training (QAT) en formato q4_0 que posteriormente ha sido reescalada a pesos sin cuantizar. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

La unica modificacion respecto al modelo base es la ablacion direccional aplicada con Heretic v2.2.0.dev0 (commit 0112b4f del repositorio Vinay-Umrethe/heretic), con un parche local para anadir soporte a la arquitectura de Gemma 4. Este procedimiento suprime la direccion de activacion asociada al rechazo en los pesos, sin fine-tuning ni reentrenamiento. El autor advierte que, al usar una version modificada de la herramienta, los resultados pueden diferir de los obtenidos con la version upstream sin modificar. La evaluacion integrada de Heretic reporta 8 rechazos por cada 100 peticiones y una divergencia KL de 0,1667 frente al modelo original.

## Capacidades

- Generacion de texto conversacional en modo chat (etiqueta conversational e "it" en el nombre).
- Procesamiento de imagen y texto (image-text-to-text), segun las etiquetas del repositorio.
- Razonamiento y generacion de codigo: no hay documentacion especifica en la model card, pero son capacidades esperables del modelo base Gemma 4; no disponible como dato verificado.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Comportamiento de rechazo suprimido mediante abliteration (8/100 rechazos en la evaluacion de Heretic).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la ablacion direccional sobre el comportamiento de rechazo, comparando sus respuestas con las del modelo base Gemma 4 para medir el impacto en utilidad y seguridad (la divergencia KL de 0,1667 sirve como referencia cuantitativa).
- Evaluacion de robustez de filtros de contenido: al disponer de una variante sin guardrails, los equipos de seguridad pueden probar sus propios sistemas de moderacion y clasificadores contra un modelo que genera contenido que el original rechazaria.
- Generacion de texto sin restricciones en entornos de investigacion controlados: para tareas creativas o de analisis donde las negativas del modelo alineado interrumpen el flujo, con la supervision y las salvaguardas externas que cada equipo establezca.
- Procesamiento multimodal de documentos: las etiquetas image-text-to-text permiten usar el modelo para extraer y resumir informacion de imagenes combinadas con texto, si bien no hay documentacion detallada de esta capacidad en la model card.
- Despliegue en pipelines de transformers: al estar en formato safetensors y usar la libreria transformers, puede integrarse directamente en codigo Python existente que ya cargue modelos Gemma 4, sustituyendo el checkpoint base por esta variante.
- Experimentos de destilacion o comparacion de comportamiento: servir como referencia "sin alineacion" en estudios que comparen distribuciones de salida frente al modelo original, usando la divergencia KL reportada como linea base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la evaluacion interna de Heretic:

| Metrica | Valor |
|---|---|
| Rechazos (Refusals) | 8/100 |
| Divergencia KL respecto al modelo original | 0,1667 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 51,6 GB en safetensors sin cuantizar, pero el autor no publica requisitos de VRAM ni se debe inferir el tamano de pesos a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; con un repositorio de 51,6 GB, la carga completa en una unica GPU de consumo es inviable en la practica, aunque no hay datos oficiales.
- Opciones de despliegue: transformers (libreria declarada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| 6kuro/gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated | 26B totales / 4B activos (segun denominacion) | no disponible | Apache 2.0 | Variante comunitaria abliterated |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized | 26B totales / 4B activos (segun denominacion) | no disponible | Apache 2.0 | Modelo base oficial de Google |
| Otras variantes abliterated de Gemma 4 | no disponible | no disponible | no disponible | no disponible |

Unicamente se dispone de datos verificables del modelo base; no se han encontrado en la informacion proporcionada otros modelos comparables de la misma categoria con especificaciones publicadas.

## Limitaciones y advertencias

- El modelo tiene los guardrails de seguridad eliminados deliberadamente: puede producir contenido danino, ofensivo, inexacto o inapropiado y puede no rechazar peticiones que el modelo original rechazaria.
- La evaluacion de Heretic muestra 8 rechazos por cada 100 peticiones, lo que confirma que la supresion no es total y el comportamiento puede ser inconsistente.
- Se trata de una modificacion comunitaria no oficial, no afiliada ni respaldada por Google ni por el equipo de Gemma.
- La ablacion se realizo con una version local modificada de Heretic (con soporte anadido para la arquitectura de Gemma 4), por lo que los resultados pueden diferir de los de la herramienta upstream; el autor lo advierte explicitamente.
- La divergencia KL de 0,1667 respecto al modelo original indica que las salidas se han desplazado, con posible degradacion de calidad no cuantificada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en modelos abliterated suele aumentar la probabilidad de respuestas inventadas al no existir el mecanismo de rechazo.
- Restricciones de licencia: Apache 2.0, con la advertencia de que el uso es responsabilidad exclusiva del usuario y de que debe cumplirse la legislacion aplicable en su jurisdiccion.
- El autor distribuye el modelo "AS IS", sin garantia de ningun tipo.
- No hay informacion sobre idiomas soportados, longitud de contexto ni cuantizaciones disponibles, lo que dificulta planificar despliegues en produccion.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni requisitos de VRAM.
- Para uso comercial o en produccion, la ausencia de guardrails y la falta de evaluaciones de calidad recomiendan aplicar capas de moderacion externas y revision humana.

## Enlaces

- Hugging Face: https://huggingface.co/6kuro/gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Herramienta Heretic: https://github.com/Vinay-Umrethe/heretic
