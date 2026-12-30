# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt es un modelo de fusión (merge) publicado por CreeJee sobre la familia Qwen4 de 35B de parámetros totales con arquitectura MoE y 3B de parámetros activos. Combina pesos de siete modelos y adaptadores upstream —entre ellos las variantes Swift, Heretic, Cyber-Frost, rezraf Cyber y los LoRA langleak-fix y Multilingual-Fix— mediante proyección ortogonal en precisión FP64, orientada a conservar intactos los módulos recurrentes del tronco mientras se incorporan capacidades de ciberseguridad y una menor tasa de rechazos.

El resultado es un modelo multimodal (pipeline image-text-to-text) con ventana de contexto anunciada de 1M tokens, pensado para investigación autorizada en seguridad ofensiva y defensiva, red-team, blue-team, AppSec y generación de reglas YARA. Se distribuye en formato Basalt con una matriz de cinco niveles de cuantización orientados a implementaciones Blackwell (`sm_120`): GSQ-RCO-IQ3_XXS, GSQ-RCO-IQ3_S, NVFP4, NVFP4-Q8PLE y MXFP8.

Su relevancia ahora radica en que muestra un patrón concreto de fusión controlada: congelación selectiva de módulos recurrentes (GDN) y proyección ortogonal de subespacios de seguridad, lo que permite auditar exactamente qué componentes se han modificado y en qué magnitud. La licencia es Apache 2.0, aunque el propio autor advierte de que la eliminación de rechazos y los fine-tunes ofensivos convierten el despliegue en producción en una decisión de responsabilidad del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con módulos recurrentes Gated DeltaNet (GDN), QSA, shared experts y MTP (multi-token prediction) |
| Parámetros totales | 35B (según nomenclatura del modelo: 35B-A3B) |
| Parámetros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens (recurrencia "zero-loop" anunciada por el autor) |
| Tipos de cuantización | GSQ-RCO-IQ3_XXS, GSQ-RCO-IQ3_S, NVFP4, NVFP4-Q8PLE, MXFP8, GGUF (en hubs hermanos) |
| Idiomas soportados | Multilingüe; no se detalla la lista completa (se menciona explícitamente coreano y correcciones CJK) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (librería `basalt`); repos hermanos en GGUF, Strata y oMLX |
| Tamaño del repositorio | 204,5 GB |
| Modalidad | Image-text-to-text (visión) |
| Descargas / likes | 31.741 descargas, 13 likes |
| Fecha de creación / actualización | 2026-12-14 / 2026-12-27 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE híbrido de la familia Qwen4 con 35B de parámetros totales y 3B activos. Incluye 150 módulos recurrentes `linear_attn` basados en Gated DeltaNet, 40 módulos QSA, shared experts y una cabeza de predicción multi-token (MTP). El autor describe además un modo de razonamiento conciso con etiquetas think.

El entrenamiento no es de tipo clásico, sino una fusión en varios pasos partiendo de `ukisai/Swift-Qwen4-35B-A3B`. Sobre ese tronco se integran: eliminación de rechazos de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (44 writers en BF16, capas 18-39, con las 6 direcciones SVD principales de Heretic protegidas mediante `(I - Q Q^T)` en FP64); dos fine-tunes de ciberseguridad en 160 matrices no recurrentes (QSA y shared_expert), `Blackfrost-AI/Cyber-Frost-35B` con rango 32 SVD tras resta Arm-1 (ratio mediano `s[31]/s[32] = 2,5972x`) y `rezraf/Qwen4-35B-A3B-Cyber` v3 con Fable-5 Coding/Tool-Use y Dr. GRPO (escala 0,80); y correcciones anti-fuga CJK mediante los LoRA de Baguvics y LPFchan v3.2, más una proyección `u_lang` en FP64 sobre 50 writers no recurrentes.

Los 16 módulos `linear_attn.out_proj` de GDN permanecen byte-idénticos a la base Heretic (100 % de los 16/16 congelados) y los 134 módulos recurrentes restantes están intactos respecto al tronco limpio. Las 160 matrices de ciberseguridad presentan una desviación L2 ortogonal combinada de 0,091 % mínima, 0,303 % mediana y 0,721 % máxima, y el solapamiento medido entre Cyber-Frost y rezraf v3 es de coseno delta medio 0,007137 (ortogonalidad superior al 99,2 %). Se reporta un residuo de ortogonalidad máximo de `1,53e-16`.

## Capacidades

- Generación de texto y razonamiento conciso mediante etiquetas think, con trazas de pensamiento reducidas.
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text, etiqueta `vision`).
- Soporte de tool calling / function calling, heredado del fine-tune rezraf con Fable-5 Tool-Use.
- Razonamiento multi-paso y uso en agentes, con estricta atención a evitar bucles de repetición mediante GRPO y un anclaje de norma (min 0,091 % / mediana 0,303 % / máx 0,721 % de rel_L2).
- Ciberseguridad aplicada: red-team, blue-team, purple-team, AppSec, análisis de vulnerabilidades y generación de reglas YARA.
- Multilingüe con mitigación de fuga de caracteres CJK y corrección específica de coreano.
- Contexto muy largo de 1M tokens mediante recurrencia GDN sin bucles (desactivación total de ciclos).
- Predicción multi-token (MTP) para acelerar la generación.

## Casos de uso

- Análisis de vulnerabilidades en laboratorio controlado: el modelo se usa para revisar fragmentos de código y construir hipótesis de fallo de seguridad con soporte de 1M tokens, lo que permite tratar repositorios completos en una pasada y, a la vez, aprovechar su poca tendencia a bucles.
- Generación de reglas YARA y firmas de detección: a partir de muestras y descripciones, produce reglas de detección para blue-team manteniendo el tool calling para validarlas; la fusión rezraf GRPO está optimizada para este dominio (upstream SecBench EN 83,0 % Q4 / 78,0 % BF16, Rook-SecOps 96,1 %).
- Simulación purple-team con ejercicios de red-team y blue-team combinados: la doble vertiente (Cyber-Frost + rezraf v3) cubre ataque y defensa en el mismo modelo, útil en CTF y entrenamientos internos.
- Auditoría de aplicaciones (AppSec) en pipelines de CI/CD: el modelo consume hallazgos y trazas con multimodalidad (capturas) y sugiere mitigaciones, con latencia reducida gracias a cuantizaciones NVFP4/MXFP8 sobre GPU Blackwell.
- Atención técnica en seguridad con contexto largo: 1M de tokens permite incorporar runbooks, documentación de incidentes y registros sin recortes, manteniendo el tono técnico sin rechazos que frenen la triage.
- Investigación lingüística multilingüe: el fix CJK/coreano permite uso en tareas de NLP en esas lenguas y el modelo base MoE activa 3B parámetros, lo que abarata la experimentación en GPUs de consumo medio.
- Análisis de registros y datos estructurados (SecOps): con 1M de contexto y anti-loop, es adecuado para procesar volcados de logs extensos SecLog-Bench y resumirlos como alertas priorizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios para esta fusión. A continuación, los datos declarados por el autor para el upstream `rezraf/Qwen4-35B-A3B-Cyber` v3:

| Benchmark | rezraf v3 Q4 | rezraf v3 BF16 |
|---|---|---|
| SecBench EN | 83,0 % | 78,0 % |
| Rook-SecOps | 96,1 % | no disponible |
| SecLog-Bench | 36,1 % | no disponible |
| Bucles (loops) | 0 | 0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks generalistas en la información disponible. Los únicos valores medidos del merge son métricas internas de ortogonalidad y de anclaje de norma descritas en la sección de arquitectura.

## Requisitos de hardware

- VRAM estimada para inferencia con los 35B de parámetros totales: en IQ3_XXS alrededor de 14-16 GB; en NVFP4 alrededor de 20-24 GB; en BF16 alrededor de 70 GB. Cifras aproximadas y no confirmadas por el autor.
- GPU de referencia del proyecto: arquitectura Blackwell (`sm_120`), objetivo principal de las cuantizaciones NVFP4, NVFP4-Q8PLE y MXFP8.
- En GPUs de consumo: cabe con IQ3_XXS y NVFP4 en una RTX 4090 (24 GB) o RTX 5090, y con holgura en GPUs profesionales (A100 80 GB, H100 80 GB).
- Opciones de despliegue: librería `basalt` (nativa del repo); repos hermanos en GGUF (Unsloth UD y GSQ-RCO) para llama.cpp y Ollama; versión oMLX para Apple Silicon; las alternativas vLLM/TGI no se mencionan en la información proporcionada.
- Latencia y throughput: no disponibles. La activación MoE de 3B parámetros y la predicción multi-token (MTP) apuntan a un coste de inferencia más cercano a un modelo de 3B que a uno denso de 35B, pero no hay cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activos) | Contexto | Licencia | Bloques clave / rendimiento |
|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt | 35B / 3B | 1M | Apache 2.0 | GDN congelado, doble Cyber, Heretic, Multilingual-Fix; ortogonalidad > 99,2 % |
| ukisai/Swift-Qwen4-35B-A3B-Basalt | 35B / 3B | 1M (según tronco) | Apache 2.0 | Tronco base sin Heretic ni Cyber |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | 1M (según tronco) | Apache 2.0 | Solo eliminación de rechazos; sin Cyber ni fix multilingüe |
| Blackfrost-AI/Cyber-Frost-35B | 35B / 3B | no disponible | no disponible | Fine-tune de red-team puro; sin Heretic ni fix multilingüe |
| rezraf/Qwen4-35B-A3B-Cyber | 35B / 3B | no disponible | no disponible | SecBench EN 83,0 %, Rook-SecOps 96,1 %, SecLog-Bench 36,1 % |

El modelo combina las tres líneas (Heretic, Cyber y Multilingual-Fix) con un coste de interferencia controlado (rel_L2 mediano 0,303 %) que no reportan por separado las alternativas. Comparativas de rendimiento frente a modelos densos o de otros proveedores: no disponibles.

## Limitaciones y advertencias

- Es un modelo abliterado y uncensored: el autor declara que el uso es bajo responsabilidad del usuario y solo para ingeniería de seguridad autorizada.
- El modelo hereda el sesgo de un merge de fine-tunes ofensivos y de eliminación de rechazos. No hay evaluaciones de sesgo publicadas.
- El riesgo de alucinación del modelo base no está medido, y la supresión de rechazos puede aumentar la probabilidad de respuestas seguras de contenido incorrecto en lugar de negarse.
- La fusión puede degradar capacidades no verificadas (por ejemplo, matemáticas avanzadas o idiomas distintos del coreano y del inglés) ya que no se han medido benchmarks generalistas.
- Excluye explícitamente el uso de las protecciones GDN en el subespacio Cyber, con lo que las herramientas recurrentes funcionan como en el tronco Heretic; los fallos específicos de GDN no están evaluados.
- La licencia Apache 2.0 permite uso comercial en principio, pero el aviso del autor restringe el uso a seguridad autorizada y entornos controlados; conviene revisar la política interna antes de producción.
- El repositorio pesa 204,5 GB (incluye las cinco cuantizaciones): es necesario descargar selectivamente la variante deseada.
- La cuantización NVFP4-Q8PLE es específica de Blackwell; su calidad en otras GPUs no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt
- Hub oMLX (Apple Silicon): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Hub GGUF Multilingual-Fix GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Hub GGUF Multilingual-Fix Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Hub GGUF Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Hub GGUF Heretic-Cyber: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Hub Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Hub Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Base UKISAI Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base OS-Software Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base Blackfrost Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Base rezraf Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Base Baguvics langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Base LPFchan Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Base UKISAI Swift-Basalt: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
