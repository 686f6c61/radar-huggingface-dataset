# BobClawblaw/Qwen4-35B-A3B-EXL3-8bpw

## Resumen

Qwen4-35B-A3B-EXL3-8bpw es una cuantizacion EXL3 de 8 bits por peso del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La cuantizacion la publica el usuario BobClawblaw y esta orientada especificamente a inferencia en Apple Silicon mediante Metal 4 NAX, con un calibrado Hessiano sobre 65.536 tokens de activaciones reales del modelo BF16 original. El resultado es un checkpoint de 56,95 GiB en disco (61,2 GB de repositorio) que reduce a la mitad el peso del BF16 original (unos 105,9 GiB) manteniendo una fidelidad muy alta respecto al modelo sin cuantizar.

El modelo base es un MoE con 40 capas, 256 expertos por capa y 3 matrices por experto (30.720 matrices enrutadas en total), lo que da 40.795.777.683 parametros reales segun los safetensors. Incorpora una torre de vision de 27 capas, una cabeza MTP (multi-token prediction) embebida y una tabla PLE N-Gram de 128 shards, ademas de soporte de tool calling y salidas estructuradas. La cuantizacion conserva el backbone, la vision y la MTP en BF16/F32 sin perdida, cuantiza los expertos enrutados a 8,00 bpw con codebook `mul1` y comprime la tabla PLE a FP8 E4M3.

Su relevancia practica es doble: por un lado demuestra que un MoE de ~41.000 millones de parametros puede servirse en un solo equipo Apple Silicon con memoria unificada, vision y contexto de 65.536 tokens; por otro, publica metricas de fidelidad (KL, perplejidad, coincidencia top-1/top-5) y de rendimiento (hasta 171,7 tok/s con decodificacion especulativa DFlash2) que permiten evaluar la perdida real de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos por capa, 3 matrices por experto) con torre de vision de 27 capas y cabeza MTP embebida |
| Parametros totales | 40.795.777.683 |
| Parametros activos | no disponible (el nombre indica A3B, pero no se detalla en la informacion) |
| Longitud de contexto | 65.536 tokens (configuracion verificada de servido) |
| Tipos de cuantizacion | EXL3 8,00 bpw (`mul1` codebook) en expertos enrutados; backbone/dense/vision/MTP en BF16/F32 sin perdida; tabla PLE en FP8 E4M3 con escala por tensor; KV cache BF16 sin perdida |
| Idiomas soportados | no disponible (la evaluacion incluye texto multilingue, pero no se enumeran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), tokenizer.json, chat_template.jinja, tokenizer_config.json, tiktoken.model |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 256 expertos por capa, cada uno con tres matrices (gate, up y down), lo que suma 30.720 matrices enrutadas. A esto se anaden un backbone denso, una torre de vision de 27 capas, una cabeza MTP para prediccion multi-token y una tabla PLE N-Gram de 128 shards. La cuantizacion no modifica la topologia: mantiene el backbone, la vision y la MTP en BF16/F32 verbatim (7,69 GiB) y solo comprime los expertos y la tabla PLE.

El proceso de cuantizacion usa el cuantizador nativo EXL3 para Metal de TensorFold, con calibracion sobre 65.536 tokens (128 x 512) de estadisticas Hessianas de activaciones MoE recogidas capa a capa del modelo BF16. Sobre esa calibracion aplica codificacion de retícula QTIP a 8,00 bpw con codebook `mul1`, rotacion Hadamard, realimentacion de error LDLQ y Viterbi de trellis. La calidad de reconstruccion por capa medida en SQNR es de 41,89 dB de media en `gate_up_proj` (rango 41,14-42,87 dB) y 37,11 dB de media en `down_proj` (rango 36,38-37,38 dB). No se dispone de informacion sobre el dataset de preentrenamiento, el numero de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking activable (la model card reporta 10/10 en una prueba de logica con thinking activado y 9/10 desactivado).
- Generacion de codigo: la evaluacion por dominio muestra una perplejidad de 2,4255 en codigo (Python/Zig) y un 98,43% de coincidencia top-1 con el BF16.
- Vision integrada mediante el flag `--vision`, con 6/6 aciertos en la prueba reportada y 56,9 tok/s.
- Tool calling / function calling: 5/5 en las variantes probadas (`auto`, `required`, nombrada, con thinking y en streaming).
- Salidas estructuradas con xgrammar: 18/18, incluyendo rechazo correcto de regex invalidas con error 400.
- Decodificacion especulativa con el drafter DFlash2 (bloque 8) y con la cabeza MTP embebida, con paridad exacta en modo greedy.
- Capacidades multilingues: la evaluacion incluye un dominio multilingue con perplejidad 6,5291, aunque no se enumeran los idiomas soportados.
- Procesamiento image-text-to-text como pipeline declarado.

## Casos de uso

- Asistente de razonamiento en local sobre Apple Silicon: el checkpoint permite ejecutar un MoE de ~41.000 millones de parametros con contexto de 65.536 tokens en memoria unificada, sin GPU dedicada, usando TensorFold con Metal 4 NAX.
- Generacion de codigo en estaciones de trabajo Mac: con 98,43% de coincidencia top-1 frente a BF16 en el dominio de codigo y 184,5 tok/s con decodificacion especulativa en fase de codigo, es adecuado para autocompletado y generacion de parches en editores o pipelines locales.
- Automatizacion de agentes con tool calling: las 5/5 pruebas de tool calling y las 18/18 de salidas estructuradas permiten integrarlo en flujos que requieren llamadas a funciones con esquemas JSON validados.
- Analisis de documentos e imagenes: la torre de vision de 27 capas, conservada en BF16, permite tareas image-text-to-text como extraccion de datos de capturas o descripcion de diagramas tecnicos.
- Procesamiento de contexto largo: 65.536 tokens verificados sirven para resumir repositorios, actas o documentacion tecnica extensa en una sola pasada.
- Servicio de inferencia privado en hardware de escritorio: al no requerir GPU de centro de datos, encaja en escenarios con requisitos de soberania de datos donde no se puede enviar contenido a la nube.
- Evaluacion de cuantizaciones: las metricas de KL, perplejidad y coincidencia top-1/top-5 publicadas lo convierten en referencia para comparar tecnicas de cuantizacion EXL3 frente a BF16 y frente al checkpoint hermano de 4,00 bpw.

## Benchmarks y rendimiento

Fidelidad frente a BF16 en corpus retenido de 4 dominios (2.048 tokens, 512 por dominio):

| Checkpoint | PPL global | Delta PPL | KL media | KL mediana | KL p95 | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | 5,5057 | 0,0000 | 0,000000 | 0,000000 | 0,000000 | 100,00% | 100,00% |
| EXL3 8,00 bpw (este repo) | 5,5049 | -0,0008 | 0,024309 | 0,005036 | 0,090383 | 94,28% | 99,80% |
| EXL3 4,00 bpw (referencia) | 5,4242 | -0,0815 | 0,048248 | 0,010496 | 0,193619 | 91,98% | 99,56% |

Desglose por dominio para EXL3 8,00 bpw frente a BF16 (511 tokens puntuados por dominio):

| Dominio | PPL BF16 | PPL 8bpw | KL media | KL mediana | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Codigo | 2,4520 | 2,4255 | 0,005604 | 0,000476 | 98,43% | 100,00% |
| Tecnico | 9,2478 | 9,3376 | 0,018367 | 0,012477 | 92,37% | 100,00% |
| Wikipedia | 6,2090 | 6,2104 | 0,027915 | 0,006123 | 93,74% | 99,41% |
| Multilingue | 6,5263 | 6,5291 | 0,045352 | 0,006990 | 92,56% | 99,80% |

Rendimiento verificado en Apple M5 Ultra con Metal 4 NAX, contexto de 65.536 tokens y `--vision`:

| Prueba | Resultado | Velocidad |
|---|---|---:|
| Puerta de logica de 10 preguntas (thinking on) | 10/10 (100,0%), 0 fugas, 0 cortes | 92,9 tok/s |
| Puerta de logica de 10 preguntas (thinking off) | 9/10 (90,0%), igual que BF16 | 87,5 tok/s |
| Salidas estructuradas (xgrammar) | 18/18 | no disponible |
| Tool calling | 5/5 | no disponible |
| Vision integrada (`--vision`) | 6/6 (100,0%), 0 errores | 56,9 tok/s |
| Decodificacion especulativa DFlash2 | 4/4 paridad greedy exacta, 1,73x | 171,7 vs 99,5 tok/s en plano |
| Especulativa por fase (prosa/codigo/estructurado/lista) | 4/4 exactas | 134,1 / 184,5 / 215,6 / 152,4 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 61,2 GB de repositorio (56,95 GiB en disco segun la model card).
- Memoria: el checkpoint esta disenado para memoria unificada de Apple Silicon; se ha verificado en un Apple M5 Ultra con contexto de 65.536 tokens y vision activada. No se especifica la cantidad exacta de memoria unificada necesaria.
- GPU dedicadas: no hay datos de despliegue en A100, H100 ni RTX 4090; el formato EXL3 de este repositorio esta orientado a Metal.
- GPU de consumo: no se documenta soporte para GPUs consumer NVIDIA o AMD en esta publicacion.
- Despliegue: `tensorfold-native` compilado con Zig 0.17.0 desde la rama `feat/qwen4-metal4-unified` de BobClawblaw/TensorFold, con flags `--drafter`, `--vision`, `--context 65536` y `--port`. `--no-drafts` desactiva la decodificacion especulativa.
- Latencia y throughput: 99,5 tok/s en modo plano y 171,7 tok/s con DFlash2 en el M5 Ultra; 56,9 tok/s en vision; 215,6 tok/s en fase estructurada.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-8bpw (este) | 40.795.777.683 | 65.536 | KL media 0,0243; 94,28% top-1; 171,7 tok/s con DFlash2 en M5 Ultra | Apache 2.0 | Hugging Face, orientado a Metal |
| Qwen4-35B-A3B-EXL3-4bpw | no disponible | no disponible | KL media 0,0482; 91,98% top-1; PPL 5,4242 | Apache 2.0 | Hugging Face, checkpoint hermano |
| Qwen/Qwen4-35B-A3B (BF16) | 40.795.777.683 | no disponible | Referencia: PPL 5,5057, 100% top-1 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion introduce ademas una divergencia medible (KL media 0,0243, 94,28% de coincidencia top-1), de modo que aproximadamente 1 de cada 18 tokens greedy puede diferir del BF16.
- La perdida de fidelidad es mayor en el dominio multilingue (KL media 0,0454) y en el tecnico (0,0184) que en codigo (0,0056).
- No se enumeran los idiomas soportados; el comportamiento fuera de los idiomas del corpus de evaluacion no esta verificado.
- El checkpoint esta disenado y verificado exclusivamente para Apple Silicon con Metal 4 NAX; no hay evidencia de funcionamiento en CUDA, ROCm ni CPU.
- Requiere compilar una rama especifica de TensorFold con Zig 0.17.0; no es compatible con runtimes de inferencia estandar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-07, por lo que no cuenta con validacion de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint hermano 4,00 bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw
- Rama TensorFold Metal 4 NAX: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Guia de servido en Apple Silicon: https://github.com/BobClawblaw/qwen4-35b-a3b-exl3-8bpw-metal
- Recibos recipe-harness (run de logica): https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-a3b-exl3-8bpw-m5/20261207-091648-logic/
- Puerta de logica de 10 preguntas: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-a3b-exl3-8bpw-m5/
- Ledger de estadisticas: https://github.com/BobClawblaw/recipe-harness/blob/main/stats/qwen4-35b-a3b-exl3-8bpw-m5.md
