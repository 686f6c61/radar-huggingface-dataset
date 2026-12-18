# HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether

## Resumen

Qwen4-35B-A3B-Single-GPU-Aether es una edicion cuantizada en formato `.aether` del modelo MoE `Qwen/Qwen4-35B-A3B`, publicada por Hadrian Labs (Nueva Zelanda). Su objetivo es permitir que el modelo base completo, con sus 35.000 millones de parametros totales y 3.000 millones activos, quepa integramente en una unica GPU Blackwell de 16 GB (RTX 5060 Ti, 5070 Ti o 5080) sin desbordamiento a RAM del sistema.

Para lograrlo, Hadrian Labs aplica un cuantizador propio de tipo Trellis, denominado STQ-PAIR1 v8, que asigna a cada experto enrutado un regimen de bits independiente entre 2,50 y 4,00 bits por peso (media de 3,102 bpw). El resultado ocupa 26,56 GiB en disco, con 11,78 GiB correspondientes a los expertos enrutados, y mantiene un contexto verificado de 134.220 tokens en una sola tarjeta.

El modelo es relevante porque demuestra que un MoE de 35B puede ejecutarse en hardware de consumo con velocidades de decodificacion de 187 a 291 tok/s y con calidad estadisticamente comparable a cuantizaciones de 4 bits mas pesadas, algo que hasta ahora requeria 32 GB de VRAM o configuraciones multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | 134.220 tokens verificados en 1x 16 GB |
| Tipos de cuantizacion | STQ-PAIR1 v8 (Trellis, Viterbi exacto), 2,50-4,00 bpw por experto, media 3,102 bpw |
| Idiomas soportados | en, zh, fr, de, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aether` (libreria `aether`) |
| Tamano del repo | 28,5 GB |
| Tamano de expertos enrutados | 11,78 GiB (26,56 GiB total en disco) |
| Hardware objetivo | 1x GPU Blackwell 16 GB (RTX 5060 Ti / 5070 Ti / 5080) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Libreria | aether |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base Qwen4-35B-A3B: 35.000 millones de parametros totales con 3.000 millones activos por token. Hadrian Labs no ha reentrenado los pesos; la intervencion se limita a la cuantizacion. La innovacion tecnica principal es el cuantizador STQ-PAIR1 v8, un esquema Trellis con decodificacion Viterbi exacta disenado especificamente para `sm_120` (Blackwell), que asigna a cada experto enrutado su propio bit-rate entre 2,50 y 4,00 bpw en funcion de su sensibilidad.

El empaquetado `.aether` permite que el 100% de los expertos resida en VRAM sin spill a RAM, lo que habilita CUDA graphs sin doorbell y decodificacion especulativa DFlash2 con `--spec 12`. La model card no detalla la composicion del dataset de entrenamiento del modelo base ni si hubo fases de RLHF o DPO, ya que el autor solo publica la cuantizacion.

## Capacidades

- Generacion de texto en cinco idiomas (ingles, chino, frances, aleman y japones).
- Razonamiento cientifico de nivel avanzado (GPQA Diamond con 69,19% en modo thinking=off).
- Generacion de codigo con soporte de ejecucion estricta (HumanEval 92,07%, HumanEval+ 87,20%, MBPP+ 77,78%).
- Razonamiento matematico (MATH-500 con 82,20% de precision por equivalencia SymPy).
- Seguimiento de instrucciones (IFEval: 79,67% estricto / 84,66% laxo en thinking=off; 83,36% / 87,43% en thinking=on).
- Conocimiento general y razonamiento (MMLU-Pro estratificado: 83,14% en thinking=on).
- Soporte de JSON estructurado y tool calling (92,50% en la evaluacion declarada).
- Recuperacion multi-aguja en contexto largo (NIAH: 100%, 45/45, hasta 134.220 tokens).
- Modo thinking activable y desactivable, con metricas separadas para cada uno.
- Capacidad de agentes y razonamiento multi-paso derivada del modelo base.

## Casos de uso

- Atencion al cliente automatizada: con 134.220 tokens de contexto verificado, el modelo puede mantener conversaciones multi-turno extensas con historial completo e inyectar bases de conocimiento largas sin truncar, manteniendo 187,3 tok/s en modo conversacional.
- Generacion de codigo en produccion: HumanEval de 92,07% y soporte de tool calling permiten integrarlo en pipelines de CI/CD para autocompletado, generacion de tests y revision de codigo, con 250,1 tok/s en tareas de codigo y 434,1 tok/s medianos en HumanEval.
- Asistentes de razonamiento cientifico: GPQA Diamond de 69,19% en thinking=off y MMLU-Pro de 83,14% en thinking=on lo hacen adecuado para asistencia a investigadores en dominios tecnicos, activando el modo thinking para consultas complejas.
- Extraccion de datos estructurados: con 291,2 tok/s en JSON estructurado y 92,50% en tool calling, es util para pipelines de extraccion de entidades, clasificacion y generacion de respuestas con esquema fijo.
- Tutorizacion matematica: MATH-500 de 82,20% permite resolver y explicar problemas paso a paso, con la ventaja de ejecutarse en una GPU de consumo para despliegues educativos locales.
- Procesamiento de documentos largos: la ventana de 134K tokens verificada en una sola tarjeta de 16 GB permite analizar contratos, informes tecnicos o repositorios de codigo completos sin fragmentacion.
- Despliegue en estaciones de trabajo con GPU unica: para equipos que disponen de una RTX 5060 Ti, 5070 Ti o 5080 y necesitan un modelo de 35B con calidad de 4 bits sin infraestructura de servidor.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor | Modo |
|---|---|---|---|
| WikiText-2 Raw (test, ctx=512) | Perplexity | 7,6128 | - |
| GPQA Diamond | Accuracy pass@1 | 69,19% | thinking=off |
| HumanEval | pass@1 estricto | 92,07% | thinking=off |
| HumanEval+ (EvalPlus) | pass@1 estricto | 87,20% | thinking=off |
| MBPP+ (EvalPlus) | pass@1 estricto | 77,78% | thinking=off |
| MATH-500 | Accuracy (SymPy) | 82,20% | thinking=off |
| IFEval | Prompt-Level Strict | 79,67% | thinking=off |
| IFEval | Prompt-Level Loose | 84,66% | thinking=off |
| IFEval | Prompt-Level Strict | 83,36% | thinking=on |
| IFEval | Prompt-Level Loose | 87,43% | thinking=on |
| MMLU-Pro (n=700 estratificado) | Accuracy | 83,14% | thinking=on |
| JSON & Tool-Calling | Accuracy | 92,50% | - |
| NIAH multi-needle (134.220 tokens) | Recall | 100% (45/45) | - |

Rendimiento declarado en 1x RTX 5060 Ti 16 GB con 0,0 GiB de spill y 0 errores en 3.241 peticiones: 187,3 tok/s conversacional, 250,1 tok/s en codigo, 291,2 tok/s en JSON estructurado, 128,6 tok/s en prosa, 434,1 tok/s mediano en HumanEval/HumanEval+ y 210,6 tok/s mediano en decodificacion con thinking=on.

## Requisitos de hardware

- VRAM: 16 GB son suficientes para el modelo completo (26,56 GiB en disco, 11,78 GiB de expertos enrutados) con 0,0 GiB de spill a RAM.
- GPU recomendadas: RTX 5060 Ti 16 GB, RTX 5070 Ti, RTX 5080 (arquitectura Blackwell, `sm_120`). No se ha validado en generaciones anteriores.
- Cabe en GPU de consumo: si, en las tres tarjetas Blackwell de 16 GB citadas.
- Opciones de despliegue: runtime `aether` (libreria propia del modelo), con soporte de CUDA graphs sin doorbell y decodificacion especulativa DFlash2 (`--spec 12`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 187,3 tok/s conversacional, 250,1 tok/s codigo, 291,2 tok/s JSON, 128,6 tok/s prosa, 434,1 tok/s mediano en HumanEval, 210,6 tok/s con thinking=on.

## Comparativa con modelos similares

| Modelo | Formato / Precision | Tamano | Hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Single-GPU-Aether (este) | `.aether`, STQ-PAIR1 v8, 3,102 bpw | 26,56 GiB (11,78 GiB expertos) | 1x 16 GB Blackwell | Apache 2.0 | 100% VRAM, 134K contexto, 187-291 tok/s |
| Qwen4-35B-A3B-Aether | `.aether`, NVFP4 + MXFP8, ~4,2 bpw | 31,97 GiB (17,93 GiB expertos) | 1x 32 GB (RTX 5090) o 2x 16 GB | Apache 2.0 | Menor divergencia KL BF16 (0,0429); parcialmente en RAM |
| NVFP4 4-bit estandar | NVFP4 | no disponible | no disponible | Apache 2.0 (base) | MATH-500 81,20% |
| Compact-IQ4 GGUF | GGUF IQ4 | no disponible | no disponible | Apache 2.0 (base) | MATH-500 80,80% |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y marcados como no verificados (`verified: false`); no hay evaluacion independiente.
- El runtime `aether` es propio de Hadrian Labs; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Requiere GPU Blackwell (`sm_120`); no se garantiza funcionamiento en Ampere, Ada u otras arquitecturas.
- La cuantizacion a 3,102 bpw introduce perdida de precision frente a BF16; la model card reporta divergencia KL de 0,0429 para la variante de 4 bits, pero no para esta edicion.
- Solo cinco idiomas soportados (en, zh, fr, de, ja); el espanol no figura entre ellos.
- Riesgo de alucinacion inherente a modelos de 35B, no cuantificado en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el formato `.aether` y el runtime asociado pueden tener restricciones no detalladas.

## Enlaces

- Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4-bit: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Aether
- GitHub de Hadrian Labs: https://github.com/hadrian-labs
