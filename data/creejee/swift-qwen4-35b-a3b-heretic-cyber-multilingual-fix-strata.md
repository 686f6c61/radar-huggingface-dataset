# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata es un modelo derivado (merge ortogonal) desarrollado por CreeJee sobre la familia Qwen4-35B-A3B, una arquitectura MoE con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token. El modelo combina tres ejes de personalización: reducción direccional de rechazos (abliteration/Heretic), fine-tunes de ciberseguridad ofensiva y defensiva (Dual-Cyber) y correcciones multilingües para evitar fugas de caracteres CJK y coreano. Se distribuye principalmente en formato propietario `.strata` v3, un formato de pesos empaquetado nativo de la librería `strata`.

La propuesta técnica más destacable es la preservación de los módulos recurrentes Gated DeltaNet (Frozen-GDN): los 150 módulos `linear_attn` se congelan frente a las ediciones de ciberseguridad para conservar la recurrencia de contexto largo (hasta 1M de tokens según la model card) y las trazas de razonamiento concisas. Las ediciones de ciberseguridad y abliteration se aplican únicamente sobre las 160 matrices no recurrentes (QSA + `shared_expert`) mediante SVD de rango 32 y escalados controlados. El resultado se cuantiza una sola vez a `S8_K` tras rotación FWHT-128, con una similitud coseno mínima reportada de 0,9999821.

Es relevante ahora porque ejemplifica una tendencia creciente: modelos abliterated y especializados en seguridad que se empaquetan con cuantizaciones agresivas de 8 bits para ejecutarse en GPUs de consumo (8-24 GB de VRAM), manteniendo contexto muy largo. No obstante, el modelo tiene cero descargas y cero likes en el momento de la ficha, y su licencia Apache 2.0 no exime de responsabilidad sobre el uso dual de sus capacidades ofensivas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida transformer + Gated DeltaNet (recurrencia lineal), con visión y MTP |
| Parámetros totales | 20.480.395.008 (según metadatos del Hub); ~35B nominales en la nomenclatura del modelo |
| Parámetros activos | ~3B (denominación A3B) |
| Longitud de contexto | Hasta 1M de tokens (recurrencia Gated DeltaNet, según model card) |
| Tipos de cuantización | `S8_K` (int8 con escalas por bloque) en packs `.strata`; `Q4` y `Q8_0` para embeddings PLE; `BF16`/`FP32` en etapas de merge |
| Idiomas soportados | Multilingüe con corrección específica para CJK y coreano; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v3 (nativo), GGUF (PLE), safetensors (add-on Loop) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE híbrida en la que conviven capas transformer convencionales con 150 módulos de atención lineal recurrente basados en Gated DeltaNet, lo que permite contextos de hasta 1M de tokens sin el coste cuadrático de la atención completa. La nomenclatura "A3B" indica aproximadamente 3.000 millones de parámetros activos por token sobre un total nominal de 35B, con 40 expertos enrutados (QSA) más un `shared_expert`. El pipeline incluye además un torre de visión (shard `Vision.strata`, ~852 MiB), un drafter MTP para decodificación especulativa (~358 MiB) y un add-on opcional de bucle de razonamiento en test-time (`Loop.safetensors`, ~140 MiB).

El entrenamiento no es desde cero: es un merge ortogonal multi-fuente. Sobre el tronco `ukisai/Swift-Qwen4-35B-A3B` se aplican direcciones de reducción de rechazo extraídas de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (top-6 direcciones SVD protegidas con proyección FP64 `(I - Q Q^T)`), fine-tunes de ciberseguridad de `Blackfrost-AI/Cyber-Frost-35B` (rank-32 SVD, ratio mediano arm1 de 0,28852, cociente mediano s[31]/s[32] de 2,5972x) y `rezraf/Qwen4-35B-A3B-Cyber` v2 (escala 0,80, ancla GRPO anti-bucle), más correcciones anti-fuga de `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2. Los 176 módulos objetivo se recomputan en FP32 de una pasada desde BF16 puro, se rotan con FWHT-128 y se cuantizan una sola vez a `S8_K`. Los pesos de mezcla son QSA 0,35, `shared_expert` 0,25 y `linear_attn` 0,0 (congelado).

## Capacidades

- Generación de texto y razonamiento conciso con trazas de pensamiento (etiquetas think) y modo de bucle de razonamiento opcional en test-time.
- Capacidades multimodales imagen-texto (pipeline `image-text-to-text`, torre de visión incluida como shard opcional).
- Ciberseguridad ofensiva: red-team, reversing, bug-hunting, análisis de vulnerabilidades, CTF.
- Ciberseguridad defensiva: blue-team, AppSec, generación de reglas YARA, detección y respuesta.
- Modo purple-team: combinación controlada de capacidades ofensivas y defensivas en el mismo modelo.
- Multilingüe con corrección anti-fuga de caracteres CJK y coreano (proyección `u_lang` sobre 50 escritores no recurrentes).
- Contexto largo de hasta 1M de tokens gracias a la recurrencia Gated DeltaNet congelada.
- Decodificación especulativa mediante drafter MTP (shards estándar y PTQ).
- Comportamiento "uncensored"/abliterated: reducción direccional de rechazos en capas L18-L39.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Laboratorios de red-team autorizados: el modelo puede generar y analizar payloads, técnicas de explotación y vectores de ataque en entornos controlados, gracias a su fine-tune Dual-Cyber y a la reducción de rechazos que evita bloqueos en tareas legítimas de pentesting.
- Generación de reglas de detección: producción de reglas YARA, firmas y lógica de detección para equipos blue-team, apoyándose en el fine-tune específico de AppSec y anti-bucle.
- Análisis de vulnerabilidades en código: revisión de repositorios y parches con contexto largo (hasta 1M de tokens) para correlacionar múltiples ficheros y trazas de ejecución en una sola pasada.
- Asistencia en CTF y formación: resolución guiada de retos de reversing, criptografía y explotación, con razonamiento multi-paso y trazas concisas.
- Documentación de seguridad y threat modeling: generación de informes de riesgo, matrices MITRE ATT&CK y planes de mitigación en varios idiomas, aprovechando el soporte multilingüe con corrección CJK.
- Experimentación local en hardware de consumo: los packs Compact (14,21 GiB) y Balanced (23,16 GiB) permiten desplegar el modelo en GPUs de 8-12 GB y 24 GB respectivamente, facilitando pruebas de seguridad sin infraestructura de datacenter.
- Análisis de imágenes en contexto de seguridad: con el shard de visión, inspección de capturas de pantalla, diagramas de red o interfaces para tareas de reconocimiento y documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pack Compact v3 ~8-12 GB de VRAM con 16+ GB de RAM; pack Balanced v3 ~24 GB de VRAM con 32+ GB de RAM.
- Embeddings PLE: `Qwen4-35B-A3B-PLE-Q4.gguf` (~10,73 GiB) en RAM del sistema, 0 VRAM; existe variante `PLE-Q8_0.gguf` que requiere 64+ GB de RAM de host.
- GPUs recomendadas: RTX 4090 (24 GB) para el pack Balanced; RTX 3060/4060 Ti (12-16 GB) o RTX 3080 (10-12 GB) para el pack Compact; A100/H100 para despliegues de mayor concurrencia o precisión superior.
- Cabe en GPU de consumo: sí, tanto en 12 GB (Compact) como en 24 GB (Balanced).
- Opciones de despliegue: librería `strata` (nativa para packs `.strata` v3); llama.cpp/Ollama para el GGUF de embeddings PLE; no se confirma soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la presencia de drafter MTP sugiere decodificación especulativa para reducir latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata (este) | ~35B totales / ~3B activos | Hasta 1M | Heretic + Dual-Cyber + multilingüe | Apache 2.0 | `.strata` v3, GGUF PLE |
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata | ~35B / ~3B | Hasta 1M | Heretic + multilingüe (sin Cyber) | Apache 2.0 | `.strata` v3 |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata | ~35B / ~3B | Hasta 1M | Estándar multilingüe (sin Heretic ni Cyber) | Apache 2.0 | `.strata` v3 |
| ukisai/Swift-Qwen4-35B-A3B (base) | ~35B / ~3B | Hasta 1M | Razonamiento conciso general | No disponible | No disponible |

Los tres modelos de CreeJee comparten tronco y arquitectura; la diferencia estriba en las capas de personalización aplicadas. El modelo base de ukisai carece de las modificaciones de rechazo y ciberseguridad. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: la reducción direccional de rechazos elimina salvaguardas de alineamiento, lo que incrementa el riesgo de generar contenido dañino si se usa fuera de contextos autorizados.
- Uso dual: las capacidades ofensivas de ciberseguridad pueden emplearse para actividades ilícitas; la licencia Apache 2.0 no exime de responsabilidad legal ni ética al desplegador.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; los merges ortogonales multi-fuente pueden introducir inconsistencias no documentadas.
- Formato propietario: los pesos principales están en `.strata` v3, lo que limita la portabilidad a ecosistemas estándar (vLLM, TGI) y ata a la librería `strata`.
- Cero adopción verificable: 0 descargas y 0 likes en el momento de la ficha; no hay validación independiente de las métricas de similitud coseno ni de la preservación de capacidades.
- Idiomas: la lista completa no está disponible; la corrección se centra en CJK y coreano, sin garantías para otras lenguas.
- Contexto de 1M: la cifra procede de la model card y no está validada de forma independiente; el rendimiento real en contextos extremos puede degradarse.
- Dependencia de shards opcionales: visión, MTP y bucle de razonamiento requieren ficheros adicionales; sin ellos, las capacidades correspondientes no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las obligaciones de atribución y las implicaciones de seguridad del modelo deben evaluarse antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata
- Modelo base troncal: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Fuente Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Fuente Cyber ofensiva: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Fuente Cyber defensiva: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Corrección anti-fuga: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Corrección multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante Heretic sin Cyber: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata
- Variante estándar: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
