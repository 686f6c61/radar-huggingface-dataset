# AI-Institute-BSC/CheckmateRTL-27B

## Resumen

CheckmateRTL-27B es un modelo denso de 27.356 millones de parámetros desarrollado por el Barcelona Supercomputing Center (AI-Institute-BSC), obtenido mediante post-entrenamiento de Qwen/Qwen3.6-27B para la generación de testbenches en SystemVerilog. A diferencia de los modelos orientados a cobertura, el modelo razona un plan de pruebas, genera estímulos y añade comprobaciones funcionales que detectan comportamiento incorrecto en el diseño bajo verificación. El modelo se distribuye junto a una variante de 9B y dos conjuntos de datos de entrenamiento abiertos.

La relevancia del modelo radica en su rendimiento en el benchmark CVDP de NVIDIA: alcanza un 37,0 % en estímulos de testbench (cid012) y un 36,2 % en comprobación funcional (cid013), por delante de modelos abiertos de hasta 1 billón de parámetros en esas categorías. Además, sus habilidades se trasladan a entornos de agente de código. Todo el entrenamiento y la evaluación se realizaron con herramientas EDA de código abierto (Verilator, Icarus Verilog, Yosys).

La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face; los datos no disponibles se indican explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (basado en Qwen3.6-27B) |
| Parámetros totales | 27.356.728.560 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; FP8 mencionado solo para modelos comparados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-27B, un transformer denso de 27B parámetros, y se somete a un post-entrenamiento específico para verificación de diseño. El pipeline combina SFT (supervised fine-tuning) y RLVR (reinforcement learning with verifiable rewards) mediante GRPO, según las etiquetas del repositorio. Los datos de entrenamiento provienen de los conjuntos SystemVerilog-Distill-86k (86.000 ejemplos de destilación) y SystemVerilog-RL-12k (12.000 ejemplos para refuerzo), complementados con MetRex y the-stack-v2-dedup. El artículo asociado (arXiv 2612.17179, DATE 2027) describe la receta como "From Coverage to Checking", centrada en estímulos y comprobación funcional.

La innovación destacable es el enfoque de post-entrenamiento orientado a la parte de verificación que los modelos guiados por cobertura dejan de lado: la comprobación funcional. El modelo razona un plan de pruebas antes de generar el testbench. La evaluación se realizó con vLLM y herramientas EDA de código abierto, portando la puntuación de CVDP desde herramientas comerciales a Verilator.

## Capacidades

- Generación de testbenches en SystemVerilog a partir de un diseño RTL.
- Razonamiento de plan de pruebas: deriva un test plan antes de generar estímulos.
- Generación de estímulos (stimulus) para ejercitar el diseño bajo verificación.
- Comprobación funcional: añade checks que detectan comportamiento incorrecto.
- Generación de aserciones (assertions) en SystemVerilog.
- Depuración (debug) de problemas de verificación.
- Razonamiento multi-paso y modo de razonamiento (modelo de razonamiento denso).
- Uso en entornos de agente de código (evaluado con OpenCode como harness).
- Capacidades multimodales heredadas: la etiqueta image-text-to-text del repositorio sugiere entrada imagen-texto, aunque no se detalla su uso en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Verificación de bloques RTL en flujo abierto: dado un módulo SystemVerilog, el modelo genera un testbench con estímulos y checks que se ejecuta con Verilator o Icarus Verilog, encajando en pipelines de CI de hardware sin herramientas comerciales.
- Generación de estímulos dirigidos a cobertura: a partir de una especificación y el código del DUT, produce un testbench orientado a alcanzar la cobertura objetivo (evaluado en AutoEval-ECov con 84,7 % pass@1).
- Comprobación funcional automatizada: el modelo añade checks que detectan comportamiento incorrecto, cubriendo la parte que los modelos orientados a cobertura no abordan.
- Generación de aserciones SystemVerilog: incorpora assertions al testbench para validar invariantes del diseño (42,4 % en cid014 de CVDP).
- Depuración asistida de fallos de verificación: analiza fallos y propone correcciones en el testbench o en la interpretación del diseño (60,6 % en cid016).
- Agente de verificación en IDE o harness de código: integrado en OpenCode u otro agente, el modelo ejecuta ciclos multi-paso de generación, ejecución y corrección de testbenches (65,0 % en stimulus agéntico).
- Formación y prototipado en verificación: al ser apache-2.0 y con datasets abiertos, sirve para experimentar con recetas de post-entrenamiento en EDA sin depender de licencias comerciales.

## Benchmarks y rendimiento

Resultados reportados en el artículo, pass@1 estimado con cinco muestras por problema, evaluados con vLLM. CVDP v1.1.0 no agéntico:

| Modelo | Stimulus (cid012) | Checking (cid013) | Assertion (cid014) | Debug (cid016) |
|---|---:|---:|---:|---:|
| Kimi-K2.5 | 22,1 % | 23,4 % | 36,1 % | 64,6 % |
| GLM-5.2-FP8 | 34,0 % | 14,0 % | 33,1 % | 44,6 % |
| DeepSeek-V4-Flash-0731 | 22,1 % | 18,5 % | 28,1 % | 65,1 % |
| Gemma-4-31B | 24,8 % | 17,7 % | 33,1 % | 63,4 % |
| Qwen3.6-27B | 19,4 % | 15,1 % | 22,4 % | 58,9 % |
| Qwen3.5-9B | 3,0 % | 1,9 % | 4,8 % | 22,9 % |
| CheckmateRTL-9B | 29,5 % | 23,0 % | 15,8 % | 29,1 % |
| CheckmateRTL-27B | 37,0 % | 36,2 % | 42,4 % | 60,6 % |

CVDP v1.1.0 heavy agentic (OpenCode como harness):

| Modelo | Stimulus (cid012) | Checking (cid013) | Assertion (cid014) | Debug (cid016) |
|---|---:|---:|---:|---:|
| Kimi-K2.5 | 37,5 % | 40,0 % | 37,1 % | 54,6 % |
| GLM-5.2-FP8 | 52,5 % | 22,9 % | 60,0 % | 58,6 % |
| DeepSeek-V4-Flash-0731 | 65,0 % | 34,3 % | 51,4 % | 57,9 % |
| Gemma-4-31B | 17,5 % | 14,3 % | 22,9 % | 31,8 % |
| Qwen3.6-27B | 32,5 % | 17,1 % | 20,0 % | 46,8 % |
| Qwen3.5-9B | 5,0 % | 0,0 % | 5,7 % | 18,6 % |
| CheckmateRTL-9B | 25,0 % | 11,4 % | 20,0 % | 24,6 % |
| CheckmateRTL-27B | 65,0 % | 42,9 % | 31,4 % | 46,4 % |

AutoEval-ECov (156 problemas de VerilogEval reformulados como generación de estímulos con cobertura objetivo del 100 %):

| Modelo | Pass@1 |
|---|---:|
| Kimi-K2.5 | 37,1 % |
| GLM-5.2-FP8 | 81,5 % |
| DeepSeek-V4-Flash-0731 | 43,5 % |
| Gemma-4-31B | 77,7 % |
| Qwen3.6-27B | 56,7 % |
| Qwen3.5-9B | 3,2 % |
| CheckmateRTL-9B | 79,5 % |
| CheckmateRTL-27B | 84,7 % |

Nota de alcance: la puntuación de stimulus, checking y assertion de CVDP se portó de herramientas comerciales a Verilator, por lo que no es directamente comparable con puntuaciones del flujo comercial. Las puntuaciones de assertion son cotas superiores porque Verilator no soporta completamente la cobertura de aserciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo denso de 27B en FP16 requiere aproximadamente 55 GB de pesos, y en cuantización de 8 bits unos 27 GB; estos cálculos no proceden de la model card.
- GPU recomendadas: no disponible. La evaluación se realizó con vLLM, sin detallar el hardware.
- Cabe en GPU de consumo: no disponible. Con cuantización agresiva (4 bits, ~14 GB) podría caber en GPUs de 16-24 GB, pero no se confirma en la documentación.
- Opciones de despliegue: vLLM (usado en la evaluación); compatible con endpoints (etiqueta endpoints_compatible). Otros motores (llama.cpp, Ollama, TGI) no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Stimulus (cid012) | Checking (cid013) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| CheckmateRTL-27B | 27B | 37,0 % | 36,2 % | apache-2.0 | Hugging Face |
| Qwen3.6-27B (base) | 27B | 19,4 % | 15,1 % | no disponible en la información | Hugging Face |
| Gemma-4-31B | 31B | 24,8 % | 17,7 % | no disponible en la información | Hugging Face |
| GLM-5.2-FP8 | no disponible | 34,0 % | 14,0 % | no disponible en la información | Hugging Face |
| Kimi-K2.5 | ~1T | 22,1 % | 23,4 % | no disponible en la información | Hugging Face |

El modelo supera a su base Qwen3.6-27B en todas las categorías de CVDP y a modelos de mayor tamaño en stimulus y checking, aunque queda por detrás en debug frente a DeepSeek-V4-Flash-0731 (65,1 % frente a 60,6 %) y en assertion agéntico frente a GLM-5.2-FP8.

## Limitaciones y advertencias

- Las puntuaciones de CVDP se obtuvieron con un flujo portado a Verilator y no son directamente comparables con las del flujo comercial de EDA.
- Las puntuaciones de assertion son cotas superiores por limitaciones de cobertura de aserciones en Verilator.
- El entrenamiento usa tareas de un solo turno; el rendimiento agéntico se evaluó sin bucle de retroalimentación del evaluador.
- El modelo está especializado en SystemVerilog y verificación de diseño; su rendimiento en tareas generales de texto o código no se documenta.
- Idiomas soportados no disponibles; el foco es código y documentación técnica en inglés.
- Riesgo de alucinación en la generación de testbenches: los checks y estímulos pueden ser sintácticamente válidos pero semánticamente incorrectos, por lo que requieren ejecución y validación con EDA.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.6-27B, no detallada aquí.
- El tamaño del repositorio (109,4 GB) implica requisitos de almacenamiento considerables para descarga y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI-Institute-BSC/CheckmateRTL-27B
- Variante 9B: https://huggingface.co/AI-Institute-BSC/CheckmateRTL-9B
- Dataset SystemVerilog-Distill-86k: https://huggingface.co/datasets/AI-Institute-BSC/SystemVerilog-Distill-86k
- Dataset SystemVerilog-RL-12k: https://huggingface.co/datasets/AI-Institute-BSC/SystemVerilog-RL-12k
- Artículo (arXiv 2612.17179): https://arxiv.org/abs/2612.17179
- Benchmark CVDP: https://github.com/NVlabs/cvdp_benchmark
- Verilator: https://github.com/verilator/verilator
- Icarus Verilog: https://github.com/steveicarus/iverilog
- Yosys: https://github.com/YosysHQ/yosys
- Contacto: cristian.gutierrez@bsc.es
