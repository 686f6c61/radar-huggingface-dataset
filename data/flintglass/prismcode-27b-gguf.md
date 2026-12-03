# flintglass/PrismCode-27B-GGUF

## Resumen

PrismCode-27B es un modelo especializado en generacion de codigo Python, desarrollado por flintglass, construido sobre la arquitectura Qwen3 y afinado mediante RLVR (Reinforcement Learning with Verifiable Rewards) con un enfoque "on-policy" y verificacion de ejecucion. El modelo base cuenta con 27.320.697.856 parametros, lo que lo situa en la gama de 27B, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Este repositorio concreto (`flintglass/PrismCode-27B-GGUF`) contiene las cuantizaciones GGUF verificadas del modelo original, pensadas para su despliegue con llama.cpp y Ollama. El autor presenta el modelo como el especialista en codigo con mejor rendimiento de su stack en las metricas EvalPlus Strict, con un 89,63% en HumanEval+, un 79,89% en MBPP+ y un 84,76% en EvalPlus Strict Macro.

La relevancia actual del modelo radica en su enfoque de entrenamiento por refuerzo con verificacion de ejecucion sobre codigo Python real, una tecnica que prioriza la correccion funcional del codigo generado frente a la simple similitud superficial. El repositorio GGUF facilita su adopcion en entornos de desarrollo locales y en produccion con hardware de consumo, al ofrecer cuantizaciones desde ~16,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (el ejemplo de quickstart usa `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, un transformer decoder-only, y ha sido especializado mediante RLVR (Reinforcement Learning with Verifiable Rewards) con un proceso "Pure On-Policy Execution-Verified" centrado en codigo Python. Segun la model card, el entrenamiento prioriza la verificacion de ejecucion del codigo generado como senal de recompensa, lo que explica su rendimiento en benchmarks como HumanEval+ y MBPP+, que miden correccion funcional. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni la presencia de fases de RLHF o DPO mas alla del RLVR descrito.

La innovacion tecnica destacable es precisamente ese enfoque de RLVR con verificacion de ejecucion y generacion on-policy, que segun el autor aporta mejoras de +1,22 puntos en HumanEval+, +1,32 puntos en MBPP+ (con una reduccion del 28% en tokens generados) y +1,27 puntos en EvalPlus Strict Macro respecto a la referencia del stack. No se detallan otras innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo Python con enfasis en correccion funcional verificada por ejecucion.
- Razonamiento orientado a resolucion de problemas de programacion (HumanEval+, MBPP+).
- Capacidad conversacional (etiqueta `conversational` en el repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Despliegue via llama.cpp y Ollama, con soporte de plantilla de chat (`--jinja`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles (`en`), segun la model card.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de programacion en local: con la cuantizacion Q4_K_M (~16,5 GB) el modelo cabe en una GPU de 24 GB o en Apple Silicon, permitiendo autocompletado y generacion de funciones Python sin conexion ni coste de API.
- Generacion de tests unitarios: el modelo, entrenado con verificacion de ejecucion, es adecuado para producir casos de prueba que se ejecutan contra el codigo, reduciendo la tasa de tests que no compilan o fallan por motivos triviales.
- Resolucion de problemas tipo benchmark en pipelines de evaluacion: su rendimiento en HumanEval+ (89,63%) y MBPP+ (79,89%) lo hace util como generador de referencia en sistemas de evaluacion automatica de codigo.
- Integracion en IDE mediante Ollama: `ollama run hf.co/flintglass/PrismCode-27B-GGUF:Q4_K_M` permite montar un servidor de completado local para editores con extensiones compatibles con la API de Ollama.
- Automatizacion de tareas de refactorizacion acotadas: para transformaciones de funciones Python con contexto de hasta 16K tokens (segun el ejemplo de quickstart), el modelo puede reescribir fragmentos manteniendo la correccion funcional.
- Servicio de inferencia en produccion con llama-server: el binario `llama-server` con `--jinja` expone una API compatible con endpoints, adecuada para desplegar el modelo detras de una capa de orquestacion propia en entornos con GPU de 24-32 GB.
- Prototipado rapido de scripts Python: para equipos que prefieren no depender de servicios en la nube por motivos de privacidad, el modelo ofrece una alternativa local con licencia Apache 2.0.

## Benchmarks y rendimiento

Datos publicados en la model card del repositorio GGUF (atribuidos al modelo base `flintglass/PrismCode-27B`):

| Benchmark | Resultado | Variacion indicada |
|---|---|---|
| HumanEval+ | 89,63% | +1,22 pts |
| MBPP+ | 79,89% | +1,32 pts (-28% tokens) |
| EvalPlus Strict Macro | 84,76% | +1,27 pts |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, GSM8K, etc.) ni comparaciones numericas directas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: ~16,5 GB de pesos; con overhead de contexto, encaja en GPU de 24 GB.
- VRAM estimada para Q5_K_M: ~19,5 GB; recomendado para 24-32 GB de VRAM.
- VRAM estimada para Q6_K: ~22,5 GB; recomendado para estaciones de trabajo con 32 GB o mas.
- GPU recomendadas: el autor menciona 24 GB de VRAM y Apple Silicon como objetivo para Q4_K_M; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB (por ejemplo, gama RTX xx90) para Q4_K_M; no se confirma para modelos inferiores.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama; TGI y vLLM no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, rendimiento, licencia) para establecer una comparativa fiable. El unico punto de referencia es la propia familia Flintglass, respecto a la cual el autor indica mejoras de +1,22 a +1,32 puntos en los benchmarks EvalPlus. Comparativa con alternativas externas: no disponible.

## Limitaciones y advertencias

- Especializacion en Python: el entrenamiento se centra en codigo Python, por lo que el rendimiento en otros lenguajes no esta documentado.
- Idioma: la model card declara unicamente ingles (`en`); el soporte de castellano no esta garantizado.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: como todo modelo generativo, puede producir codigo sintacticamente plausible pero funcionalmente incorrecto; la verificacion por ejecucion en entrenamiento no elimina este riesgo en inferencia.
- Contexto: la longitud maxima de contexto no se declara; el ejemplo de quickstart usa 16.384 tokens, que puede ser insuficiente para repositorios grandes.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3 del que deriva.
- Produccion: no hay datos publicados de latencia, throughput ni estabilidad en cargas concurrentes; las cuantizaciones Q4_K_M introducen perdida de precision respecto a los pesos originales.
- Fecha de publicacion: el repositorio figura creado el 2026-12-02, dato que conviene verificar antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismCode-27B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCode-27B
