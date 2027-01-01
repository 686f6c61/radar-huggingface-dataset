# Harsha001/elephant-1-ROCmFPX

## Resumen

elephant-1-ROCmFPX es la cuantizacion en formato GGUF/ROCmFPX de elephant-1, un modelo de decision de 9B parametros desarrollado por Base Labs y post-entrenado a partir de Qwen3.5-9B. A diferencia de un modelo conversacional, su tarea consiste en recibir un estado (texto o JSON) y un conjunto de preguntas tipificadas, y devolver una probabilidad para cada opcion de cada pregunta en un unico prefill compartido. Esta publicado por el usuario Harsha001 orientado a GPU AMD mediante los formatos ROCmFPX, con builds especificos para Strix Halo (gfx1151) y variantes de 8, 6 y 4 bits.

El repositorio se encuentra archivado: los ficheros de pesos se eliminaron el 31 de diciembre de 2026 y ya no son descargables, aunque la pagina permanece como documentacion. La relevancia actual es, por tanto, documental y tecnica: ilustra un flujo completo de cuantizacion con importance matrix para un modelo de clasificacion/decision y detalla metricas de degradacion (perplejidad, KL divergence y coincidencia de top-1) frente a la referencia BF16.

El modelo base tiene 9B parametros, ventana de contexto no especificada en la informacion disponible y licencia MIT. La inferencia requiere el binario `llama-decide` del fork HV3002/ROCmFPX de llama.cpp, no un servidor de chat convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-9B, con atencion bidireccional por bloques en las capas de atencion completa (mascara `qwen35.decision.*`) |
| Parametros totales | 9B (modelo base baselabs/elephant-1) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_0_ROCMFPX (6 bits, etiquetado como Q6_K en el nombre del fichero), Q4_0_ROCMFP4_STRIX (4 bits, ajustado a gfx1151) y Q4_0_ROCMFP4_FAST (4 bits, una escala por bloque) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF con tipos de cuantizacion ROCmFPX, cargables solo en un build ROCmFPX de llama.cpp |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del checkpoint original de Base Labs, post-entrenado sobre Qwen3.5-9B como "decision model". Los ficheros GGUF incorporan la configuracion de decision del checkpoint original (`qwen35.decision.*`), que incluye atencion bidireccional por bloques en las capas de atencion completa y 256 etiquetas de respuesta. El modelo no se usa con generacion autoregresiva abierta, sino con el formato de peticion de `llama-decide`: un campo `state` (texto o JSON) y un objeto `questions` con preguntas de tipo `noul` (si/no), `choice` (opciones nombradas con descripcion) o `score` (niveles ordenados). La salida son probabilidades por opcion, y existe la opcion `--debias N` para promediar sobre N desplazamientos ciclicos de las etiquetas de respuesta, ademas de `--causal` para usar atencion causal estandar en lugar de la mascara bidireccional por bloques entrenada.

El proceso de cuantizacion documentado consta de cuatro pasos: conversion a BF16 con `convert_hf_to_gguf.py` del fork (que escribe tambien los ajustes de decision), generacion de una importance matrix desde el modelo BF16 en GPU sobre el corpus de calibracion `calibration_datav3` en fragmentos de 512 tokens, cuantizacion con `llama-quantize --imatrix` por cada tipo (ROCmFPX `fb08d7c` fusionado sobre llama.cpp upstream) y evaluacion de calidad comparando cada cuantizacion contra la referencia BF16 (perplejidad 7.5591 en WikiText-2 test, 40 fragmentos de 512 tokens). No se detallan en la informacion disponible los datos de entrenamiento originales, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de texto en sentido amplio: devuelve probabilidades calibradas para preguntas de tipo si/no (`noul`), eleccion entre opciones nombradas (`choice`) y puntuacion sobre niveles ordenados (`score`).
- Evaluacion de estado en entornos de agente: el ejemplo de la model card evalua el exito de una tarea robotica, el modo de fallo (`grasp_slip` con 0.996) y el progreso (`grasped the object` 0.719, `lifted the object` 0.223).
- Puntuacion conjunta de multiples preguntas en un unico prefill compartido, lo que reduce coste frente a ejecutar varias llamadas independientes.
- Acepta estado en texto libre o como JSON estructurado.
- Atencion bidireccional por bloques entrenada, con opcion de forzar atencion causal.
- Desplazamiento ciclico de etiquetas (`--debias`) para reducir sesgo de posicion de las etiquetas.
- No es un modelo conversacional: no soporta chat multi-turno, tool calling, generacion de codigo ni otras capacidades no especificadas en la informacion disponible.

## Casos de uso

- Evaluacion automatica del exito de tareas roboticas: a partir de la descripcion de la tarea, la lista de observaciones y lectura de sensores, el modelo devuelve P(exito), el modo de fallo mas probable y el nivel de progreso alcanzado.
- Clasificacion de modos de fallo en logistica o manufactura: con un estado JSON (lecturas de maquina, incidencias) se usan preguntas `choice` para categorizar la causa raiz con probabilidades ordenables.
- Calibracion de umbrales de decision: las probabilidades por opcion permiten fijar umbrales operativos en pipelines de triaje donde hace falta una confianza numerica y no una transcripcion generativa.
- Verificacion de completitud de procesos: con preguntas `score` sobre niveles ordenados se miden fases completadas en flujos de trabajo (por ejemplo, etapas de un procedimiento industrial).
- Control de calidad en anotacion: el modelo puntua si un ejemplo cumple criterios descritos en `instructions`, como apoyo a revision humana.
- Fragmentos de evaluacion en entornos de investigacion en agentes: su evaluacion de una traza de agente (observaciones, herramientas, resultado) sirve como metrica automatica en experimentos de aprendizaje por refuerzo o simulacion.
- Prototipado en hardware AMD: con los formatos ROCmFPX y el binario `llama-decide` se puede montar un nodo local de decision sobre GPU AMD integrada (Strix Halo), aunque el propio autor advierte de que los ficheros no se han probado aun en hardware AMD.

## Benchmarks y rendimiento

Metricas de cuantizacion frente a BF16 (perplejidad 7.5591) en WikiText-2 test, 40 fragmentos de 512 tokens. KLD es la divergencia KL media; "same top" es la frecuencia con la que la cuantizacion elige el mismo siguiente token que BF16. Segun el autor, estos numeros miden el cambio en los pesos con atencion causal sobre texto plano, no la exactitud en tareas de decision, que no se midio.

| Fichero | Tamano | PPL | KLD | Same top | Notas |
|---|---:|---:|---:|---:|---|
| `elephant-1-Q8_0_ROCMFPX.gguf` | 9.2 GB | 7.5678 | 0.0054 | 96.47% | 8 bits, el mas cercano a BF16 |
| `elephant-1-Q6_K_ROCMFPX.gguf` | 7.4 GB | 7.5805 | 0.0067 | 95.96% | 6 bits, tipo `Q6_0_ROCMFPX` |
| `elephant-1-Q4_0_ROCMFP4_STRIX.gguf` | 5.1 GB | 7.7795 | 0.0478 | 88.63% | Recomendado, ajustado a gfx1151 |
| `elephant-1-Q4_0_ROCMFP4_FAST.gguf` | 4.8 GB | 7.8060 | 0.0496 | 88.54% | El mas pequeno, una escala por bloque |
| `Q3_0_ROCMFPX` (no publicado) | 4.9 GB | 7.9236 | 0.0750 | 86.74% | Descartado por tamano y calidad |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 4.8 GB (`Q4_0_ROCMFP4_FAST`) y 9.2 GB (`Q8_0_ROCMFPX`) solo para pesos; hay que anadir el coste de la ventana de contexto y del estado de atencion, no cuantificado en la informacion disponible.
- GPU recomendadas: AMD con soporte ROCm. Los builds documentados apuntan a Strix Halo (`gfx1151`) y a RX 7900 (`gfx1100`, indicado en el ejemplo de compilacion HIP).
- Cabe en GPU de consumo: si, los ficheros de 4 bits (4.8-5.1 GB) pueden caber en GPUs de 8-12 GB; el de 8 bits (9.2 GB) encaja en tarjetas de 12 GB o superiores. El autor senala que los ficheros no se habian probado todavia en hardware AMD en el momento de publicar la model card.
- Opciones de despliegue: solo el fork `HV3002/ROCmFPX` de llama.cpp con el binario `llama-decide`. Se documenta compilacion con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151` (gfx1100 para RX 7900). No sirve vLLM, Ollama ni TGI; un servidor de chat normal no es el modo correcto de uso. Existe respaldo CPU, usado en la evaluacion de calidad.
- Latencia y throughput: no disponibles. La model card solo indica que el resultado de ejemplo se obtuvo con el backend CPU y que `llama-decide` se valido frente al runtime PyTorch de Base Labs con diferencias de probabilidad por debajo de 0.004.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tarea del modelo base ni de cuantizaciones comparables en la informacion proporcionada, por lo que la comparativa cuantitativa marcada como no disponible. A modo de referencia de formato, se contrastan las variantes del mismo modelo:

| Variante | Tamano | PPL | KLD | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| elephant-1 Q8_0 ROCmFPX | 9.2 GB | 7.5678 | 0.0054 | MIT | Ficheros eliminados (archivado) |
| elephant-1 Q4_0 ROCmFP4 STRIX | 5.1 GB | 7.7795 | 0.0478 | MIT | Ficheros eliminados (archivado) |
| elephant-1 BF16 (referencia, base) | no disponible | 7.5591 | 0 | MIT (base) | Disponible en baselabs/elephant-1 |

## Limitaciones y advertencias

- Los ficheros de pesos se eliminaron el 31 de diciembre de 2026 y no son descargables; la pagina solo conserva documentacion.
- No es un modelo de chat ni un generador de texto abierto: requiere el formato de `request.json` y el binario `llama-decide`.
- Los ficheros solo cargan en un build ROCmFPX de llama.cpp; el tipo etiquetado como `Q6_K` es en realidad `Q6_0_ROCMFPX`, no un `Q6_K` estandar de llama.cpp.
- En fecha de publicacion no estaban probados en hardware AMD; las metricas de calidad se obtuvieron con backend CPU y kernels BF16 sobre GPU NVIDIA.
- La calidad medida con PPL y KLD refleja fidelidad de pesos en texto generico, no exactitud en las tareas de decision, que no se evaluo.
- No hay informacion sobre idiomas soportados, sesgos, riesgo de alucinacion ni longitud de contexto; al operar sobre probabilidades de opciones, el riesgo practico es una calibracion deficiente en dominios fuera del entrenamiento.
- La model card es de un tercero (Harsha001) y no una version oficial de Base Labs ni de Baseten; la licencia MIT se aplica segun lo indicado, y no se detallan restricciones adicionales del modelo base.
- El autor descarta la variante de 3 bits por ser mas grande que la de 4 bits FAST y estar mas lejos del BF16, lo que limita las opciones de despliegue en memoria reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/elephant-1-ROCmFPX
- Modelo base: https://huggingface.co/baselabs/elephant-1
- Repositorio del fork con `llama-decide`: https://github.com/HV3002/ROCmFPX
- Repositorio de los formatos ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Modelo destacado en la model card (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
