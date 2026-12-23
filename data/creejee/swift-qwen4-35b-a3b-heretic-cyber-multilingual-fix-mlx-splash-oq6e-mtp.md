# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp es un checkpoint derivado publicado por el usuario CreeJee sobre la familia Qwen4-35B-A3B, una arquitectura MoE con 35B de parámetros totales y 3B activos. El modelo combina mediante un merge ortogonal en FP64 varias fuentes: el tronco conciso de ukisai/Swift-Qwen4-35B-A3B, la eliminación de rechazo de OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, dos ajustes de ciberseguridad (Blackfrost-AI/Cyber-Frost-35B y rezraf/Qwen4-35B-A3B-Cyber) y dos correcciones multilingües coreanas (Baguvics y LPFchan). El resultado está empaquetado en formato MLX de 6 bits para expertos (oQ6e-mtp) y pensado para ejecutarse en Apple Silicon.

La propuesta técnica más destacable es la protección "Frozen-GDN": las 30 capas recurrentes Gated DeltaNet (150 módulos `linear_attn`) permanecen congeladas frente a las ediciones de ciberseguridad, de modo que el modelo conserva la recurrencia de contexto largo sin bucles mientras incorpora capacidades ofensivas y defensivas en los 160 módulos no recurrentes (QSA y shared_expert). El repositorio ocupa 82,3 GB y declara licencia Apache 2.0, aunque su naturaleza "uncensored/abliterated" y su orientación a red-team exigen controles de despliegue estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas recurrentes Gated DeltaNet (30 capas) y módulos QSA + shared_expert no recurrentes (160 módulos) |
| Parametros totales | 35B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura del modelo) |
| Longitud de contexto | 1M tokens (contexto recurrente Gated DeltaNet, según la model card) |
| Tipos de cuantizacion | MLX 6-bit para expertos (oQ6e-mtp); el repositorio incluye pesos safetensors en 10 shards |
| Idiomas soportados | Multilingüe con corrección específica para coreano/CJK; lista oficial de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 10 shards, 3.260 claves, 48.716.665.466 bytes de payload tensorial) |

## Arquitectura y entrenamiento

El modelo es un merge de siete checkpoints base mediante proyección ortogonal en FP64. La columna vertebral es la arquitectura Qwen4 MoE con capas recurrentes Gated DeltaNet que habilitan contexto de 1M tokens sin bucles; sobre esa base se aplican ediciones selectivas: 44 writers 2D BF16 de la variante Heretic para eliminar rechazos, 160 matrices no recurrentes (QSA y shared_expert) con ajustes de ciberseguridad procedentes de Cyber-Frost (rank-32 SVD, escala QSA 0.35 y shared_expert 0.25) y de rezraf Cyber v2 (escala 0.80, ancla GRPO anti-bucle), y correcciones multilingües sobre 190 módulos de atención más lm_head 8-bit y proyección `u_lang` en 50 writers no recurrentes. Las 150 capas `linear_attn` recurrentes quedan congeladas al 100 % frente a las ediciones de ciberseguridad.

El autor reporta métricas de control del merge: residual ortogonal máximo de 1,63e-16 en las direcciones protegidas, coseno delta medio de 0,007137 entre Cyber-Frost y rezraf v3 (subespacios >99,2 % ortogonales), envolvente de norma rel_L2 combinada entre 0,091 % y 0,721 % (dentro del rango anti-bucle de rezraf v3) y fidelidad de cuantización 8-bit MLX con coseno de peso mínimo 0,999885 y medio 0,999944 sobre 176 módulos parcheados. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset de las fuentes.

## Capacidades

- Generación de texto y razonamiento conciso con trazas de pensamiento más cortas (etiquetas think de la variante Swift).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, tag `vision`).
- Razonamiento de ciberseguridad ofensiva: red-team, reversing, bug hunting y análisis de vulnerabilidades (hereda de Cyber-Frost y rezraf Cyber).
- Ciberseguridad defensiva: AppSec, reglas YARA, SecOps y detección (Blue Team), con ancla GRPO anti-bucle.
- Soporte de tool calling y uso de herramientas (herencia de Fable-5 Coding/Tool-Use en rezraf v3).
- Razonamiento multi-paso y comportamiento de agente en contexto largo gracias a la recurrencia Gated DeltaNet de 1M tokens.
- Multilingüe con protección anti-fuga para coreano y CJK (correcciones Baguvics y LPFchan v3.2).
- Modo sin censura (abliterated/uncensored) mediante reducción direccional de rechazo Heretic.
- Decodificación especulativa con MTP (multi-token prediction) y soporte dflash2 según los tags.

## Casos de uso

- Análisis de vulnerabilidades en laboratorio autorizado: el modelo puede revisar código y configuraciones para identificar fallos explotables, aprovechando el ajuste red-team y el contexto de 1M tokens para analizar repositorios completos en una sola pasada.
- Generación de reglas YARA y detección defensiva: su ajuste Blue Team/AppSec permite redactar firmas y reglas de detección a partir de muestras o descripciones de malware, con menor tendencia a bucles gracias al ancla GRPO.
- Automatización de SecOps con tool calling: integrado en pipelines que invocan herramientas de escaneo, el modelo puede orquestar consultas multi-paso y resumir hallazgos en informes estructurados.
- Asistente de reversing y CTF: en entornos de formación o competición, el modelo ayuda a interpretar binarios, explicar técnicas de explotación y proponer hipótesis de ataque dentro de un sandbox.
- Investigación local sin conexión en Apple Silicon: el formato MLX oQ6e-mtp con offload SSD a PLE permite ejecutar el modelo en Macs con memoria unificada, manteniendo los datos sensibles de seguridad fuera de la nube.
- Procesamiento multilingüe de documentación técnica coreana/CJK: las correcciones anti-fuga permiten traducir y resumir documentación de seguridad en coreano sin contaminación de contenido Han.
- Evaluación de robustez y red-team de otros modelos: como generador de prompts adversarios y casos límite en pipelines de evaluación de seguridad.
- Análisis de imágenes en contexto forense: el pipeline image-text-to-text permite describir capturas, diagramas de red o paneles de alertas dentro de un flujo de triaje.

## Benchmarks y rendimiento

Los únicos datos numéricos disponibles provienen de los modelos base citados en la model card, no de una evaluación directa de este checkpoint:

| Benchmark | Resultado reportado | Fuente |
|---|---|---|
| SecBench EN (Q4) | 83,0 % | rezraf/Qwen4-35B-A3B-Cyber v3 (upstream) |
| SecBench EN (BF16) | 78,0 % | rezraf/Qwen4-35B-A3B-Cyber v3 (upstream) |
| Rook-SecOps | 96,1 % | rezraf/Qwen4-35B-A3B-Cyber v3 (upstream) |
| SecLog-Bench | 36,1 % | rezraf/Qwen4-35B-A3B-Cyber v3 (upstream) |
| Bucles (loops) | 0 | rezraf/Qwen4-35B-A3B-Cyber v3 (upstream) |

No se han publicado resultados de benchmarks propios del merge en la información disponible. Tampoco hay datos de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria unificada: el autor indica ~45,4 GiB en disco para los 10 shards y ~28,7 GiB residentes con offload SSD de PLE en Apple Silicon. El payload tensorial total es de 48,7 GB en safetensors.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (M-series con memoria unificada de 32 GB o superior para el modo con offload; 64 GB o más para carga completa sin offload). No se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: en Macs con 32 GB unificados sí, con offload SSD; en GPUs consumer NVIDIA no está soportado por el formato MLX sin conversión previa.
- Opciones de despliegue: MLX (oMLX v0.8.6rc2 según la model card) y Splash 1.7.6 para Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles. La model card menciona verificación en vivo con Splash 1.7.6 sobre Apple Silicon, pero sin cifras publicadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (CreeJee) | 35B totales / 3B activos | 1M (GDN) | Merge híbrido: Swift + Heretic + doble Cyber + multilingüe, MLX 6-bit | Apache 2.0 | Hugging Face, 1.515 descargas |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | 1M (GDN) | Razonamiento conciso base | No disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | 1M (GDN) | Eliminación de rechazo Heretic | No disponible | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | 35B / 3B | No disponible | Red-team y reversing | No disponible | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber | 35B / 3B | No disponible | Blue-team, AppSec, GRPO anti-bucle | No disponible | Hugging Face |
| mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp | 35B / 3B | 1M (GDN) | Cuantización MLX 6-bit de referencia | No disponible | Hugging Face |

La ventaja diferencial de este checkpoint frente a sus fuentes es la combinación simultánea de razonamiento conciso, ausencia de rechazo, doble dominio de ciberseguridad y corrección multilingüe, con las capas recurrentes Gated DeltaNet intactas para preservar el contexto de 1M tokens.

## Limitaciones y advertencias

- Modelo sin censura (abliterated): puede generar contenido ofensivo o peligroso; el autor restringe su uso a investigación autorizada y advierte explícitamente de no exponerlo sin filtros a usuarios finales no confiables.
- Riesgo de alucinación: como cualquier LLM, puede inventar vulnerabilidades, reglas YARA incorrectas o referencias CVE falsas; requiere validación humana en contextos de seguridad.
- Sesgos: la reducción direccional de rechazo y los ajustes de dominio pueden sesgar las respuestas hacia la permisividad en solicitudes límite; no se han publicado evaluaciones de sesgo.
- Idiomas: la lista oficial de idiomas no está disponible; las correcciones se centran en coreano/CJK y no hay garantías para otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero las obligaciones de atribución y las condiciones de los checkpoints base deben verificarse individualmente, ya que varios figuran con licencia "no disponible".
- Contexto: aunque se declara 1M tokens vía Gated DeltaNet, no hay mediciones publicadas de degradación de calidad a longitudes extremas.
- Formato: los pesos MLX no son directamente portables a vLLM o llama.cpp sin conversión; el offload SSD de PLE introduce dependencia de almacenamiento local rápido.
- Repositorio de gran tamaño (82,3 GB): la descarga y el almacenamiento requieren planificación de espacio en disco.
- Recuento de parámetros no verificado: la información de Hugging Face advierte de que el conteo no está verificado y no debe inferirse el tamaño de pesos o VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Modelo base principal: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Fuente Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Fuente Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Fuente rezraf Cyber v3: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Esqueleto MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- Corrección anti-fuga coreana: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Corrección multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Checkpoint previo del autor: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
