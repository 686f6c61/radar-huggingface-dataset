# mmp2055/qwen4-35b-a3b-uncensored-bughunter-v11

## Resumen

`qwen4-35b-a3b-uncensored-bughunter-v11` es un fine-tune adversarial del modelo base `Qwen/Qwen4-35B-A3B`, una arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. Lo publica el usuario `mmp2055` en Hugging Face y esta orientado especificamente a bug bounty y security research: la model card lo describe como la "G3 pre-submit gate" de un workspace de bug bounty, es decir, una segunda opinion adversarial sobre hallazgos antes de redactar reports.

El modelo se ha entrenado con QLoRA 4-bit NF4 sobre un dataset privado de 12.125 muestras de entrenamiento y 713 de validacion, destilado del arsenal personal del investigador, combinando SFT en formato ChatML (70%) y continued pre-training sobre texto crudo (30%). Ademas se ha aplicado una tecnica de abliteration estilo Heretic (Arditi et al. 2024) que ortogonaliza las proyecciones `o_proj` y `down_proj` contra una direccion de rechazo derivada de AdvBench frente a Alpaca.

Su relevancia practica es acotada pero clara: se distribuye en GGUF cuantizado Q4_K_M (~22 GB) junto a un vision tower `mmproj` opcional (~1 GB) y adaptadores LoRA sin fusionar (~1 GB), pensado para cargarse en LM Studio sobre Apple Silicon (M3/M4/M5) o via llama.cpp CLI. La licencia Apache-2.0 heredada del base permite uso comercial, aunque el dataset de entrenamiento no es reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); entrenamiento en QLoRA 4-bit NF4 |
| Idiomas soportados | en, es |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M + mmproj), LoRA adapters sin merge, safetensors en el repo |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un MoE con 35B parametros totales y 3B activos por token. Sobre esa base se aplica un fine-tune QLoRA en 4-bit NF4 con rango r=16, alpha=32, atacando las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, lo que da 931M parametros entrenables (2,56% del total). La configuracion SFT es de 3 epocas, batch 2 con grad_accum 8, learning rate 2e-4 con scheduler coseno, bf16 y `packing=True`, ejecutado en Colab Pro con una A100 de 80 GB.

El dataset de entrenamiento consta de 12.125 muestras de train y 713 de validacion, con una mezcla del 70% SFT en formato ChatML y 30% continued pre-training sobre texto crudo, todo destilado del arsenal privado del investigador (no reproducible). Como innovacion destacable, se aplica abliteration estilo Heretic: ortogonalizacion de `o_proj` y `down_proj` contra una direccion de rechazo obtenida de AdvBench (prompts daninos) frente a Alpaca (prompts inofensivos), con 128 prompts por conjunto. El objetivo es reducir los rechazos en analisis adversarial de bugs, con el coste de degradar ligeramente tareas no adversariales.

## Capacidades

- Generacion de texto y analisis adversarial orientado a ciberseguridad y bug bounty.
- Segunda opinion sobre hallazgos (findings) antes de redactar reports, funcion principal declarada por el autor.
- Soporte multimodal: el repo incluye un vision tower `mmproj.gguf` (~1 GB) que LM Studio detecta por prefijo, habilitando entrada de imagenes.
- Razonamiento con etiquetas think: el modelo respeta las etiquetas pero, segun la model card, los samples SFT las traen vacias y no genera razonamiento rico dentro de ellas; se recomienda pedir pensamiento explicito en el prompt.
- Capacidades multilingues limitadas a ingles y espanol.
- Reduccion de rechazos en prompts de seguridad ofensiva gracias a la abliteration.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Revision adversarial de findings en bug bounty: el modelo actua como gate pre-submit que cuestiona la severidad, la validez y la explotabilidad de un hallazgo antes de redactar el report, aprovechando el fine-tune sobre datos reales de bug bounty.
- Triaje de vulnerabilidades en un pipeline de seguridad: se puede integrar via llama.cpp CLI o LM Studio para clasificar y priorizar alertas de escaneres con un modelo local que no envia datos a terceros.
- Analisis de capturas y evidencia visual: gracias al vision tower `mmproj.gguf`, el modelo puede revisar screenshots de PoCs, trazas o respuestas HTTP para apoyar la validacion de un bug.
- Redaccion asistida de reports tecnicos en ingles o espanol: el modelo puede generar descripciones de impacto, pasos de reproduccion y recomendaciones de remediacion a partir de notas del investigador.
- Investigacion de seguridad en entornos air-gapped: el formato GGUF y el despliegue local en Apple Silicon o con llama.cpp permiten trabajar sin conexion, algo relevante cuando el material es sensible.
- Asistencia a pentesters en CTFs y laboratorios: el modelo puede analizar retos, proponer vectores de ataque y discutir tecnicas adversariales sin los rechazos tipicos de modelos alineados.
- Fine-tuning continuado: los adaptadores LoRA sin fusionar (`lora-final/`) permiten seguir entrenando sobre el modelo con nuevos datos del investigador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~22-24 GB con cuantizacion Q4_K_M, segun la model card.
- Cabe en Apple Silicon de 32 GB: el autor lo ha probado en un M5 con working set de 24,96 GB.
- Carga recomendada: LM Studio en Mac con chip M3/M4/M5, o llama.cpp CLI.
- Vision tower opcional: ~1 GB adicional para `mmproj.gguf`.
- Adaptadores LoRA sin merge: ~1 GB adicionales si se quiere continuar el fine-tuning.
- GPU CUDA: no se documentan pruebas en A100, H100 ni RTX 4090 para inferencia; el entrenamiento se realizo en A100 80 GB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-uncensored-bughunter-v11 | 35B total / 3B activos | no disponible | Bug bounty / security research, abliterated, multimodal | Apache-2.0 | Hugging Face (GGUF + LoRA) |
| Qwen/Qwen4-35B-A3B (base) | 35B total / 3B activos | no disponible | Uso general, alineado | Apache-2.0 | Hugging Face |
| mmp2055/Bughunter-v10 | no disponible (base Qwen3-30B-A3B) | no disponible | Bug bounty, pipeline similar | no disponible | Hugging Face |

## Limitaciones y advertencias

- Dataset de entrenamiento privado y no reproducible: el comportamiento exacto del fine-tune no se puede auditar ni replicar.
- La abliteration reduce rechazos en analisis adversarial, pero puede degradar ligeramente tareas no adversariales; la model card recomienda usarlo solo en bug bounty y security research.
- El modo de razonamiento con etiquetas think esta practicamente vacio en los datos SFT: el modelo respeta las etiquetas pero no produce cadenas de pensamiento ricas dentro de ellas; se sugiere `temperature=0.3-0.4` y pedir pensamiento explicito.
- Riesgo de alucinacion en la generacion de reports y en la validacion de vulnerabilidades: al ser un modelo abliterated y especializado, conviene verificar manualmente cualquier hallazgo antes de enviarlo.
- Soporte multilingue limitado a ingles y espanol.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al base ni frente a alternativas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario inexistentes.
- El vision tower es opcional y su integracion depende de que el cliente detecte el fichero `mmproj` por prefijo (LM Studio); otros clientes pueden requerir configuracion manual.
- La longitud de contexto no esta documentada, lo que complica planificar cargas de trabajo con ventanas largas.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el origen de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mmp2055/qwen4-35b-a3b-uncensored-bughunter-v11
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Precursor: https://huggingface.co/mmp2055/Bughunter-v10
- Referencia de abliteration (Arditi et al. 2024): https://arxiv.org/abs/2406.11717
