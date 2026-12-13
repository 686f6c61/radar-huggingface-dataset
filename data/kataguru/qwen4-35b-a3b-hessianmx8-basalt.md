# kataguru/Qwen4-35B-A3B-HessianMX8-Basalt

## Resumen

Qwen4-35B-A3B-HessianMX8-Basalt es una cuantizacion del modelo oficial Qwen/Qwen4-35B-A3B (Apache-2.0), desarrollada por el usuario kataguru. Se trata de una compresion de pesos que combina tres tecnicas: GPTQ con Hessiano medido por capa, formato MXFP8 en 15 capas seleccionadas y NVFP4 en las 25 restantes, mas embeddings densos y PLE en Q8_0. El objetivo declarado es reducir la perdida de calidad observada en cuantizaciones NVFP4 de terceros sin modificar los pesos originales ni aplicar fine-tuning.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B original, con capacidades multimodales (image-text-to-text) y una ventana de contexto de 24 576 tokens configurada en el runtime de referencia. La relevancia de esta ficha radica en que ilustra una metodologia de cuantizacion guiada por sensibilidad medida (auditoria Hessiana de 40 capas) en lugar de heuristicas de frontera, un enfoque poco comun en el ecosistema open source.

El artefacto se distribuye en un unico fichero `.basalt` de 52,4 GB (48,8 GiB) que solo funciona con el motor Basalt v0.7.3 o superior sobre GPUs NVIDIA Blackwell (SM120+). No es compatible con vLLM, llama.cpp ni MLX, lo que limita drasticamente su portabilidad y lo orienta a entornos con hardware Blackwell y el runtime especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), basado en Qwen4-35B-A3B |
| Parametros totales | 35B (heredado del modelo base) |
| Parametros activos | A3B (3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | 24 576 tokens (configuracion de referencia del runtime) |
| Tipos de cuantizacion | MXFP8 (15 capas), GPTQ-NVFP4 (25 capas), Q8_0 (densas/PLE), BF16 (vision), head en i8 |
| Idiomas soportados | en, zh, fi, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico, 52,4 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, con torre de vision para entrada image-text-to-text. Esta cuantizacion no altera la arquitectura: aplica una asignacion de precision por capa derivada de una auditoria de sensibilidad Hessiana sobre 512 secuencias de calibracion (227 451 tokens). Las 15 capas mas sensibles (`0-10, 22, 23, 26, 39`) se mantienen en MXFP8, mientras que las 25 restantes usan GPTQ-NVFP4 con Cholesky en GPU. Segun el autor, esta seleccion elimina el 59,01% del error residual NVFP4 post-GPTQ, frente al 27,28% de una heuristica ingenua de 10 capas.

No hay fine-tuning ni edicion de dominios: los pesos son identicos al modelo oficial. El autor reporta que GPTQ-Hessiano completo reduce el error L2 relativo medio del MoE un 29,86% (de 0,1051 a 0,0744), con reducciones de hasta el 54,4% en la capa 39. La tabla PLE se mantiene en Q8_0 en RAM de host (21,7 GiB, error L2 del 0,535%), y la torre de vision permanece en BF16. El runtime incorpora decodificacion especulativa `DFlash2` y cache KV INT8.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 24 576 tokens.
- Generacion de codigo, con resultados destacados en LiveCodeBench v6 (62,86%) y MBPP (93,4%).
- Razonamiento matematico con cadena de pensamiento (GSM8K CoT: 83,78%).
- Comprension de imagenes mediante torre de vision BF16 (Vision-265: 92,45%).
- Soporte multilingue: ingles, chino, finlandes y otros idiomas.
- Capacidades de instruccion y seguimiento de formato (IFEval strict prompt: 78,93%).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.
- No se documenta modo thinking ni etiquetas think en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo alcanza 62,86% en LiveCodeBench v6 y 93,4% en MBPP, por lo que es adecuado para asistentes de programacion integrados en pipelines de CI/CD con verificacion automatica de tests.
- Razonamiento matematico asistido: con 83,78% en GSM8K CoT, puede emplearse en herramientas educativas o de verificacion de calculos paso a paso.
- Analisis de documentos con imagenes: la torre de vision BF16 permite procesar capturas, diagramas o formularios escaneados junto con texto en un mismo prompt.
- Atencion al cliente multilingue: soporta en, zh, fi y otros idiomas, con contexto de 24k tokens suficiente para historiales de conversacion largos.
- Evaluacion de calidad de cuantizaciones: el repositorio incluye scripts de auditoria Hessiana reutilizables para medir sensibilidad por capa en otros modelos MoE.
- Procesamiento de texto en finlandes: los resultados EuroEval (scala-fi MCC 20,13; tydiqa-fi F1 60,29) lo hacen util para tareas de NLP en ese idioma.
- Despliegue en estacion de trabajo unica: con 26,5 GiB de VRAM y 21,7 GiB de RAM de host, cabe en una RTX 5090 de 32 GB para inferencia local con 4 slots concurrentes.

## Benchmarks y rendimiento

Resultados reportados por el autor en Basalt v0.7.3 sobre 1x RTX 5090 (<=500 W), comparados con RadixArk/Qwen4-35B-A3B-NVFP4:

| Benchmark | RadixArk NVFP4 | HessianMX8-15L (este repo) | Delta |
|---|---|---|---|
| LiveCodeBench v6 (n=175) | 52,57% | 62,86% | +10,29 pp |
| MBPP / MBPP+ (n=378) | 93,4% / 78,0% | 93,4% / 79,9% | +1,9 pp (MBPP+) |
| HumanEval / HE+ (n=164) | 95,1% / 91,5% | 93,3% / 87,8% | -1,8 / -3,7 pp |
| IFEval strict P / I (n=541) | 77,82% / 84,89% | 78,93% / 85,25% | +1,11 / +0,36 pp |
| GSM8K CoT (n=1 319) | 83,47% | 83,78% | +0,31 pp |
| GPQA Diamond (n=198) | 84,34% | 81,82% | -2,52 pp |
| Vision-265 (n=265) | 92,08% | 92,45% | +0,37 pp |
| EuroEval scala-fi (MCC/F1) | 18,50 / 58,96 | 20,13 / 59,65 | +1,63 MCC |
| EuroEval tydiqa-fi (F1/EM) | 58,78 / 38,99 | 60,29 / 37,86 | +1,51 F1 |
| EuroEval flores-en-fi (4++/3++) | 57,12 / 54,72 | 57,03 / 55,16 | -0,09 / +0,44 |
| Throughput (DFlash2 ON) | 534,2 tok/s | 503,4 tok/s | -5,8% |

No se han publicado resultados de benchmarks frente al modelo oficial en BF16 o FP8 en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: 26,5 GiB con cache KV INT8 a 24k, 4 slots concurrentes, vision dinamica y DFlash2 activado.
- RAM de host: 21,7 GiB para la tabla PLE en Q8_0; minimo 32 GB, recomendado 64 GB.
- GPU compatibles: NVIDIA Blackwell SM120 o superior (RTX 5090 32 GB, RTX PRO 6000, B200).
- No cabe en GPUs consumer anteriores a Blackwell (RTX 4090, 3090, etc.) por requisito de arquitectura del runtime.
- Motor de despliegue: exclusivamente Basalt v0.7.3 o superior. No funciona en vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia reportada: TPOT p50 de 2,0 ms y p99 de 2,3 ms con contexto de 24k y PLE en RAM; recall de 500 tok/s en 24k.
- Throughput ponderado: 503,4 tok/s global, 662,4 tok/s en tareas de codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| HessianMX8-Basalt (este) | 35B (3B activos) | 24 576 | `.basalt` | Apache-2.0 | Blackwell + Basalt |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B (3B activos) | no disponible | NVFP4 | Apache-2.0 | no disponible |
| Qwen/Qwen4-35B-A3B (oficial) | 35B (3B activos) | no disponible | BF16/FP8 | Apache-2.0 | Amplio (vLLM, etc.) |
| kataguru/Qwen4-35B-A3B-Sovereign-v2-GGUF | 35B (3B activos) | no disponible | GGUF | Apache-2.0 | llama.cpp |

El modelo oficial y la variante GGUF ofrecen mayor portabilidad; la variante RadixArk ocupa menos VRAM (21,6 GiB) y disco (33,0 GB) a costa de mayor error de cuantizacion segun el autor. No se dispone de datos de benchmarks del modelo oficial en BF16 para comparar directamente.

## Limitaciones y advertencias

- Dependencia total del motor Basalt: no ejecutable en vLLM, llama.cpp, Ollama, TGI ni MLX, lo que reduce la portabilidad y ata el despliegue a una herramienta concreta.
- Requiere GPU NVIDIA Blackwell (SM120+); inutilizable en generaciones anteriores.
- El autor reconoce que se preservan las caracteristicas de sangrado CJK del modelo base; no se ha aplicado especializacion en finlandes ni eliminacion de sesgos idiomaticos.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Regresiones medidas frente a RadixArk en HumanEval (-1,8 pp), HE+ (-3,7 pp) y GPQA Diamond (-2,52 pp).
- Perdida de throughput del 5,8% respecto a la variante NVFP4 de referencia.
- Tamano en disco superior (52,4 GB frente a 33,0 GB) y mayor uso de VRAM (26,5 frente a 21,6 GiB).
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente de la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero la viabilidad practica queda condicionada por el runtime y el hardware requeridos.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-HessianMX8-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF del mismo autor: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-GGUF
- Motor Basalt: https://github.com/basalt-engine/basalt
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Script de auditoria incluido en el repo: `scripts/audit_qwen4_40layer_sensitivity_and_gptq_stats.py`
- Informe de sensibilidad incluido en el repo: `sensitivity_40layer_report.json`
