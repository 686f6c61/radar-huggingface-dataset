# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt es un modelo derivado por merge (no un entrenamiento desde cero) publicado por CreeJee sobre la familia Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Combina mediante proyeccion ortogonal en FP64 varios linajes: el tronco conciso de razonamiento de Swift-Qwen4-35B-A3B, la reduccion de rechazos de la variante Heretic, dos fine-tunes de ciberseguridad (Cyber-Frost-35B para red-team/reversing y rezraf/Qwen4-35B-A3B-Cyber v3 para blue-team/AppSec/YARA) y dos LoRA de correccion multilingue (langleak-fix y Multilingual-Fix v3.2) para evitar fugas de caracteres CJK.

El resultado es un modelo sin censura (abliterated) orientado a investigacion autorizada de seguridad, con capacidad de vision (pipeline image-text-to-text), modo de razonamiento con etiquetas think y soporte de tool calling heredado de la familia Qwen4. La innovacion tecnica principal es el "Frozen-GDN": los 16 modulos `linear_attn.out_proj` y el resto de la recurrencia Gated DeltaNet quedan congelados byte a byte respecto al linaje Heretic, de modo que las ediciones de ciberseguridad solo tocan 160 matrices no recurrentes (QSA y shared_expert). Se distribuye en cinco niveles de cuantizacion Basalt para GPU Blackwell (`sm_120`), con pesos NVFP4, MXFP8 y GSQ-RCO IQ3.

Es relevante ahora porque demuestra un patron reproducible de merge multi-linaje con proteccion de subespacios (residuo maximo de proyeccion 1,63e-16) para combinar especializaciones incompatibles sin degradar la recurrencia de contexto largo ni reintroducir rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet (recurrencia lineal) y QSA; 150 modulos `linear_attn` y 40 QSA |
| Parametros totales | 35B (familia Qwen4-35B-A3B) |
| Parametros activos | A3B, aproximadamente 3B activos por token |
| Longitud de contexto | 1M tokens (recurrencia "zero-loop" segun la model card) |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (3,25 bpw), GSQ-RCO IQ3_S (3,50 bpw), NVFP4, NVFP4-Q8PLE, MXFP8; PLE en IQ4_NL (10,73 GiB); lm_head en 8-bit/S8_K |
| Idiomas soportados | No disponible de forma explicita; incluye correccion multilingue y anti-fuga CJK/coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (5 packs, 18-20 secciones), con DFlash2, 1207 MTP y vision integrados |
| Tamano del repositorio | 409,0 GB |
| Pipeline | image-text-to-text |
| Libreria | basalt |

## Arquitectura y entrenamiento

El modelo no se entrena: es un merge de siete modelos base mediante fusion ortogonal de subespacios. El tronco Swift-Qwen4-35B-A3B aporta 150 modulos recurrentes `linear_attn` (134 intactos y 16 `out_proj` de Heretic+Baguvics) mas 40 QSA, con recurrencia Gated DeltaNet congelada al 100% frente a las ediciones de ciberseguridad. Sobre esa base se fusionan: 44 escritores 2D BF16 de Heretic (capas L18..39, 28 no recurrentes y 16 `linear_attn.out_proj`) con las 6 direcciones SVD principales protegidas mediante `(I - Q Q^T)` en FP64; 160 matrices no recurrentes (QSA + shared_expert) de Cyber-Frost-35B con SVD de rango 32 tras resta Arm-1 (ratio mediano Arm-1 de 0,28852, mediana s[31]/s[32] de 2,5972x) y escalas 0,35 para QSA y 0,25 para shared_expert; y las mismas 160 matrices de rezraf v3 (r=32, alpha=32, Fable-5 Coding/Tool-Use + Dr. GRPO) con escala 0,80 como ancla anti-bucle.

La correccion multilingue aplica 190 matrices de atencion con escala 1,0, `lm_head` en 8-bit/S8_K con escala 0,80 y una proyeccion `u_lang` en FP64 sobre 50 escritores no recurrentes. Las metricas de control publicadas son: `rel_L2` combinado minimo 0,091%, mediana 0,303% y maximo 0,721% sobre los 160 modulos Dual-Cyber; coseno delta medio entre Cyber-Frost y rezraf v3 de 0,007137 (mas del 99,2% de subespacios ortogonales); y residuo maximo de proyeccion de 1,63e-16 en los 50 escritores no recurrentes. La model card cita datos de los linajes fuente: SecBench EN 83,0% en Q4 y 78,0% en BF16, Rook-SecOps 96,1%, SecLog-Bench 36,1% y 0 bucles en rezraf v3.

## Capacidades

- Generacion de texto y razonamiento conciso en modo think (trazas cortas heredadas del tronco Swift).
- Contexto largo de hasta 1M tokens con recurrencia Gated DeltaNet sin bucles.
- Capacidad de vision: entrada de imagen y texto (pipeline image-text-to-text).
- Tool calling y function calling heredados de Qwen4 y reforzados por el linaje Fable-5 Coding/Tool-Use de rezraf v3.
- Razonamiento multi-paso y uso en agentes, con ancla GRPO anti-bucle.
- Ciberseguridad ofensiva y defensiva: red-team, blue-team, purple-team, AppSec, generacion de reglas YARA, analisis de logs de seguridad.
- Multilingue con correccion anti-fuga de caracteres CJK y coreano.
- Modelo sin censura (abliterated) con reduccion direccional de rechazos.
- Decodificacion especulativa DFlash2 y 1207 cabezas MTP integradas en los packs Basalt.

## Casos de uso

- Gestion de reglas de deteccion: generar y revisar reglas YARA y firmas de IDS a partir de muestras o descripciones de comportamiento, aprovechando el linaje blue-team/AppSec con GRPO anti-bucle para evitar salidas repetitivas.
- Analisis de logs de seguridad a gran escala: procesar trazas de SecOps de cientos de miles de tokens en una sola pasada gracias al contexto de 1M tokens y a la recurrencia GDN congelada.
- Laboratorios de red-team y CTF: asistencia en reversing, analisis de binarios y redaccion de exploits en entornos controlados, donde la reduccion de rechazos evita bloqueos en consultas tecnicas legitimas.
- Triaje de vulnerabilidades en pipelines de CI/CD: el modelo puede actuar como revisor de codigo con tool calling para consultar repositorios y emitir informes de AppSec estructurados.
- Atencion a desarrolladores en coreano y CJK: la correccion Multilingual-Fix y langleak-fix evita la fuga de caracteres en respuestas tecnicas multilingues, un fallo frecuente en merges de modelos asiaticos.
- Asistente multimodal de documentacion tecnica: al aceptar imagen y texto, puede extraer diagramas de arquitectura o capturas de paneles de seguridad y convertirlos en texto operativo.
- Evaluacion comparativa de politicas de seguridad: usar la variante sin censura como referencia en estudios sobre comportamiento de rechazo frente a modelos alineados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios del merge en la informacion disponible. La model card solo reporta metricas de los linajes fuente y de control del merge:

| Metrica | Valor | Ambito |
|---|---|---|
| SecBench EN (Q4) | 83,0% | rezraf v3, linaje fuente |
| SecBench EN (BF16) | 78,0% | rezraf v3, linaje fuente |
| Rook-SecOps | 96,1% | rezraf v3, linaje fuente |
| SecLog-Bench | 36,1% | rezraf v3, linaje fuente |
| Bucles detectados | 0 | rezraf v3, linaje fuente |
| `rel_L2` combinado (min / mediana / max) | 0,091% / 0,303% / 0,721% | 160 modulos Dual-Cyber del merge |
| Coseno delta medio Cyber-Frost vs rezraf v3 | 0,007137 | Subespacios fusionados |
| Residuo maximo de proyeccion | 1,63e-16 | 50 escritores no recurrentes |

## Requisitos de hardware

- GSQ-RCO IQ3_XXS (29,10 GiB): 12-16 GB de VRAM con PLE en IQ4_NL (10,73 GiB); cabe en RTX 4090, RTX 5090 y GPUs Blackwell de gama consumer.
- GSQ-RCO IQ3_S (30,03 GiB): 16-24 GB de VRAM; RTX 4090 24 GB o RTX 5090.
- NVFP4 (32,06 GiB): requiere GPU Blackwell (`sm_120`) para aceleracion nativa NVFP4; en A100/H100 habria que usar los niveles GSQ-RCO o MXFP8.
- NVFP4-Q8PLE y MXFP8: orientados a Blackwell; VRAM estimada por encima de 32 GB, aptos para B200 o configuraciones multi-GPU.
- Despliegue: la libreria nativa es Basalt; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt | 35B MoE (3B activos) | 1M | Ciberseguridad + sin censura + vision | Apache 2.0 | Hugging Face, 5 packs Basalt |
| ukisai/Swift-Qwen4-35B-A3B | 35B MoE (3B activos) | 1M | Razonamiento conciso, tronco base | No disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B MoE (3B activos) | 1M | Reduccion de rechazos | No disponible | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber | 35B MoE (3B activos) | No disponible | Blue-team/AppSec con GRPO | No disponible | Hugging Face |

El modelo de CreeJee es el unico de la comparativa que agrega simultaneamente los cuatro linajes (Heretic, Cyber-Frost, rezraf y correccion multilingue) con recurrencia GDN congelada y cuantizacion nativa para Blackwell; los demas son fuentes parciales del merge.

## Limitaciones y advertencias

- Modelo sin censura (abliterated): puede generar contenido ofensivo o peligroso; la licencia Apache 2.0 no exime de responsabilidad legal por el uso de las salidas.
- Orientado a investigacion de seguridad autorizada; el uso en sistemas reales sin permiso puede vulnerar leyes de acceso no autorizado.
- Riesgo de alucinacion en reglas YARA, exploits y analisis de vulnerabilidades: las salidas deben validarse manualmente antes de produccion.
- El merge ortogonal preserva la recurrencia pero no garantiza que las capacidades de ciberseguridad se mantengan intactas al 100% tras la fusion; no hay benchmarks del modelo final.
- La cuantizacion IQ3_XXS a 3,25 bpw puede degradar tareas de razonamiento y codigo frente a BF16.
- Los packs NVFP4 y MXFP8 dependen de hardware Blackwell; en GPUs anteriores hay que recurrir a los niveles GSQ-RCO.
- La correccion multilingue esta documentada para CJK y coreano; el soporte de otros idiomas no se detalla.
- El repositorio ocupa 409 GB por incluir los cinco niveles; descargar solo el pack necesario.
- La model card advierte explicitamente de que el modelo se distribuye "AS IS" y el usuario asume toda la responsabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt
- ukisai/Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Blackfrost-AI/Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- rezraf/Qwen4-35B-A3B-Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- ukisai/Swift-Qwen4-35B-A3B-Basalt: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
