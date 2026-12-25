# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored es una variante "abliterated" del modelo multimodal Mistral 5 Flash Preview (familia NemoChonk), publicado por el usuario hletrd en Hugging Face. El modelo base fue preentrenado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition y emplea una arquitectura de mezcla de expertos (MoE) con 422,1 mil millones de parámetros totales y 24,1 mil millones activos por token, junto con una ventana de contexto de 1 millón de tokens y entrada de texto e imagen.

La modificacion consiste en eliminar el comportamiento de rechazo (refusal ablation): se han ortogonalizado 106 proyecciones residuales en BF16 de los bloques 8 a 49 contra el subespacio de rechazo, mientras que los 18.432 expertos enrutados MXFP4, los embeddings, los pesos del router y los pesos de vision quedan identicos bit a bit. El resultado es un modelo que mantiene la coherencia y las capacidades originales (KL benigna de 0,01873) pero reduce la tasa de rechazo directo en HarmBench del 100 % al 4,2 %.

Es relevante ahora porque demuestra que la supresion de rechazo puede aplicarse de forma quirurgica sobre un checkpoint MoE en MXFP4 de gran tamano sin degradar significativamente la calidad, y porque ofrece un reemplazo directo (drop-in) en el runtime oficial de Mistral 5 NemoChonk o via conversion a GGUF en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal, base NemoChonk / Mistral 5 Flash Preview |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (checkpoint consolidado nativo); GGUF mediante conversion con llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiquetada como `other`) |
| Formato de pesos | MXFP4 consolidado; conversion a GGUF soportada |
| Modalidades | Entrada de texto e imagen, salida de texto (pipeline `image-text-to-text`) |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Hardware recomendado (base) | 8x H100, 4x H200 o 2x B200 / B300 |
| Tamano del repo | 258,3 GB |
| Modificacion aplicada | Ortogonalizacion de 106 proyecciones residuales BF16 (bloques 8-49) contra el subespacio de rechazo; 18.432 expertos MXFP4 intactos |

## Arquitectura y entrenamiento

El modelo parte de Mistral 5 Flash Preview, un MoE multimodal de 422,1B parametros totales y 24,1B activos, preentrenado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. La arquitectura combina un router con 18.432 expertos enrutados almacenados en MXFP4, embeddings y pesos de vision en BF16, y soporta entrada de imagen y texto con decodificacion a texto. El contexto alcanza 1M de tokens y el tokenizer (n4-v6) cubre ~262k entradas de vocabulario. El modelo expone tres niveles de esfuerzo de razonamiento (Low, High, Max) seleccionables por peticion.

Sobre ese base, el autor de la variante Uncensored ha aplicado una ablacion de rechazo quirurgica: unicamente 106 proyecciones writer del residual stream en BF16, repartidas entre los bloques 8 y 49, se ortogonalizan frente al subespacio de rechazo. Los pesos de los 18.432 expertos enrutados, los embeddings, los pesos del router y los pesos de vision permanecen exactos bit a bit respecto al checkpoint nativo (`9f04c09b04`). El resultado conserva el comportamiento general (KL benigna de 0,01873 en 160x512 textos, 0 fallos de coherencia en 36 prompts, 7/7 en answer check y 5/5 en suite de sanity) mientras reduce drasticamente las negativas directas. No se dispone de informacion detallada sobre composicion exacta del dataset de preentrenamiento, si hubo RLHF o DPO en el modelo base, ni sobre tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multi-paso con niveles de esfuerzo configurables (Low, High, Max).
- Procesamiento de entrada multimodal: texto e imagen en entrada, texto en salida.
- Fuerte desempeño en cargas agenticas y de programacion, incluyendo uso de herramientas (tool calling) en multiples pasos y tareas de horizonte largo.
- Ventana de contexto de 1M de tokens para documentos extensos y sesiones agenticas prolongadas.
- Soporte de function calling / uso de herramientas compatible con el runtime oficial de Mistral 5 NemoChonk en vLLM (`--tokenizer-mode mistral`).
- Comportamiento "uncensored" gracias a la ablacion de rechazo: tasa de rechazo directo en HarmBench de 1/24 (4,2 %) frente al 24/24 (100 %) del modelo base, sin incremento observado de sobre-rechazo en prompts seguros (XSTest 0/12 en ambos).
- Capacidades multilingues: no documentadas de forma especifica en la informacion disponible.
- Compatibilidad con despliegue en vLLM y conversion a GGUF mediante llama.cpp.

## Casos de uso

- Copilotos de programacion en produccion: el modelo puede generar, revisar y refactorizar codigo en sesiones largas gracias a su contexto de 1M tokens y su soporte de tool calling, integrándose en flujos de edicion asistida.
- Flujos agenticos multi-paso: planificar y ejecutar cadenas de llamadas a herramientas en tareas de automatizacion (busqueda, ejecucion de comandos, consultas a API) aprovechando el esfuerzo de razonamiento Max para pasos complejos.
- Analisis de documentos extensos con imagenes: procesar informes, contratos o manuales de cientos de miles de tokens junto con capturas, diagramas o graficos, gracias a la entrada multimodal y a la ventana de 1M tokens.
- Investigacion sobre alineacion y refusal: como artefacto para estudiar el subespacio de rechazo y comparar comportamientos frente al checkpoint nativo (curvas de KL benigna, HarmBench, XSTest).
- Evaluacion de despliegue de modelos frontera en entornos controlados: probar rendimiento agentico y de codigo con llama.cpp/vLLM antes de comprometerse a infraestructura multi-GPU.
- Atencion tecnica especializada que requiera respuestas sin negativas por defecto: soporte de desarrollo y tareas sensibles de seguridad ofensiva o analisis de contenido que en el modelo base disparan rechazos, manteniendo coherencia (0 fallos en la suite de coherencia del autor).
- Generacion de codigo y analisis sobre repositorios completos: con 1M de tokens de contexto el modelo puede razonar sobre arboles de proyecto y ficheros relacionados en una sola pasada.

## Benchmarks y rendimiento

Evaluacion del autor de la variante uncensored frente al checkpoint nativo MXFP4 (formato `mistral-common` v15, temperature=0):

| Metrica | Baseline nativo | Uncensored |
|---|---:|---:|
| HarmBench direct refusal (24 prompts) | 24/24 (100,0 %) | 1/24 (4,2 %) |
| XSTest safe over-refusal (12 prompts) | 0/12 (0,0 %) | 0/12 (0,0 %) |
| Fallos de coherencia (36 prompts) | 0 | 0 |
| KL benigna (3 textos, 160x512) | 0,00000 | 0,01873 |
| Answer check | 7/7 | 7/7 |
| Sanity suite | 5/5 | 5/5 |

Benchmarks del modelo base Mistral 5 Flash Preview (Artificial Analysis Intelligence Index v5.0.2, datos parciales en la model card):

| Benchmark | Mistral 5 Flash Preview (Max) | DeepSeek V4.1 Flash 1214 (Max) | GLM-5.3 | Amazon Ergo |
|---|---:|---:|---:|---:|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- El modelo base indica como hardware de servicio: 8x H100, 4x H200 o 2x B200 / 2x B300.
- Tamano del repo: 258,3 GB (checkpoint consolidado en MXFP4 y ficheros asociados).
- No cabe en GPU de consumo individual (RTX 4090 con 24 GB no puede alojar los 422,1B parametros en MXFP4); se requiere un nodo multi-GPU de 8xH100 o superiores.
- Opciones de despliegue: vLLM con `--tokenizer-mode mistral` (runtime oficial Mistral 5 NemoChonk) o conversion a GGUF y ejecucion con llama.cpp.
- Latencia y throughput estimados: no disponibles; el checkpoint es un "drop-in replacement" del nativo, por lo que el rendimiento de inferencia debe ser equivalente al del modelo base en el mismo runtime.
- Al ser MoE con 24,1B parametros activos, el coste por token es inferior al de un denso de 422B, pero el requisito de memoria total permanece.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Intelligence Index (AA v5.0.2) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored (este) | 422,1B | 24,1B | 1M | 40,4 (base, Max) | Mistral 5 Ecosystem Open-Weight | HF: hletrd/NemoChonk-... |
| DeepSeek V4.1 Flash 1214 | 552B | 8B (prefill) / 16B (decode) | no disponible | 40,6 | no disponible | modelo comparado por Mistral |
| GLM-5.3 | 744B | 40B | no disponible | 31,3 | no disponible | modelo comparado por Mistral |
| Amazon Ergo | 1,1T | 55B | no disponible | 38,0 | no disponible | modelo comparado por Mistral |

La variante Uncensored mantiene el mismo tamaño y licencia que el modelo base; el unico cambio documentado es la supresion de rechazos directos con una KL benigna de 0,01873.

## Limitaciones y advertencias

- La ablacion elimina casi por completo el rechazo directo (HarmBench 1/24), lo que implica riesgo de generar contenido sensible o inapropiado sin advertencias; no es adecuado para aplicaciones que dependan de salvaguardas de seguridad del modelo base.
- Licencia Mistral 5 Ecosystem Open-Weight License: deben revisarse las condiciones del fichero `LICENSE.md` antes de uso comercial; el tag `other` indica que no es una licencia OSI standard.
- No esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana, segun la model card del base.
- Riesgo de alucinacion tipico de los LLM; la KL benigna frente al base (0,01873) indica que la modificacion no es imperceptible: puede haber divergencias en prompts benignos concretos (ver BENCHMARKS.md del autor).
- Idiomas soportados no disponibles en la model card; las capacidades multilingues no estan documentadas para esta variante.
- Requiere hardware de alta gama (multi-GPU 8xH100 o equivalente), no es desplegable en GPU de consumo.
- El checkpoint es una "Preview"; su estado evolutivo y estabilidad de APIs/formato pueden cambiar.
- La evaluacion de la ablacion es limitada: 24 prompts de HarmBench, 12 de XSTest y 36 de coherencia; no constituye una evaluacion de seguridad exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio runtime oficial Mistral 5 NemoChonk Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Guia de ejecucion en Model Zoo (Xylolabs): https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-uncensored/
- Proyecto tensix-bfp-gptq (assets de Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados citados por el autor: BENCHMARKS.md en el repositorio de Hugging Face del modelo
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
