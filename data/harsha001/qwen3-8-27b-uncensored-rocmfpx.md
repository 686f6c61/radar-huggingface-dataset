# Harsha001/Qwen3.8-27B-Uncensored-ROCmFPX

## Resumen

Qwen3.8-27B-Uncensored-ROCmFPX es una cuantizacion GGUF del modelo denso de razonamiento Qwen3.8-27B, en su variante abliterated (sin alineamiento de seguridad) publicada por orcarouter. El autor de esta ficha de cuantizacion es Harsha001, que aplica los formatos de bajo bit ROCmFPX, un fork de llama.cpp orientado a GPU AMD (Vulkan y HIP/ROCm). El modelo resuelve el problema de ejecutar un transformer denso de 27.320 millones de parametros en hardware AMD de consumo y en equipos Strix Halo, donde las cuantizaciones estandar de llama.cpp no aprovechan los kernels especificos de esta plataforma.

La relevancia actual del artefacto es doble: por un lado demuestra el estado de las cuantizaciones de 4 y 6 bits con matriz de importancia (imatrix) sobre un modelo de razonamiento de 27B; por otro, expone con mediciones de perplejidad y divergencia KL que las cuantizaciones propietarias no siempre superan a un Q4_K_M estandar. El repositorio incluye cuatro variantes de pesos (8, 6 y dos de 4 bits), un proyector de vision F16 y una tabla de calidad medida sobre WikiText-2.

El modelo base conserva las capacidades del Qwen3.8-27B original: razonamiento con etiquetas think, entrada de imagen y texto, y soporte de ingles y chino. La licencia es Apache-2.0. El repositorio declara 1.676 descargas y 1 like, y los archivos no han sido probados todavia en hardware AMD segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B), con cabeza de decodificacion especulativa MTP en el original (no incluida en estos GGUF) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion de la model card; contexto nativo del base no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_0_ROCMFPX (6 bits, etiquetado Q6_K en el nombre de archivo), Q4_0_ROCMFP4_STRIX_O8, Q4_0_ROCMFP4_FAST; proyector de vision F16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (requiere el fork ROCmFPX; no carga en llama.cpp, LM Studio u Ollama estandar) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27.320 millones de parametros derivado de Qwen3.8-27B, un modelo de razonamiento de Qwen. Sobre el se aplico un proceso de abliteration (eliminacion de rechazos) por parte de orcarouter, que dio lugar a Qwen3.8-27B-Uncensored. El modelo original incorpora una cabeza de decodificacion especulativa MTP que esta version GGUF no incluye, por lo que se pierde esa aceleracion. El pipeline declarado es image-text-to-text, con un proyector de vision separado en F16 (`mmproj-Qwen3.8-27B-Uncensored-F16.gguf`) que se carga con `--mmproj`.

La cuantizacion se realizo en cuatro pasos documentados: conversion a GGUF BF16 y del proyector de vision con el script del fork; generacion de una matriz de importancia desde el BF16 sobre el corpus de calibracion `calibration_datav3` en fragmentos de 512 tokens; ejecucion de `llama-quantize --imatrix` una vez por tipo, con `--output-tensor-type q8_0_rocmfpx` para la variante _O8; y evaluacion de calidad decodificando cada cuantizacion a F16 con el codigo CPU del fork y midiendo en una GPU NVIDIA con kernels estandar. No se detalla el volumen de tokens de entrenamiento del modelo base ni la composicion del dataset, y no se especifica si hubo RLHF o DPO en el base.

La innovacion tecnica principal es el uso de tipos de peso de bajo bit propios de ROCmFPX (ROCmFP4, ROCmFPX) disenados para GPU AMD con escalas por bloque, mas una variante STRIX pensada para Strix Halo que mantiene la capa de salida en 8 bits. Las mediciones indican que el beneficio es de velocidad, no de fidelidad: el Q4_K_M estandar de llama.cpp (16,8 GB) obtiene PPL 5,9486, KLD 0,0138 y 94,89% de mismo token superior, mejor que ambos archivos ROCmFPX de 4 bits.

## Capacidades

- Generacion de texto y razonamiento multi-paso: el modelo piensa antes de responder por defecto, usando etiquetas think.
- Entrada de imagen y texto (image-text-to-text) mediante el proyector de vision F16, cargado con `--mmproj`; la model card advierte que no se ha probado con estos archivos.
- Generacion de codigo y matematicas: capacidades heredadas del base Qwen3.8-27B, sin benchmarks publicados en esta ficha.
- Soporte multilingue limitado a ingles y chino.
- Conversacion multi-turno con plantilla Jinja (`--jinja`).
- Sin alineamiento de seguridad: responde a peticiones que el modelo original rechaza.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y orquestacion: no disponible en la informacion proporcionada.
- Modo thinking: activado por defecto; los parametros de muestreo recomendados son temp 1.0, top-p 0.95 y top-k 20.

## Casos de uso

- Razonamiento local en equipos Strix Halo: con el archivo Q4_0_ROCMFP4_STRIX_O8 (15,6 GB) el modelo cabe en una GPU de 32 GB o en un equipo Strix Halo, permitiendo razonamiento de 27B en hardware integrado AMD con contexto de 32.768 tokens.
- Analisis de imagenes en local: cargando el proyector F16 con `--mmproj` se puede hacer descripcion de imagenes, extraccion de texto o preguntas sobre capturas, util en entornos sin conexion; conviene validar antes la compatibilidad, no probada por el autor.
- Investigacion sobre alineamiento y seguridad: al ser una variante abliterated, sirve para estudiar como se comporta un modelo sin rechazos en tareas de red teaming controlado, comparando respuestas con el base alineado.
- Procesamiento de documentacion tecnica en ingles y chino: la ventana de 32.768 tokens permite resumir manuales, contratos o informes bilingues en una sola pasada.
- Generacion de codigo asistida en estaciones de trabajo AMD: el modelo puede integrarse en un servidor `llama-server` local para autocompletado y explicacion de codigo, aceptando el coste de fidelidad de la cuantizacion de 4 bits a cambio de velocidad.
- Despliegue de un servidor de inferencia privado: `llama-server` con `-ngl 999 -fa on` expone una API compatible con endpoints, adecuada para prototipos internos donde la privacidad del dato prima sobre la calidad maxima.
- Evaluacion de cuantizaciones: el repositorio incluye metricas de PPL, KLD y mismo token superior, lo que lo convierte en un caso de estudio util para comparar formatos de bajo bit en AMD frente a Q4_K_M estandar.

## Benchmarks y rendimiento

Calidad medida sobre WikiText-2 test, 40 fragmentos de 512 tokens. Referencia BF16: perplejidad 5,9336. KLD es la divergencia KL media de la distribucion del siguiente token respecto a BF16 (menor es mejor); mismo token superior indica la frecuencia con la que la cuantizacion elige el mismo token que BF16.

| Archivo | Tamano | PPL | KLD | Mismo token superior |
|---|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 28,2 GB | 5,9587 | 0,0033 | 97,49% |
| Q6_K_ROCMFPX (pesos Q6_0_ROCMFPX) | 22,5 GB | 5,9435 | 0,0043 | 96,90% |
| Q4_0_ROCMFP4_STRIX_O8 | 15,6 GB | 5,9958 | 0,0334 | 91,80% |
| Q4_0_ROCMFP4_FAST | 14,6 GB | 6,0810 | 0,0440 | 89,43% |
| Q4_K_M estandar de llama.cpp (referencia) | 16,8 GB | 5,9486 | 0,0138 | 94,89% |

Mediciones adicionales no publicadas en tabla: Q4_0_ROCMFP4_STRIX simple (15,0 GB, KLD 0,0432), FAST con salida en 8 bits (15,6 GB, KLD 0,0341), STRIX con atencion y salida en 8 bits (19,2 GB, KLD 0,0243) y Q3_0_ROCMFPX (15,2 GB, KLD 0,0645). No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 28,2 GB para Q8_0, 22,5 GB para Q6, 15,6 GB para STRIX_O8 y 14,6 GB para FAST, mas overhead de contexto KV cache para 32.768 tokens.
- GPU recomendadas: AMD con soporte ROCm o Vulkan, incluida gfx1151 (Strix Halo) y gfx1100 (RX 7900) segun los ejemplos de compilacion; el autor no ha probado los archivos en hardware AMD.
- Cabe en GPU de consumo: si, en GPU AMD de 16 GB o mas para los archivos de 4 bits, y en 24 GB para el de 6 bits; el de 8 bits requiere 32 GB o mas.
- Opciones de despliegue: exclusivamente el fork HarshaVardhan3002/ROCmFPX de llama.cpp, compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON`; llama.cpp estandar, LM Studio y Ollama no cargan estos archivos.
- Latencia y throughput: no disponible; no se publican medidas de tokens por segundo.
- Nota de calidad: para maxima fidelidad sin necesidad de los tipos ROCmFPX, el autor recomienda un Q4_K_M estandar, que queda mas cerca de BF16 que ambos archivos de 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD vs BF16) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.8-27B-Uncensored-ROCmFPX (Q4 STRIX_O8) | 27,3B | 32.768 (ejemplo) | 0,0334 | Apache-2.0 | GGUF solo con fork ROCmFPX |
| Qwen3.8-27B-Uncensored Q4_K_M estandar | 27,3B | 32.768 (ejemplo) | 0,0138 | Apache-2.0 | GGUF en llama.cpp estandar |
| orcarouter/Qwen3.8-27B-Uncensored (OrcaSAQ2 GGUF) | 27,3B | no disponible | no disponible | Apache-2.0 | GGUF, mismo modelo base |
| Qwen3.8-27B (original alineado) | 27,3B | no disponible | referencia BF16 | Apache-2.0 | safetensors y GGUF comunidad |

La comparativa se limita al mismo modelo base en distintos formatos porque no se dispone de datos de benchmarks de tareas frente a otros modelos de 27B. La diferencia clave entre las variantes ROCmFPX y el Q4_K_M estandar es la fidelidad: el estandar gana en KLD y mismo token superior, mientras que los archivos ROCmFPX estan pensados para velocidad en AMD.

## Limitaciones y advertencias

- Alineamiento de seguridad eliminado por los autores: el modelo responde a peticiones que el original rechaza; la responsabilidad de uso y de las salidas recae en el usuario.
- No probado en hardware AMD: el propio autor advierte que los archivos no se han testado en GPU AMD, pese a estar disenados para ellas.
- Compatibilidad restringida: requiere el fork ROCmFPX; llama.cpp estandar, LM Studio y Ollama pueden no cargarlos.
- Fidelidad inferior al Q4_K_M estandar en los archivos de 4 bits: KLD de 0,0334 y 0,0440 frente a 0,0138, con menor tasa de mismo token superior.
- Sin cabeza MTP: se pierde la decodificacion especulativa del modelo original, lo que afecta al throughput.
- Vision no validada: el proyector F16 no se ha probado con estos archivos.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en esta ficha; al tratarse de un modelo abliterated, los sesgos del base pueden aflorar sin filtros de rechazo.
- Contexto efectivo no documentado mas alla del ejemplo de 32.768 tokens; no se confirma la ventana nativa del base.
- Repositorio con muy baja adopcion (1.676 descargas, 1 like) y actualizacion prevista a Qwen 4 27B Uncensored, lo que puede dejar estos archivos sin mantenimiento.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base y del proceso de abliteration deben revisarse en la model card original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Qwen3.8-27B-Uncensored-ROCmFPX
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Fork ROCmFPX (HarshaVardhan3002): https://github.com/HarshaVardhan3002/ROCmFPX
- Proyecto ROCmFPX original: https://github.com/charlie12345/ROCmFPX
