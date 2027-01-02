# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Este checkpoint es un merge de múltiples derivados de la familia Qwen4-35B-A3B orientado a ciberseguridad ofensiva y defensiva (red team, blue team y purple team), con reducción de rechazos ("Heretic"), corrección multilingüe y un parche anti-fuga de contexto en coreano. Lo publica el usuario CreeJee en Hugging Face y está empaquetado en formato MLX con cuantización 8 bits (`oQ8e-mtp`), pensado para ejecutarse en Apple Silicon.

El modelo parte de una arquitectura MoE de la familia Qwen4 con 35B de parámetros totales y 3B activos (según la nomenclatura del identificador), e incorpora módulos recurrentes Gated DeltaNet ("Frozen-GDN") que permanecen congelados durante las fusiones de pesos. El pipeline declarado es `image-text-to-text`, por lo que el checkpoint también incluye capacidades de visión.

Su relevancia actual radica en que combina en un único artefacto varias líneas de trabajo (desensibilización, ajuste en ciberseguridad, corrección de fugas multilingües y decodificación especulativa MTP) mediante proyección ortogonal en FP64, con el objetivo declarado de evitar bucles de herramientas y reducir la tasa de cierre prematuro de las etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE) con capas recurrentes Gated DeltaNet y atención; inferencia MLX |
| Parametros totales | 35B (segun nomenclatura del ID; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura del ID; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (variante `oQ8e-mtp`); no se detallan otros esquemas |
| Idiomas soportados | no disponibles (se menciona coreano y correccion multilingue en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo MLX de 62.1 GB, 13 shards segun la model card) |

## Arquitectura y entrenamiento

El modelo es un merge de pesos (`base_model_relation: merge`) construido a partir de siete checkpoints base: `ukisai/Swift-Qwen4-35B-A3B`, `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, `Blackfrost-AI/Cyber-Frost-35B`, `rezraf/Qwen4-35B-A3B-Cyber`, `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp`, `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`. La arquitectura de base combina bloques de mezcla de expertos con capas recurrentes Gated DeltaNet (`linear_attn.out_proj`), de las cuales 30 permanecen congeladas en la fusion final según la model card.

El proceso de fusion, descrito como "Frozen-GDN Purple-Team Orthogonal Merge", aplica proyeccion ortogonal en FP64 de escritores residuales (self-attention `o_proj`, `linear_attn.out_proj` y `shared_expert.down_proj`) frente a subespacios asociados a multilingue y a componentes SVD del modelo Heretic, sin re-cuantizar los expertos enrutados. Segun las notas del autor, este procedimiento reduce la probabilidad de emitir la etiqueta de cierre think de forma temprana (de 61,05 % a 1,95 % en una sonda concreta) y elimina bucles en pruebas de "poisonsting" (de 1/40 a 0/40). Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada; se mencionan GRPO y datos de Fable-5 en los checkpoints ciber upstream, pero no se detallan.

## Capacidades

- Generacion de texto conversacional con razonamiento conciso (herencia de la linea "Swift").
- Razonamiento con modo de pensamiento controlable; la model card menciona el parametro `preserve_thinking` y etiquetas think, cuyo cierre prematuro se ha mitigado.
- Ciberseguridad ofensiva y defensiva: red team, blue team, purple team, analisis de vulnerabilidades, AppSec y reglas YARA.
- Capacidades de vision e imagen-texto segun el pipeline declarado (`image-text-to-text`) y el tag `vision`.
- Soporte multilingue, con correccion de fugas de contexto en coreano (tags `korean`, `multilingual-fix`, `langleak-fix`).
- Decodificacion especulativa mediante MTP (`oQ8e-mtp`) y la variante DFlash2 citada en los hubs relacionados.
- Uso en agentes y llamadas a herramientas, con mitigacion de bucles en flujos multi-paso.
- Modo "uncensored/abliterated" que reduce rechazos en dominios sensibles.

## Casos de uso

- Laboratorios de seguridad autorizados: el modelo puede analizar vulnerabilidades y proponer explotaciones controladas en entornos de CTF o pentesting, gracias a su ajuste en ciberseguridad y a la reduccion de rechazos.
- Generacion de reglas de deteccion (Blue Team): util para redactar reglas YARA y firmas de deteccion en pipelines de analisis de malware.
- Analisis de logs y SecOps: el checkpoint upstream `rezraf` reporta 96,1 % en Rook-SecOps y 36,1 % en SecLog-Bench segun la model card, lo que lo hace adecuado para triaje automatizado.
- Asistencia de desarrollo seguro: revision de codigo con foco en AppSec y generacion de parches en pipelines de CI/CD, con soporte de llamadas a herramientas.
- Despliegue local en estaciones Apple Silicon: la cuantizacion MLX de 8 bits y el offload a SSD (36,3 GiB residentes segun la model card) permiten ejecutar el modelo en portatiles y Mac Studio sin GPU dedicada.
- Investigación de alineacion y seguridad: el modelo sirve como objeto de estudio para medir tasas de rechazo, comportamiento bajo jailbreak y estabilidad de razonamiento con etiquetas think.
- Procesamiento multilingue en coreano y otros idiomas: la correccion de fugas de contexto lo hace apto para tareas que requieren coherencia entre idiomas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de los checkpoints upstream citados en la model card del autor:

| Benchmark | Resultado reportado | Fuente |
|---|---|---|
| SecBench EN (Q4) | 83,0 % | `rezraf/Qwen4-35B-A3B-Cyber` v3 |
| SecBench EN (BF16) | 78,0 % | `rezraf/Qwen4-35B-A3B-Cyber` v3 |
| Rook-SecOps | 96,1 % | `rezraf/Qwen4-35B-A3B-Cyber` v3 |
| SecLog-Bench | 36,1 % | `rezraf/Qwen4-35B-A3B-Cyber` v3 |
| Poisonsting (bucles) | 0/40 | Notas de reconstruccion del merge |
| Cyber (pruebas de dominio) | 15/15 | Notas de reconstruccion del merge |
| T9_post_int P(etiqueta think de cierre) | 1,95 % (antes 61,05 %) | Notas Frozen-GDN |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este checkpoint en la informacion disponible.

## Requisitos de hardware

- Repositorio de 62,1 GB en disco; la model card indica unos 57,8 GiB en 13 shards y aproximadamente 36,3 GiB residentes con offload a SSD (PLE).
- Pensado para Apple Silicon mediante MLX; no se documenta soporte nativo CUDA en esta ficha.
- Con 35B totales y 3B activos (sin verificar), el modelo puede caber en equipos de consumo de gama alta si se cumple el presupuesto de memoria mencionado, pero la informacion proporcionada no detalla configuraciones concretas por GPU.
- Opciones de despliegue: MLX en macOS. El autor publica variantes GGUF y ROCm en hubs separados (`Radiance`, `Multilingual-Fix-GGUF`, `Heretic-Cyber-GGUF`, `Strata`, `Basalt`).
- Latencia y throughput: no disponibles.
- Parametros de muestreo recomendados: `temperature=0.7`, `top_p=0.95`, `top_k=20`, `repetition_penalty=1.05`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (CreeJee, Heretic-Cyber-Multilingual-Fix MLX) | 35B / 3B activos (sin verificar) | no disponible | Apache 2.0 | Cyber + uncensored + multilingue, MLX 8-bit | HF |
| `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp` | 35B / 3B activos | no disponible | no disponible | Base MLX MTP sin ajuste cyber | HF |
| `rezraf/Qwen4-35B-A3B-Cyber` | 35B / 3B activos | no disponible | no disponible | Ciberseguridad, sin capas recurrentes congeladas | HF |
| `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` | LoRA sobre Qwen4-35B-A3B | no disponible | no disponible | Correccion multilingue | HF |

## Limitaciones y advertencias

- El checkpoint esta explicitamente desensibilizado (`uncensored`, `abliterated`): el autor advierte de no exponerlo sin filtros a usuarios finales.
- Riesgo elevado de respuestas dañinas en dominios sensibles; solo debe usarse en investigacion autorizada de seguridad.
- Riesgo de alucinacion en tareas de ciberseguridad (por ejemplo, identificadores de CVE o rutas de explotacion inexistentes), por lo que cualquier salida tecnica debe verificarse.
- Aunque se reportan mejoras en fugas de contexto en coreano, no hay datos de evaluacion por idioma ni soporte multilingue verificado fuera del coreano.
- La fusion de pesos modifica escritores residuales; existe el riesgo de degradar capacidades no medidas (razonamiento general, matematicas, codigo).
- Riesgo de cierre prematuro de la etiqueta think persiste en un 1,95 % segun la sonda del autor, lo que puede truncar el razonamiento en algunos casos.
- Licencia Apache 2.0 permite uso comercial, pero los checkpoints base pueden tener condiciones propias no detalladas aqui.
- El recuento de parametros y el tamano efectivo no estan verificados; la cifra de 35B/3B proviene solo de la nomenclatura del identificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Base `ukisai/Swift-Qwen4-35B-A3B`: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base `Blackfrost-AI/Cyber-Frost-35B`: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Base `rezraf/Qwen4-35B-A3B-Cyber`: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Base `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp`: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Base `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA`: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Base `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Referencia upstream `InfronAI/Qwen4-35B-A3B-Cyber`: https://huggingface.co/InfronAI/Qwen4-35B-A3B-Cyber
- Variante MLX previa: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Hub unificado Apple Silicon: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Hub unificado ROCm: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- GGUF Heretic-Cyber: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- GGUF Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- GGUF Multilingual-Fix (GSQ-RCO): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- GGUF Multilingual-Fix (Unsloth-UD): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Apoyo al autor (Buy Me a Coffee): https://buymeacoffee.com/creejee
