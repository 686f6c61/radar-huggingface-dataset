# mradermacher/IteraCoder-9B-Adaptive-i1-GGUF

## Resumen

IteraCoder-9B-Adaptive-i1-GGUF es la version cuantizada en formato GGUF, generada por mradermacher, del modelo IteraCoder-9B-Adaptive de IteraCompute. Se trata de un modelo de 9.000 millones de parametros orientado a programacion, agentes SWE (software engineering agents), uso de herramientas (tool calling / function calling) y razonamiento adaptativo, construido sobre la arquitectura Qwen 3.5 segun las etiquetas de la model card.

El modelo base se ha afinado con LoRA sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO, que combina SFT y ORPO (Odds Ratio Preference Optimization) para alinear el comportamiento agente. La model card lo etiqueta como multimodal y menciona MTP (multi-token prediction), aunque no se detallan los detalles tecnicos de dichas capacidades.

Esta variante i1-GGUF ofrece cuantizaciones con imatrix (pesos ponderados) en un rango muy amplio, desde IQ1_S (3,1 GB) hasta Q6_K (7,7 GB), lo que permite desplegar el modelo en GPUs de consumo y en entornos con memoria limitada mediante llama.cpp, Ollama o servidores compatibles con GGUF. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen 3.5 (segun etiquetas de la model card); detalles internos no disponibles |
| Parametros totales | 9B (denominacion del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como perteneciente a la familia Qwen 3.5 (etiquetas `qwen3.5` y `qwen3_5`), sin especificar el numero de capas, dimensiones ocultas, mecanismo de atencion ni otros detalles estructurales. El modelo se presenta como multimodal y con soporte de MTP (multi-token prediction), pero no se documenta como se implementan estas capacidades ni que modulos adicionales requieren (por ejemplo, ficheros mmproj para la parte visual, que se distribuyen en el repositorio estatico).

El ajuste se realizo mediante LoRA sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO, que combina datos de SFT para comportamiento agente y ORPO para alineacion por preferencias. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros. Las etiquetas indican especializacion en codigo, agentes SWE, uso de herramientas y razonamiento adaptativo, pero no se detalla en que consiste dicho razonamiento adaptativo.

Esta variante i1-GGUF ha sido generada por mradermacher aplicando cuantizacion con imatrix (matriz de importancia) para mejorar la calidad de las cuantizaciones de baja precision. El repositorio incluye el fichero imatrix para que terceros puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de codigo y asistencia a la programacion, con especializacion declarada en tareas de tipo SWE-agent.
- Tool calling y function calling, segun las etiquetas del modelo.
- Comportamiento agente y razonamiento multi-paso, derivado del entrenamiento SFT/ORPO sobre datos de agentes.
- Razonamiento adaptativo (adaptive-reasoning): la model card no detalla el mecanismo concreto.
- Capacidades multimodales declaradas (etiqueta `multimodal`); los ficheros mmproj, si existen, estan en el repositorio estatico.
- Soporte de MTP (multi-token prediction) segun etiquetas; sin detalles tecnicos.
- Capacidades multilingues limitadas a ingles y chino.
- Formato conversacional (etiqueta `conversational`).

## Casos de uso

- Agentes de resolucion de incidencias de software (SWE-agent): el modelo puede integrarse en pipelines que reciben un issue o un fallo de test, exploran el repositorio mediante tool calling y proponen parches. Su entrenamiento especifico en datos de agentes SWE lo hace adecuado para este flujo.
- Asistente de programacion en IDE: con cuantizaciones Q4_K_M (5,9 GB) o Q5_K_M (6,8 GB) puede ejecutarse en local en una GPU de consumo y ofrecer autocompletado, explicacion de codigo y refactorizacion en ingles y chino.
- Automatizacion de CI/CD con function calling: el modelo puede invocar herramientas (ejecutar tests, consultar logs, abrir PRs) en un bucle de razonamiento multi-paso para tareas de mantenimiento repetitivo.
- Despliegue en entornos con memoria limitada: las cuantizaciones IQ2/IQ3 (3,4-5,3 GB) permiten servir el modelo en GPUs de 6-8 GB o incluso en CPU con llama.cpp, a costa de perdida de calidad.
- Generacion de codigo en produccion con servidores GGUF: compatible con endpoints tipo OpenAI (etiqueta `endpoints_compatible`), puede servirse con llama.cpp server u Ollama para integrarse en aplicaciones existentes.
- Evaluacion de modelos y experimentacion en investigacion: el rango completo de cuantizaciones y el fichero imatrix facilitan estudios de degradacion por cuantizacion en tareas de codigo y agentes.
- Prototipado de asistentes tecnicos bilingues (ingles/chino) para documentacion y soporte de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - i1-IQ1_S / IQ1_M: 3,1-3,2 GB.
  - i1-IQ2_XXS a IQ2_M: 3,4-3,9 GB.
  - i1-Q2_K a IQ3_M: 4,0-4,7 GB.
  - i1-Q3_K_M a Q3_K_L: 4,9-5,3 GB.
  - i1-IQ4_XS a Q4_K_M: 5,5-5,9 GB (recomendado Q4_K_M por equilibrio tamano/velocidad/calidad).
  - i1-Q5_K_S / Q5_K_M: 6,6-6,8 GB.
  - i1-Q6_K: 7,7 GB.
- GPU recomendadas: no hay datos especificos del autor. Por tamano de pesos, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090); las cuantizaciones IQ2/IQ3 pueden caber en GPUs de 6-8 GB. Para despliegue en servidor con contexto largo, A100/H100 o GPUs de 24 GB o mas dan margen para KV cache.
- Cabe en GPU de consumo: si, en el rango Q4_K_M (5,9 GB) o inferior en GPUs de 8 GB o mas; las cuantizaciones IQ2/IQ3 en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con endpoints OpenAI (etiqueta `endpoints_compatible`); vLLM y TGI no soportan GGUF de forma nativa, por lo que para esos motores habria que usar el modelo base en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones detalladas (contexto, arquitectura interna) que permitan una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, se situa en la categoria de modelos de ~9B especializados en codigo y agentes con licencia permisiva (Apache 2.0), pero no se han publicado benchmarks en la informacion disponible para comparar con modelos como Qwen2.5-Coder-7B, DeepSeek-Coder-V2-Lite o CodeLlama-7B.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| IteraCoder-9B-Adaptive (i1-GGUF) | 9B (no verificado) | No disponible | Apache 2.0 | GGUF en HF |
| Alternativas de ~7-9B para codigo | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado principalmente en ingles y chino, el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no evaluado; como modelo de codigo y agentes, puede generar APIs, funciones o rutas de ficheros inexistentes, por lo que conviene validar sus salidas en produccion.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; la longitud de contexto no esta disponible, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base (IteraCompute/IteraCoder-9B-Adaptive) y del dataset de entrenamiento.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor las marca como "for the desperate" o "very low quality". Para produccion se recomienda Q4_K_M o superior.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el; las cifras de VRAM de esta ficha se basan en el tamano de los ficheros GGUF.
- Las capacidades multimodales y MTP se declaran en etiquetas pero no se documentan; los ficheros mmproj, si existen, estan en el repositorio estatico, no en este.
- El modelo es una cuantizacion de terceros (mradermacher), no la version oficial de IteraCompute; para maxima fidelidad usar el modelo base en safetensors.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/IteraCoder-9B-Adaptive-i1-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/IteraCoder-9B-Adaptive-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Vista general y lista de descargas: https://hf.tst.eu/model#IteraCoder-9B-Adaptive-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2
