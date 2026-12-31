# EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX

## Resumen

NemoChonk-Flash 422B-A24B-Preview-TrellisMX es una cuantizacion del modelo multimodal Mistral `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario EspenJD. Se trata de un modelo de mezcla de expertos (MoE) con 422.000 millones de parametros totales y 24.000 millones activos por token, orientado a tareas de imagen-texto (pipeline `image-text-to-text`), con decodificacion especulativa integrada (drafter incluido). La cuantizacion emplea el formato propietario TrellisMX P8 y esta disenada para ejecutarse completamente en la VRAM de dos GPU NVIDIA Blackwell de 96 GB.

El interes de esta variante radica en hacer viable en hardware de estacion de trabajo un modelo de 422B con vision, drafter integrado y mas de 1,5 millones de tokens de cache KV. Los pesos solo son compatibles con el motor HyperFlare y una receta especifica; no cargan en Transformers, vLLM, SGLang ni llama.cpp.

La calidad reportada por el autor muestra una divergencia KL media de 0,0157 frente al modelo original en respuestas generadas, con un 96,7 % de coincidencia en el token top, y una perdida media practicamente nula en un conjunto de cinco benchmarks (90,0 % frente a 89,9 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con capas Gated DeltaProduct; incluye drafter para decodificacion especulativa y codificador de vision |
| Parametros totales | 422B (denominacion del modelo base) |
| Parametros activos | 24B (denominacion del modelo base) |
| Longitud de contexto | No disponible de forma explicita; capacidad de cache KV superior a 1,5 millones de tokens |
| Tipos de cuantizacion | TrellisMX P8 (2,5, 3 o 4 bits por experto, media de 2,83 bits) en 18.944 expertos enrutados y drafter; MXFP8 de 8 bits con redondeo GPTQ en expertos compartidos, capas densas FFN y proyecciones query/output de atencion; sin cuantizar: capas Gated DeltaProduct, proyecciones latentes, routers, codificador de vision, embeddings y cabeza de salida |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | TrellisMX P8 / MXFP8, solo compatible con HyperFlare; dividido para 2 GPU en `trellismx_tp2/` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 422B parametros totales y 24B activos con un drafter incorporado para decodificacion especulativa y un codificador de vision. La arquitectura combina capas de atencion con capas Gated DeltaProduct, expertos enrutados y expertos compartidos, ademas de capas densas feed-forward. La cuantizacion aplica bits variables segun la importancia de cada experto, con asignacion independiente por capa; en cinco capas se eliminan neuronas muertas (pesos exactamente cero en el original) sin alterar la salida. La calibracion utiliza conversaciones reales en el formato de chat del propio modelo, con modo de razonamiento, llamadas a herramientas y documentos largos. Tras cuantizar, se ajusto brevemente tanto los pesos sin cuantizar como los de 8 bits para aproximarlos de nuevo al modelo original, con el resultado fusionado en el checkpoint.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO del modelo base en la informacion proporcionada. Tampoco se detalla el mecanismo interno del drafter ni el esquema de cuantizacion TrellisMX P8 mas alla de lo indicado.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) y esfuerzo de razonamiento configurable.
- Entrada multimodal image-text-to-text: procesa imagenes junto con texto.
- Llamadas a herramientas (tool calling / function calling), con 77,8 % en BFCL live de un turno.
- Seguimiento de instrucciones estricto: 94,3 % en IFEval strict.
- Razonamiento matematico: 97,9 % en GSM8K (1.319 problemas, temperatura 0).
- Programacion competitiva: 96,4 % en LiveCodeBench (AtCoder 2025).
- Conocimiento y ciencias: 91,0 % en MMLU-Pro y 90,4 % en GPQA Diamond.
- Recuperacion de informacion en contextos largos: localizacion de hechos y sumas en textos de hasta 945K tokens (500 de 500 correctas en el caso de 8K y 5 de 5 en textos de 107K a 945K).
- Decodificacion especulativa nativa mediante drafter integrado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto muy largo gracias a la cache KV de mas de 1,5 millones de tokens, con modo de pensamiento y llamadas a herramientas para consultar sistemas internos.
- Analisis de documentos extensos: extraccion de hechos, resumes y sumas sobre textos de cientos de miles de tokens, terreno validado en las pruebas del autor (hasta 945K tokens).
- Generacion de codigo en produccion: integracion en pipelines de CI/CD mediante tool calling y soporte de instrucciones estrictas, con un 96,4 % en LiveCodeBench.
- Agentes de razonamiento multi-paso: tareas que requieren planificacion, llamadas a herramientas y esfuerzo de razonamiento alto, aprovechando el drafter integrado para reducir latencia.
- Asistentes con vision: pipelines image-text-to-text como soporte tecnico sobre capturas de pantalla, analisis de diagramas o documentacion escaneada.
- Investigacion cientifica asistida: preguntas de dominio cientifico (90,4 % en GPQA Diamond) con acceso a literatura extensa en el contexto.
- Evaluacion de cuantizaciones y motores de inferencia: el repositorio sirve como caso de estudio reproducible de cuantizacion agresiva de MoE con metricas de KL y pruebas de equivalencia.

## Benchmarks y rendimiento

Comparacion con el modelo original (mismas preguntas, esfuerzo de razonamiento alto, temperatura 1; el original ejecutado en la API de Mistral, con `min_p` 0 en la cuantizacion):

| Tarea | Preguntas | Esta cuantizacion | Original | Diferencia (IC 95 %) |
|---|---:|---:|---:|---:|
| Tool calls (BFCL live, un turno) | 500 | 77,8 % | 75,2 % | +2,6 (+0,4 a +4,8) |
| Seguimiento de instrucciones (IFEval strict) | 541 | 94,3 % | 93,9 % | +0,4 (-1,5 a +2,2) |
| Conocimiento (MMLU-Pro, muestra) | 600 | 91,0 % | 90,5 % | +0,5 (-1,0 a +2,2) |
| Ciencia (GPQA Diamond) | 198 | 90,4 % | 92,4 % | -2,0 (-5,1 a +1,0) |
| Programacion (LiveCodeBench, AtCoder 2025) | 112 | 96,4 % | 97,3 % | -0,9 (-4,5 a +2,7) |
| Media de las cinco | 1.951 | 90,0 % | 89,9 % | +0,1 (-1,1 a +1,3) |

Divergencia KL frente al original, token a token:

| Comparacion | Tokens | KL media (IC 95 %) | KL mediana | Mismo token top |
|---|---:|---:|---:|---:|
| Respuestas del original, solo pesos | 134.415 | 0,0157 (0,0124 a 0,0193) | 0,0003 | 96,7 % |
| Respuestas del original, en servidor real | 21.000 | 0,0178 (0,0140 a 0,0219) | 0,0003 | 96,2 % |
| Articulos de Wikipedia, solo pesos | 40.940 | 0,0476 (0,0433 a 0,0523) | 0,0135 | 92,1 % |
| Prompts y listas de herramientas, solo pesos | 68.341 | 0,49 (0,46 a 0,52) | 0,0658 | 76,3 % |

Pruebas solo de esta cuantizacion (sin comparativa con el original):

| Prueba | Resultado |
|---|---|
| GSM8K, 1.319 problemas, temperatura 0 | 97,9 % (IC 95 %: 96,9 a 98,5 %) |
| Tool calls, 92 escenarios (tool-eval-bench) | 95 de 100 puntos |
| Tres hechos y una suma en texto de 8K, 500 repeticiones | 500 de 500 correctas |
| Cinco codigos ocultos en textos de 107K, 231K, 562K y 945K tokens | Todos encontrados |

La perplejidad de las respuestas es 1,44 para el original y 1,46 para esta cuantizacion. El autor advierte que la ventaja en tool calls no indica superioridad, ya que dos tercios de las diferencias son de redaccion o valores opcionales.

## Requisitos de hardware

- VRAM: el modelo completo ocupa 181 GB en disco, disenado para ejecutarse integramente en 2 GPU de 96 GB (192 GB de VRAM en total).
- GPU recomendadas: NVIDIA Blackwell de 96 GB; probado en una RTX PRO 6000 Blackwell Workstation Edition junto con una Max-Q Workstation Edition. Solo se soporta la configuracion de dos GPU (`trellismx_tp2/`).
- GPU de consumo: no cabe en GPU de consumo.
- Despliegue: exclusivamente con HyperFlare (https://github.com/NVIDIA/hyperflare-inference) y la receta https://github.com/EspenJD/hyperflare-recipes (rama `nemochonk-flash`). El paquete preparado `EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX-FLARE` no requiere Python ni compilacion de kernels. Transformers, vLLM, SGLang y llama.cpp no son compatibles.
- Configuracion sugerida en la receta: `--max-concurrency 16 --image-concurrency 2 --prefill-chunk-size 3200`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisitos de entorno: Linux (paquetes indicados para Ubuntu 24.04), toolkit de CUDA y ambas GPU libres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash 422B (original, Mistral) | 422B totales / 24B activos | No disponible | 89,9 % media en el conjunto de cinco tareas; api Mistral | mistral-5-ecosystem-open-weight-license (no confirmado) | API y Hugging Face |
| NemoChonk-Flash 422B TrellisMX (esta ficha) | 422B / 24B activos | Cache KV > 1,5M tokens | 90,0 % media; KL 0,0157 | mistral-5-ecosystem-open-weight-license | Hugging Face, 57 descargas, 0 likes |
| NemoChonk-Flash 422B TrellisMX-FLARE (paquete) | Igual que la anterior | Igual que la anterior | Igual que la anterior | Igual que la anterior | Hugging Face (paquete preparado) |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad muy restringida: los pesos solo cargan en HyperFlare con la receta indicada; no funciona en Transformers, vLLM, SGLang ni llama.cpp.
- Topologia fija: solo se soporta la ejecucion en dos GPU; el repositorio esta dividido en `trellismx_tp2/` y no se admiten otros numeros de GPU.
- Licencia: `mistral-5-ecosystem-open-weight-license` (etiquetada como "other"); deben revisarse las condiciones para uso comercial en el archivo LICENSE.md del repositorio.
- Riesgo de alucinacion: el modelo original puede alucinar y la cuantizacion introduce divergencias con KL medio de 0,49 en prompts y listas de herramientas (el peor caso medido), con solo un 76,3 % de coincidencia en el token top.
- Perdida no cuantificable fuera del conjunto evaluado: el autor indica que la prueba detectaria una perdida media de 2 puntos, no de 1, y los conjuntos individuales son menos precisos.
- Idiomas: no se especifican los idiomas soportados.
- Advertencia operativa del autor: las pruebas se realizaron con una combinacion concreta de dos tarjetas Blackwell; el texto sobre dos tarjetas iguales queda cortado en la model card.
- El modelo base se encuentra en estado Preview.
- La cuantizacion no replica exactamente el comportamiento de tool calling del original: parte de las diferencias son de redaccion o valores opcionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Paquete preparado FLARE: https://huggingface.co/EspenJD/NemoChonk-Flash-422B-A24B-Preview-TrellisMX-FLARE
- Motor HyperFlare: https://github.com/NVIDIA/hyperflare-inference
- Recetas HyperFlare (rama `nemochonk-flash`): https://github.com/EspenJD/hyperflare-recipes
- Notas de la receta: https://github.com/EspenJD/hyperflare-recipes/blob/nemochonk-flash/docs/models/mistral.md
- Detalles de pruebas: TESTS.md (en el repositorio del modelo)
- Licencia: LICENSE.md (en el repositorio del modelo)
