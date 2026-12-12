# ExclusiveMovies/Mistral-Large-4-1T-A52B

## Resumen

Mistral Large 4 (nombre interno "Le Chonk") es un modelo de lenguaje nativamente multimodal desarrollado por Mistral AI, con aproximadamente 1 billon de parametros totales y 52 mil millones de parametros activos por token. Se trata de un Mixture-of-Experts (MoE) de grano fino que unifica en un unico conjunto de pesos el seguimiento de instrucciones, el razonamiento, la generacion de codigo y los flujos de trabajo agenticos, aceptando entrada de texto e imagen y produciendo salida de texto.

El modelo fue entrenado desde cero en 3800 GPU NVIDIA Grace Blackwell en los centros de datos propios de Mistral en Europa, y destaca especialmente en cargas de trabajo de ciberseguridad, finanzas y derecho, ademas de mostrar un rendimiento puntero en grounding visual entre los modelos de pesos abiertos. Incorpora una ventana de contexto de 1 millon de tokens y fluidez nativa en mas de 160 idiomas, incluidos todos los idiomas oficiales de la Union Europea.

Es relevante ahora porque representa el mayor esfuerzo de Mistral hasta la fecha en la categoria de pesos abiertos, con un checkpoint que incluye una cabeza de decodificacion especulativa DSpark embebida y una variante cuantizada NVFP4 para GPU Blackwell. La licencia, Mistral Ecosystem Open-Weight License, permite uso comercial y no comercial, con la excepcion de operar un negocio de Model-as-a-Service, que requiere licencia comercial separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer con encoder de vision estilo Pixtral |
| Parametros totales | ~1 billon (1T) |
| Parametros activos | ~52B por token (49B en expertos + embeddings y capas de salida) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | FP8, NVFP4 (checkpoint oficial), GGUF via llama.cpp |
| Idiomas soportados | 160+ idiomas; lista declarada: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl |
| Licencia | Mistral Ecosystem Open-Weight License (basada en MIT, con restriccion para Model-as-a-Service) |
| Formato de pesos | safetensors (repo de 1060,6 GB), NVFP4, GGUF |

## Arquitectura y entrenamiento

Mistral Large 4 es un MoE de grano fino con 128 expertos enrutados, de los cuales se activan 4 por token, mas 1 experto compartido. La multimodalidad se resuelve con un encoder de vision de estilo Pixtral entrenado para manejar tamanos y relaciones de aspecto variables, con salida exclusivamente de texto. El checkpoint incorpora una cabeza de decodificacion especulativa DSpark embebida, lo que permite acelerar la inferencia sin necesidad de un modelo borrador separado.

El entrenamiento se realizo desde cero sobre 3800 GPU NVIDIA Grace Blackwell en infraestructura propia de Mistral en Europa. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset, ni confirma explicitamente el uso de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. El modelo expone un parametro de esfuerzo de razonamiento configurable por peticion (low, medium, high, con high por defecto), lo que sugiere un entrenamiento orientado a modos de razonamiento adaptativos.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables por peticion: low, medium y high (por defecto).
- Vision: analisis de imagenes, graficos, dibujos tecnicos y documentos, con grounding visual de referencia entre modelos de pesos abiertos.
- Codigo y flujos agenticos de programacion, con buen rendimiento por token consumido.
- Function calling nativo, salida JSON y cumplimiento estricto de esquemas JSON.
- Soporte de agentes y razonamiento multi-paso mediante el modo de razonamiento alto.
- Multilingue nativo en mas de 160 idiomas, con cobertura completa de los idiomas oficiales de la UE.
- Alta adherencia a system prompts.
- Especializacion en ciberseguridad, finanzas y derecho, rechazando peticiones maliciosas.
- Capacidad de contexto largo de hasta 1 millon de tokens.

## Casos de uso

- Agentes de programacion en produccion: el modelo puede integrarse en pipelines de CI/CD y herramientas de desarrollo para tareas de refactorizacion, generacion de tests y correccion de errores, con un coste por tarea reducido gracias a su eficiencia en tokens (47 % menos que el lider de pesos abiertos segun la model card).
- Analisis de documentos legales y contractuales: su ventana de 1M tokens permite procesar expedientes completos y su especializacion en derecho lo hace adecuado para extraccion de clausulas, resumen y deteccion de riesgos.
- Ciberseguridad defensiva: triaje de alertas, analisis de logs extensos y asistencia en respuesta a incidentes, con rechazo de peticiones maliciosas integrado.
- Analisis financiero: procesamiento de informes anuales, estados financieros y graficos, combinando vision y contexto largo para extraer metricas y generar resumenes.
- Atencion al cliente multilingue: conversaciones multi-turno en mas de 160 idiomas con contexto largo y adherencia estricta a system prompts para mantener la politica de la empresa.
- Automatizacion de flujos con herramientas: orquestacion de APIs mediante function calling y salida JSON validada contra esquema, util en integraciones empresariales y RPA.
- Analisis de documentos tecnicos con imagenes: interpretacion de planos, diagramas y capturas junto con texto asociado, aprovechando el encoder de vision para tamanos variables.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia comparativa |
|---|---|---|
| Artificial Analysis Coding Agent Index | 48 % | Practicamente empatado con GLM-5.3, usando 47 % menos tokens por tarea |
| Artificial Analysis Intelligence Index v5 | 26 | El mas alto entre modelos de pesos abiertos occidentales; los lideres chinos puntuan mas alto en este indice agregado |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar; la model card remite al blog y al informe tecnico para mas datos, especialmente en ciberseguridad, finanzas y derecho.

## Requisitos de hardware

- El checkpoint en safetensors ocupa 1060,6 GB, por lo que la inferencia en precision completa requiere multiples GPU de gran memoria (varios nodos con H100 o B200/Grace Blackwell).
- Existe un checkpoint NVFP4 oficial orientado a GPU Blackwell, con menor huella de memoria y mayor velocidad de inferencia manteniendo el rendimiento; es la opcion recomendada para despliegue en B200.
- FP8 esta soportado y es adecuado para H100 y GPU con soporte de FP8.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en ninguna configuracion razonable; las versiones GGUF via llama.cpp permiten ejecucion en CPU o con offloading, pero con latencia muy elevada para 1T de parametros.
- Opciones de despliegue: vLLM, SGLang, transformers, llama.cpp y la API de Mistral como `mistral-large-4`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la decodificacion especulativa DSpark embebida esta pensada para mejorar el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral Large 4 1T-A52B | ~1T totales, ~52B activos | 1M | Coding Agent Index 48 %; Intelligence Index v5 26 | Mistral Ecosystem Open-Weight License | Pesos abiertos + API |
| GLM-5.3 | no disponible | no disponible | Coding Agent Index ~48 % (empatado, mas tokens por tarea) | no disponible | no disponible |
| Modelos de pesos abiertos chinos lideres en Intelligence Index v5 | no disponible | no disponible | Puntuacion superior a 26 en el indice agregado | no disponible | no disponible |

Los datos de los modelos comparables no estan detallados en la informacion proporcionada; solo se dispone de las referencias cualitativas de la model card.

## Limitaciones y advertencias

- La licencia es "other" (Mistral Ecosystem Open-Weight License): permite uso comercial y no comercial, pero operar un negocio de Model-as-a-Service requiere licencia comercial separada con Mistral.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas concretas en la informacion disponible.
- Sesgos conocidos: no documentados en la model card.
- El modelo solo produce salida de texto; la vision es unicamente de entrada.
- El rendimiento en el indice agregado de inteligencia es inferior al de los principales modelos de pesos abiertos chinos, aunque superior en codigo y ciberseguridad.
- El despliegue en precision completa exige infraestructura multi-GPU de gama alta; no es viable en hardware de consumo.
- La fecha de creacion del repositorio (2026-10-29) y el tamano del repo deben verificarse antes de un despliegue en produccion.
- El autor del repositorio en Hugging Face es "ExclusiveMovies", no la organizacion oficial de Mistral; conviene confirmar la procedencia de los pesos antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/Mistral-Large-4-1T-A52B
- Blog oficial: https://mistral.ai/news/mistral-large-4-oss/
- Informe tecnico: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/assets/technical_report.pdf
- Checkpoint NVFP4: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B-NVFP4
- Documentacion de la API: https://docs.mistral.ai/models/mistral-large-4-0
- Galeria de demos: https://mistralai-ml4-le-chonk-gallery.hf.space/
- Mistral Vibe (agente de programacion): https://github.com/mistralai/mistral-vibe
- Licencia: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/LICENSE
