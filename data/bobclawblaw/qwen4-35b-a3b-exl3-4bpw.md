# BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-EXL3-4bpw es una cuantización EXL3 de 4 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario BobClawblaw. Se trata de un checkpoint derivado que preserva el backbone, la torre de visión y el módulo MTP (multi-token prediction) en BF16 verbatim, mientras comprime las 30.720 matrices de expertos enrutados a 4.00 bpw mediante el codebook `mul1` de EXL3. El objetivo es servir el modelo completo con contexto de 262.144 tokens en hardware de consumo: una NVIDIA RTX 5090 de 32 GB o un Apple Silicon con 64 GB o más de memoria unificada.

La relevancia de esta ficha radica en que demuestra que un MoE de 32.742.714.003 parámetros totales y aproximadamente 3.000 millones activos puede ejecutarse con una degradación de calidad prácticamente nula: la perplejidad en WikiText-2 baja de 7,4817 a 7,4741 y la coincidencia top-1 codiciosa con el BF16 original es del 92,18%. El autor reporta además serving nativo en TensorFold con decodificación especulativa, vision, tool calling y salidas estructuradas.

La arquitectura subyacente combina atención QSA, capas Gated DeltaNet, hyper-connections y una tabla PLE de n-gramas de 128 shards almacenada en FP8 E4M3 fuera de VRAM. El checkpoint ocupa 41,91 GiB en disco pero solo 23,15-23,27 GiB de pesos en GPU, lo que lo hace viable en una única RTX 5090. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con atención QSA, Gated DeltaNet, hyper-connections y MTP; torre de visión de 27 capas |
| Parametros totales | 32.742.714.003 |
| Parametros activos | A3B (aproximadamente 3.000 millones, según nomenclatura del modelo base) |
| Longitud de contexto | 262.144 tokens (BF16 KV) |
| Tipos de cuantizacion | EXL3 4.00 bpw `mul1` en expertos enrutados; BF16/F32 verbatim en backbone, visión y MTP; FP8 E4M3 en tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards de expertos EXL3, 1 backbone BF16, 5 shards PLE FP8, tokenizer tiktoken + JSON) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer disperso con mezcla de expertos: 40 capas, 256 expertos enrutados por capa y 3 matrices por experto (30.720 matrices en total). La arquitectura incorpora atención QSA, capas Gated DeltaNet para modelado secuencial eficiente, hyper-connections entre bloques y un módulo MTP embebido de 31 tensores que habilita decodificación especulativa sin pérdida. Dispone además de una torre de visión de 27 capas y 333 tensores, y de una tabla PLE (probablemente positional/lookup embedding de n-gramas) distribuida en 128 shards.

Esta ficha concreta no entrena el modelo, sino que lo cuantiza. El autor aplica calibración Hessiana sobre 250 secuencias de 2.048 tokens para las 30.720 matrices de expertos, logrando una similitud coseno media de 0,999834 frente a BF16, un SQNR medio de 50,35 dB y un error Frobenius relativo medio del 1,22%. El backbone, la visión y el MTP se copian bit a bit en BF16/F32. La tabla PLE se comprime a FP8 E4M3 con un `weight_scale` escalar de 0,00512695 y se mapea desde RAM del host, sin consumir VRAM. No se documentan datos de entrenamiento originales ni procesos de RLHF/DPO en la información disponible; esos detalles corresponden al modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (thinking) activable y desactivable.
- Procesamiento de imagen y texto (`image-text-to-text`), gracias a la torre de visión de 27 capas preservada en BF16.
- Tool calling y function calling con salidas estructuradas.
- Decodificación especulativa nativa mediante MTP sin pérdida, y externa con DFlash2.
- Soporte de contexto largo de hasta 262.144 tokens en BF16 KV.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo agente con razonamiento encadenado y ejecución de herramientas.
- Cuantización selectiva que mantiene intactas las capas críticas (normas, embeddings, `lm_head`, expertos compartidos).

## Casos de uso

- Asistente de razonamiento en estación de trabajo local: con 262.144 tokens de contexto y modo thinking, el modelo puede resolver problemas lógicos de varios pasos sin salir de una RTX 5090 o un Mac con memoria unificada, evitando costes de API.
- Análisis de documentos largos con imágenes intercaladas: la torre de visión en BF16 permite procesar PDFs escaneados, gráficos e informes extensos en una sola pasada de contexto, algo inviable en modelos de 7B-14B.
- Automatización de agentes con tool calling: las salidas estructuradas y el soporte de function calling permiten integrar el modelo en pipelines de agentes que consultan APIs, bases de datos o sistemas de ficheros.
- Generación de código asistida en local: el modelo puede integrarse en un IDE o en CI/CD mediante tool calling, con la ventaja de que los pesos no salen del equipo y la latencia es predecible.
- Serving multiusuario en hardware de consumo: gracias a los 23,15-23,27 GiB de pesos en GPU y a la tabla PLE mapeada en RAM, un único RTX 5090 puede atender varias sesiones concurrentes con contexto moderado.
- Investigación en cuantización: el checkpoint sirve como referencia reproducible para estudiar el impacto de EXL3 4 bpw en MoE grandes, con métricas de KL, perplejidad y acuerdo top-1 publicadas.
- Despliegue en Apple Silicon para prototipado: la receta Metal 4 NAX permite ejecutar el modelo completo en un Mac con 64 GB o más de memoria unificada, útil para demos y evaluación sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | BF16 original | EXL3 4bpw + FP8 PLE | Delta |
|---|---:|---:|---:|
| Perplejidad WikiText-2 (204.800 tokens) | 7,4817 | 7,4741 | -0,0076 (-0,10%) |
| Ground-truth en top-1 | 56,50% | 56,52% | +0,02 pp |
| Ground-truth en top-5 | 79,50% | 79,50% | 0,00 pp |
| Acuerdo top-1 codicioso | - | 92,18% | - |
| KL medio (EXL3 ‖ BF16) | - | 0,0393 (mediana 0,0128; p90 0,0849) | - |
| Similitud coseno por capa | - | 0,999834 media | - |
| SQNR por capa | - | 50,35 dB media | - |
| Error Frobenius relativo por capa | - | 1,22% media | - |

Rendimiento medido en Apple M5 Ultra con Metal 4 NAX, contexto 65.536, vision y DFlash2: 10/10 en el test de lógica de 10 preguntas con thinking desactivado a 105,6 tok/s (pico 158,0), y 10/10 con thinking activado a 116,3 tok/s. Prefill Metal 4 NAX de 2.048 filas hasta 6.601 tok/s en estado estacionario (7,17x frente a 16 filas). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 23,15-23,27 GiB de pesos en GPU; la tabla PLE FP8 (19,4 GiB) se mapea desde RAM del host y no consume VRAM. El KV cache BF16 a 262.144 tokens requiere memoria adicional no cuantificada en la información disponible.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB, `sm_120`) validada por el autor; Apple Silicon con 64 GB o más de memoria unificada (M5 Ultra validado).
- Cabe en GPU de consumo: sí, en RTX 5090. No se documenta compatibilidad con GPUs de 24 GB o menos.
- Opciones de despliegue: TensorFold (ramas Metal 4 NAX y CUDA del autor), ExLlamaV3 para evaluación; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 105,6-116,3 tok/s en M5 Ultra con contexto 65.536 y DFlash2; prefill de hasta 6.601 tok/s. No hay datos de throughput en RTX 5090 más allá de la validación funcional.
- Disco: 41,91 GiB el checkpoint; 45,1 GB el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4bpw (esta ficha) | 32,74 B (A3B) | 262.144 | EXL3 4 bpw + BF16 backbone + FP8 PLE | Apache 2.0 | Hugging Face, 86 descargas |
| Qwen4-35B-A3B (base) | 32,74 B (A3B) | 262.144 | BF16 | Apache 2.0 | Hugging Face oficial |
| Qwen4-35B-A3B-EXL3-4bpw-v2 | 32,74 B (A3B) | 262.144 | EXL3 4 bpw con calibración Empirical Bayes y Sponge Healing | Apache 2.0 | Hugging Face, mismo autor |
| Qwen4-35B-A3B-EXL3-8bpw | 32,74 B (A3B) | 262.144 | EXL3 8 bpw | Apache 2.0 | Hugging Face, mismo autor |

La comparativa con modelos de otros fabricantes no está disponible en la información proporcionada. Frente al BF16 original, esta versión reduce el peso en disco un 60,4% (de 105,87 GiB a 41,91 GiB) y el peso en GPU a 23,15-23,27 GiB, con una degradación de perplejidad del 0,10%. La v2 del mismo autor reporta una mejora adicional del 11,2% en KL retenido frente a BF16 con idéntico footprint de 19,47 GiB, a costa de un mayor tamaño en disco (41,91 GiB de PLE FP8 en v1 frente a la variante v2).

## Limitaciones y advertencias

- Es un checkpoint cuantizado, no un modelo oficial: la calidad depende de la calibración Hessiana y del codebook `mul1`; el autor reporta métricas favorables, pero no hay validación independiente.
- El acuerdo top-1 codicioso con BF16 es del 92,18%, lo que implica que aproximadamente 8 de cada 100 tokens generados en modo greedy difieren del original; en tareas de razonamiento esto puede amplificarse.
- La tabla PLE se mapea desde RAM del host; el rendimiento depende del ancho de banda de memoria del sistema y del tamaño de la RAM disponible (19,4 GiB adicionales).
- Solo se valida en TensorFold con recetas propias del autor; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad a producción.
- La RTX 5090 requiere `sm_120` y una rama específica de TensorFold; no se garantiza funcionamiento en GPUs anteriores.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de robustez en la información disponible; deben asumirse los del modelo base Qwen4-35B-A3B.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingüe más allá de lo que herede el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado conviene verificar los términos del modelo base y de las herramientas de cuantización (EXL3, TensorFold) por si imponen restricciones adicionales.
- El repositorio tiene 86 descargas y 0 likes: es un artefacto reciente (diciembre de 2026) con poca validación comunitaria.
- El contexto de 262.144 tokens en BF16 KV puede exceder la VRAM disponible en RTX 5090 según el tamaño del KV cache; no se cuantifica en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint v2 para Apple Silicon: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2
- Checkpoint 8 bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-8bpw
- Receta Metal: https://github.com/BobClawblaw/qwen4-35b-a3b-exl3-metal
- Receta CUDA RTX 5090: https://github.com/BobClawblaw/qwen4-35b-a3b-exl3-5090
- Run v2 Metal: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-a3b-exl3-m5/20261208-083844-logic/
- Run v1 Metal: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-a3b-exl3-m5/20261207-150929-logic/
- Ledger de resultados: https://github.com/BobClawblaw/recipe-harness/blob/main/stats/qwen4-35b-a3b-exl3-m5.md
- Telemetría CUDA: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-a3b-exl3-5090/
- Rama TensorFold Metal 4 NAX: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Rama TensorFold CUDA: https://github.com/BobClawblaw/TensorFold/tree/qwen4-35b-5090-exl3
- DFlash2 para Qwen4-35B-A3B: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
