# desert-ant-labs/diffusiongemma-26b-a4b

## Resumen

DiffusionGemma 26B-A4B es un modelo de lenguaje de tipo Mixture-of-Experts (26.000 millones de parametros totales, 4.000 millones activos por pasada) desarrollado originalmente por Google DeepMind y distribuido por Desert Ant Labs en formato `.antk` para su SDK. A diferencia de los modelos autorregresivos convencionales, DiffusionGemma emplea difusion por bloques: desruida bloques de tokens en paralelo mediante atencion bidireccional sobre un lienzo de 256 tokens, lo que le permite generar varios tokens por paso en lugar de uno solo.

El repositorio contiene dos ediciones cuantizadas (Silver NL3 de 11,37 GB y Standard NL4 de 14,23 GB) pensadas para ejecucion local en equipos con 16 GB o 24 GB de memoria, respectivamente, con soporte para Apple Silicon (Metal), NVIDIA (CUDA), otros GPU (Vulkan) y CPU. Su relevancia radica en combinar un modelo de 26B con decodificacion paralela por difusion y cuantizacion agresiva no lineal, alcanzando velocidades declaradas de 1.354 tokens/s en una RTX 5090 y 77,3 tokens/s en un Mac Studio M3 Ultra.

La licencia es Apache-2.0 y el estado del proyecto es Beta. El modelo base es `google/diffusiongemma-26B-A4B-it`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con difusion por bloques y atencion bidireccional sobre lienzo de 256 tokens |
| Parametros totales | 26.000 millones |
| Parametros activos | 4.000 millones por pasada |
| Longitud de contexto | No disponible (lienzo de difusion de 256 tokens por bloque) |
| Tipos de cuantizacion | NL3 (3 bits no lineal, Desert Ant Silver, 11,37 GB) y NL4 (4 bits no lineal, Standard, 14,23 GB) |
| Idiomas soportados | Ingles y multilingue (segun etiquetas de la model card; lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (formato propietario del SDK Desert Ant) y `tokenizer.json` |
| Modelo base | `google/diffusiongemma-26B-A4B-it` |
| Libreria | `desert-ant` |
| Plataformas | macOS, Linux, Windows |
| Tamano del repositorio | 25,6 GB |

## Arquitectura y entrenamiento

DiffusionGemma es un transformer de tipo Mixture-of-Experts con 26B de parametros totales y 4B activos por forward pass. Su rasgo distintivo es el paradigma de difusion por bloques: en lugar de predecir token a token de forma autorregresiva, desruida bloques de tokens en paralelo usando atencion bidireccional sobre un lienzo de 256 tokens. Esto implica que el modelo escribe un bloque completo de tokens a la vez, por lo que no dispone de ajuste de drafting como en decodificacion especulativa.

La cuantizacion aplicada por Desert Ant Labs es no lineal y cubre los expertos MoE, la atencion densa, el MLP, el self-conditioning y los embeddings atados. La edicion Silver usa 3 bits no lineales (NL3) y la Standard usa 4 bits no lineales (NL4). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Generacion de codigo, con resultados medidos en LiveCodeBench v6 del 45,8 % (NL4) y 42,0 % (NL3).
- Razonamiento matematico, con GSM8K del 90,1 % (NL4) y 89,1 % (NL3).
- Conocimiento general y razonamiento, con MMLU-Pro del 73,7 % (NL4) y 73,4 % (NL3).
- Soporte de tool calling / function calling (evaluado con BFCL v3: 31,0 % NL4 y 32,3 % NL3; la evaluacion se realizo antes de anadir la plantilla nativa de tool-call de Gemma 4 en CLI 1.0.6).
- Seguimiento de instrucciones (IFBench: 35,7 % NL4 y 37,0 % NL3).
- Generacion de JSON estructurado y reescrituras estructuradas.
- Capacidades multilingues segun las etiquetas del modelo (lista concreta no disponible).
- Decodificacion paralela por difusion con controles de lienzo (`LLMDiffusionOptions`) y previsualizacion de desruido en vivo.
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Generacion de codigo en local: el modelo puede generar funciones y fragmentos de codigo en equipos de sobremesa con 16-24 GB de memoria, sin depender de la nube, con un rendimiento medido de 45,8 % en LiveCodeBench v6 (edicion NL4).
- Reescrituras estructuradas y generacion de JSON: la difusion por bloques con atencion bidireccional sobre 256 tokens favorece tareas de reescritura y salida estructurada, donde el modelo puede planificar el bloque completo antes de emitirlo.
- Razonamiento matematico en entornos con recursos limitados: con GSM8K por encima del 89 % en ambas ediciones, es adecuado para asistentes de resolucion de problemas en portatiles y estaciones de trabajo.
- Asistentes conversacionales en local para macOS y Windows: el SDK ofrece integracion en Swift y CLI, con soporte para streaming, lo que permite construir asistentes de escritorio sin conexion.
- Evaluacion e investigacion de modelos de difusion: al ser un modelo de difusion por bloques con pesos abiertos y controles de lienzo expuestos, sirve para estudiar decodificacion paralela y comparar con modelos autorregresivos.
- Despliegue en GPU de consumo: con 1.354 tokens/s en una RTX 5090, es viable para aplicaciones interactivas de generacion de texto en tiempo real en una unica GPU.
- Procesamiento por lotes en servidores con GPU: el rendimiento en CUDA permite integrar el modelo en pipelines de generacion masiva de texto donde la latencia por token es critica.

## Benchmarks y rendimiento

| Benchmark | Standard 4-bit (NL4, 14,23 GB) | Desert Ant Silver (NL3, 11,37 GB) |
|---|---:|---:|
| GSM8K (1.319) | 90,1 % | 89,1 % |
| MMLU-Pro (2.000) | 73,7 % | 73,4 % |
| BFCL v3 (3.641) | 31,0 % | 32,3 % |
| IFBench (300) | 35,7 % | 37,0 % |
| LiveCodeBench v6 (131) | 45,8 % | 42,0 % |

Evaluacion greedy completa (`temperature=0`) con Desert Ant SDK 7.0.3. BFCL v3 se ejecuto con CLI 1.0.4 antes de anadir la plantilla nativa de tool-call de Gemma 4 en CLI 1.0.6. Segun el autor, la edicion Silver de 3 bits sigue de cerca a la Standard de 4 bits en los cinco benchmarks.

Velocidad de decodificacion (tokens/s, media de medianas de cuatro prompts, 256 tokens generados, seed 42):

| Dispositivo | Silver (NL3) | Standard (NL4) |
|---|---:|---:|
| NVIDIA RTX 5090 (32 GB, CUDA) | 1.354 | 1.328 |
| NVIDIA RTX 5090 (32 GB, Vulkan) | 95,2 | no disponible |
| Mac Studio M3 Ultra (96 GB) | 77,3 | 145 |
| Mac mini M6 (32 GB) | 62,5 | 103 |
| AMD Radeon 780M (30 GB unificada, Vulkan) | 14,8 | no disponible |

## Requisitos de hardware

- VRAM/memoria estimada: 11,37 GB para la edicion Silver (NL3) y 14,23 GB para la Standard (NL4).
- Equipos recomendados: 16 GB o mas de memoria para Silver; 24 GB o mas para Standard.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB) con CUDA o Vulkan; Apple Silicon (Mac Studio M3 Ultra, Mac mini M6) con Metal.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM para Silver (por ejemplo, RTX 5090) y 24 GB para Standard.
- Opciones de despliegue: SDK Desert Ant (Swift y CLI), con backend CUDA, Metal, Vulkan y CPU. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI; de hecho, el autor indica que llama.cpp mainline no soportaba DiffusionGemma en el momento de la medicion.
- Latencia y throughput: 1.354 tokens/s en RTX 5090 con CUDA (Silver), 77,3 tokens/s en Mac Studio M3 Ultra (Silver) y 145 tokens/s en el mismo equipo con Standard (NL4).

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. El modelo base es `google/diffusiongemma-26B-A4B-it`, pero no se han publicado en esta ficha resultados de benchmarks de ese modelo ni de alternativas comparables (mismo tamano o misma tarea de difusion por bloques). Los unicos datos comparativos disponibles son los de las dos ediciones cuantizadas entre si, recogidos en las secciones de benchmarks y rendimiento.

## Limitaciones y advertencias

- Estado Beta: el proyecto se encuentra en fase beta segun la model card, por lo que la estabilidad y el soporte pueden ser limitados.
- Formato propietario: los pesos estan en `.antk`, un formato especifico del SDK Desert Ant, lo que limita la portabilidad a otros frameworks de inferencia.
- Soporte limitado de terceros: llama.cpp mainline no soportaba el modelo en el momento de la medicion, y no se menciona soporte en vLLM, Ollama ni TGI.
- Tool calling debil: los resultados de BFCL v3 (31,0-32,3 %) son bajos, lo que sugiere capacidad limitada para function calling complejo.
- Seguimiento de instrucciones moderado: IFBench del 35,7-37,0 % indica margen de mejora en instrucciones complejas.
- Sesgos conocidos: no se dispone de informacion sobre sesgos en la model card.
- Riesgo de alucinacion: no se dispone de evaluaciones especificas de factualidad o alucinacion.
- Idiomas: la lista concreta de idiomas soportados no esta disponible; las etiquetas indican ingles y multilingue.
- Contexto: no se especifica la longitud de contexto total; el lienzo de difusion es de 256 tokens por bloque, lo que condiciona el comportamiento en tareas de contexto largo.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base es de Google DeepMind y el repositorio es una conversion de Desert Ant Labs, no un entrenamiento propio.
- La cuantizacion de 3 bits (Silver) puede degradar la calidad en tareas sensibles, aunque los benchmarks publicados muestran diferencias pequenas frente a NL4.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/diffusiongemma-26b-a4b
- Modelo base: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Repositorio de pesos v0.2.1: https://huggingface.co/desert-ant-labs/diffusiongemma-26b-a4b/tree/v0.2.1
- SDK Desert Ant Core: https://github.com/Desert-Ant-Labs/desert-ant-core
- CLI Desert Ant: https://github.com/Desert-Ant-Labs/desert-ant-cli
- Guia de DiffusionGemma: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/diffusion.md
- Instalador macOS/Linux: https://desertant.com/install.sh
- Instalador Windows: https://desertant.com/install.ps1
