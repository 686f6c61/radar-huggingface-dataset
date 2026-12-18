# intel-ai/MiniMax-M2.7-NVFP4-E5M3-AutoRound

## Resumen

MiniMax-M2.7-NVFP4-E5M3-AutoRound es una version cuantizada a 4 bits del modelo MiniMax-M2.7 de MiniMaxAI, generada por Intel mediante su herramienta AutoRound (version 0.17.0). La cuantizacion emplea el esquema NVFP4 E5M3 W4A4: pesos y activaciones en FP4 E2M1, escalas de bloque sin signo E5M3 con tamano de grupo 16 y sin escala global por tensor, con escalado dinamico por bloque en las activaciones. El proceso se realizo en modo "model-free", es decir, sin necesidad de datos de calibracion.

El checkpoint cuantiza capas Linear seleccionadas, incluidas las proyecciones de atencion y las proyecciones de expertos del bloque MoE; quedan fuera de la cuantizacion los routers del MoE, los embeddings y el `lm_head`, que conservan su precision original. La cache KV y el softmax de atencion no forman parte de esta cuantizacion W4A4. El objetivo es reducir el peso en disco y los requisitos de memoria del modelo base manteniendo una recuperacion de rendimiento superior al 98% en los benchmarks evaluados.

El modelo esta pensado para despliegue en produccion con vLLM sobre hardware NVIDIA que soporte kernels FP4 Marlin, y resulta relevante porque demuestra que una cuantizacion agresiva W4A4 puede aplicarse a un modelo MoE de gran tamano con perdida minima de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, segun tag `minimax_m2` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 102400` |
| Tipos de cuantizacion | NVFP4 E5M3 W4A4 (pesos y activaciones FP4 E2M1, escalas de bloque E5M3, grupo 16); cache KV en FP8 como ajuste de runtime |
| Idiomas soportados | no disponible |
| Licencia | other (se remite a la licencia del modelo base MiniMaxAI/MiniMax-M2.7) |
| Formato de pesos | safetensors, empaquetado `auto_round:llm_compressor_nvfp4_e5m3` |

## Arquitectura y entrenamiento

El checkpoint es una version cuantizada de MiniMaxAI/MiniMax-M2.7, un modelo de tipo mixture of experts con soporte para tool calling y razonamiento segun los parsers indicados en el ejemplo de despliegue (`--tool-call-parser minimax_m2` y `--reasoning-parser minimax_m2`). La cuantizacion se aplico con AutoRound 0.17.0 en flujo model-free, con el esquema NVFP4_E5M3 y formato `auto_round`. Los elementos FP4 E2M1 representan pesos y activaciones, las escalas de bloque son E5M3 sin signo con grupo de 16 y no existe escala global por tensor; las activaciones usan escalado dinamico por bloque.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La innovacion tecnica destacable es el propio esquema de cuantizacion: NVFP4 E5M3 W4A4 con escalas de bloque E5M3 y cuantizacion-decuantizacion (QDQ) en las activaciones, ejecutada con kernels FP4 Marlin en lugar de computo nativo NVFP4.

## Capacidades

- Generacion de texto conversacional en el pipeline `text-generation`, con soporte de plantillas de chat (`conversational`).
- Razonamiento y resolucion de problemas matematicos: los benchmarks AIME 2025 y GSM8K muestran rendimiento casi identico al modelo original.
- Capacidades de agente y razonamiento multi-paso: el ejemplo de despliegue habilita `--enable-auto-tool-choice` y un parser de razonamiento especifico (`minimax_m2`).
- Tool calling / function calling mediante el parser `minimax_m2` en vLLM.
- Capacidades de ingenieria de software: evaluado en SWE-bench Verified Mini Agentic.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con ventanas de contexto de hasta 102.400 tokens en la configuracion de ejemplo, lo que permite mantener historial largo y documentos de referencia en la misma sesion.
- Agentes de codigo en produccion: el soporte de tool calling y el parser de razonamiento permiten integrarlo en pipelines que invocan herramientas externas, ejecutan tests y resuelven tareas de SWE-bench con una recuperacion del 98,11% respecto al modelo original.
- Razonamiento matematico asistido: con un 87,78% en AIME 2025 y un 96,34% en GSM8K, es adecuado para tutoria o generacion de soluciones paso a paso donde la precision aritmetica es critica.
- Despliegue en infraestructura con memoria limitada: al ser una cuantizacion W4A4 sobre un MoE, reduce el peso en disco (el repo ocupa 130,6 GB) y permite servir el modelo con `--gpu-memory-utilization 0.85` y cache KV en FP8.
- Evaluacion de calidad y benchmarking interno: util como checkpoint de referencia para comparar el impacto de la cuantizacion NVFP4 frente al modelo original en tareas de razonamiento y agentes.
- Generacion de codigo con contexto largo: la ventana de 102.400 tokens y el soporte de chunked prefill (`--enable-chunked-prefill`) permiten procesar repositorios o documentos extensos en una sola peticion.
- Integracion en endpoints compatibles: el tag `endpoints_compatible` indica que puede servirse como endpoint de texto generico para aplicaciones que consumen APIs de tipo chat.

## Benchmarks y rendimiento

Los resultados cuantizados se calculan como la media de tres de cinco ejecuciones (se descartan la mejor y la peor). La recuperacion es el cociente entre la puntuacion cuantizada y la del modelo original, en porcentaje.

| Benchmark | Modelo original | NVFP4 E5M3 | Recuperacion |
|---|---:|---:|---:|
| AIME 2025 | 87,78 | 87,78 | 100,00% |
| GPQA Diamond | 88,55 | 88,38 | 99,81% |
| GSM8K | 96,67 | 96,34 | 99,66% |
| PIQA | 94,51 | 94,23 | 99,70% |
| SWE-bench Verified Mini Agentic | 70,67 | 69,33 | 98,11% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 130,6 GB, por lo que el checkpoint completo en disco ronda ese tamano; la VRAM necesaria depende de la longitud de contexto, el tamano de la cache KV y el grado de paralelismo.
- GPU recomendadas: no se especifican modelos concretos; el flujo evaluado usa vLLM 0.32.0 con kernels FP4 Marlin, lo que implica GPUs NVIDIA compatibles con esos kernels (serie Hopper/Ada o superior).
- Cabe en GPU consumer: no disponible; no se confirma soporte en GPUs de consumo.
- Opciones de despliegue: vLLM 0.32.0 con el plugin QDQ de Intel Neural Compressor (PR #2621); no se documentan llama.cpp, Ollama ni TGI para este formato.
- Parametros de runtime recomendados en el ejemplo: `--dtype bfloat16`, `--trust-remote-code`, `--kv-cache-dtype fp8`, `--gpu-memory-utilization 0.85`, `--max-model-len 102400`, `--enable-chunked-prefill`, `NCCL_NVLS_ENABLE=0` y `VLLM_QDQ=1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M2.7-NVFP4-E5M3-AutoRound | no disponible | no disponible (ejemplo: 102.400) | NVFP4 E5M3 W4A4 | other | Hugging Face (intel-ai) |
| MiniMaxAI/MiniMax-M2.7 (base) | no disponible | no disponible | sin cuantizar | other | Hugging Face (MiniMaxAI) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria o tamano en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo puede generar contenido factualmente incorrecto y no debe usarse como fuente de verdad; la model card recomienda pruebas de seguridad antes de cualquier despliegue.
- Riesgo de sesgos y de generar contenido ofensivo o inapropiado heredado del modelo base y de sus datasets de ajuste.
- La licencia es "other" y se remite a la del modelo base; la model card advierte de que no constituye asesoria legal y recomienda consultar a un abogado antes de uso comercial.
- Requiere una implementacion de inferencia que soporte el tipo de dato `nvfp4_v2` de AutoRound y las escalas de bloque E5M3; el flujo evaluado usa QDQ con kernels FP4 Marlin, no computo nativo NVFP4.
- La cache KV y el softmax de atencion no estan cuantizados en W4A4; la cache KV en FP8 es un ajuste de runtime independiente.
- Los routers del MoE, los embeddings y el `lm_head` permanecen en precision original, por lo que el ahorro de memoria no es uniforme en todas las capas.
- No se especifican idiomas soportados ni resultados de benchmarks multilingues.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/MiniMax-M2.7-NVFP4-E5M3-AutoRound
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M2.7
- AutoRound (GitHub): https://github.com/intel/auto-round
- Intel Neural Compressor (GitHub): https://github.com/intel/neural-compressor
- Plugin QDQ para vLLM (PR #2621): https://github.com/intel/neural-compressor/pull/2621
- Paper AutoRound (arXiv): https://arxiv.org/abs/2309.05516
