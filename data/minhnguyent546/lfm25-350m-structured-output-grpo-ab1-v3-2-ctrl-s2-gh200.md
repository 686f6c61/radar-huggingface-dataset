# minhnguyent546/lfm25-350m-structured-output-grpo-ab1-v3.2-ctrl-s2-gh200

## Resumen

`lfm25-350m-structured-output-grpo-ab1-v3.2-ctrl-s2-gh200` es un ajuste fino experimental del modelo base `LiquidAI/LFM2.5-350M` de Liquid AI, publicado por el usuario `minhnguyent546` en Hugging Face. Se trata de una rama de un experimento A/B (brazo `ab1-v3.2-ctrl-s2-gh200`) en la que se ha fusionado en bf16 un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) durante 200 pasos sobre el dataset `minhnguyent546/lfm25-structured-output-grpo-v3.2`. El objetivo declarado es el entrenamiento de salida estructurada (structured output) mediante refuerzo, no una release de produccion.

El modelo hereda la arquitectura LFM2 del modelo base, un transformer compacto de aproximadamente 354 millones de parametros, pensado para despliegue en entornos con recursos limitados. Al ser un fine-tune sobre LFM2.5-350M, conserva las capacidades del modelo original y anade el sesgo inducido por el entrenamiento GRPO hacia la generacion de respuestas en formatos estructurados.

La relevancia de esta ficha es acotada: se trata de un checkpoint experimental sin metricas publicadas, sin licencia declarada en el repositorio y con cero descargas en el momento de la consulta. Resulta util como referencia para quienes investigan tecnicas de RL aplicadas a modelos pequenos para salida estructurada, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer, segun modelo base LiquidAI/LFM2.5-350M) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM2.5-350M`, revision `9921cd4d82c0e3986887aa4b376f9446729ef8a3`, un transformer de la familia LFM2 de Liquid AI con 354 millones de parametros. Sobre este base se entreno un adaptador LoRA mediante GRPO, un algoritmo de optimizacion por politica con recompensas relativas dentro de un grupo de muestras, orientado a mejorar la generacion de salidas estructuradas. El adaptador resultante del paso 200 se fusiono en bf16 con los pesos del modelo base, dando lugar a este checkpoint.

El entrenamiento se realizo sobre el dataset `minhnguyent546/lfm25-structured-output-grpo-v3.2` (revision `5032cd38cc1ef0c86544b27791ccc45006f05ba1`) durante 200 pasos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas adicionales de RLHF o DPO. El autor indica explicitamente que se trata de un brazo experimental de A/B y no de una release. Los checkpoints de entrenamiento, logs de evaluacion y el manifiesto de la ejecucion estan disponibles en el repositorio `minhnguyent546/lfm25-350m-structured-output-grpo-checkpoints`, en la ruta `ab1-v3.2-ctrl-s2-gh200`.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base LFM2.5-350M.
- Generacion de salida estructurada (structured output), objetivo principal del entrenamiento GRPO segun el nombre del dataset y del experimento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en RL para salida estructurada: el checkpoint sirve como referencia reproducible de un brazo A/B con GRPO sobre un modelo de 350M, util para comparar tecnicas de refuerzo en generacion de JSON o formatos reglados.
- Experimentacion academica con modelos pequenos: al caber en hardware modesto, permite iterar sobre tecnicas de alineacion sin grandes presupuestos de computo.
- Generacion de JSON en prototipos: el sesgo hacia salida estructurada inducido por GRPO puede aprovecharse en pruebas de extraccion de campos o formateo de respuestas, siempre validando la salida con un parser.
- Reproduccion de experimentos A/B: junto con el repositorio de checkpoints y logs, permite replicar el pipeline de entrenamiento y evaluacion del autor.
- Base para nuevos fine-tunes: al ser un modelo de 354M con pesos en safetensors y compatible con transformers, puede servir como punto de partida para ajustes posteriores en tareas de formato.
- Evaluacion de tecnicas de fusion de adaptadores LoRA: el checkpoint ilustra la fusion en bf16 de un adaptador GRPO, util para estudiar el impacto de la fusion en el comportamiento del modelo.
- Docencia y demos de bajo coste: su tamano permite desplegarlo en entornos de demostracion o notebooks sin GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 0,7 GB para los pesos (354M parametros a 2 bytes), mas overhead de activaciones y cache KV; el tamano del repo es de 0,7 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4-8 GB de VRAM deberia poder ejecutar el modelo en bf16 o fp16; para cuantizacion a 8 o 4 bits, GPUs con 2-4 GB podrian ser suficientes (estimacion, no verificada en la informacion disponible).
- Cabe en GPU consumer: si, por el tamano reducido del modelo.
- Opciones de despliegue: transformers (libreria declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas en la informacion disponible, aunque al ser un transformer estandar podrian ser compatibles previa conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lfm25-350m-structured-output-grpo-ab1-v3.2-ctrl-s2-gh200 | 354.483.968 | no disponible | no disponible | Hugging Face (0 descargas) |
| LiquidAI/LFM2.5-350M (modelo base) | ~350M | no disponible | no disponible | Hugging Face (modelo oficial de Liquid AI) |
| Otros fine-tunes de LFM2.5-350M | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria (modelos de ~350M para salida estructurada) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental: el autor lo describe como brazo A/B, no como release; no debe usarse en produccion sin evaluacion propia.
- Sin licencia declarada en el repositorio: no se puede confirmar el uso comercial; conviene consultar la licencia del modelo base LiquidAI/LFM2.5-350M.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base ni frente a otros fine-tunes.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; la salida estructurada debe validarse con un parser y esquema.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponible en la informacion proporcionada.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Entrenamiento de solo 200 pasos: posible sobreajuste al dataset especifico de structured output y perdida de capacidades generales del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minhnguyent546/lfm25-350m-structured-output-grpo-ab1-v3.2-ctrl-s2-gh200
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Repositorio de checkpoints, logs y manifiesto: https://huggingface.co/minhnguyent546/lfm25-350m-structured-output-grpo-checkpoints/tree/main/ab1-v3.2-ctrl-s2-gh200
- Dataset de entrenamiento: https://huggingface.co/datasets/minhnguyent546/lfm25-structured-output-grpo-v3.2
