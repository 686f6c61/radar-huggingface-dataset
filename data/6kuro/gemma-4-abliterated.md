# 6kuro/gemma-4-abliterated

## Resumen

`gemma-4-abliterated` (titulado por su autor como gemma-4-26B-A4B-Abliterated) es una variante abliterada del modelo google/gemma-4-26B-A4B-it-qat-q4_0-unquantized, publicada por el usuario 6kuro en Hugging Face el 25 de diciembre de 2026. El modelo base es un Gemma 4 de arquitectura MoE con 26.000 millones de parametros totales y 4.000 millones activos, derivado de los pesos QAT cuantizados a q4_0 de Google y reescalados a precision sin cuantizar. La modificacion consiste en una ablacion direccional (abliteration) aplicada con la herramienta Heretic v2.2.0.dev0, parcheada localmente para anadir soporte a la arquitectura de Gemma 4, que suprime el comportamiento de rechazo del modelo original sin reentrenar ni afinar los pesos.

Es relevante para desarrolladores e investigadores que necesitan evaluar rapidamente variantes sin filtros de seguridad de modelos abiertos, y para quienes comparan el impacto de la ablacion sobre la calidad (divergencia KL de 0,1667 frente al original) y sobre la tasa de rechazos (8 de 100 en la evaluacion integrada de Heretic). Se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors y pipeline text-generation, y el repositorio ocupa 51,6 GB. El modelo conserva la entrada multimodal image-text-to-text del base, aunque la model card solo documenta la tarea de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 MoE (transformer con mezcla de expertos) |
| Parametros totales | 26B |
| Parametros activos | 4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para esta variante; el base procede de pesos QAT q4_0 reescalados a sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Biblioteca | transformers |
| Tamano del repositorio | 51,6 GB |
| Pipeline | text-generation (tag image-text-to-text presente) |
| Modificacion | Abliteration con Heretic v2.2.0.dev0 (commit base 0112b4f, parche local para la arquitectura de Gemma 4) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base: un transformer de mezcla de expertos (MoE) con 26B de parametros totales y 4B activos por token, lo que permite inferencia con un coste computacional cercano al de un modelo denso de 4B. Los pesos originales de Google son el resultado de un proceso de Quantization-Aware Training (QAT) con cuantizacion q4_0, que el autor ha reescalado a precision sin cuantizar para poder aplicar la ablacion; no se ha realizado ningun tipo de fine-tuning ni reentrenamiento posterior.

La unica modificacion sobre los pesos es la ablacion direccional ejecutada con Heretic v2.2.0.dev0, herramienta que identifica y elimina las direcciones del espacio de activaciones asociadas al comportamiento de rechazo. El autor indica que el binario de Heretic fue parcheado localmente para anadir soporte a la arquitectura de Gemma 4, por lo que los resultados pueden diferir de los obtenidos con la version sin modificar en el commit 0112b4f. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (el pipeline es text-generation y los tags incluyen conversational).
- Razonamiento y generacion de codigo, heredados del modelo base, aunque no se documentan resultados que lo cuantifiquen.
- Capacidad multimodal image-text-to-text segun el tag del repositorio, si bien la model card no la detalla.
- Tool calling y function calling: no documentado en la informacion disponible.
- Uso como agente y razonamiento multi-paso: no documentado en la informacion disponible.
- Modo de pensamiento (etiquetas think): no documentado en la informacion disponible.
- Abliteration: la supresion del comportamiento de rechazo reduce los rechazos a 8 de 100 en la evaluacion integrada de Heretic, con una divergencia KL de 0,1667 respecto al original.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion direccional sobre la distribucion de salida (KL de 0,1667) y sobre la tasa de rechazos (8/100), como objeto de analisis comparativo frente al modelo base.
- Evaluacion de robustez de filtros y clasificadores externos: al no tener guardrails internos, sirve para probar clasificadores de contenido y sistemas de moderacion que se colocan por delante del modelo.
- Generacion creativa sin censura editorial: escritura de ficcion o guiones donde el autor necesita respuestas que el modelo original rechazaria, aceptando el riesgo de contenido inapropiado.
- Red teaming y auditoria de seguridad de aplicaciones: simulacion de adversarios para verificar que los controles de produccion no dependen unicamente del modelo.
- Prototipado de asistentes conversacionales en entornos controlados de desarrollo, con el modelo desplegado tras una capa de validacion propia.
- Benchmarking de herramientas de abliteration: comparar el pipeline de Heretic con otras tecnicas sobre una arquitectura MoE de 26B/4B, dado que el autor documenta el commit y la version empleados.
- Investigacion academica sobre mecanismos de refusal en modelos MoE y sobre la relacion entre direcciones de activacion y politicas de seguridad.

## Benchmarks y rendimiento

La model card solo publica la evaluacion integrada de Heretic:

| Metrica | Valor |
|---|---|
| Rechazos | 8/100 |
| Divergencia KL respecto al modelo original | 0,1667 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 51,6 GB en safetensors, lo que orienta el requisito de memoria para pesos sin cuantizar, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; no se han dado cifras que permitan confirmarlo o descartarlo.
- Opciones de despliegue: biblioteca transformers (unica documentada por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 6kuro/gemma-4-abliterated | 26B totales / 4B activos | no disponible | 8/100 rechazos, KL 0,1667 | Apache 2.0 | Hugging Face, 204 descargas |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized | 26B totales / 4B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras variantes abliteradas de modelos Gemma | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteration elimina los guardrails de seguridad: el modelo puede generar contenido danino, ofensivo, inexacto o inapropiado y no declinar peticiones que el modelo original rechazaria.
- La supresion de rechazos degrada la fidelidad respecto al original, con una divergencia KL de 0,1667 medida por Heretic; no se han publicado evaluaciones adicionales de calidad (razonamiento, codigo, matematicas).
- Riesgo de alucinacion: no documentado en la informacion disponible, pero la ausencia de benchmarks sobre el modelo base y sobre esta variante impide cuantificarlo.
- Idiomas soportados y longitud de contexto: no disponibles en la model card.
- El soporte para la arquitectura de Gemma 4 en Heretic fue parcheado localmente por el autor; los resultados pueden no ser reproducibles con la version upstream sin modificar.
- El uso es responsabilidad exclusiva del usuario; el autor distribuye el modelo "AS IS" sin garantia de ningun tipo.
- Es una modificacion no oficial, sin afiliacion ni respaldo de Google ni del equipo de Gemma.
- Se deben respetar las leyes, regulaciones y terminos de servicio aplicables en la jurisdiccion del usuario.
- El recuento de parametros figura como no verificado en la informacion de Hugging Face; el tamano de pesos y los requisitos de VRAM no deben inferirse de el.

## Enlaces

- Hugging Face: https://huggingface.co/6kuro/gemma-4-abliterated
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Heretic (repositorio): https://github.com/Vinay-Umrethe/heretic
- Commit de referencia de Heretic: 0112b4f
