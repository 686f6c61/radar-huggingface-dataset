# Harsha001/flint-v1.1-ROCmFPX

## Resumen

Flint 1.1 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por RecursiveSI, orientado especificamente a agentes de programacion y flujos de trabajo agenticos. El modelo cuenta con 39.785.323.895 parametros totales distribuidos en 256 expertos, de los cuales 6 permanecen activos por token, lo que resulta en aproximadamente 2.5B parametros activos durante la inferencia. Esta arquitectura permite un equilibrio entre capacidad y eficiencia computacional, adecuado para despliegues en hardware de consumo y estaciones de trabajo.

Esta ficha corresponde a la cuantizacion ROCmFPX publicada por el usuario Harsha001, que adapta el modelo base a un fork de llama.cpp (HV3002/ROCmFPX) con tipos de peso de baja precision optimizados para GPUs AMD mediante Vulkan y HIP/ROCm. Los archivos estan disponibles en tres niveles de cuantizacion (Q8, Q6 y Q4) con tamanos que van de 23.3 GB a 41.1 GB, disenados para ejecutarse en equipos con 32-64 GB de memoria, como las plataformas Strix Halo.

La relevancia de esta publicacion radica en que ofrece una via practica para ejecutar un modelo MoE de casi 40B parametros en hardware AMD de consumo, con metricas de fidelidad respecto al modelo BF16 (divergencia KL, coincidencia de token top y perplejidad) que permiten evaluar el coste de la cuantizacion antes de desplegar. La licencia Apache-2.0 facilita su uso comercial y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 256 expertos, 6 activos por token |
| Parametros totales | 39.785.323.895 |
| Parametros activos | Aproximadamente 2.5B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX, Q6_0_ROCMFPX, Q4_0_ROCMFP4, Q8_0, Q6_K |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (requiere fork ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

Flint 1.1 emplea una arquitectura de mezcla de expertos con 256 expertos enrutados y 6 activos por token, lo que da lugar a unos 2.5B parametros activos sobre un total de 39.8B. Los expertos enrutados concentran aproximadamente el 95% de los pesos del modelo; el resto (atencion, experto compartido, dos capas densas iniciales y capa de salida) es pequeno pero sensible a la cuantizacion, por lo que todas las cuantizaciones ROCmFPX lo mantienen en 8 bits. El codigo del modelo, la configuracion y la plantilla de chat de la version 1.1 son identicos a los de la version 1.0.

El proceso de cuantizacion documentado por el autor sigue tres pasos: conversion a BF16 con `convert_hf_to_gguf.py` desde la revision `db1fdc0f`, generacion de una matriz de importancia con 64 fragmentos de 2048 tokens de conversaciones agenticas y de tool-calling renderizadas con la plantilla de chat de Flint, y cuantizacion con `llama-quantize --imatrix`. Se aplico la opcion `LLAMA_ROCMFPX_TENSOR_SCALE=1` para multiplicar cada tensor de pesos por una potencia de dos antes de cuantizar, evitando la perdida de precision que provocaria el paso minimo fijo de la escala de bloque de ROCmFPX sobre pesos muy pequenos. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de tipo agentico, con modo de razonamiento previo a la respuesta (etiquetas think).
- Programacion: generacion de codigo en Python, bash y otros lenguajes, con verificacion en las pruebas realizadas por el autor (funcion `merge_sorted`, one-liner de conteo de lineas en `.py`).
- Soporte de tool calling y function calling, segun la matriz de importancia construida sobre conversaciones agenticas y de llamadas a herramientas.
- Razonamiento multi-paso orientado a agentes de codigo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision y audio: no disponibles.

## Casos de uso

- Agentes de programacion autonomos: el modelo esta entrenado y evaluado con plantillas de chat agenticas y tool-calling, por lo que puede integrarse en bucles de edicion de codigo con llamadas a herramientas (ejecucion de tests, lectura de archivos, comandos de shell) en pipelines de desarrollo.
- Asistente de codigo en estacion de trabajo AMD: con la cuantizacion Q4 (23.3 GB) puede ejecutarse en equipos con 32 GB de memoria, como plataformas Strix Halo, ofreciendo un asistente local sin dependencia de la nube.
- Generacion de scripts y utilidades de shell: las pruebas del autor confirman respuestas correctas para tareas de bash y Python, adecuado para automatizacion de tareas de administracion y scripting.
- Integracion en CI/CD como revisor de codigo: mediante `llama-server` con la API compatible con endpoints, puede desplegarse como servicio interno que analiza diffs y sugiere correcciones en pull requests.
- Chat conversacional tecnico con razonamiento: el modo de pensamiento previo a la respuesta permite obtener explicaciones razonadas en consultas de depuracion y diseno de arquitectura.
- Evaluacion y experimentacion en hardware AMD: el repositorio sirve como referencia para medir el impacto de cuantizaciones ROCmFPX frente a cuantizaciones estandar de llama.cpp en tareas de codigo y agente.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente al modelo BF16 (perplejidad BF16: 84.70, medida sobre 40 fragmentos de 512 tokens de WikiText-2 en CPU):

| Archivo | Tamano | Divergencia KL vs BF16 | Coincidencia token top | Perplejidad |
|---|---:|---:|---:|---:|
| `flint-v1.1-Q8_0_ROCMFPX.gguf` | 41.1 GB | 0.256 | 88.0% | 84.87 |
| `flint-v1.1-Q6_K_ROCMFPX.gguf` | 32.8 GB | 0.338 | 85.8% | 85.69 |
| `flint-v1.1-Q4_0_ROCMFP4_Q8BASE.gguf` | 23.3 GB | 0.568 | 79.5% | 85.73 |
| Q8_0 estandar (referencia, no subido) | 42.4 GB | 0.282 | 87.1% | no disponible |
| Q4_K_M estandar (referencia, no subido) | 24.2 GB | 0.752 | 74.8% | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas comprobaciones cualitativas reportadas son tres preguntas con decodificacion greedy (ciudades mas grandes de Alemania, funcion `merge_sorted` en Python y one-liner de bash), con respuestas correctas y coherentes en los tres archivos.

## Requisitos de hardware

- VRAM estimada: Q4 aproximadamente 23.3 GB, Q6 aproximadamente 32.8 GB, Q8 aproximadamente 41.1 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: el fork ROCmFPX soporta Vulkan y HIP/ROCm; el autor menciona `gfx1151` (Strix Halo) y `gfx1100` (RX 7900) como objetivos de compilacion.
- Cabe en GPU de consumo: si, en equipos con 32-64 GB de memoria unificada o VRAM (el autor recomienda Q4 para maquinas de 32-64 GB).
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX de llama.cpp (rama `qwen4`), con `llama-server`; llama.cpp estandar, LM Studio y Ollama no cargan estos archivos.
- Latencia y throughput: no disponibles; los archivos solo se han verificado en CPU y no se han probado aun en GPUs AMD.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint 1.1 (ROCmFPX) | 39.8B (MoE, 256 expertos) | ~2.5B | No disponible | Apache-2.0 | GGUF para fork ROCmFPX |
| Flint 1.0 | No disponible | No disponible | No disponible | Apache-2.0 | GGUF en Harsha001/flint-ROCmFPX |
| Cuantizaciones estandar de Flint 1.1 (llama.cpp) | 39.8B | ~2.5B | No disponible | Apache-2.0 | No subidas por el autor |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Los archivos requieren el fork HV3002/ROCmFPX (rama `qwen4`); no funcionan con llama.cpp estandar, LM Studio ni Ollama.
- Los archivos solo se han verificado en CPU y no se han probado en GPUs AMD, por lo que el rendimiento real en hardware ROCm/Vulkan es desconocido.
- La perplejidad del modelo es alta en texto enciclopedico (84.7 frente a 19.1 en Flint 1.0), lo que indica menor confianza en dominios generales; el autor advierte de comparar solo dentro de la tabla de cuantizaciones.
- Riesgo de alucinacion no cuantificado en la informacion disponible; las pruebas cualitativas se limitan a tres preguntas.
- Idiomas soportados no disponibles; no hay garantia de calidad multilingue.
- El nombre del archivo Q6 usa `Q6_K` por compatibilidad con el panel de hardware del Hub, pero los pesos de expertos son `Q6_0_ROCMFPX`.
- No es una publicacion oficial de Recursive; el credito del modelo corresponde a sus autores.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo `LICENSE` del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/flint-v1.1-ROCmFPX
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Repositorio de Flint 1.0 (cuantizado): https://huggingface.co/Harsha001/flint-ROCmFPX
- DeepSeek-V4.1-Flash-1214 para Strix Halo (mencionado en la model card): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
