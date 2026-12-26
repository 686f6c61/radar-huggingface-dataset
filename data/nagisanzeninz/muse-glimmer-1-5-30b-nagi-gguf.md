# nagisanzeninz/Muse-Glimmer-1.5-30B-Nagi-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Nagi-IQ2_XXS es una cuantizacion GGUF de 2 bits del modelo instructivo Meta-AI/Muse-Glimmer-1.5-30B-Instruct, publicada por el usuario nagisanzeninz (proyecto nagi-quant). Su objetivo es ofrecer una version de un modelo de ~30B parametros que ocupa menos de 10 GiB en disco, de modo que pueda ejecutarse en GPU de consumo de 12 GB de VRAM o en equipos Apple Silicon de 16 GB de memoria unificada sin kernels personalizados ni parches de llama.cpp.

La cuantizacion emplea el esquema IQ2_XXS con calibracion mediante matriz de importancia (imatrix) y el metodo propietario "Nagi", orientado a preservar el rendimiento en razonamiento matematico, STEM y generacion de codigo. El autor publica comparativas emparejadas frente a Unsloth UD-IQ2_XXS en MMLU-Pro STEM, MATH-500, HumanEval y JSON estricto, con pequenas ventajas en agregados de n=3 y mejor fidelidad KL respecto al modelo BF16 de referencia.

Su relevancia actual radica en la combinacion de tamano (< 10 GiB), compatibilidad con llama.cpp sin modificaciones y preservacion de capacidades de razonamiento en un regimen de cuantizacion extremo, lo que permite desplegar un modelo de clase 30B en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun metadatos del Hub; detalles no publicados en la model card) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; el nombre comercial indica 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de uso emplean ctx_size=10240 |
| Tipos de cuantizacion | IQ2_XXS (2 bits, con imatrix, metodo Nagi E19); file_type=19 en GGUF |
| Idiomas soportados | no disponible |
| Licencia | other (licencia no estandar; consultar terminos del modelo base) |
| Formato de pesos | GGUF (safetensors del modelo base no incluido en este repo) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base Meta-AI/Muse-Glimmer-1.5-30B-Instruct ni su proceso de entrenamiento (datos, numero de tokens, RLHF/DPO). La informacion disponible se centra en el proceso de cuantizacion: un esquema IQ2_XXS de 2 bits con matriz de importancia (imatrix), calibrado sobre documentos verificados sin fuga respecto a los conjuntos de evaluacion (comprobacion exacta, de subcadena de 48 caracteres y de 12-gramas tras tokenizacion frente a 14.215 items de evaluacion).

El resultado ocupa 9,9983 GiB (10.735.628.064 bytes), ligeramente por debajo del umbral de 10 GiB. El autor menciona "Pillars" y "Theorems" en Lean 4 como parte de su metodologia de verificacion formal, y publica comparativas de fidelidad KL respecto al modelo BF16 en canales de "held-out teacher", incluyendo dominios OOD (FineWeb) y canales de tokens de control de formato "Harmony" (identificadores >= 200000). No se detallan innovaciones de decodificacion especulativa ni mecanismos de atencion alternativos.

## Capacidades

- Generacion de texto conversacional en formato chat con plantilla Jinja de estilo Harmony.
- Razonamiento matematico: MATH-500 con 97,38% avg@3 y 98,78% maj@3 en la evaluacion del autor.
- Razonamiento STEM: MMLU-Pro STEM con 90,62% avg@3 y 91,71% pass@1.
- Generacion de codigo: HumanEval con 98,58% avg@3 y 98,17% pass@1.
- Salida estructurada: 100% en Strict JSON Schema (200 casos, n=1).
- Modo de razonamiento configurable mediante el parametro reasoning_effort (los ejemplos usan "low").
- No se documenta soporte de tool calling, agentes, vision, audio ni capacidades multilingues en la informacion disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el archivo de 9,9983 GiB cabe en tarjetas de 12 GB de VRAM con cache KV en FP16, permitiendo ejecutar un modelo de ~28B parametros en equipos de escritorio.
- Ejecucion en Apple Silicon: con 16 GB de memoria unificada se puede cargar el modelo en llama.cpp sin plugins, util para desarrollo en portatiles.
- Resolucion de problemas matematicos y STEM en entornos sin conexion: el modelo mantiene niveles altos en MATH-500 y MMLU-Pro STEM segun las evaluaciones del autor, adecuado para asistentes tecnicos locales.
- Generacion de codigo con baja latencia de despliegue: compatible con llama-server y plantilla Jinja, se puede integrar en flujos de autocompletado o generacion de funciones.
- Extraccion de datos con salida JSON estricta: el 100% en Strict JSON Schema lo hace util para pipelines que requieren respuestas parseables sin post-procesado.
- Experimentacion en investigacion sobre cuantizacion extrema: el repo incluye metodologia de evaluacion emparejada y comparativas KL, util como referencia para estudiar el impacto de IQ2_XXS.
- Servidores de chat ligeros en produccion: el autor indica compatibilidad con endpoints y ejecucion en llama.cpp stock, lo que facilita despliegues con herramientas estandar.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluacion emparejada con llama-server stock, temp=0,6, top_p=0,95, top_k=40, reasoning_effort="low", max_tokens=8192, ctx=10240):

| Benchmark | BF16 referencia | Unsloth UD-IQ2_XXS | Nagi E19 IQ2_XXS | Delta (Nagi - Unsloth) |
|---|---:|---:|---:|---:|
| MMLU-Pro STEM (200, avg@3) | 87,50% (n=1) | 89,06% | 90,62% (maj@3: 91,44%, pass@1: 91,71%) | +1,56 pp |
| MATH-500 (500, avg@3) | no disponible | 97,64% | 97,38% (maj@3: 98,78%) | -0,27 pp |
| HumanEval (164, avg@3) | no disponible | 99,59% | 98,58% (pass@1: 98,17%) | -1,01 pp |
| Strict JSON Schema (200, n=1) | no disponible | 100,00% | 100,00% | 0,00 pp |
| Macro 3 benchmarks (avg@3) | no disponible | 95,43% | 95,53% | +0,09 pp |
| Macro 3 benchmarks (maj@3) | no disponible | 95,82% | 96,27% | +0,45 pp |
| Macro 3 benchmarks (pass@1) | no disponible | 95,29% | 95,95% | +0,67 pp |

Fidelidad KL respecto al profesor BF16 (canal val_128, 131.072 tokens):

| Metrica | Unsloth UD-IQ2_XXS | Nagi E19 IQ2_XXS |
|---|---:|---:|
| KL compuesto en 6 canales | 0,15022 | 0,11318 (-24,7%) |
| KL medio FineWeb-Edu (OOD) | 0,08207 | 0,07116 |
| Cola p99 FineWeb | 0,931 | 0,777 |
| Peor token KL FineWeb | 8,634 | 7,163 |
| Error de margen top-2 FineWeb | 0,3033 | 0,2467 |
| KL de tokens de control Harmony | 0,2839 | 0,1677 |

Nota de transparencia del autor: los numeros emparejados cubren el 98,64% de las generaciones (2.754 de 2.792); en items completos 3/3 (493 de 500 en MATH, 187 de 200 en MMLU) Nagi gana 11-5 en MMLU-Pro STEM y empata 14-15 en MATH-500. No hay resultados de benchmarks externos independientes publicados.

## Requisitos de hardware

- VRAM estimada: ~10 GiB para los pesos (9,9983 GiB) mas cache KV; el autor indica que cabe en 12 GB de VRAM con cache KV en FP16.
- GPU recomendadas: cualquier tarjeta con >= 12 GB de VRAM; el autor menciona 12 GB VRAM y 16 GB de memoria unificada en Apple Silicon como escenarios objetivo. No se enumeran modelos concretos de GPU.
- Compatibilidad con GPU de consumo: si, cabe en tarjetas de 12 GB o superiores (RTX 3060 12GB, RTX 4070, etc., no confirmado explicitamente por el autor).
- Opciones de despliegue: llama.cpp y llama-server stock (sin parches, file_type=19); compatible con endpoints; no se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Ejemplo de ejecucion documentado: llama-server con -ngl 99, -fa on, --jinja, -c 10240, temp 0,6, top_p 0,95, top_k 40 y reasoning_effort en "low".

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-1.5-30B-Nagi-IQ2_XXS | Unsloth UD-IQ2_XXS (mismo base) | BF16 de referencia (51,90 GiB) |
|---|---:|---:|---:|
| Tamano en disco | 9,9983 GiB | 10,0029 GiB | 51,90 GiB |
| Parametros | 27,86B (metadatos) | 27,86B (mismo base) | 27,86B (mismo base) |
| Contexto | no disponible (ejemplo con 10240) | no disponible (ejemplo con 10240) | no disponible |
| MMLU-Pro STEM avg@3 | 90,62% | 89,06% | 87,50% (n=1) |
| MATH-500 avg@3 | 97,38% | 97,64% | no disponible |
| HumanEval avg@3 | 98,58% | 99,59% | no disponible |
| KL compuesto val_128 | 0,11318 | 0,15022 | referencia |
| Licencia | other | segun repo de Unsloth | other |

No se dispone de informacion sobre otros modelos comparables del mismo tamano o tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion de 2 bits: aunque las metricas del autor son altas, la fidelidad respecto al BF16 es imperfecta (KL compuesto 0,11318) y se observan degradaciones en HumanEval (-1,01 pp frente a Unsloth).
- Los benchmarks son autoinformados por el autor; carecen de validacion independiente y presentan metodologia no estandar (evaluaciones emparejadas con cobertura parcial del 98,64% y penalizacion de timeout de 17 minutos).
- Riesgo de alucinacion no cuantificado en la informacion disponible; los modelos cuantizados agresivamente suelen perder fiabilidad en contextos largos y tareas de seguimiento estricto.
- Licencia "other": deben revisarse los terminos del modelo base Meta-AI/Muse-Glimmer-1.5-30B-Instruct antes de uso comercial; el repo no clarifica restricciones.
- Idiomas soportados no documentados: no se garantiza un buen rendimiento multilingue, en particular en castellano.
- Longitud de contexto no confirmada en la model card; los ejemplos usan 10.240 tokens, lo que sugiere limites practicos en el despliegue documentado.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integracion en flujos automatizados complejos.
- El proceso de calibracion y la verificacion Lean descritos proceden del autor; no hay auditoria externa disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nagisanzeninz/Muse-Glimmer-1.5-30B-Nagi-GGUF
- Repositorio del metodo Nagi Quant: https://github.com/nagisanzenin/nagi-quant
- Verificacion formal en Lean 4: https://github.com/nagisanzenin/nagi-quant/tree/main/formal
- DOI Zenodo: https://zenodo.org/badge/DOI/10.5281/zenodo.25604534.svg (enlace al DOI referenciado en la model card)
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
