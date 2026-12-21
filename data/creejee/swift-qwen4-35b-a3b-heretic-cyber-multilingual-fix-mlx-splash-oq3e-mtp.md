# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp es un checkpoint mergeado y cuantizado a 3 bits en formato MLX, publicado por el usuario CreeJee, que combina sobre la base de Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos) varias lineas de ajuste fino: una variante "Heretic" con reduccion de rechazos, dos lineas de ciberseguridad (ofensiva y defensiva) y dos LoRA de correccion multilingue y de fuga de caracteres CJK. El resultado se distribuye como un paquete de 7 shards de safetensors cuantizados en 3 bits para ejecucion nativa en Apple Silicon mediante la libreria MLX y el stack oMLX/Splash.

El modelo esta orientado a tareas de seguridad autorizada (red team, blue team, AppSec, reglas YARA), razonamiento conciso y conversacion multimodal imagen-texto, con soporte de decodificacion especulativa mediante un modelo draft DFlash2 y de offload de embeddings PLE a SSD para equipos Mac de 16 a 24 GB de memoria unificada. Su relevancia actual radica en que muestra una tecnica de merge ortogonal en FP64 que protege los modulos recurrentes linear_attn (Gated DeltaNet) de las ediciones de ciberseguridad, manteniendo intacta la recurrencia de contexto largo mientras se incorporan los ajustes de dominio.

La informacion publicada no incluye datos de evaluacion propios del merge, ni una lista cerrada de idiomas soportados, ni el detalle completo del dataset de entrenamiento de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con modulos recurrentes linear_attn (Gated DeltaNet, 150 modulos) y QSA (40 modulos); etiqueta qwen4_moe |
| Parametros totales | 35B (3.000 millones activos, segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | 1M tokens (mencionado en la model card como recurrencia "1M-context"); no se detalla la ventana efectiva tras cuantizacion |
| Tipos de cuantizacion | 3 bits (esquema oQ3e-mtp, expertos en 3 bits); kv-format int8 en el ejemplo de despliegue |
| Idiomas soportados | No disponible (la model card menciona correccion multilingue y anti-fuga CJK/coreano, pero no publica lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 31.283.548.794 bytes de payload tensorial, 3.260 claves |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE hibrida: 150 modulos recurrentes linear_attn (Gated DeltaNet) y 40 modulos QSA, con 35.000 millones de parametros totales y 3.000 millones activos. El merge se construye en una pasada unica en FP32 sobre la base ukisai/Swift-Qwen4-35B-A3B, a la que se anaden los LoRA de Baguvics (langleak-fix) y LPFchan (Multilingual-Fix v3.2). Sobre esa base se fusionan cuatro lineas: OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (44 writers 2D en BF16, capas L18-L39, con 28 no recurrentes y 16 linear_attn.out_proj), Blackfrost-AI/Cyber-Frost-35B (160 matrices no recurrentes QSA y shared_expert, con pesos 0,35 y 0,25 respectivamente), rezraf/Qwen4-35B-A3B-Cyber v3 (160 matrices no recurrentes con escala 0,80) y los LoRA multilingues (190 matrices de atencion con peso 1,0 y lm_head en 8 bits/S8_K con peso 0,80).

La innovacion tecnica principal es la proyeccion ortogonal en FP64 de los subespacios: los modulos linear_attn se congelan al 100% frente a las ediciones de ciberseguridad (16 de 16 out_proj byte-identicos), las 6 direcciones SVD principales de Heretic se protegen con (I - Q Q^T) y la proyeccion u_lang se aplica sobre 50 writers no recurrentes. La model card reporta una norma residual relativa combinada de 0,091% minima, 0,303% mediana y 0,721% maxima, un coseno delta medio de 0,007137 entre Cyber-Frost y rezraf v3 (mas del 99,2% de subespacios ortogonales) y un residuo maximo de proyeccion de 1,63e-16. No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en los modelos base; si se menciona Dr. GRPO y Fable-5 Coding/Tool-Use en la linea rezraf v3.

## Capacidades

- Generacion de texto y razonamiento conciso, con trazas de pensamiento delimitadas por etiquetas think.
- Capacidades multimodales imagen-texto (pipeline image-text-to-text).
- Ciberseguridad ofensiva y defensiva: red team, blue team, purple team, AppSec, analisis de vulnerabilidades y generacion de reglas YARA.
- Tool calling y uso de herramientas (la linea rezraf v3 incorpora Fable-5 Coding/Tool-Use).
- Razonamiento multi-paso y modo agente, con decodificacion especulativa mediante el draft RadixArk/Qwen4-35B-A3B-Dflash2.
- Recurrencia de contexto largo (hasta 1M tokens) gracias a los modulos Gated DeltaNet congelados.
- Correccion multilingue y anti-fuga de caracteres CJK/coreano mediante los LoRA langleak-fix y Multilingual-Fix.
- Modo sin censura (abliterated) orientado a investigacion de seguridad autorizada.
- Modo thinking y non-thinking configurables con parametros de muestreo distintos.

## Casos de uso

- Analisis de vulnerabilidades en laboratorio: el modelo puede revisar fragmentos de codigo y describir posibles fallos de seguridad, apoyandose en los ajustes de AppSec y red team y en el contexto largo para manejar repositorios completos.
- Generacion de reglas de deteccion YARA: la linea blue team permite redactar reglas a partir de indicadores y muestras descritas en texto, reduciendo el trabajo manual en pipelines de deteccion.
- Simulacion de ejercicios purple team: el modelo mantiene conversaciones multi-turno con contexto extendido, lo que permite encadenar escenarios de ataque y defensa sin perder el hilo.
- Asistente de desarrollo con tool calling: integrado en un pipeline de CI/CD, puede invocar herramientas para consultar documentacion, ejecutar analisis estatico y proponer parches.
- Procesamiento de documentacion tecnica multilingue: los LoRA de correccion multilingue y anti-fuga CJK permiten trabajar con textos en coreano, japones y chino sin mezclar caracteres entre idiomas.
- Analisis de imagenes tecnicas: al ser un modelo imagen-texto, puede describir capturas de paneles, diagramas de red o interfaces de herramientas de seguridad.
- Investigacion local en Mac: con 17,1 GiB residentes y offload PLE a SSD, es viable en equipos Apple Silicon de 16 a 24 GB para experimentacion controlada sin enviar datos a la nube.
- Generacion de codigo en entornos aislados: el soporte de tool use y el modo agente permiten tareas de refactorizacion o escritura de scripts en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios del merge en la informacion disponible. La model card cita cifras de la linea upstream rezraf v3: SecBench EN 83,0% en Q4 y 78,0% en BF16, Rook-SecOps 96,1%, SecLog-Bench 36,1% y 0 bucles de repeticion. No se especifica si esas cifras se trasladan al checkpoint cuantizado a 3 bits.

| Benchmark | Valor reportado (upstream rezraf v3) | Notas |
|---|---|---|
| SecBench EN | 83,0% (Q4) / 78,0% (BF16) | Dato de la linea base, no del merge |
| Rook-SecOps | 96,1% | Dato de la linea base |
| SecLog-Bench | 36,1% | Dato de la linea base |
| Bucles de repeticion | 0 | Dato de la linea base |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 17,1 GiB residentes con qwen4_ple_ssd_offload activado; el repositorio ocupa 41,8 GB en disco y el payload tensorial son 31,28 GB en 7 shards.
- GPU recomendadas: Apple Silicon con MLX (oMLX/Splash); la model card lo recomienda para Mac de 16 a 24 GB de memoria unificada.
- Cabe en GPU consumer: si, en equipos Apple Silicon de 16 GB o mas con offload PLE a SSD. No se documenta soporte para GPU NVIDIA en esta version.
- Opciones de despliegue: MLX mediante oMLX/Splash (comando splash serve con --kv-format int8); decodificacion especulativa con RadixArk/Qwen4-35B-A3B-Dflash2; es necesario activar trust_remote_code.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de muestreo sugeridos: thinking/agent mode con temperature 0,75, top_p 0,90, top_k 20, repetition_penalty 1,05 y presence_penalty 0,7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp | 35B totales / 3B activos | 1M tokens (segun model card) | Merge ciberseguridad + multilingue, 3 bits MLX | Apache 2.0 | Hugging Face, 440 descargas |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | 1M tokens (heredado) | Base de razonamiento conciso | No disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales / 3B activos | No disponible | Reduccion de rechazos (abliterated) | No disponible | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber | 35B totales / 3B activos | No disponible | Ciberseguridad blue team/AppSec con GRPO | No disponible | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | 35B totales / 3B activos | No disponible | Ciberseguridad red team/reversing | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo sin censura y abliterated: puede generar contenido sensible o peligroso; la propia model card lo restringe a investigacion de seguridad autorizada y asume que el usuario es responsable de las salidas.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas del merge que midan la tasa de alucinacion tras la fusion de multiples LoRA.
- Cuantizacion agresiva a 3 bits: puede degradar la precision en tareas de razonamiento y codigo respecto a los modelos base en BF16; las cifras de benchmark citadas corresponden a la linea upstream, no al checkpoint cuantizado.
- Contexto de 1M tokens anunciado, pero no se documenta la ventana efectiva ni el impacto del offload PLE a SSD en la calidad de recuperacion a larga distancia.
- Lista de idiomas no publicada: aunque se menciona correccion multilingue y anti-fuga CJK, no hay garantia documentada de rendimiento por idioma.
- Dependencia de MLX y Apple Silicon: no se ofrece version GGUF ni soporte documentado para CUDA, lo que limita el despliegue en infraestructura NVIDIA.
- Requiere trust_remote_code y un modelo draft especifico (DFlash2) para la decodificacion especulativa, lo que anade dependencias al stack de despliegue.
- Licencia Apache 2.0 en el repositorio, pero los modelos base tienen licencias no disponibles en la informacion proporcionada; conviene verificar las condiciones de cada upstream antes de uso comercial.
- El recuento de parametros (35B/3B) procede del nombre del modelo y no ha sido verificado; el tamano del repo (41,8 GB) no debe usarse para inferir VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Base ukisai/Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base Blackfrost-AI/Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Base rezraf/Qwen4-35B-A3B-Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Base mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp
- LoRA Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo draft DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Verificacion estatica: ./verification/mlx_heretic_cyber_oq3e_static_verify.json (ruta relativa dentro del repositorio)
