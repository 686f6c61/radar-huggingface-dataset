# mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-i1-GGUF

## Resumen

oathbreaker-qwen4-35b-a3b-abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo oathbreaker-qwen4-35b-a3b-abliterated, publicado por el usuario mradermacher en Hugging Face. Se trata de una variante "abliterated" (es decir, con las capas de rechazo eliminadas mediante tecnicas de ablation) de un supuesto modelo Qwen4 de 35B de parametros totales con 3B activos, lo que sugiere una arquitectura de mezcla de expertos (MoE). El repositorio contiene unicamente los pesos cuantizados, generados con el metodo de cuantizacion por imatrix de llama.cpp.

La relevancia de esta ficha es limitada: el repositorio no incluye model card descriptiva, no declara licencia, no especifica idiomas soportados y no aporta informacion sobre entrenamiento, benchmarks ni capacidades. Ademas, los metadatos de parametros del repositorio (97.310.637) no concuerdan con el nombre del modelo (35B-A3B), lo que apunta a que el dato de safetensors corresponde a otro artefacto o a un error de publicacion. Todo ello obliga a tratar el modelo con cautela y a verificar la fuente original antes de cualquier uso en produccion.

El modelo se distribuye exclusivamente como ficheros GGUF, pensados para inferencia local con llama.cpp y herramientas compatibles (Ollama, LM Studio, etc.). No hay evidencia de publicacion de resultados de evaluacion ni de documentacion tecnica adicional en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE con 35B totales y 3B activos; sin confirmar) |
| Parametros totales | 35B segun el nombre del modelo; el metadato safetensors del repo indica 97.310.637 (dato inconsistente) |
| Parametros activos | 3B segun el nombre del modelo (no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones weighted/imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens procesados ni las tecnicas de alineacion (RLHF, DPO u otras) empleadas en el modelo base. El nombre indica una variante "abliterated", una tecnica que consiste en identificar y neutralizar las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder ante ciertos contenidos. Este proceso se aplica habitualmente sobre el modelo ya entrenado y no requiere reentrenamiento completo, pero degrada potencialmente la calibracion y la seguridad del modelo original.

La cuantizacion se ha realizado con el metodo de imatrix de llama.cpp (segun las etiquetas del repositorio), que calcula una matriz de importancia a partir de un corpus de calibracion para asignar mas bits a los pesos mas relevantes. El repositorio incluye un amplio conjunto de cuantizaciones desde IQ1_S hasta Q6_K, lo que permite ajustar el equilibrio entre calidad y tamano en disco. No hay informacion sobre el corpus de calibracion ni sobre la perdida de calidad respecto al modelo en punto flotante.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no hay documentacion que la confirme.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision: no disponible; el repositorio no incluye proyector multimodal (skip_mmproj vacio).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Efecto de la ablation: se espera una reduccion de los rechazos ante peticiones sensibles, sin garantia de que el resto de capacidades se mantenga intacta.

## Casos de uso

- Inferencia local en equipos de sobremesa: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo con llama.cpp u Ollama en GPUs consumer con suficiente VRAM, aunque el tamano real de 35B totales limita el despliegue a configuraciones de gama alta o a ejecucion en CPU con RAM abundante.
- Experimentacion con modelos sin capas de rechazo: util para investigadores que estudian el comportamiento de modelos abliterated y comparan respuestas frente a la version original.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece una matriz completa de cuantizaciones (desde IQ1 hasta Q6_K) que permite medir la degradacion de calidad en funcion del numero de bits.
- Prototipado offline y privacidad: al ejecutarse en local, el modelo no envia datos a terceros, lo que resulta adecuado para pruebas con datos sensibles en entornos controlados.
- Pruebas de red teaming y evaluacion de seguridad: permite analizar como responde un modelo sin alineacion de rechazo ante prompts adversarios, siempre dentro de un marco etico y legal.
- Integracion en pipelines de generacion de texto por lotes: mediante llama.cpp o servidores compatibles con la API de OpenAI, para tareas de procesamiento masivo donde la calidad del modelo base sea suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision al no confirmarse el tamano real del modelo. Como referencia orientativa para un modelo de 35B totales: Q4_K_M requeriria del orden de 20-22 GB, Q5_K_M alrededor de 24-26 GB y Q6_K en torno a 28-30 GB; las cuantizaciones IQ2 e IQ3 quedarian por debajo de 15 GB, con perdida notable de calidad.
- GPU recomendadas: no disponibles de forma oficial. Para las cuantizaciones de mayor calidad se necesitarian GPUs con 24 GB o mas (RTX 3090, RTX 4090, A6000, A100 40/80 GB, H100). Las cuantizaciones bajas podrian caber en GPUs de 12-16 GB.
- Cabe en GPU consumer: probablemente si en RTX 3090/4090 con cuantizaciones Q4 o inferiores, sujeto a verificacion del tamano real.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de llama.cpp; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables verificables a partir de la informacion proporcionada, y el propio modelo base carece de documentacion publica en este repositorio.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre arquitectura, entrenamiento, licencia ni idiomas, lo que impide evaluar su idoneidad para uso comercial.
- Inconsistencia de metadatos: el numero de parametros del safetensors (97 millones) no coincide con el nombre del modelo (35B-A3B), lo que sugiere un error de publicacion o un artefacto distinto.
- Modelo abliterated: la eliminacion de las capas de rechazo incrementa el riesgo de generar contenido danino, ilegal o inapropiado; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no evaluado; se desconoce la fiabilidad factual del modelo base.
- Licencia no declarada: no se puede asumir permiso para uso comercial ni redistribucion.
- Idiomas no declarados: se desconoce el soporte multilingue real.
- Cuantizaciones muy bajas (IQ1, IQ2): degradacion significativa de calidad; no recomendadas para tareas que requieran precision.
- Fecha de publicacion futura en los metadatos (2026-12-09), lo que impide verificar la procedencia y autenticidad del modelo.
- Sin benchmarks ni evaluaciones de seguridad publicadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-i1-GGUF
- Modelo base referenciado: https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated
