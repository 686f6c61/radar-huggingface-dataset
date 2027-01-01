# ggufvault/gemma-4-26B-A4B-it-assistant-i1-GGUF

## Resumen

`ggufvault/gemma-4-26B-A4B-it-assistant-i1-GGUF` es un repositorio de cuantizaciones GGUF publicadas por ggufvault sobre el modelo base `google/gemma-4-26B-A4B-it-assistant`. Incluye dos variantes compactas de 4 bits (`IQ4_NL` e `IQ4_XS`) generadas con llama.cpp y guiadas por una matriz de importancia (imatrix), pensadas para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

A pesar del nombre del repositorio, que hace referencia a la familia Gemma 4 26B A4B, los metadatos del Hub y la model card indican que los pesos de este repositorio suman unos 419,7 millones de parametros (etiquetados como 420M) y que la arquitectura es `Gemma4AssistantForCausalLM` (`gemma4_assistant`), una variante de asistente. El repositorio ocupa 0,8 GB en total y cada fichero GGUF ronda los 0,38-0,39 GB.

La relevancia practica es inmediata: al tratarse de un modelo de menos de 500 millones de parametros cuantizado a ~4,25-4,50 bits por peso, cabe holgadamente en cualquier GPU de consumo e incluso en CPU con aproximadamente 1 GB de RAM/VRAM disponible, lo que permite desplegar un asistente conversacional local con un consumo de recursos minimo. La licencia publicada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4AssistantForCausalLM` (familia `gemma4_assistant`) |
| Parametros totales | 419.711.492 (~420M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para este repositorio; el modelo base Gemma 4 26B A4B reporta evaluaciones a 128k (MRCR v2 8 needle 128k: 44,1%) |
| Tipos de cuantizacion | `IQ4_NL` (~4,50 bpw) e `IQ4_XS` (~4,25 bpw), non-linear, con proteccion `Q8_0` en tensores de salida/embedding y perfil `sota_protect` |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; los benchmarks heredados del modelo base incluyen MMMLU) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio); el repo declara tambien `transformers` como libreria |

Datos adicionales del repositorio: tamano total 0,8 GB; 1.309 descargas y 2 likes en el momento de la consulta; creado el 2026-12-29 y actualizado el mismo dia; pipeline `text-generation`.

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo propio: cuantiza `google/gemma-4-26B-A4B-it-assistant`. La arquitectura declarada en la model card es `Gemma4AssistantForCausalLM` (clase `Model` `gemma4_assistant`), con 419.711.492 parametros segun los metadatos del Hub. No se proporciona informacion sobre numero de capas, dimensiones de atencion, tipo de atencion (estandar o lineal), ni si existe mezcla de expertos; por los parametros declarados no se trata de un MoE de 26B con 4B activos, sino de un modelo compacto de ~420M.

La cuantizacion emplea el metodo i1-GGUF de ggufvault: cuantizacion no lineal `IQ*` fuertemente optimizada con una matriz de importancia calculada sobre un corpus de referencia (`auto`), y proteccion en `Q8_0` de los tensores de salida y de embedding mediante el perfil `sota_protect`. En la model card se indica que `IQ4_NL` supera a `Q4_K_S` con un tamano similar. Los ajustes de muestreo del `generation_config.json` del modelo base son `temperature=1.0`, `top_p=0.95` y `top_k=64`. No hay informacion disponible sobre dataset de entrenamiento, numero de tokens, RLHF/DPO ni innovaciones de decodificacion.

## Capacidades

- Generacion de texto en formato conversacional multi-turno siguiendo el formato de turnos de Gemma 4 (`<bos><|turn>system`, `<|turn>user`, `<|turn>model`, con tokens de parada `<turn|>` y `<eos>`).
- Perfil de asistente: el sufijo `it-assistant` y la clase `Gemma4AssistantForCausalLM` indican un ajuste orientado a respuestas de asistente, no a completado de texto generico.
- Razonamiento de tipo cadena de pensamiento: el modelo base emplea el modo de razonamiento de Gemma 4 (etiquetas think en su plantilla); la model card no detalla el comportamiento de este checkpoint de asistente.
- Capacidades any-to-any declaradas a nivel de modelo base: multimodalidad (vision y audio) y razonamiento con y sin herramientas, segun los benchmarks heredados del modelo base.
- Tool calling y uso de agentes: el modelo base reporta resultados en Tau2 (68,2% de media en Gemma 4 26B A4B), lo que implica soporte de interaccion con herramientas.
- Multilingue: no se declara lista de idiomas; el modelo base incluye MMMLU (86,3%) como referencia de capacidades multilingues.
- No hay informacion disponible sobre soporte de function calling especifico para este checkpayment cuantizado, ni sobre vision/audio al nivel de este fichero GGUF.

## Casos de uso

- Asistente local en portatil o mini-PC: con ~0,38 GB por fichero GGUF y ~1 GB de RAM/VRAM minima, se ejecuta en CPU con llama.cpp u Ollama y sirve como asistente de chat sin conexion, sin coste de API y sin enviar datos a servidores externos.
- Prototipado rapido de aplicaciones conversacionales: al ser un modelo de 420M, la latencia de arranque es muy baja, lo que permite iterar sobre prompts y plantillas de sistema en pruebas automatizadas de integracion.
- Enrutamiento y preprocesado dentro de un pipeline mayor: usar el asistente para clasificar, resumir o reformatear entradas antes de pasarlas a un modelo mas grande, reduciendo tokens de entrada en el modelo principal.
- Generacion de respuestas en entornos de recursos extremos (Raspberry Pi, VM pequeñas, contenedores de 1 GB): el peso en disco de 0,38 GB y la ausencia de requisitos de GPU lo hacen viable en dispositivos embebidos.
- Evaluacion de cuantizaciones: los ficheros `IQ4_NL` e `IQ4_XS` sirven para medir el impacto real de la cuantizacion iMatrix frente a los K-quants estandar (`Q4_K_M`, `Q5_K_M`), comparando calidad de respuestas en un conjunto de prompts propio.
- Integracion en clientes compatibles con OpenAI API mediante `llama serve` o Ollama, por ejemplo LM Studio, Jan u Open WebUI, para demos de asistente con historial de conversacion.
- Experimentos academicos de destilacion o ajuste fino de modelos pequeños: al ser Apache 2.0 y estar en GGUF, se puede usar como linea base ligera en estudios de reduccion de tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este repositorio cuantizado. La model card copia la tabla de resultados del modelo base `google/gemma-4-26B-A4B-it-assistant` (antes de cuantizar), que se reproduce a continuacion como referencia del modelo original y no del GGUF:

| Benchmark | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 12B Unified | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|---|
| MMLU Pro | 85,2% | 82,6% | 77,2% | 69,4% | 60,0% | 67,6% |
| AIME 2026 (sin herramientas) | 89,2% | 88,3% | 77,5% | 42,5% | 37,5% | 20,8% |
| LiveCodeBench v6 | 80,0% | 77,1% | 72,0% | 52,0% | 44,0% | 29,1% |
| Codeforces ELO | 2150 | 1718 | 1659 | 940 | 633 | 110 |
| GPQA Diamond | 84,3% | 82,3% | 78,8% | 58,6% | 43,4% | 42,4% |
| Tau2 (media de 3) | 76,9% | 68,2% | 69,0% | 42,2% | 24,5% | 16,2% |
| HLE sin herramientas | 19,5% | 8,7% | 5,2% | no disponible | no disponible | no disponible |
| HLE con busqueda | 26,5% | 17,2% | no disponible | no disponible | no disponible | no disponible |
| BigBench Extra Hard | 74,4% | 64,8% | 53,0% | 33,1% | 21,9% | 19,3% |
| MMMLU | 88,4% | 86,3% | 83,4% | 76,6% | 67,4% | 70,7% |
| MMMU Pro (vision) | 76,9% | 73,8% | 69,1% | 52,6% | 44,2% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,131 | 0,149 | 0,164 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 85,6% | 82,4% | 79,7% | 59,5% | 52,4% | 46,0% |
| MedXPertQA MM | 61,3% | 58,1% | 48,7% | 28,7% | 23,5% | no disponible |
| CoVoST (audio) | no disponible | no disponible | 38,5* | 35,54 | 33,47 | no disponible |
| FLEURS (menor es mejor) | no disponible | no disponible | 0,069* | 0,08 | 0,09 | no disponible |
| MRCR v2 8 needle 128k | 66,4% | 44,1% | 43,4% | 25,4% | 19,1% | 13,5% |

*Notese que estos numeros corresponden al modelo base de la familia Gemma 4 y no a un modelo de 420M; no deben atribuirse a `gemma-4-26B-A4B-it-assistant` sin verificacion independiente.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~1,0 GB minima segun la tabla de ficheros de la model card, tanto para `IQ4_NL` (0,39 GB) como para `IQ4_XS` (0,38 GB). Debe añadirse la memoria de la ventana de contexto activa.
- GPU recomendadas: no disponible de forma especifica; por volumen de pesos, cualquier GPU con 2 GB o mas de VRAM es suficiente.
- GPU de consumo: cabe sin problema en RTX 3050, RTX 4050, RTX 4060, RTX 4090, iGPU modernas y tambien en ejecucion CPU-only.
- Opciones de despliegue: llama.cpp (`llama serve`), Ollama, LM Studio, Jan, Open WebUI; el repositorio declara compatibilidad con `transformers` y con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Recomendacion del autor: `IQ4_XS` (0,38 GB) como mejor equilibrio entre precision, velocidad y memoria; `IQ4_NL` (0,39 GB, ~4,50 bpw) como alternativa con mayor fidelidad.

## Comparativa con modelos similares

No hay informacion suficiente para comparar con modelos de la misma categoria y tamano (asistentes de ~420M cuantizados a 4 bits) sin recurrir a datos externos no proporcionados. La comparativa que si es posible construir es entre las dos variantes de este mismo repositorio y los K-quants estandar publicados por el mismo autor:

| Variante | Bits por peso | Tamano | RAM/VRAM minima | Notas |
|---|---|---|---|---|
| `IQ4_XS` (i1) | ~4,25 bpw | 0,38 GB | ~1,0 GB | Recomendado por el autor para VRAM ajustada |
| `IQ4_NL` (i1) | ~4,50 bpw | 0,39 GB | ~1,0 GB | La model card indica que supera a `Q4_K_S` en tamano similar |
| `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` | no disponible | no disponible | no disponible | En el repositorio `ggufvault/gemma-4-26B-A4B-it-assistant-GGUF` |

Respecto a modelos comparables de terceros, no disponible.

## Limitaciones y advertencias

- Discrepancia de denominacion: el ID del repositorio y los tags aluden a `gemma-4-26B-A4B`, pero los metadatos del Hub y la model card indican 419.711.492 parametros y una clase `Gemma4AssistantForCausalLM`. Conviene verificar la naturaleza real del checkpoint antes de asumir capacidades de un modelo de 26B.
- Los benchmarks incluidos en la model card pertenecen al modelo base de la familia Gemma 4 y no al cuantizado; no hay mediciones publicadas del impacto de la cuantizacion IQ4 sobre la calidad.
- Riesgo de alucinacion: inherente a modelos de ~420M de parametros, especialmente en tareas que requieren conocimiento factual extenso, matematicas o codigo de varios ficheros.
- Idioma: no se declara lista de idiomas soportados; el rendimiento en castellano no esta verificado para este checkpoint.
- Contexto: la longitud de contexto efectiva del modelo cuantizado no esta documentada en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero debe revisarse la licencia del modelo base `google/gemma-4-26B-A4B-it-assistant`, ya que este repositorio solo cuantiza y declara su propia licencia heredada.
- Formato de prompt obligatorio: el modelo espera la plantilla de turnos de Gemma 4 con los tokens de parada `<turn|>` y `<eos>`; usarlo con plantillas genericas degrada la calidad de las respuestas.
- Nombres de fichero con mayusculas y guiones (`i1-IQ4_XS.gguf`): algunos clientes o scripts pueden requerir ajustar rutas o argumentos.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/gemma-4-26B-A4B-it-assistant-i1-GGUF
- Fichero `IQ4_XS`: https://huggingface.co/ggufvault/gemma-4-26B-A4B-it-assistant-i1-GGUF/blob/main/gemma-4-26B-A4B-it-assistant.i1-IQ4_XS.gguf
- Fichero `IQ4_NL`: https://huggingface.co/ggufvault/gemma-4-26B-A4B-it-assistant-i1-GGUF/blob/main/gemma-4-26B-A4B-it-assistant.i1-IQ4_NL.gguf
- Repositorio de K-quants estandar del mismo autor: https://huggingface.co/ggufvault/gemma-4-26B-A4B-it-assistant-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- llama.cpp: https://github.com/ggml-org/llama.cpp
