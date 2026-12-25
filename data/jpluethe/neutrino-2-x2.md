# Jpluethe/Neutrino-2-X2

## Resumen

Neutrino-2-X2 es un port para Snapdragon X2 del modelo de generacion de texto Neutrino-2, desarrollado originalmente por Fermion Research y adaptado por Jpluethe. El repositorio no contiene pesos: es un paquete de configuracion y documentacion orientado a ejecutar el modelo en plataformas ARM64 Linux, con soporte experimental de inferencia en la NPU Hexagon v81 mediante el runtime Ghostdrake.

El modelo resuelve un problema de despliegue: llevar un LLM de texto a hardware Snapdragon X2 (portatiles y dispositivos ARM con acelerador Hexagon) sin depender de GPUs dedicadas. Su relevancia radica en la integracion de Ghostdrake-KV, un esquema de compresion de KV cache independiente para Hexagon que permite almacenar claves y valores en INT8 en modo equilibrado.

La informacion publicada es escasa: no se detallan parametros, arquitectura interna ni datos de entrenamiento del modelo base. La model card se limita a instrucciones de compilacion, conversion y ejecucion, junto con avisos sobre el estado experimental del soporte NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 posiciones (segun los tests sinteticos de Ghostdrake-KV) |
| Tipos de cuantizacion | KV cache en INT8 (modo balanced de Ghostdrake-KV); cuantizacion de pesos no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el modelo; el codigo Ghostdrake usa MIT y los terminos de Fermion Research aplican al modelo upstream |
| Formato de pesos | no disponible (el repositorio no contiene pesos; se descargan del modelo original y se convierten con Ghostdrake) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna de Neutrino-2 en la documentacion disponible. Se sabe que es un modelo de generacion de texto (pipeline `text-generation`) desarrollado por Fermion Research, pero no se especifican tipo de transformer, numero de capas, dimensiones ni si emplea tecnicas como MoE o atencion lineal.

Tampoco hay datos sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO, o innovaciones tecnicas del modelo base. La unica innovacion documentada en este repositorio es de inferencia, no de entrenamiento: Ghostdrake-KV, que implementa compresion independiente de claves y valores en la NPU Hexagon, con modo balanced que almacena ambos en INT8. Los tests sinteticos cubren 8.192 posiciones, pero la calidad en contexto largo no esta verificada de extremo a extremo.

## Capacidades

- Generacion de texto autoregresiva mediante el runtime Ghostdrake.
- Inferencia en CPU ARM64 Linux y, de forma experimental, en la NPU Hexagon v81 de Snapdragon X2.
- Compresion de KV cache en INT8 con el modo balanced de Ghostdrake-KV.
- Ejecucion con contexto configurable (ejemplo documentado con `--context 8192`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Inferencia local en portatiles Snapdragon X2: el modelo se ejecuta sobre ARM64 Linux aprovechando la NPU Hexagon, lo que permite generar texto sin GPU dedicada en equipos con ese SoC.
- Prototipado de aplicaciones de texto en dispositivos ARM: los desarrolladores pueden validar prompts y flujos de generacion en hardware Snapdragon antes de portar a otros entornos.
- Evaluacion de compresion de KV cache: Ghostdrake-KV permite medir el impacto de almacenar claves y valores en INT8 frente a precision completa en tareas de contexto medio (hasta 8.192 posiciones en tests sinteticos).
- Experimentacion con aceleracion NPU: el runtime sirve como banco de pruebas para inferencia de LLMs en Hexagon v81, un caso de uso relevante para investigacion en edge AI.
- Completado de texto corto en herramientas de linea de comandos: el ejemplo documentado (`./htp 'The capital of France is' --context 8192 --kv balanced -n 2`) muestra un uso de completado interactivo desde terminal.
- Integracion en pipelines de CI para verificar builds de Ghostdrake: al no incluir pesos, el repositorio puede usarse como referencia de configuracion y pruebas de conversion del modelo original.
- Despliegue en entornos con restricciones de memoria: la compresion INT8 de la KV cache reduce el consumo de memoria durante la generacion, util en dispositivos con RAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona tests sinteticos de Ghostdrake-KV que cubren 8.192 posiciones y pruebas de generacion de extremo a extremo con prompts cortos, sin cifras de calidad ni comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se conocen los parametros del modelo).
- GPU recomendadas: no aplica; el objetivo es CPU ARM64 y NPU Hexagon v81 de Snapdragon X2.
- Cabe en consumer GPU: no disponible; el despliegue documentado es en SoC Snapdragon X2.
- Opciones de despliegue: runtime Ghostdrake (repositorio `JLuethe/snapdragon-x2-neutrino`), con soporte ARM64 Linux y Hexagon v81 experimental. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Contexto de ejecucion: el ejemplo usa `--context 8192` y `--kv balanced`; los tests sinteticos cubren 8.192 posiciones.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni especificaciones del modelo base que permitan compararlo con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es necesario descargar el modelo original de Fermion Research y convertirlo con Ghostdrake.
- El soporte de la NPU Hexagon v81 es experimental; no hay garantias de estabilidad en produccion.
- La calidad en contexto largo no esta verificada: los tests sinteticos cubren 8.192 posiciones, pero la generacion de extremo a extremo solo se ha probado con prompts cortos.
- La licencia del modelo no esta disponible en este repositorio; el codigo Ghostdrake usa MIT, pero los terminos de Fermion Research aplican al modelo upstream y deben revisarse antes de uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica ausencia de validacion comunitaria.
- No se documentan benchmarks ni evaluaciones de calidad, por lo que no es posible estimar su rendimiento frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jpluethe/Neutrino-2-X2
- Modelo base Neutrino-2: https://huggingface.co/FermionResearch/Neutrino-2
- Licencia del modelo base: https://huggingface.co/FermionResearch/Neutrino-2/blob/main/LICENSE.md
- Runtime Ghostdrake: https://github.com/JLuethe/snapdragon-x2-neutrino
- Guia de configuracion NPU: https://github.com/JLuethe/snapdragon-x2-neutrino/blob/main/npu/README.md#setup
- Documentacion de Ghostdrake-KV: https://github.com/JLuethe/snapdragon-x2-neutrino/blob/main/npu/KV.md
- Licencia del codigo Ghostdrake: https://github.com/JLuethe/snapdragon-x2-neutrino/blob/main/LICENSE
