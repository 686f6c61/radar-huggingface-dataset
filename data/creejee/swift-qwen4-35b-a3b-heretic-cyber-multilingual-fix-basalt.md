# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt es un merge de tipo MoE (35B de parametros totales, 3B activos) publicado por el usuario CreeJee sobre la familia Qwen4-35B-A3B. Combina en un unico checkpoint varias derivaciones: la base UkisAI Swift (razonamiento conciso y recurrencia Gated DeltaNet), la variante Heretic sin rechazos (OS-Software), dos fine-tunes de ciberseguridad ofensiva y defensiva (Blackfrost-AI Cyber-Frost-35B y rezraf Qwen4-35B-A3B-Cyber v2) y las correcciones multilingues de Baguvics y LPFchan. El resultado es un modelo multimodal image-text-to-text orientado a tareas de seguridad autorizada, red-team, blue-team y analisis de aplicaciones.

La relevancia tecnica del checkpoint esta en su procedimiento de merge ortogonal: congela los 16 modulos `ssm_out` de Gated DeltaNet y los 150 modulos `linear_attn` recurrentes, y aplica pesos ortogonales de las dos fuentes de ciberseguridad solo a 160 modulos no recurrentes (QSA y shared_expert). Ademas se distribuye en cinco cuantizaciones Basalt para GPU Blackwell (`sm_120`), con soporte de vision, MTP y DFlash2, y una ventana de contexto de 1M tokens segun la model card.

Su utilidad practica es servir como modelo local de analisis de seguridad que no bloquea peticiones tecnicas legitimas, con capacidad multilingue reforzada (incluido coreano) y despliegue en GPUs de consumo mediante cuantizaciones de 3,25 a 8 bits por peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet (linear attention recurrente) + QSA + shared experts; multimodal image-text-to-text; soporte MTP y DFlash2 |
| Parametros totales | 35B (familia Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE, segun nomenclatura A3B) |
| Longitud de contexto | 1M tokens (recurrencia "zero-loop" de Gated DeltaNet, segun la model card) |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (3,25 bpw), GSQ-RCO IQ3_S (3,50 bpw), NVFP4 calibrado GPTQ, NVFP4-Q8PLE, MXFP8 (8-bit nativo Blackwell); PLE en IQ4_NL o Q8_0 |
| Idiomas soportados | No disponible de forma explicita; la model card menciona correcciones CJK/coreano y "Multilingual-Fix" |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (5 packs), con secciones y PLE separados; etiquetas adicionales nvfp4, mxfp8, iq3_xxs, iq3_s |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE de 35B parametros totales y 3B activos con atencion lineal recurrente Gated DeltaNet (150 modulos `linear_attn`) combinada con modulos QSA y shared experts. Sobre esa base se aplican varias modificaciones mediante merge, no mediante entrenamiento adicional desde cero: la capa Heretic de OS-Software reduce rechazos en 44 escritores 2D BF16 (L18..39, incluidos 16 `linear_attn.out_proj`), con las seis direcciones SVD principales protegidas mediante proyeccion FP64 `(I - Q Q^T)`; los fine-tunes de ciberseguridad de Blackfrost-AI (rank 32 SVD, escala 0,35 en QSA y 0,25 en shared_expert) y rezraf v2 (escala 0,80, ancla GRPO anti-loop) se aplican solo a 160 matrices no recurrentes; y las correcciones multilingues de Baguvics y LPFchan v3.2 actuan sobre 190 modulos de atencion, el `lm_head` (8-bit/S8_K) y una proyeccion `u_lang` en FP64 sobre 50 escritores no recurrentes.

La model card reporta metricas del merge: envolvente de norma `rel_L2` combinada de 0,091% (min), 0,303% (mediana) y 0,721% (max) en los 160 modulos Dual-Cyber; coseno delta medio de 0,007137 entre Cyber-Frost y rezraf v2 (subespacios ortogonales en mas del 99,2%); y proyeccion residual maxima de 1,63e-16 a lo largo de `u_lang` y los ejes Heretic. No se especifican tokens de entrenamiento ni composicion del dataset original, al tratarse de un merge de checkpoints ya entrenados.

## Capacidades

- Generacion de texto y razonamiento conciso con trazas de pensamiento (etiquetas think) de baja verbosidad.
- Codigo, matematicas y tareas tecnicas de ingenieria, con enfasis en analisis de seguridad (red-team, blue-team, purple-team, AppSec, YARA).
- Capacidad multimodal image-text-to-text (pipeline declarado) con soporte de vision.
- Contexto largo de hasta 1M tokens mediante recurrencia Gated DeltaNet "zero-loop".
- Multilingue con correcciones especificas para CJK y coreano (prevencion de fuga de caracteres).
- Soporte de MTP (multi-token prediction) y DFlash2 en los packs Basalt.
- Modo sin censura ("abliterated"/"heretic") que reduce rechazos direccionales en peticiones tecnicas.
- Tool calling y function calling: no se documenta de forma explicita en la informacion disponible; debe verificarse en la practica.

## Casos de uso

- Analisis de vulnerabilidades en laboratorio: el modelo puede revisar codigo fuente y binarios para identificar patrones de explotacion en entornos CTF o pentesting autorizado, gracias a la combinacion de los fine-tunes Cyber-Frost y rezraf y a la reduccion de rechazos Heretic.
- Generacion de reglas de deteccion (YARA, Sigma, Snort): la etiqueta YARA y el componente blue-team de rezraf lo orientan a producir firmas de deteccion a partir de indicadores o muestras descritas en texto.
- Asistente de AppSec en pipelines CI/CD: con contexto largo de 1M tokens puede recibir diffs extensos, informes de SAST y logs completos en una sola pasada para priorizar hallazgos.
- Analisis de trazas y logs de incidentes: la ventana de 1M tokens permite cargar sesiones de red o registros de aplicacion completos y correlacionar eventos multi-paso.
- Redaccion de informes tecnicos multilingues: las correcciones CJK/coreano y el fix multilingue facilitan documentar hallazgos en coreano, chino o japones sin fugas de caracteres.
- Experimentacion local en GPU de consumo: las cuantizaciones IQ3_XXS (29,10 GiB) e IQ3_S (30,03 GiB) con PLE en IQ4_NL permiten ejecutar el modelo en 12-24 GB de VRAM.
- Evaluacion de robustez de modelos: util como sujeto de pruebas para estudiar comportamiento sin rechazos y riesgo de doble uso en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas internas del merge (normas `rel_L2`, cosenos delta y proyecciones residuales), no evaluaciones tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada segun pack Basalt:
  - GSQ-RCO IQ3_XXS: 29,10 GiB en disco, PLE IQ4_NL de 10,73 GiB, 12-16 GB de VRAM.
  - GSQ-RCO IQ3_S: 30,03 GiB en disco, PLE IQ4_NL de 10,73 GiB, 16-24 GB de VRAM.
  - NVFP4: 32,06 GiB en disco, PLE IQ4_NL de 10,73 GiB, 24-32 GB de VRAM.
  - NVFP4-Q8PLE: 41,58 GiB en disco, PLE Q8_0 de 20,27 GiB, 24-32 GB de VRAM + 64 GB de RAM.
  - MXFP8 (flagship): 57,66 GiB en disco, PLE Q8_0 de 20,27 GiB, requiere GPU Blackwell `sm_120`.
- GPU recomendadas: Blackwell `sm_120` (los packs NVFP4 y MXFP8 son nativos de esa arquitectura); para IQ3_XXS e IQ3_S cabe en GPUs consumer de 16-24 GB como RTX 4080/4090 o superiores.
- Opciones de despliegue: el repositorio usa la libreria `basalt`; no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt | 35B totales / 3B activos | 1M tokens | Ciberseguridad + sin censura + multilingue | Apache 2.0 | Hugging Face, 5 packs Basalt |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | 1M tokens | Base de razonamiento conciso | No disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | 1M tokens | Reduccion de rechazos | No disponible | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | 35B / 3B | No disponible | Red-team y reversing | No disponible | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber | 35B / 3B | No disponible | Blue-team y AppSec | No disponible | Hugging Face |

La diferencia principal frente a sus fuentes es la integracion de las cuatro lineas (Heretic, Cyber-Frost, rezraf Cyber y fixes multilingues) en un solo checkpoint con proteccion ortogonal de los modulos recurrentes, mas la matriz de cinco cuantizaciones Basalt para Blackwell. No hay datos de benchmarks que permitan comparar rendimiento numerico con estas alternativas.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": reduce rechazos y puede producir contenido sensible o potencialmente danino; la model card lo restringe a investigacion de seguridad autorizada y declara responsabilidad total del usuario.
- Riesgo de alucinacion: al ser un merge de fine-tunes especializados sin evaluaciones publicadas, no hay evidencia de calibracion ni de rendimiento en tareas generales.
- Sesgos conocidos: no documentados; la reduccion de rechazos puede amplificar respuestas sesgadas en contextos no tecnicos.
- Idiomas: no se lista el conjunto completo de idiomas soportados; solo se documentan correcciones para CJK y coreano.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ("AS IS") y advierte sobre el doble uso.
- Caveat de produccion: los packs NVFP4 y MXFP8 requieren GPU Blackwell `sm_120`; el pack NVFP4-Q8PLE necesita 64 GB de RAM adicional. La libreria `basalt` es menos comun que vLLM o llama.cpp, lo que puede complicar el despliegue estandar.
- Tool calling y soporte de agentes no estan documentados de forma explicita; conviene validarlos antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt
- Base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Base rezraf Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Base Basalt: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
