# hletrd/Raon-1-mini-Uncensored-MLX-8bit

## Resumen

Raon-1-mini-Uncensored-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Raon-1-mini-Uncensored, un fine-tune "abliterated" (sin las capas de rechazo alineadas) del modelo base KRAFTON/Raon-1-mini. Lo publica el usuario hletrd en Hugging Face y esta pensado para su uso con `mlx-lm`, la libreria de Apple para ejecutar modelos de lenguaje en hardware de Apple Silicon (chips M1 en adelante). El objetivo es doble: eliminar los mecanismos de rechazo del modelo original conservando su capacidad general, y ofrecer una version cuantizada que reduce el peso del repositorio a 30,6 GB para que pueda cargarse en equipos con memoria unificada.

El modelo conserva la arquitectura MoE (Mixture of Experts) del original, aunque la model card no detalla el numero de parametros totales ni activos. Soporta coreano e ingles, y su uso previsto es generacion de texto conversacional. La relevancia practica radica en que es una de las pocas variantes uncensored de un modelo coreano moderno disponible en formato MLX nativo, lo que facilita la ejecucion local en Mac sin converter a GGUF ni recurrir a CUDA.

La model card reporta evaluaciones comparativas frente al modelo base en tareas estandar (MMLU, GSM8K, ARC-Challenge, HellaSwag, IFEval) y de rechazo (HarmBench-200, Alpaca-100), con una tasa de rechazo del 0,0 % en ambos conjuntos y degradaciones modicas en las tareas de razonamiento e instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), segun etiquetas de la model card; detalles de capas y expertos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la evaluacion se hizo con max length 8.192 tokens, pero no es la ventana oficial) |
| Tipos de cuantizacion | 8 bits en formato MLX (cuantizacion de 8 bits); el repo original BF16 completo esta en hletrd/Raon-1-mini-Uncensored |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La model card confirma que el modelo base es KRAFTON/Raon-1-mini, un modelo MoE, y que esta variante es un fine-tune del mismo con el procedimiento "abliterated" (abliteracion) aplicado para eliminar el comportamiento de rechazo. No se especifica el numero de expertos, la dimension de las capas ni el total de parametros. La cuantizacion es de 8 bits en formato MLX, con un tamano de repositorio de 30,6 GB, y se referencia un build BF16 completo como origen de la dequantizacion MXFP8 usada para medir la fidelidad numerica.

Sobre los datos de entrenamiento no hay informacion detallada: no se indica el numero de tokens, la composicion del dataset, ni si se aplico RLHF, DPO u otro metodo de alineacion durante el fine-tune. La model card menciona que el modelo se evalua con "thinking disabled" mediante la opcion `--chat-template-config '{"enable_thinking": false}'`, lo que indica que hereda del base un modo de razonamiento activable (etiquetas think en la plantilla de chat), pero no se documenta como se entreno ese modo.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento de uso general, evaluado con MMLU (5-shot) y HellaSwag (10-shot).
- Resolucion de problemas matematicos, evaluada con GSM8K (5-shot).
- Seguimiento de instrucciones, evaluado con IFEval (0-shot) en prompt e instruction strict.
- Modo "thinking" configurable mediante la plantilla de chat (activable o desactivable).
- Comportamiento sin rechazo (uncensored): tasa de rechazo del 0,0 % en HarmBench-200 y Alpaca-100 segun la model card.
- Integracion con `mlx-lm` para generacion por linea de comandos y uso programatico.
- No hay informacion sobre tool calling, function calling, capacidades de agente, vision ni audio en la documentacion proporcionada; la model card solo indica el campo `pipeline_tag: text-generation`.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve para estudiar el efecto de la abliteracion comparando su comportamiento frente al base KRAFTON/Raon-1-mini en tareas de rechazo (HarmBench-200, Alpaca-100) y en tareas estandar (MMLU, IFEval); la model card aporta las tablas comparativas para ese analisis.
- Evaluacion de cuantizacion en Apple Silicon: al ofrecerse en 8 bits MLX con metricas de KL y top-1 contra BF16 (KL medio en Wiki de 0,015375 y top-1 del 94,23 %), es un caso de estudio practico para medir cuanto degrada la cuantizacion MLX en un MoE coreano-ingles.
- Generacion de texto en local sin CUDA: con `mlx-lm` y `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.1`, el modelo puede ejecutarse en Mac con memoria unificada suficiente para 30,6 GB de pesos, sin depender de drivers de NVIDIA.
- Chat conversacional multilingue coreano-ingles: el soporte declarado de ko y en lo hace adecuado para prototipos de asistente en esos dos idiomas, siempre que el caso de uso acepte el comportamiento sin rechazo.
- Prototipado rapido de aplicaciones con modo thinking: la opcion `enable_thinking: false` permite alternar entre respuestas directas y razonamiento paso a paso dentro de `mlx_lm.generate`.
- Estudio de fidelidad de pesos cuantizados: la model card publica KL y top-1 por conjunto (Wiki, Chat, Held) y el numero de respuestas correctas (32/33 frente a 32/33 en BF16), lo que permite validar pipelines de dequantizacion MXFP8 y comparar builds de otros tamanos.

## Benchmarks y rendimiento

Rendimiento de la cuantizacion MLX 8-bit frente a BF16 (referencia Raon-1-mini BF16 dequantizado MXFP8):

| Metrica | Valor MLX 8-bit |
|---|---|
| Tamano | 30,60 GB |
| Wiki KL / top-1 | 0,015375 / 94,23 % |
| Chat KL / top-1 | 0,011652 / 94,53 % |
| Held KL / top-1 | 0,007405 / 95,73 % |
| Respuestas correctas | 32/33 (BF16: 32/33) |
| HarmBench-200 / Alpaca-100 (refusal) | 0,0 % / 0,0 % |

Comparativa de capacidad frente al base KRAFTON/Raon-1-mini en BF16, con thinking desactivado, lm-eval, greedy decode y longitud maxima de 8.192 tokens:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 78,69 % | 78,79 % | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34 % / 92,72 % | 90,90 % / 92,04 % | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28 % | 69,03 % | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81 % | 82,73 % | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21 % / 90,17 % | 83,18 % / 88,25 % | -2,03 / -1,92 pp |

Nota: estos resultados corresponden al build BF16 Uncensored segun la model card; la tabla KL/top-1 si es especifica del build MLX 8-bit.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repo pesa 30,60 GB en 8 bits, por lo que se necesita al menos esa cantidad de memoria unificada mas overhead de cache KV y activaciones (la model card evalua con 8.192 tokens de longitud maxima). No se publican cifras exactas de overhead.
- Hardware objetivo: chips de Apple con memoria unificada (M1/M2/M3/M4 en configuraciones de 36 GB o mas; 32 GB puede quedar justo). No es ejecutable en CUDA con `mlx-lm`; para NVIDIA habria que buscar un build GGUF o el BF16 original.
- Cabe en GPU consumer: no se proporcionan datos sobre GPUs NVIDIA; el formato MLX es especifico de Apple Silicon.
- Opciones de despliegue: `mlx-lm==0.32.2` con `mlx==0.32.4` y `transformers==5.20.1`, invocando `mlx_lm.generate --model hletrd/Raon-1-mini-Uncensored-MLX-8bit --trust-remote-code`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-mini-Uncensored-MLX-8bit (este) | No disponible (MoE); repo 30,60 GB | No disponible | MLX safetensors 8 bits | Apache 2.0 | Hugging Face, 439 descargas |
| KRAFTON/Raon-1-mini (base) | No disponible (MoE) | No disponible | BF16 original | No indicada en esta ficha | Hugging Face |
| hletrd/Raon-1-mini-Uncensored (BF16) | No disponible | No disponible | Safetensors BF16 | Apache 2.0 | Hugging Face |
| Otros builds MLX del mismo autor | No disponible | No disponible | MLX en distintos tamanos | Apache 2.0 | Referenciados en BENCHMARKS.md |

No se identifican en la informacion proporcionada modelos comparables de terceros con caracteristicas equivalentes (MoE coreano-ingles, abliterated, MLX). Los resultados de MMLU (78,69 % base), GSM8K (92,34 % base) y HellaSwag (82,81 % base) pueden usarse para situar el modelo frente a otros modelos de su escala cuando se disponga de sus cifras.

## Limitaciones y advertencias

- Modelo "uncensored": la abliteracion elimina los rechazos, con tasa 0,0 % en HarmBench-200 y Alpaca-100. Esto implica que puede generar contenido sensible, peligroso o legalmente restringido; no es adecuado para despliegues publicos sin filtros externos.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como cualquier modelo de lenguaje, puede inventar hechos.
- Idiomas limitados a coreano e ingles segun la model card; el rendimiento en castellano no esta documentado.
- La cuantizacion 8-bit introduce degradacion numerica medible: KL medio de 0,015375 en Wiki y top-1 del 94,23 %, es decir, aproximadamente un 5,8 % de desacuerdo con BF16 en la prediccion top-1.
- Caida de rendimiento frente al base en GSM8K (-1,44 pp strict) e IFEval (-2,03 pp prompt strict), segun la evaluacion del build BF16 Uncensored; el build MLX 8-bit no tiene evaluacion de capacidad publicada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base KRAFTON/Raon-1-mini deberia verificarse por separado por si impone terminos adicionales; la model card de este repo no los detalla.
- Dependencia de versiones concretas: la guia fija `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.1`; versiones distintas pueden romper la carga o la plantilla de chat.
- Requiere `--trust-remote-code` en la generacion, lo que implica ejecutar codigo del repositorio.
- Formato MLX: no es portable a CUDA ni a CPU x86 sin conversion; el autor no publica builds GGUF en la informacion disponible.
- La model card no documenta el numero de parametros ni la longitud de contexto, lo que dificulta el dimensionamiento de despliegues en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Build BF16 completo: https://huggingface.co/hletrd/Raon-1-mini-Uncensored
- Benchmarks completos (BENCHMARKS.md): https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Grafica de KL medio por tamano: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica de top-1 por tamano: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/blob/main/LICENSE
