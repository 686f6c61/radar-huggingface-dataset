# mradermacher/ferdowsi-9b-v1-i1-GGUF

## Resumen

`mradermacher/ferdowsi-9b-v1-i1-GGUF` es una coleccion de cuantizaciones GGUF del modelo base `ClueyLabs/ferdowsi-9b-v1`, publicada por el usuario mradermacher. No se trata de un modelo entrenado de nuevo, sino de una conversion a formatos GGUF (incluida la variante I1, generada con importance matrix) destinada a su uso en motores de inferencia local como llama.cpp, Ollama o similares.

El modelo subyacente tiene 9.197.093.888 parametros (aproximadamente 9.200 millones), lo que lo situa en la categoria de modelos de 9B. El repositorio ocupa 23,0 GB e incluye un amplio abanico de niveles de cuantizacion, desde IQ1_S hasta Q6_K, lo que permite ajustar el compromiso entre calidad y huella de memoria para distintos entornos de despliegue.

Su relevancia practica es la habitual en este tipo de publicaciones: facilita ejecutar un modelo de 9B en hardware de consumo o en servidores modestos sin depender del formato original de pesos. No obstante, la informacion disponible sobre el modelo base es muy limitada (sin datos de arquitectura, licencia, idiomas ni benchmarks), por lo que las evaluaciones de calidad deben hacerse directamente sobre la model card del repo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 23,0 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo subyacente (`ClueyLabs/ferdowsi-9b-v1`): no se especifica si es un transformer denso, un MoE, un modelo hibrido con SSM ni detalles sobre atencion, capas o dimensiones. Tampoco constan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

Lo unico verificable es el proceso de cuantizacion aplicado por el publicador: se trata de una conversion desde el formato Hugging Face original (`convert_type: hf`) mediante cuantizaciones ponderadas con importance matrix, indicadas por el sufijo `i1`. La model card menciona las etiquetas de configuracion `quantize_version: 2` y `output_tensor_quantised: 1`, propias de las herramientas de cuantizacion de llama.cpp.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` sugiere que el modelo base esta orientado o ajustado a dialogos multi-turno.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el modelo GGUF puede servirse a traves de endpoints compatibles con la API de inferencia.
- Cuantizacion con importance matrix: permite conservar mejor la calidad en niveles bajos como IQ2, IQ3 y Q4.
- Capacidades adicionales (razonamiento, codigo, matematicas, tool calling, vision, agentes, multilingue, thinking mode): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: el modelo puede cargarse en llama.cpp o Ollama a traves de los ficheros GGUF y ejecutarse en una GPU de gama alta con niveles Q4_K_M o Q5_K_M, o en CPU con cuantizaciones IQ2 o Q3 si la memoria es limitada.
- Chat conversacional en entornos con pocos recursos: con 9B parametros y cuantizaciones IQ2/IQ3, el modelo puede ejecutarse en GPUs de consumo con 8 a 12 GB de VRAM para tareas de dialogo general.
- Prototipos de asistentes offline: su uso con llama.cpp permite integraciones en aplicaciones de escritorio o embebidas sin conexion a servicios en la nube.
- Evaluacion y comparativa experimental: disponible en multiples cuantizaciones para medir el impacto de la compresion en calidad sobre un mismo modelo base.
- Servido con endpoints compatibles: permitiria exponer una API estilo OpenAI en un servidor interno si el modelo base esta ajustado para ello.
- Investigacion y desarrollo de tokenizadores o pipelines: util como referencia de cuantizacion de 9B para probar flujos de conversion con imatrix.
- Seleccion de cuantizacion para produccion: el abanico IQ/Q permite seleccionar el nivel que cumpla un presupuesto de memoria concreto antes de integrar el modelo en un servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, segun cuantizacion y carga de contexto): aproximadamente 4-6 GB para IQ2/IQ3, 6-7 GB para Q4_K_M, 8-10 GB para Q5_K_M/Q6_K, mas memoria adicional para la clave-valor segun la longitud de contexto, que no esta especificada.
- GPU recomendadas: cualquier GPU con 8-12 GB o mas de VRAM (RTX 4070, RTX 4080, RTX 4090) para cuantizaciones Q4_K_M o superiores; A100/H100 no son necesarias, pero permitirian mayor contexto y tasa de tokens.
- Encaje en GPU de consumo: si, con niveles IQ2/IQ3/IQ4 en tarjetas de 6-8 GB y con Q4_K_M/Q5_K_M en tarjetas de 10-16 GB; el tamaño exacto depende de la longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con endpoints OpenAI sobre GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos del modelo base (arquitectura, licencia, contexto ni benchmarks), por lo que no es posible comparar con modelos de ~9B de forma fiable. Los modelos comparables dependerian de la naturaleza del repo `ClueyLabs/ferdowsi-9b-v1`, que no esta descrito en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| mradermacher/ferdowsi-9b-v1-i1-GGUF | ~9,2B (total) | no disponible | no disponible | Publicado 2026-12-24 |
| ClueyLabs/ferdowsi-9b-v1 | ~9,2B (total) | no disponible | no disponible | Modelo base referenciado |
| Otros modelos GGUF ~9B | no disponible | no disponible | no disponible | No comparado por falta de datos |

## Limitaciones y advertencias

- Ausencia de informacion sobre licencia: no se indica en la informacion disponible si el modelo permite uso comercial, por lo que no deberia utilizarse en produccion sin verificar la licencia del repo base.
- Ausencia de datos de arquitectura y contexto: no se puede planificar el coste de memoria de clave-valor ni la viabilidad de tareas con contextos largos.
- Cuantizaciones IQ1/IQ2: los niveles mas bajos pueden degradar notablemente la calidad; no se han publicado evaluaciones de perdida de rendimiento.
- Riesgo de alucinacion: al no incluirse benchmarks ni descripcion del entrenamiento, no hay evidencia disponible sobre fiabilidad.
- Idioma: los idiomas soportados no estan confirmados; no se recomienda asumir buen rendimiento multilingue.
- Repositorio recien publicado: 0 descargas y 0 likes en la fecha de consulta, por lo que no existe validacion comunitaria del funcionamiento.
- Herramientas de conversion: los resultados dependen de la version de llama.cpp y del pipeline de imatrix empleado; validar siempre el fichero concreto elegido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ferdowsi-9b-v1-i1-GGUF
- Modelo base: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1
