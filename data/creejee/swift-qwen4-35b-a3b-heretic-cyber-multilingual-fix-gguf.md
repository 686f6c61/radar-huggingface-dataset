# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF es un repositorio de cuantizaciones GGUF publicado por el usuario CreeJee que empaqueta un modelo derivado de la familia Qwen4 de 35B en arquitectura MoE (35B totales, 3B activos). El modelo es el resultado de un merge de nueve modelos base, entre los que se incluyen variantes "uncensored/abliterated" (OS-Software Swift-Qwen4-35B-A3B-Uncensored-Heretic), fine-tunes de ciberseguridad ofensiva y defensiva (Blackfrost-AI Cyber-Frost-35B y rezraf Qwen4-35B-A3B-Cyber) y LoRAs de corrección multilingüe y anti-fuga de caracteres CJK (Baguvics langleak-fix y LPFchan Multilingual-Fix).

El resultado es un modelo multimodal (pipeline image-text-to-text) orientado a tareas de seguridad autorizada (red-team, blue-team, purple-team, AppSec, reglas YARA), con rechazo reducido, contexto declarado de 1M tokens y soporte de decodificación especulativa mediante borradores DFlash2. El repositorio distribuye nueve niveles de cuantización pre-mergeados (desde IQ2_S hasta UD-Q8_K_XL), un proyector multimodal mmproj-BF16 y una LoRA independiente de rango 96.

Su relevancia actual radica en que ofrece un paquete GGUF listo para llama.cpp, LM Studio y Ollama con cobertura de cuantizaciones muy amplia (GSQ-RCO + Unsloth Dynamic), lo que facilita ejecutar un MoE de 35B en hardware de consumo con cuantizaciones de 2-4 bits, algo poco habitual en modelos de esta categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet (linear_attn) y QSA; multimodal image-text-to-text |
| Parametros totales | 35B (según nomenclatura del nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nomenclatura del nombre del modelo) |
| Longitud de contexto | 1M tokens (declarado en la model card) |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL |
| Idiomas soportados | No disponibles (etiqueta multilingual-fix y korean en tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards de 2 partes por tier), mmproj-BF16.gguf, LoRA standalone (227.3 MiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales con 3B activos, que incorpora módulos de atención lineal recurrentes Gated DeltaNet (`linear_attn`, 150 módulos) y QSA. Sobre ese tronco se aplica un merge ortogonal en FP64 de varios derivados: reducción de rechazo mediante 44 writers BF16 de la variante Heretic (L18..39), fine-tunes de ciberseguridad (Cyber-Frost con 160 matrices no recurrentes y rezraf Cyber v3 con escala 0.80 como ancla GRPO anti-bucle) y correcciones multilingües (LoRA langleak-fix y Multilingual-Fix v3.2 sobre 190 módulos de atención y lm_head en 8 bits). Los módulos Gated DeltaNet se mantienen congelados al 100% (16/16 `linear_attn.out_proj` byte-idénticos) para preservar la recurrencia de contexto largo sin bucles.

El merge usa proyección ortogonal en doble subespacio FP64 con residuo máximo declarado de 1.53e-16, y una envolvente de norma con rel_L2 mínimo 0.091%, mediana 0.303% y máximo 0.721% en los 160 módulos Dual-Cyber. El autor declara además un coseno medio de 0.007137 entre Cyber-Frost y rezraf v3 (subespacios >99.2% ortogonales). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el tronco original; sí se menciona Dr. GRPO y Fable-5 Coding/Tool-Use en el fine-tune rezraf v3 incorporado.

## Capacidades

- Generación de texto y razonamiento conciso con trazas de razonamiento (etiquetas think) de baja verbosidad.
- Capacidades multimodales de imagen y texto (pipeline image-text-to-text, proyector mmproj-BF16).
- Conocimiento especializado en ciberseguridad: red-team, blue-team, purple-team, AppSec y generación de reglas YARA.
- Reducción de rechazos (variante uncensored/abliterated) para experimentación en laboratorios autorizados.
- Soporte multilingüe con corrección anti-fuga de caracteres CJK y coreano (multilingual-fix + langleak-fix).
- Contexto largo declarado de hasta 1M tokens con recurrencia Gated DeltaNet congelada.
- Decodificación especulativa mediante borradores DFlash2 (dflash-Qwen4-35B-A3B-Q8_0 y Q4_K_M) incluidos en el repositorio.
- Capacidad de tool calling / function calling inferida del fine-tune rezraf v3 (Fable-5 Coding/Tool-Use); no se detalla soporte explícito de agentes multi-paso en la model card.

## Casos de uso

- Análisis de vulnerabilidades en laboratorio autorizado: el modelo puede generar hipótesis de explotación y revisar código en busca de debilidades, apoyándose en el fine-tune Cyber-Frost y rezraf v3.
- Generación de reglas de detección (YARA/Sigma): útil para blue-team que necesita redactar firmas a partir de muestras o descripciones de comportamiento malicioso.
- Pentesting y CTF: escenarios de red-team controlados donde se requiere razonamiento ofensivo sin filtros de rechazo excesivos.
- Revisión de código y AppSec: análisis de fragmentos de código con soporte de tool calling para integrarse en pipelines de revisión.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, permite extraer información de capturas, diagramas de red o informes escaneados en flujos de análisis de seguridad.
- Experimentación local en hardware de consumo: las cuantizaciones IQ2_S a Q4_K_XL permiten ejecutar un MoE de 35B en GPUs de 16-24 GB con llama.cpp, LM Studio u Ollama.
- Investigación sobre alineación y rechazo: la variante Heretic permite estudiar direcciones de rechazo y comportamiento abliterated en entornos académicos.
- Asistencia multilingüe en coreano/CJK: la corrección anti-fuga reduce la mezcla de caracteres no latinos en respuestas en otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos del modelo fusionado en la información disponible. La model card cita cifras del fine-tune rezraf v3 incorporado (no del merge final): SecBench EN 83.0% en Q4 y 78.0% en BF16, Rook-SecOps 96.1%, SecLog-Bench 36.1% y 0 bucles. No hay datos de MMLU, HumanEval ni GSM8K para el modelo resultante.

## Requisitos de hardware

- VRAM estimada: depende del tier. IQ2_S ronda ~13 GB por shard 1 (más shard 2 PLE), y UD-Q5_K_M se declara con 27.02 + 15.36 GB; UD-Q8_K_XL se acerca al tamaño BF16 (repo total de 490.1 GB incluyendo todos los tiers).
- GPU recomendadas: A100/H100 para tiers Q6/Q8 y contexto largo; RTX 4090 (24 GB) para Q3/Q4 con contexto moderado; GPUs de 16 GB solo con IQ2_S/IQ3.
- Cabe en consumer GPU: sí, en RTX 3090/4090 con cuantizaciones de 2-4 bits; en GPUs de 8-12 GB solo con IQ2_S y contexto reducido.
- Despliegue: llama.cpp, LM Studio, Ollama (etiquetas del repo); también compatible con servidores GGUF que soporten mmproj y decodificación especulativa DFlash2.
- Latencia y throughput: no disponibles; al ser MoE con 3B activos se espera throughput alto respecto a modelos densos de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix (este) | 35B MoE (3B activos) | 1M | Ciberseguridad + uncensored + multilingüe | Apache 2.0 | GGUF (9 tiers) |
| ukisai/Swift-Qwen4-35B-A3B | 35B MoE | 1M | Razonamiento conciso base | No disponible en la información | HF (BF16/GGUF) |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B MoE | 1M | Reducción de rechazo | No disponible en la información | HF |
| rezraf/Qwen4-35B-A3B-Cyber | 35B MoE | No disponible | Ciberseguridad blue-team/AppSec | No disponible en la información | HF |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo uncensored/abliterated: puede generar contenido ofensivo o peligroso; el autor restringe su uso a investigación de seguridad autorizada y asume el usuario toda la responsabilidad.
- Riesgo de alucinación en contenido técnico de ciberseguridad (reglas YARA, exploits) sin validación humana.
- El merge de nueve modelos puede degradar capacidades generales (razonamiento, matemáticas, código) no medidas en benchmarks.
- Contexto de 1M declarado pero no verificado con pruebas independientes; el rendimiento en ventanas muy largas puede degradarse.
- Licencia Apache 2.0 en el repo, pero los modelos base pueden tener condiciones adicionales no detalladas; revisar antes de uso comercial.
- El recuento de parámetros (35B/3B) proviene del nombre del modelo y está marcado como no verificado por Hugging Face.
- Idiomas soportados no especificados formalmente; la corrección multilingüe se centra en CJK/coreano.
- Tamaño del repo (490.1 GB) y multiplicidad de tiers pueden complicar la selección y el almacenamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Base ukisai/Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Blackfrost-AI/Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- rezraf/Qwen4-35B-A3B-Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
