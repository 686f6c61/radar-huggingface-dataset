# chleba/breadwen-35b-a3b-NVFP4-basalt

## Resumen

Breadwen-35B-A3B-NVFP4-Basalt (v5.4) es una variante post-entrenada del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario chleba. El autor describe el modelo base con 55.000 millones de parametros totales y 3.000 millones activos, y distribuye esta version como un peso unico en formato Basalt NVFP4 de 34,4 GB, disenado para ejecutarse en una sola GPU de consumo NVIDIA Blackwell (RTX 5090, 32 GiB).

El modelo se presenta como un ajuste orientado a razonamiento, generacion de codigo (con enfasis en GLSL, Rust y Three.js), vision multimodal y contexto largo, con una ventana anunciada de 262.144 tokens y decodificacion especulativa (`--spec 8`). El autor reporta unos 260 tokens por segundo en una RTX 5090 y mejoras medidas sobre el modelo base en un conjunto propio de 2.396 tareas ("Matilda-24"), especialmente en codigo y herramientas (+5,9 puntos porcentuales).

La relevancia actual reside en que demuestra un flujo de post-entrenamiento y cuantizacion NVFP4 ejecutable en hardware de consumo, con licencia Apache 2.0 y pesos empaquetados para un runtime especifico (Basalt). No obstante, la mayor parte de las cifras provienen de evaluaciones autoinformadas por el autor y no de benchmarks independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen/Qwen4-35B-A3B) |
| Parametros totales | 55.000 millones (segun la model card); el nombre del repo indica 35B |
| Parametros activos | 3.000 millones (MoE) |
| Longitud de contexto | 262.144 tokens (configuracion `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 (formato Basalt); KV cache en int8; el autor menciona guias para GGUF, vLLM y MLX |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt NVFP4 (`.basalt`, 34,4 GB); repo de 68,8 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) con 55.000 millones de parametros totales y 3.000 millones activos por token. Sobre esa base, el autor aplica un post-entrenamiento denominado JEPA-RSI, ejecutado en una unica RTX 5090 de 32 GiB mediante su framework `chleba/jepa_rsi_llm`, y fusiona el resultado en un peso NVFP4 de Basalt que, segun la model card, es "160/160 bit-exact".

Las tecnicas citadas en las etiquetas y en la model card incluyen GRPO y DR-GRPO con recompensas verificables (verifiable RL), un verificador denominado INTACT-JEPA y un LoRA complementario de 30 MB publicado aparte (`chleba/breadwen4-35b-a3b-lora`). La model card menciona tambien "Zero-SFT", aunque el texto disponible esta truncado y no detalla la composicion del dataset, el numero de tokens de entrenamiento ni el proceso de RLHF/DPO. El autor reporta una metrica de diversidad latente (`mean_eff_rank_z9 = 69,47` frente a 66,71 del base) para argumentar que no hay colapso de representacion.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto en las evaluaciones del autor (etiquetas think).
- Generacion de codigo en lenguajes generales y con enfasis declarado en GLSL (shaders), Rust y Three.js.
- Razonamiento 3D y espacial, segun los conjuntos de evaluacion propios del autor (3D-55, geometria solida, Three.js).
- Vision multimodal: la model card indica soporte de vision con `--vision dynamic` y lo describe como "100% intacto".
- Contexto largo de hasta 262.144 tokens, con resultados reportados en LongBench v2 y RULER.
- Soporte de tool calling / function calling, medido con BFCL (92,2% reportado).
- Capacidades multilingues: no disponible el detalle; se reporta Belebele al 97,0%, pero sin lista de idiomas.
- Decodificacion especulativa (`--spec 8`) en el runtime Basalt.
- No se mencionan capacidades de audio ni de generacion de imagenes.

## Casos de uso

- Generacion de shaders GLSL y codigo Rust: el modelo reporta un 90,0% en GLSL (18/20) y un 60,0% en Rust en conjuntos propios; encaja en pipelines de desarrollo grafico o de sistemas donde se necesite asistencia de codigo especializada.
- Escenas 3D con Three.js: el 66,7% reportado en tareas de Three.js y el 100% en geometria solida lo hacen util para prototipado de escenas y utilidades de geometria en web.
- Asistente de codigo con tool calling: el 92,2% en BFCL permite integrarlo como agente que invoca funciones o APIs en flujos de automatizacion.
- Analisis de documentos largos: con 262.144 tokens de contexto y 79,2% en LongBench v2, es adecuado para resumen y preguntas sobre repositorios, contratos o informes extensos.
- Atencion al cliente multi-turno: el contexto largo y el 85,8% en IFEval permiten mantener conversaciones largas con instrucciones complejas.
- Despliegue en estacion de trabajo con una sola GPU: al caber en una RTX 5090 (32 GiB) a unos 260 tok/s, sirve para prototipado local de agentes y evaluacion de prompts sin infraestructura de servidor.
- Razonamiento cientifico y matematico asistido: con SciBench al 83,0% y MATH-500 al 92,7% reportados, puede apoyar resolucion de problemas tecnicos en entornos de investigacion.

## Benchmarks y rendimiento

Todos los datos provienen de la model card del autor, medidos en el mismo harness Basalt NVFP4 (temp=1.0, top_p=0.95, top_k=20, thinking activado) frente al modelo base Qwen4-35B-A3B. No hay verificacion independiente.

| Benchmark | Base Qwen4 | Breadwen v5.4 | Diferencia |
|---|---:|---:|---:|
| Matilda-24 macro (2.396 tareas) | 80,44% | 81,20% | +0,76% |
| Matilda-24 micro (2.396 tareas) | 80,88% | 82,26% | +1,38% |
| Code & Tools (5 benchmarks, n=554) | 73,5% | 79,4% | +5,9% |
| HumanEval+ | 80,5% | 92,7% | +12,2% |
| MBPP+ | 76,6% | 85,8% | +9,2% |
| LiveCodeBench | 26,2% | 31,2% | +5,0% |
| CRUXEval | 93,0% | 95,0% | +2,0% |
| BFCL | 91,1% | 92,2% | +1,1% |
| IFEval | 85,0% | 85,8% | +0,8% |
| LongBench v2 | 77,1% | 79,2% | +2,1% |
| RULER | no disponible | 100,0% | no disponible |
| Belebele | no disponible | 97,0% | no disponible |
| SciBench | 78,0% | 83,0% | +5,0% |
| GPQA Diamond (n=198) | 81,8% | 83,3% | +1,5% |
| MMLU-Pro | no disponible | 83,6% | no disponible |
| BBEH | 50,0% | 50,0% | 0,0% |
| Zebra | 83,8% | 86,2% | +2,4% |
| MATH-500 | 92,0% | 92,7% | +0,7% |
| HMMT | no disponible | 70,0% | no disponible |
| MedQA | no disponible | 98,0% | no disponible |
| FinQA | 60,0% | 60,0% | 0,0% |
| LegalBench | 80,2% | 81,2% | +1,0% |
| GLSL + Rust (n=40) | 67,50% | 75,00% | +7,50% |
| 3D-55 (n=55) | 60,00% | 65,45% | +5,45% |
| General-60 (temp=0.0) | 75,00% | 76,67% | +1,67% |

Nota: el autor reporta tambien una verificacion A/A del base en 1.096 tareas con resultados de 79,6% y 79,7% frente al 80,3% de v5.4. En la model card se declaran retrocesos en las categorias de razonamiento (-1,9%) y matematicas (-1,8%) agregadas, que el autor atribuye a varianza del base a temp=1.0.

## Requisitos de hardware

- VRAM: el peso NVFP4 ocupa 34,4 GB; con KV cache int8 y `--vram-reserve-mib 700`, el autor indica que requiere entre 24 y 32 GiB de VRAM.
- GPU recomendadas: NVIDIA Blackwell (sm_120), en concreto RTX 5090 de 32 GiB, con driver R580 o superior y runtime CUDA 13.
- GPU de consumo: si cabe en RTX 5090; no se indica compatibilidad con GPUs anteriores a Blackwell para el formato NVFP4.
- Despliegue: runtime Basalt >= v0.7.0 (`basalt serve`); la model card remite a una guia para GGUF, vLLM y MLX.
- Latencia y throughput: unos 260 tok/s con `--spec 8` en RTX 5090, segun el autor.
- Contexto: hasta 262.144 tokens con KV cache int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breadwen-35B-A3B-NVFP4-Basalt v5.4 | 55B totales / 3B activos | 262.144 | 81,20% macro Matilda-24 (autor) | Apache 2.0 | Hugging Face, formato Basalt NVFP4 |
| Qwen/Qwen4-35B-A3B (base) | 55B totales / 3B activos | no disponible | 80,44% macro Matilda-24 (autor) | no disponible en la informacion | Hugging Face |
| chleba/breadwen4-35b-a3b-lora | LoRA de 30 MB sobre el mismo base | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparativas con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor en un harness propio (Basalt NVFP4) y no han sido verificados de forma independiente; los conjuntos "Matilda-24", "3D-55" y "General-60" son propios.
- La model card declara retrocesos agregados en razonamiento (-1,9%) y matematicas (-1,8%) frente al base, aunque el autor los atribuye a varianza.
- Existe una discrepancia entre el nombre del modelo (35B) y los 55.000 millones de parametros totales citados en la model card; conviene verificar la arquitectura real del base.
- El formato NVFP4 esta atado a GPU NVIDIA Blackwell (sm_120) y al runtime Basalt >= v0.7.0; el despliegue en otros entornos requiere conversion a GGUF, vLLM o MLX segun la guia del autor.
- No se detalla la lista de idiomas soportados ni la composicion del dataset de entrenamiento, lo que dificulta evaluar sesgos y cobertura linguistica.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo "thinking" activado por defecto incrementa el consumo de tokens.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado, ya que su licencia no aparece en la informacion proporcionada.
- El repo ocupa 68,8 GB frente a los 34,4 GB del peso principal, por lo que la descarga completa incluye artefactos adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/chleba/breadwen-35b-a3b-NVFP4-basalt
- LoRA complementario: https://huggingface.co/chleba/breadwen4-35b-a3b-lora
- Framework de entrenamiento: https://github.com/chleba/jepa_rsi_llm
- Guia de fusion y despliegue: https://github.com/chleba/jepa_rsi_llm/blob/master/docs/MERGE_AND_DEPLOYMENT.md
- Runtime Basalt: https://github.com/jesdga95/basalt
- Paper referenciado (arXiv:2607.26056): https://arxiv.org/abs/2607.26056
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
