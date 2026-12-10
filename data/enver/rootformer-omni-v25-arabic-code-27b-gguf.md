# enver/rootformer-omni-v25-arabic-code-27b-GGUF

## Resumen

Rootformer-Omni v25.3 (Arabic + Code, 27B) es un modelo de lenguaje bilingüe arabe-ingles especializado en traduccion y en ingenieria de software, desarrollado por el usuario enver. Se distribuye aqui como cuantizacion oficial Q4_K_M en formato GGUF (15,84 GiB) del modelo base BF16 `enver/rootformer-omni-v25-arabic-code-27b`, pensada para inferencia local en una sola GPU de 24 GB (RTX 3090/4090/5090) o en Apple Silicon con 32 GB o mas de memoria unificada. El modelo parte de una base Qwen3.8-27B (segun los tags y la model card) y anade capacidades de arabe clasico, traduccion arabe-ingles y resolucion de issues sobre repositorios reales.

El interes principal esta en su enfoque agentico para SWE-bench: el autor publica un agente propio, KhalilSWE v4.4.0, que combinado con el modelo alcanza 63/100 en un subconjunto SWE-bench Verified (66 Django + 34 SymPy), frente a 10/100 del modelo base con un bucle ReAct estandar. Tambien reporta resultados de traduccion en FLORES-200, NTREX-128 y un corpus de arabe clasico. El repositorio GGUF incluye ademas un proyector de vision opcional (mmproj-BF16.gguf, 888 MiB).

La licencia es Apache 2.0 y el modelo declara soporte para Ollama, llama.cpp y LM Studio, lo que reduce la friccion de despliegue. Conviene tomar con cautela las cifras de benchmarks, ya que proceden del autor y se midieron sobre el modelo BF16 sin cuantizar, no sobre este GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con componentes SSM (Gated DeltaNet, segun la model card) sobre base Qwen3.8; vision projector opcional |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 16.384 tokens (configuracion recomendada en llama-server; no se declara maximo oficial) |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector de vision en BF16 |
| Idiomas soportados | arabe (incluido arabe clasico), ingles, codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); BF16 en el modelo base |

## Arquitectura y entrenamiento

La model card describe el modelo como un transformer hibrido que combina atencion con capas SSM del tipo Gated DeltaNet, partiendo de una base Qwen3.8-27B. El autor menciona tecnicas de "orthogonal merge" y un proceso de entrenamiento en etapas: una "Stage 25.2" centrada en codigo (LoRA de 4 bits) y una "Stage 25.3" que integra el modulo de arabe clasico y traduccion. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

El modelo se presenta como un modelo unificado bilingue que preserva capacidades de codigo mientras anade competencia en arabe clasico y traduccion arabe-ingles. La cuantizacion Q4_K_M mantiene precision q6_K en tensores criticos (attn_v, ffn_down) y f32 en normas y compuertas SSM, lo que segun el autor reduce la perdida de calidad respecto a una cuantizacion 4-bit convencional. No se especifica si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general en ingles y arabe.
- Traduccion arabe-ingles, con enfasis en arabe clasico (generos multiples) y arabe moderno estandar.
- Generacion de codigo y resolucion de issues en repositorios reales (Python, Django, SymPy en los benchmarks).
- Razonamiento agentico multi-turno mediante el agente KhalilSWE (modos de razonamiento como "qata", hasta 20 turnos).
- Soporte de tool calling / function calling (verificado con generacion de llamadas Python en llama-cli).
- Capacidades de vision opcionales mediante el proyector mmproj-BF16 (multimodal en llama-mtmd-cli, LM Studio y Ollama).
- Capacidad de gramatica arabe clasica (etiqueta classical-arabic-grammar).

## Casos de uso

- Traduccion de documentacion tecnica arabe-ingles: el modelo rinde en FLORES-200 (BLEU 40,42 / chrF++ 64,52) y NTREX-128, por lo que es adecuado para pipelines de localizacion de contenido.
- Traduccion de textos de arabe clasico: el corpus de 200 capitulos en 6 generos muestra BLEU 28,54 / chrF++ 53,97, util para digitalizacion y estudio de patrimonio textual.
- Resolucion automatica de issues en repositorios: con KhalilSWE v4.4.0 alcanza 63/100 en SWE-100, lo que lo hace viable para triaje y parcheo asistido en CI/CD.
- Asistente de codigo local en una sola GPU: la cuantizacion Q4_K_M (15,84 GiB) cabe en 24 GB de VRAM, permitiendo un copiloto de codigo sin enviar datos a la nube.
- Atencion al cliente bilingue: soporta conversaciones multi-turno en arabe e ingles con 16k tokens de contexto, adecuado para soporte en mercados del Golfo y Oriente Proximo.
- Agente de mantenimiento de repositorios: integrado en llama-server con API compatible con OpenAI, puede ejecutarse en pipelines internos con tool calling para leer issues, ejecutar tests y proponer parches.
- Analisis de documentos con vision: con el proyector mmproj puede procesar capturas o diagramas junto a texto, por ejemplo para extraer informacion de documentacion escaneada.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el modelo BF16 sin cuantizar (no sobre este GGUF):

| Benchmark | Resultado | Referencia |
|---|---|---|
| SWE-bench Verified 100 (Rootformer + KhalilSWE v4.4.0) | 63/100 (63,0%) | Base Qwen3.8-27B + ReAct: 10/100 |
| SWE-100 Unseen-76 | 48/76 (63,2%) | Base Qwen3.8-27B + ReAct: 6/76 |
| Parches no vacios | 95/100 | — |
| FLORES-200 MSA→En | BLEU 40,42 / chrF++ 64,52 | +1,86 / +1,67 vs Stage 25.2 |
| NTREX-128 MSA→En | BLEU 34,09 / chrF++ 60,34 | +0,29 / +0,75 vs v17.12 |
| Arabe clasico 200 capitulos | BLEU 28,54 / chrF++ 53,97 | +4,97 / +3,07 vs Stage 25.2 |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible. Las cifras proceden del autor y no han sido replicadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16-18 GB para el GGUF Q4_K_M (15,84 GiB de pesos mas overhead de contexto y KV cache); el proyector de vision anade 888 MiB.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090 (24 GB), A100 40/80 GB, H100 para el modelo BF16 completo (52,6 GB).
- Cabe en GPU de consumo: si, en RTX 3090/4090/5090 con 24 GB; tambien en Apple Silicon con 32 GB o mas de memoria unificada.
- Opciones de despliegue: Ollama (`ollama run hf.co/enver/...:Q4_K_M`), llama.cpp (`llama-server` con `--n-gpu-layers 99 --flash-attn on`), LM Studio; el modelo base BF16 requiere vLLM, SGLang o Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rootformer-Omni v25.3 (este) | 27,3B | 16k (recomendado) | 63/100 (SWE-100, agente propio) | Apache 2.0 | GGUF + BF16 |
| Base Qwen3.8-27B | 27B | no disponible | 10/100 (ReAct estandar) | no disponible | no disponible |
| Standalone Stage 25.2 (Code LoRA 4-bit) | 27B | no disponible | 49/100 (v3.6) | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria (bilingues arabe-ingles con foco en codigo) en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de benchmarks las publica el autor y se midieron sobre el modelo BF16 sin cuantizar; el rendimiento real de este GGUF Q4_K_M puede ser inferior.
- El resultado de SWE-bench depende del agente KhalilSWE v4.4.0 y de su configuracion (K=2, T=20); no es comparable directamente con evaluaciones de un solo disparo.
- El contexto recomendado es de 16.384 tokens; no se declara un maximo oficial y superarlo puede degradar la calidad.
- El soporte de idiomas se limita a arabe e ingles (mas codigo); no se declaran capacidades en otras lenguas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en traduccion de arabe clasico y en generacion de parches de codigo.
- No se documentan sesgos especificos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar la procedencia de los datos de entrenamiento antes de un despliegue en produccion.
- El repositorio tiene 490 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b-GGUF
- Modelo base BF16: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b
- Repositorio GitHub (khalil_swe + tests): https://github.com/ihyatafsir/rootformer-code-v25
- Demo interactiva: https://huggingface.co/spaces/enver/rootformer-code-v25-showcase
