# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B Heretic Cyber Multilingual-Fix Basalt es un modelo derivado por fusión (merge) de pesos publicado por el usuario CreeJee sobre la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con visión integrada y arquitectura híbrida que combina atención y módulos recurrentes de tipo Gated DeltaNet. El objetivo declarado es combinar tres líneas de trabajo: eliminación direccional de rechazos (abliteration, etiquetado como Heretic), especialización en ciberseguridad ofensiva y defensiva (red-team, blue-team, AppSec, YARA) y corrección multilingüe orientada a evitar fugas de caracteres CJK y coreano.

El modelo se distribuye en cinco niveles de cuantización empaquetados en formato Basalt (GSQ-RCO IQ3_XXS, GSQ-RCO IQ3_S, NVFP4, NVFP4-Q8PLE y MXFP8), diseñados para hardware Blackwell (`sm_120`) y con decodificación especulativa DFlash2 y predicción multi-token (MTP) incorporadas. La fusión congela por completo los 16 módulos GDN `ssm_out` y aplica proyecciones ortogonales en precisión FP64 sobre 160 matrices no recurrentes (QSA y shared_expert), de modo que las ediciones de ciberseguridad no degraden la recurrencia de contexto largo.

Es relevante ahora porque propone un caso poco habitual: un modelo abierto, con licencia Apache 2.0, sin filtros de rechazo y orientado explícitamente a ingeniería de seguridad autorizada, empaquetado en cuantizaciones de 3,25 a 3,50 bits por peso que caben en GPU de consumo de 12-24 GB pese a un tamaño nominal de 35B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con módulos recurrentes Gated DeltaNet (GDN) y QSA; pipeline image-text-to-text |
| Parametros totales | 35B (según nomenclatura del modelo; no se detalla desglose en la información disponible) |
| Parametros activos | A3B, aproximadamente 3B activos (según nomenclatura) |
| Longitud de contexto | 1M tokens (mencionado como recurrencia de contexto largo sin bucles) |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (3,25 bpw), GSQ-RCO IQ3_S (3,50 bpw), NVFP4, NVFP4-Q8PLE, MXFP8; PLE en IQ4_NL (10,73 GiB) |
| Idiomas soportados | Multilingüe con corrección específica para CJK y coreano; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (5 niveles, 18-20 secciones), con DFlash2 y MTP 1207 |

## Arquitectura y entrenamiento

La arquitectura es un MoE híbrido con 150 módulos recurrentes `linear_attn` de tipo Gated DeltaNet, 40 módulos QSA y 160 matrices no recurrentes que agrupan QSA y `shared_expert`. La fusión se realizó en una sola pasada en FP32 y protege los 16 módulos `ssm_out` de GDN para que queden byte-idénticos al modelo Heretic de origen, mientras que sobre las 160 matrices no recurrentes aplica proyección ortogonal en FP64 de dos subespacios (`max_orth_res = 1,53e-16`). Los pesos de Cyber-Frost entran con escala 0,35 en QSA y 0,25 en shared_expert, y los de rezraf v3 con escala 0,80 como ancla principal de GRPO anti-bucles, con `linear_attn` fijado a 0,0.

El entrenamiento no es propio: el autor parte de `ukisai/Swift-Qwen4-35B-A3B` como tronco de razonamiento conciso y recurrencia, añade la reducción de rechazos de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (44 escritores 2D BF16 en capas L18-L39, con las seis direcciones SVD principales protegidas mediante `(I - Q Q^T)`), y superpone los ajustes de ciberseguridad de `Blackfrost-AI/Cyber-Frost-35B` y `rezraf/Qwen4-35B-A3B-Cyber` v3 (Fable-5 Coding/Tool-Use más Dr. GRPO). La corrección multilingüe proviene de `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2, con 190 módulos de atención a escala 1,0, `lm_head` en 8 bits/S8_K a 0,80 y una proyección FP64 `u_lang` sobre 50 escritores no recurrentes. La ortogonalidad medida entre Cyber-Frost y rezraf v3 es de coseno delta medio 0,007137 (más del 99,2% de subespacios ortogonales) y el error relativo L2 combinado oscila entre 0,091% y 0,721%.

## Capacidades

- Generación de texto y razonamiento conciso, con trazas de razonamiento breves (etiquetas think) y modo de predicción multi-token (MTP).
- Capacidades de visión integradas: el pipeline es image-text-to-text y el paquete incluye soporte de visión.
- Contexto largo de hasta 1M tokens gracias a la recurrencia Gated DeltaNet congelada, sin bucles.
- Soporte de tool calling y function calling, reforzado por el ajuste Fable-5 Coding/Tool-Use de rezraf v3.
- Razonamiento multi-paso y uso en agentes, con ancla GRPO anti-bucles que reporta 0 bucles en SecLog-Bench.
- Especialización en ciberseguridad: red-team, blue-team, purple-team, AppSec, generación de reglas YARA, análisis de vulnerabilidades y reversing.
- Multilingüe con mitigación de fuga de caracteres CJK y coreano (`langleak-fix` y `multilingual-fix`).
- Comportamiento sin filtros de rechazo (uncensored/abliterated) por reducción direccional de negativa.

## Casos de uso

- Generación de reglas YARA y firmas de detección: el ajuste blue-team de rezraf v3, con 96,1% en Rook-SecOps, permite redactar reglas a partir de muestras o descripciones de comportamiento malicioso en un flujo de trabajo de detección.
- Análisis de vulnerabilidades y AppSec en revisión de código: el modelo puede revisar fragmentos de código y señalar patrones de inyección, desbordamientos o configuraciones inseguras, apoyándose en el ajuste de coding y tool-use y en su ventana de 1M tokens para repositorios grandes.
- Laboratorios de red-team y CTF: al no aplicar rechazos, puede asistir en la elaboración de exploits controlados, payloads de prueba y análisis de binarios dentro de entornos autorizados.
- Registro y triaje de seguridad (SecOps): con 36,1% en SecLog-Bench y comportamiento sin bucles, es adecuado para resumir y clasificar eventos de log en pipelines de SIEM.
- Asistente de reversing y bug-hunting: la fusión con Cyber-Frost (escala 0,35 en QSA) aporta conocimiento de análisis de binarios y búsqueda de fallos, útil en sesiones interactivas de ingeniería inversa.
- Atención multilingüe en contextos técnicos: la corrección CJK/coreano evita fugas de caracteres en respuestas en español, inglés o coreano, lo que lo hace utilizable en documentación y soporte técnico multilingüe.
- Despliegue en estación de trabajo con GPU de consumo: las cuantizaciones IQ3_XXS e IQ3_S (29-30 GiB de archivo, 12-24 GB de VRAM) permiten ejecutar el modelo en local para experimentación en seguridad sin depender de la nube.
- Generación de código asistida en pipelines: el soporte de tool calling y MTP facilita integrarlo en flujos de CI/CD para tareas de análisis estático o generación de pruebas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden al modelo upstream `rezraf/Qwen4-35B-A3B-Cyber` v3, no al merge completo:

| Benchmark | Resultado | Notas |
|---|---|---|
| SecBench EN | 83,0% (Q4) / 78,0% (BF16) | Upstream rezraf v3 |
| Rook-SecOps | 96,1% | Upstream rezraf v3 |
| SecLog-Bench | 36,1% | Upstream rezraf v3, 0 bucles |
| Ortogonalidad Cyber-Frost vs rezraf v3 | coseno delta medio 0,007137 | >99,2% subespacios ortogonales |
| Error relativo L2 combinado (160 módulos) | mín 0,091% / mediana 0,303% / máx 0,721% | Envelope de norma sin bucles |
| Residuo de proyección FP64 | 1,63e-16 | Protección de subespacios |

No se han publicado resultados de benchmarks del modelo fusionado completo en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12-16 GB para GSQ-RCO IQ3_XXS (29,10 GiB de archivo, PLE IQ4_NL de 10,73 GiB); 16-24 GB para GSQ-RCO IQ3_S (30,03 GiB); NVFP4 ocupa 32,06 GiB y requiere GPU Blackwell.
- GPU recomendadas: Blackwell `sm_120` para NVFP4, NVFP4-Q8PLE y MXFP8; para las variantes IQ3_XXS e IQ3_S basta una RTX 4090 (24 GB) o similar.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080/4070 Ti Super (16 GB) con IQ3_XXS, y en GPUs de 12 GB con margen reducido.
- Opciones de despliegue: el formato es Basalt (librería `basalt`), con DFlash2 y MTP 1207 integrados; no se documentan en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B Heretic Cyber Multilingual-Fix Basalt (este) | 35B totales / 3B activos | 1M | Ciberseguridad + sin filtros + multilingüe | Apache 2.0 | Hugging Face, 5 cuantizaciones Basalt |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | 1M | Razonamiento conciso, tronco base | No disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | No disponible | Eliminación de rechazos | No disponible | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber | 35B / 3B | No disponible | Ciberseguridad blue-team/AppSec | No disponible | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | 35B / 3B | No disponible | Red-team y reversing | No disponible | Hugging Face |

La ventaja diferencial de este merge es la combinación de las tres líneas (Heretic, Dual-Cyber y Multilingual-Fix) con congelación total de GDN y empaquetado en cinco niveles de cuantización para Blackwell, algo que ninguno de los modelos base ofrece por separado según la información disponible.

## Limitaciones y advertencias

- Modelo sin filtros de rechazo (uncensored/abliterated): puede producir contenido ofensivo o peligroso; el autor restringe su uso a investigación en seguridad autorizada y declara que se distribuye "AS IS".
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación del merge completo.
- Sesgos conocidos: no disponibles; la reducción direccional de rechazos puede alterar el comportamiento en dominios sensibles más allá de la seguridad.
- Limitaciones de idioma: la información solo menciona corrección CJK y coreana; el resto de idiomas no está evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos base pueden tener condiciones adicionales no detalladas en la información disponible; conviene verificar cada upstream antes de producción.
- Caveat de producción: el formato Basalt y las cuantizaciones NVFP4/MXFP8 dependen de hardware Blackwell `sm_120`; en otras GPU solo son utilizables las variantes IQ3.
- El tamaño del repositorio (204,5 GB) implica descargas muy pesadas si se quieren todos los niveles.
- Los benchmarks disponibles son del upstream rezraf v3, no del merge; el rendimiento real del modelo fusionado no está medido en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt
- Modelo base principal: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Cyber (rezraf): https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Basalt (ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- langleak-fix LoRA: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Multilingual-Fix LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
