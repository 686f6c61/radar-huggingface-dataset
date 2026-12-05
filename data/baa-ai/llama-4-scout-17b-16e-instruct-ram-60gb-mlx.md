# baa-ai/Llama-4-Scout-17B-16E-Instruct-RAM-60GB-MLX

## Resumen

Llama-4-Scout-17B-16E-Instruct-RAM-60GB-MLX es una version cuantizada en precision mixta del modelo meta-llama/Llama-4-Scout-17B-16E-Instruct, publicada por baa-ai (Black Sheep AI) en formato MLX para su ejecucion en hardware Apple Silicon. El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por Meta, con 17.000 millones de parametros activos y 16 expertos, disenado para tareas de instruccion, razonamiento y comprension multimodal. Esta version comprimida reduce el peso del modelo a 54 GB en disco (59,9 GB de repositorio) manteniendo una media de 4,3 bits por parametro.

La relevancia de esta ficha radica en que permite ejecutar un modelo de clase frontier en un unico equipo Apple Silicon con 64 GB o mas de memoria unificada, algo impensable con los pesos originales en BF16. La cuantizacion se realiza mediante un metodo propietario de Black Sheep AI que asigna anchos de bit por tensor segun analisis de sensibilidad y optimizacion con restriccion de presupuesto, sin necesidad de datos de calibracion. El resultado declarado es una perplejidad mediana de 7,3206 en WikiText-2.

La licencia es la Llama 4 Community License, lo que condiciona el uso comercial. El modelo no incluye en su model card informacion sobre idiomas soportados, benchmarks de tareas ni pipeline de inferencia, por lo que varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), modelo base Llama 4 Scout |
| Parametros totales | 108.641.793.536 (108,6 mil millones) |
| Parametros activos | 17 mil millones (17B, segun denominacion del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Precision mixta MLX, media de 4,3 bits por parametro, asignacion por tensor |
| Idiomas soportados | no disponible |
| Licencia | Llama 4 Community License (license: other, license_name: llama4) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano en disco | 54 GB (59,9 GB de repositorio) |
| Perplejidad WikiText-2 (mediana) | 7,3206 |
| Hardware objetivo | Apple Silicon con memoria unificada de 60 GB o superior |

## Arquitectura y entrenamiento

El modelo base Llama 4 Scout emplea una arquitectura transformer con capas de Mixture of Experts: 16 expertos enrutados por token, de los cuales se activan 17.000 millones de parametros sobre un total de 108,6 mil millones. Esta relacion de activacion (aproximadamente 1:6,4) permite obtener capacidad de un modelo grande con coste computacional de uno mediano en cada pasada. La model card de esta version cuantizada no detalla la composicion del dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card de Meta, que no se incluye en la informacion proporcionada.

La innovacion tecnica de esta publicacion concreta es el metodo de cuantizacion de Black Sheep AI: asignacion de ancho de bit por tensor mediante analisis de sensibilidad y optimizacion con restriccion de presupuesto, sin datos de calibracion. Esto contrasta con cuantizaciones uniformes de 4 bits y busca preservar las capas mas sensibles a mayor precision. El resultado es una media de 4,3 bits y un tamano de 54 GB que cabe en equipos con 64 GB de memoria unificada. No se documentan en la informacion disponible innovaciones adicionales como decodificacion especulativa o atencion lineal especifica de esta version.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Instruct.
- Capacidades multimodales (vision) del modelo base Llama 4 Scout, segun la denominacion del modelo original; la model card de esta cuantizacion no las detalla.
- Soporte de tool calling y function calling, propio del modelo base Instruct; no verificado en esta version cuantizada.
- Razonamiento multi-paso y uso como agente, sujeto a la preservacion de capacidades tras la cuantizacion.
- Generacion de codigo y matematicas, capacidades tipicas del modelo base; sin benchmarks publicados en esta ficha.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac Studio o MacBook Pro con 64 GB o mas de memoria unificada: el modelo cabe en memoria y permite ejecutar un MoE de 108,6 mil millones de parametros totales sin GPU dedicada, usando MLX como runtime nativo de Apple Silicon.
- Asistente de codigo en entorno local: al ejecutarse en el propio equipo, el codigo del usuario no sale del dispositivo, lo que encaja en equipos con politicas estrictas de confidencialidad.
- Procesamiento de documentos sensibles en sectores regulados: la ejecucion local y la licencia Llama 4 permiten desplegar el modelo en infraestructura propia para resumir o extraer informacion de contratos, informes medicos o expedientes, siempre que se cumpla la licencia.
- Prototipado rapido de agentes con tool calling: la ventana de contexto del modelo base (no confirmada en esta version) y el soporte de function calling permiten construir pipelines de agentes en local antes de moverlos a produccion.
- Investigacion y evaluacion de tecnicas de cuantizacion: el modelo sirve como referencia para comparar perplejidad y calidad frente a cuantizaciones uniformes de 4 bits, dado que publica la metrica WikiText-2.
- Generacion aumentada por recuperacion (RAG) en local: combinado con una base vectorial en el mismo equipo, permite construir un asistente sobre documentacion interna sin enviar datos a la nube.
- Educacion y demos tecnicas: permite mostrar el comportamiento de un MoE de clase frontier en hardware de sobremesa sin coste de GPU en la nube.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la perplejidad en WikiText-2.

| Metrica | Valor |
|---|---|
| WikiText-2 PPL (mediana) | 7,3206 |
| Bits medios por parametro | 4,3 |
| Tamano | 54 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones directas con el modelo base en BF16.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 60 GB para cargar los 54 GB de pesos mas overhead de contexto y cache KV; se recomienda 64 GB o mas.
- Hardware objetivo: Apple Silicon (serie M) con memoria unificada de 64 GB o superior, como Mac Studio o MacBook Pro de gama alta.
- No esta pensado para GPU NVIDIA ni CUDA: el formato es MLX, exclusivo del ecosistema Apple.
- Opciones de despliegue: `mlx_lm` (libreria oficial de MLX) mediante `load` y `generate`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| baa-ai/Llama-4-Scout-17B-16E-Instruct-RAM-60GB-MLX | 108,6 B | 17 B | no disponible | MLX safetensors, 4,3 bits | Llama 4 | Cuantizacion mixta para Apple Silicon |
| meta-llama/Llama-4-Scout-17B-16E-Instruct | 108,6 B | 17 B | no disponible en esta ficha | safetensors BF16 | Llama 4 | Modelo base original, requiere mucha mas memoria |
| Otros modelos de clase similar | no disponible | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

La comparacion con alternativas de la misma categoria (por ejemplo, otros MoE abiertos o cuantizaciones MLX de Llama 4) no puede completarse con rigor porque la informacion proporcionada no incluye sus especificaciones.

## Limitaciones y advertencias

- La cuantizacion a 4,3 bits medios puede degradar capacidades de razonamiento, codigo y matemáticas respecto al modelo base en BF16; la unica metrica publicada es perplejidad, insuficiente para garantizar paridad funcional.
- No se publican benchmarks de tareas ni evaluaciones de seguridad, por lo que el impacto real de la compresion en calidad es desconocido.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion puede incrementarlo en tareas de conocimiento factual.
- Idiomas soportados no documentados: no se puede garantizar calidad en castellano ni en otros idiomas sin evaluacion previa.
- Longitud de contexto no confirmada en esta version; no debe asumirse la del modelo base sin verificacion.
- Licencia Llama 4 Community License: impone restricciones al uso comercial (umbral de usuarios activos mensuales, obligaciones de atribucion y nomenclatura); debe revisarse antes de cualquier despliegue en produccion.
- Exclusivo para MLX y Apple Silicon: no es portable a CUDA sin reconversion, lo que limita su uso en infraestructura NVIDIA.
- Modelo publicado por un tercero (baa-ai) y no por Meta: la trazabilidad de la cuantizacion depende del metodo propietario del autor, que no es auditable publicamente.
- Sin datos de latencia ni throughput: no se puede dimensionar un despliegue en produccion sin mediciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baa-ai/Llama-4-Scout-17B-16E-Instruct-RAM-60GB-MLX
- Modelo base: https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct
- Sitio del autor: https://baa.ai
- Producto Ram (capa de razonamiento): https://baa.ai/compression.html
- Producto Paddock (plano de conocimiento): https://baa.ai/paddock.html
- Producto Watchman (capa GRC): https://baa.ai/watchman.html
- Producto Shepherd (despliegue): https://baa.ai/shepherd.html
