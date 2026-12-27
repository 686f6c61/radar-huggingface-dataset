# jackjusko/NVIDIA-Nemotron-Labs-Dory2.0-4B-JuskoDynamic-GGUF

## Resumen

JuskoDynamic es una coleccion de cinco cuantizaciones GGUF dinamicas por tensor del modelo NVIDIA Nemotron-Labs Dory2.0-4B, publicadas por el usuario jackjusko bajo el repositorio `jackjusko/NVIDIA-Nemotron-Labs-Dory2.0-4B-JuskoDynamic-GGUF`. No se trata de un modelo nuevo ni de un fine-tune, sino de una cuantizacion derivada directamente de los pesos BF16 originales de NVIDIA (`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`), pensada para ejecucion local con llama.cpp en cargas de trabajo agenticas en ingles.

El modelo base emplea una arquitectura hibrida de "gated delta product" (GDP) con bucles recurrentes, fijada en 2 bucles (`dory2.num_loops=2`) tanto en calibracion como en evaluacion, con 4.116.202.816 parametros totales. Las cuantizaciones cubren un rango de tamano de 1,711 GB (etiqueta Q2_K) hasta 4,363 GB (etiqueta Q8_0), usando asignaciones de precision distintas por tensor en lugar de presets uniformes.

Su relevancia practica reside en que permite desplegar un modelo de 4B con arquitectura recurrente hibrida en hardware de consumo, con una calibracion orientada especificamente a matematicas, codigo y uso de herramientas en ingles, y con mediciones de divergencia KL declaradas por el autor sobre un conjunto de validacion interno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory2.0, modelo de lenguaje hibrido con "gated delta product" (GDP) y bucles recurrentes |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con fragmentos de 2.048 tokens; no se declara maximo) |
| Tipos de cuantizacion | GGUF dinamicas por tensor con etiquetas Q2_K, Q3_K_M, Q4_K_M, Q6_K y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW License 1.1 (heredada del modelo base) |
| Formato de pesos | GGUF (compatible con llama.cpp) |
| Bucles recurrentes | 2 (`dory2.num_loops=2`) |
| Tamano de los ficheros | 1,711 GB / 2,144 GB / 2,682 GB / 3,223 GB / 4,363 GB |
| Tamano del repositorio | 14,1 GB |
| Libreria | llama.cpp |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un Dory2.0 de 4B con arquitectura hibrida basada en "gated delta product" (GDP) y mecanismo de recurrencia por bucles, configurado a 2 bucles. Esta combinacion mezcla componentes de estado recurrente con procesamiento tipo transformer, lo que reduce coste de atencion frente a un transformer denso clasico a igualdad de parametros. Los datos de preentrenamiento y postentrenamiento declarados en las etiquetas provienen de `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`, pero no se detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

Las cuantizaciones de este repositorio se generaron con un pipeline privado del autor ("JuskoDynamic") que asigna precision de forma independiente a cada tensor, considerando estadisticas de pesos y activaciones, datos de respuesta de cuantizadores por tipo GGUF y retroalimentacion de calidad medida como divergencia KL de siguiente token en un conjunto reservado. El imatrix de calibracion se construyo con `combined_en_micro`, derivado de `eaddario/imatrix-calibration`, mezclando texto general en ingles con prompts de matematicas, codigo y uso de herramientas. La evaluacion se realizo con `llama-perplexity --kl-divergence`, referencia BF16 a 2 bucles, 182 fragmentos de 2.048 tokens y 186.186 posiciones puntuadas. Las asignaciones exactas por tensor estan en las carpetas `recipes/` y `results/` del repositorio, aunque los detalles del algoritmo de busqueda y ponderacion no son publicos.

## Capacidades

- Generacion de texto en ingles con soporte conversacional multi-turno.
- Razonamiento tecnico en ambititos de algoritmos, sistemas, bases de datos, ingenieria de software y GPU/CUDA, segun el corpus de validacion empleado por el autor.
- Matematicas y resolucion de problemas tecnicos, reforzadas por la calibracion con prompts matematicos.
- Generacion y comprension de codigo, con calibracion especifica en prompts de programacion.
- Uso de herramientas (tool calling / function calling) en flujos agenticos en ingles.
- Razonamiento agentico multi-paso y conversaciones largas dentro del limite de contexto efectivo del modelo.
- Capacidad de recurrencia configurable mediante `dory2.num_loops` (fijada en 2 en esta publicacion).
- No se declaran capacidades de vision, audio ni modo "thinking" explicito.

## Casos de uso

- Asistente de programacion local: ejecutado con llama.cpp en un portatil o estacion de trabajo, el modelo puede generar y revisar codigo en ingles con un consumo de VRAM de entre aproximadamente 2 y 5 GB segun la cuantizacion, lo que lo hace viable en GPUs de consumo.
- Agente de uso de herramientas en entornos tecnicos: la calibracion con prompts de tool-use permite integrarlo en pipelines donde el modelo debe elegir funciones, construir llamadas JSON y encadenar pasos en tareas de automatizacion.
- Soporte tecnico especializado en ingles: conversaciones multi-turno sobre sistemas, redes, bases de datos o CUDA, aprovechando la ventana de contexto y la naturaleza conversacional del modelo.
- Generacion asistida de documentacion tecnica: redaccion de explicaciones de algoritmos, notas de arquitectura y guias de operacion en ingles para equipos de ingenieria.
- Prototipado de agentes en CI/CD: el modelo puede actuar como generador de parches o revisor de cambios en flujos automatizados, con despliegue via llama.cpp o servidores compatibles con la API de OpenAI.
- Investigacion en cuantizacion: el repositorio sirve como referencia reproducible para estudiar el impacto de recetas dinamicas por tensor frente a presets uniformes en arquitecturas recurrentes hibridas.
- Evaluacion comparativa de formatos GGUF: util para medir divergencia KL y perplejidad de distintas asignaciones de precision sobre un corpus tecnico en ingles.

## Benchmarks y rendimiento

El autor publica una tabla de divergencia KL sobre un conjunto de validacion interno en ingles agentico (1.508.816 bytes, 16.042 lineas, 837 turnos usuario/asistente, SHA-256 `93fc20a3bc5d92d8b8c83d1f66044c144321ea5b8e6f0b630f0d92920793ca79`), con referencia BF16 a 2 bucles. En la informacion proporcionada no se incluyen los valores numericos de esa tabla ni resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, y el autor advierte de que las cifras de las series comunitarias de comparacion no son directamente comparables porque usan corpus y arneses distintos.

| Benchmark | Resultado |
|---|---|
| MMLU | No disponible |
| HumanEval | No disponible |
| GSM8K | No disponible |
| Divergencia KL (conjunto interno en ingles agentico) | Tabla publicada en el repositorio, valores numericos no disponibles en la informacion suministrada |

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 1,7 GB con la variante Q2_K, 2,1 GB con Q3_K_M, 2,7 GB con Q4_K_M, 3,2 GB con Q6_K y 4,4 GB con Q8_0.
- VRAM total recomendada: anadir entre 0,5 y 2 GB para cache KV y buffers segun la longitud de contexto efectiva.
- GPUs de datacenter: A100, H100, L40S y similares, con margen amplio; el modelo es pequeno para estas tarjetas y puede ejecutarse en paralelo con otros servicios.
- GPUs de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con cualquiera de las cuantizaciones; en tarjetas de 8 GB son viables Q2_K, Q3_K_M y Q4_K_M con contexto moderado.
- Despliegue: llama.cpp es la libreria declarada; tambien son compatibles servidores que consuman GGUF como Ollama o llama-cpp-python. No se declara soporte explicito para vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| JuskoDynamic Dory2.0-4B (este repo) | 4,12 B | No disponible | OpenMDW 1.1 | GGUF dinamico por tensor | Calibrado para ingles agentico (math, code, tool-use) |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,12 B | No disponible | OpenMDW 1.1 | Safetensors BF16 | Modelo base original de NVIDIA |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | 4,12 B | No disponible | OpenMDW 1.1 | GGUF | Cuantizaciones oficiales de NVIDIA |
| Cuantizaciones comunitarias generales de Dory2.0-4B | 4,12 B | No disponible | OpenMDW 1.1 | GGUF | Calibradas con corpus general; no comparables directamente segun el autor |

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta evaluado.
- La calibracion y la evaluacion estan sesgadas hacia cargas de trabajo tecnicas y agenticas en ingles, por lo que el comportamiento en dominios generales o conversacionales puede diferir.
- Las etiquetas Q2_K, Q3_K_M, Q4_K_M, Q6_K y Q8_0 son aproximaciones al preset estandar mas cercano segun los bits por peso reales; no son cuantizaciones uniformes y pueden comportarse de forma distinta a un preset homonimo.
- El pipeline de cuantizacion es privado: no se publican los pesos de las senales ni el algoritmo de busqueda, lo que limita la reproducibilidad completa mas alla de las recetas y resultados incluidos.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de razonamiento prolongado o contextos muy largos.
- La licencia OpenMDW 1.1 impone obligaciones especificas; debe revisarse antes de uso comercial o redistribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad sobre estas cuantizaciones.
- La longitud maxima de contexto no esta declarada; la evaluacion se realizo con fragmentos de 2.048 tokens, por lo que el rendimiento mas alla de esa longitud no esta verificado.
- El modelo base es de NVIDIA y la cuantizacion es de un tercero; para producción conviene contrastar con las GGUF oficiales de NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jackjusko/NVIDIA-Nemotron-Labs-Dory2.0-4B-JuskoDynamic-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- GGUF oficial de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset de postentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
- Dataset de preentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
- Mezcla de calibracion imatrix: `eaddario/imatrix-calibration` (referenciada en la model card; no se proporciona URL directa)
