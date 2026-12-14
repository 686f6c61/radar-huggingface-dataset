# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt es un modelo derivado de la familia Qwen4, publicado por el usuario CreeJee en Hugging Face. Se trata de un fine-tune de tipo merge ortogonal que combina varias ramas: el tronco de razonamiento conciso ukisai/Swift-Qwen4-35B-A3B, una variante "abliterated" (sin rechazo direccional) de OS-Software, y dos fine-tunes orientados a ciberseguridad (Blackfrost-AI/Cyber-Frost-35B y rezraf/Qwen4-35B-A3B-Cyber), además de correcciones multilingües anti-fuga de caracteres CJK. El modelo es de arquitectura MoE con 35B parámetros totales y aproximadamente 3B activos por token, e incorpora módulos de atención recurrente (linear_attn) que el autor denomina "Frozen-GDN".

La relevancia de esta ficha radica en que el modelo se distribuye en formato `.basalt` v2, un contenedor propietario de la librería "basalt" orientado a GPUs Blackwell (sm_120), con cuantizaciones NVFP4 y GSQ-RCO/IQ3_XXS. El modelo tiene capacidades de visión (pipeline image-text-to-text) y está pensado para tareas de seguridad ofensiva y defensiva, análisis de vulnerabilidades, reglas YARA y laboratorios de CTF, con la salvedad de que ha sido deliberadamente "abliterated" para reducir los rechazos. La licencia declarada es Apache 2.0, aunque el uso responsable recae enteramente en el usuario.

No se dispone de información sobre el número de descargas (0) ni sobre idiomas declarados en la ficha de Hugging Face, y el repositorio ocupa 65,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido con atención recurrente (linear_attn / Frozen-GDN) y módulos QSA; visión multimodal (mmproj BF16) |
| Parametros totales | 35B (familia Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B (MoE, A3B) |
| Longitud de contexto | 1M tokens (recurrencia "zero-loop" de 1M según la model card) |
| Tipos de cuantizacion | NVFP4 (GPTQ calibrado), GSQ-RCO Q2_0 / IQ3_XXS, dense_i8, Q8_0, IQ4_NL (PLE), BF16 (visión y dense) |
| Idiomas soportados | No disponible (la model card menciona corrección multilingüe y anti-fuga CJK/coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` v2 (librería basalt), con secciones dense_i8, head_i8, gguf Q8_0, compat_bf16, IQ4_NL PLE, MTP drafters |

## Arquitectura y entrenamiento

El modelo parte de un transformer MoE de la familia Qwen4 (35B totales, ~3B activos) que incorpora 150 módulos de atención lineal recurrente (`linear_attn`) y 40 módulos QSA. Sobre ese tronco, el autor aplica un merge ortogonal por SVD de rango 32 sobre 160 matrices no recurrentes (QSA y shared_expert), combinando las ramas Cyber-Frost (red-team/reversing) con peso 0.35 en QSA y 0.25 en shared_expert, y la rama rezraf Cyber v2 (blue-team/AppSec/YARA con GRPO anti-bucle) con escala 0.80. Los 150 módulos `linear_attn` se congelan al 100% para preservar la recurrencia de contexto largo y las trazas de razonamiento concisas.

La componente "Heretic" aplica reducción direccional de rechazo mediante SVD en FP64 sobre 44 escritores 2D BF16 (capas L18..39), protegiendo las top-6 direcciones con proyección `(I - Q Q^T)`. La corrección multilingüe combina el LoRA langleak-fix de Baguvics, el Multilingual-Fix v3.2 de LPFchan y una proyección `u_lang` en FP64 sobre 50 escritores no recurrentes para evitar fugas de caracteres CJK. El modelo incluye además drafters MTP (1207) y DFlash2 para decodificación especulativa, y un proyector de visión BF16 (mmproj). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento conciso con trazas de pensamiento (etiquetas think) heredadas de UkisAI Swift.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, proyector BF16).
- Razonamiento multi-paso y soporte de agentes (drafters MTP y DFlash2 para decodificación especulativa).
- Conocimiento especializado en ciberseguridad: red-team, blue-team, purple-team, AppSec, reglas YARA y reversing.
- Comportamiento "uncensored"/abliterated: reducción deliberada de rechazos direccionales.
- Soporte multilingüe con corrección anti-fuga de caracteres CJK y coreano.
- Contexto largo de hasta 1M tokens gracias a la recurrencia linear_attn congelada.
- No se documenta explícitamente soporte de tool calling o function calling en la información disponible.

## Casos de uso

- Análisis de vulnerabilidades en laboratorio: el modelo puede asistir en la revisión de código y binarios para identificar debilidades, apoyándose en su fine-tune de reversing y bug-hunting.
- Generación de reglas de detección YARA y firmas blue-team: adecuado por su entrenamiento específico en AppSec y detección defensiva.
- Ejercicios de red-team y CTF controlados: su naturaleza abliterated y su orientación ofensiva lo hacen útil en entornos autorizados de simulación de adversarios.
- Análisis de documentos técnicos extensos: gracias a su ventana de 1M tokens puede procesar manuales, informes o repositorios completos en una sola pasada.
- Asistencia multimodal en seguridad: al aceptar imagen y texto, puede interpretar capturas de paneles, diagramas de red o interfaces para tareas de auditoría.
- Investigación multilingüe: la corrección anti-fuga CJK permite trabajar con documentación en coreano, chino y japonés sin contaminación de caracteres.
- Prototipado de agentes de razonamiento: los drafters MTP y DFlash2 habilitan pipelines de razonamiento multi-paso con decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack NVFP4 ocupa 32,06 GiB y el pack GSQ-RCO/IQ3_XXS ocupa 29,10 GiB, por lo que se requiere al menos ~32-40 GB de VRAM para inferencia según el pack y el overhead.
- GPU recomendadas: GPUs Blackwell (sm_120) por el formato `.basalt` y las cuantizaciones NVFP4; el autor menciona explícitamente sm_120.
- En consumer GPU: no se confirma compatibilidad con GPUs de consumo; el tamaño y el formato propietario apuntan a GPUs profesionales Blackwell (por ejemplo, series RTX PRO o datacenter Blackwell). No disponible confirmación para RTX 4090.
- Opciones de despliegue: librería `basalt` (formato nativo `.basalt` v2); el autor menciona scripts de construcción (`build_basalt_nvfp4_q8ple.py`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt (este) | 35B totales / ~3B activos | 1M | Ciberseguridad + abliterated + multilingüe + visión | Apache 2.0 | Hugging Face (formato .basalt) |
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt | 35B / ~3B | 1M | Abliterated + multilingüe, sin Cyber | Apache 2.0 | Hugging Face |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt | 35B / ~3B | 1M | Estándar + multilingüe, sin Heretic ni Cyber | Apache 2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | 35B / ~3B | 1M | Tronco base de razonamiento conciso | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo deliberadamente "abliterated"/uncensored: reduce los rechazos de seguridad, lo que aumenta el riesgo de generar contenido dañino si no se supervisa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- Orientación explícita a ciberseguridad ofensiva: su uso debe restringirse a entornos autorizados; el autor declara responsabilidad del usuario.
- El formato `.basalt` es propietario y ligado a la librería `basalt` y a GPUs Blackwell (sm_120), lo que limita la portabilidad frente a GGUF/safetensors estándar.
- Idiomas soportados no declarados formalmente en la ficha de Hugging Face; la corrección multilingüe se centra en CJK/coreano.
- Licencia Apache 2.0 declarada, pero la combinación de múltiples modelos base puede arrastrar condiciones adicionales de sus respectivas licencias; conviene verificar cada upstream.
- Repositorio de 65,7 GB y 0 descargas: ecosistema muy reciente y poco validado por la comunidad.
- No se documenta soporte de tool calling ni integración con frameworks de despliegue estándar.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt
- Variante Heretic sin Cyber: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt
- Variante estándar multilingüe: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Heretic upstream: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cyber-Frost upstream: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Cyber upstream rezraf: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix v3.2: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Script de construcción NVFP4+Q8 PLE: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt/blob/main/scripts/build_basalt_nvfp4_q8ple.py
