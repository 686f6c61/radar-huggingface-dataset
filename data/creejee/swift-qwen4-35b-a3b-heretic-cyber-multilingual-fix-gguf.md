# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B Heretic-Cyber-Multilingual-Fix es un merge de terceros (no oficial) publicado por el usuario CreeJee sobre la familia Qwen4-35B-A3B, una arquitectura MoE de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El modelo combina varias derivaciones comunitarias: el tronco de razonamiento conciso de UkisAI Swift, la reducción de rechazos de OS-Software Heretic, los ajustes de ciberseguridad ofensiva y defensiva de Blackfrost-AI Cyber-Frost y rezraf Qwen4-35B-A3B-Cyber, y correcciones multilingües anti-fuga de Baguvics y LPFchan.

La relevancia de este repositorio es que distribuye los pesos ya fusionados en formato GGUF en nueve niveles de cuantización (desde IQ2_S hasta UD-Q8_K_XL), junto con el proyector multimodal `mmproj-BF16.gguf`, borradores de decodificación especulativa y una LoRA independiente de rango 96, lo que permite ejecutar el modelo en llama.cpp, LM Studio u Ollama sin repetir el proceso de merge. El pipeline declarado es image-text-to-text, por lo que incluye capacidades de visión.

El autor presenta el modelo como material para investigación autorizada en seguridad, análisis de vulnerabilidades, reglas YARA, laboratorios de red-team y experimentación local controlada. La licencia declarada es Apache 2.0, aunque los pesos derivan de múltiples merges comunitarios cuyas condiciones conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (QSA) y módulos recurrentes Gated DeltaNet (linear_attn), más proyector de visión |
| Parametros totales | 35B (según el identificador del modelo; recuento no verificado) |
| Parametros activos | A3B, aproximadamente 3B activos por token (según el identificador del modelo) |
| Longitud de contexto | 1M tokens (mencionado en la model card: "1M-context recurrence") |
| Tipos de cuantizacion | GSQ-RCO (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S) y Unsloth Dynamic (UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL) |
| Idiomas soportados | No disponible de forma explícita; incluye correcciones multilingües y anti-fuga para CJK/coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multishard, con shard PLE), mmproj-BF16.gguf, LoRA independiente r=96 (227,3 MiB) y borradores DFlash en Q8_0 y Q4_K_M |

## Arquitectura y entrenamiento

El modelo es un merge de múltiples derivados, no un entrenamiento desde cero. El tronco es Qwen4-35B-A3B en su variante Swift, con 150 módulos `linear_attn` (Gated DeltaNet) y 40 módulos QSA. La model card indica que los módulos recurrentes se mantienen congelados al 100 % frente a las ediciones de ciberseguridad: 134 quedan intactos y 16 `linear_attn.out_proj` provienen de la combinación Heretic + Baguvics. La fusión se realiza mediante proyección ortogonal en FP64 de subespacios, con residual máximo declarado de 1,53e-16 en las direcciones protegidas (top-6 ejes Heretic y vector `u_lang`).

Las contribuciones se combinan con escalas diferenciadas: QSA a 0,35 y `shared_expert` a 0,25 para Cyber-Frost; escala 0,80 para rezraf v3 como ancla principal de GRPO anti-bucle; 190 matrices de atención a 1,0 y `lm_head` en 8-bit/S8_K a 0,80 para las correcciones multilingües. La model card reporta una ortogonalidad media entre Cyber-Frost y rezraf v3 de 0,007137 en coseno delta, y un sobreimpulso relativo L2 combinado en los 160 módulos Dual-Cyber de 0,091 % mínimo, 0,303 % mediana y 0,721 % máximo. El ajuste de rezraf v3 se entrenó con Fable-5 Coding/Tool-Use y Dr. GRPO; no se detallan el número de tokens de entrenamiento ni la composición completa de los datasets.

## Capacidades

- Generación de texto y razonamiento con trazas concisas mediante etiquetas think.
- Contexto largo de hasta 1M tokens con recurrencia sin bucles (zero-loop).
- Capacidades multimodales de imagen y texto (pipeline image-text-to-text, proyector `mmproj-BF16.gguf`).
- Conocimiento especializado en ciberseguridad: red-team, blue-team, purple-team, AppSec, reglas YARA y análisis de logs de seguridad.
- Soporte de tool calling y uso de herramientas, heredado del ajuste Fable-5 Coding/Tool-Use de rezraf.
- Reducción de rechazos (variante "Heretic", derivada de un proceso de abliteration) para consultas técnicas sensibles.
- Correcciones multilingües anti-fuga para caracteres CJK y coreano.
- Decodificación especulativa mediante borradores DFlash incluidos (Q8_0 de 431 MB y Q4_K_M de 240 MB).
- Aplicación opcional de una LoRA independiente r=96 sobre el modelo base.

## Casos de uso

- Análisis de vulnerabilidades en laboratorio: el modelo puede revisar fragmentos de código y describir posibles fallos de seguridad, apoyándose en los ajustes de AppSec y reversing de Cyber-Frost y rezraf.
- Generación de reglas YARA y firmas de detección: la especialización blue-team permite redactar reglas a partir de indicadores y muestras descritas en texto.
- Triaje de logs de seguridad: con 1M tokens de contexto puede procesar volcados extensos de eventos y resumir anomalías, aprovechando el ajuste SecLog-Bench de rezraf.
- Ejercicios de red-team y CTF: la reducción de rechazos permite plantear escenarios ofensivos en entornos controlados sin bloqueos innecesarios.
- Asistente de código con tool calling: integrable en pipelines de CI/CD o agentes que invocan herramientas, gracias al ajuste de uso de herramientas y a la decodificación especulativa para reducir latencia.
- Despliegue local en estaciones de trabajo: las nueve cuantizaciones GGUF permiten elegir el equilibrio entre calidad y VRAM en llama.cpp, LM Studio u Ollama.
- Procesamiento multimodal de capturas y documentación técnica: el proyector de visión permite analizar diagramas o capturas junto con texto.
- Experimentación multilingüe: las correcciones anti-fuga reducen la aparición de caracteres CJK o coreanos espurios en respuestas en otros idiomas.

## Benchmarks y rendimiento

La model card cita métricas de los modelos base, no del merge final:

| Benchmark | Resultado citado | Modelo de origen |
|---|---|---|
| SecBench EN (Q4) | 83,0 % | rezraf/Qwen4-35B-A3B-Cyber v3 |
| SecBench EN (BF16) | 78,0 % | rezraf/Qwen4-35B-A3B-Cyber v3 |
| Rook-SecOps | 96,1 % | rezraf/Qwen4-35B-A3B-Cyber v3 |
| SecLog-Bench | 36,1 % | rezraf/Qwen4-35B-A3B-Cyber v3 |

No se han publicado resultados de benchmarks del modelo fusionado completo en la información disponible. Tampoco hay datos de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 490,1 GB en total por incluir las nueve cuantizaciones; la model card menciona que el tier UD-Q5_K_M ocupa 27,02 + 15,36 GB entre sus dos shards.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de los shards (decenas de GB), los tiers bajos (IQ2_S, IQ3_XXS) son los candidatos para GPU de consumo con 24 GB o menos, y los tiers altos requieren GPUs de datacenter (A100, H100) o descarga parcial a CPU.
- Despliegue: llama.cpp, LM Studio y Ollama (etiquetas del repositorio); también es compatible con decodificación especulativa mediante los borradores DFlash incluidos.
- Latencia y throughput: no disponibles.
- La LoRA independiente (227,3 MiB) puede aplicarse con `--lora` en llama.cpp sin recargar pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix (este) | 35B totales / ~3B activos | 1M | Apache 2.0 | Merge comunitario con GGUF en 9 tiers, visión y LoRA |
| ukisai/Swift-Qwen4-35B-A3B | 35B / ~3B activos | 1M | No disponible | Tronco base sin ajustes de ciberseguridad ni reducción de rechazos |
| rezraf/Qwen4-35B-A3B-Cyber | 35B / ~3B activos | No disponible | No disponible | Ajuste blue-team/AppSec con GRPO; base de este merge |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / ~3B activos | No disponible | No disponible | Variante sin censura (abliterated) sobre el tronco Swift |

Los modelos comparables son los propios ancestros del merge; no se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está deliberadamente "desbloqueado" (abliterated/uncensored): puede generar contenido ofensivo o peligroso y no incorpora salvaguardas estándar de rechazo.
- Riesgo de alucinación propio de un MoE de 3B activos, agravado por el contexto de 1M tokens, donde la recuperación de información puede degradarse.
- Es un merge de terceros sin evaluación independiente publicada; los benchmarks citados corresponden a los modelos base, no al resultado final.
- La licencia Apache 2.0 declarada puede no reflejar las condiciones de todos los modelos base del merge; conviene verificar cada ancestro antes de uso comercial.
- El autor restringe el uso previsto a seguridad autorizada y experimentación controlada; el usuario asume la responsabilidad de los resultados.
- Los idiomas soportados no están documentados explícitamente; las correcciones multilingües se centran en CJK y coreano.
- El repositorio de 490,1 GB requiere planificar la descarga por tier; no se recomienda clonar el repositorio completo.
- La cuantización IQ2_S y similares de baja precisión pueden degradar notablemente el razonamiento y el seguimiento de instrucciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Modelo base principal: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante sin censura: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Ajuste cyber ofensivo: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Ajuste cyber defensivo: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Corrección anti-fuga: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Corrección multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Cuantizaciones GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
