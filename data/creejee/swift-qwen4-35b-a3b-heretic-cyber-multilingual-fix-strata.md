# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata

## Resumen

CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata es un modelo derivado por fusión (merge) a partir de siete variantes de la familia Qwen4-35B-A3B, publicado por el usuario CreeJee. Combina un tronco de razonamiento conciso con eliminación selectiva de rechazos ("abliterated"), dos ajustes finos de ciberseguridad ofensiva y defensiva (red-team y blue-team), y correcciones multilingües para evitar fugas de caracteres CJK. El resultado es un modelo MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, orientado a investigación en seguridad autorizada y experimentación local.

El modelo se distribuye en formato propietario nativo Strata (`v3`, librería `strata`) con tres niveles de empaquetado (Compact, Balanced y Ultra), además de dos ficheros GGUF para la tabla de embeddings por capa (PLE) y un shard MTP para decodificación especulativa. El repositorio ocupa 103,3 GB y acumula 856 descargas. La relevancia actual radica en su enfoque de fusión ortogonal controlada: protege subespacios de peso mediante proyecciones FP64 para evitar que los ajustes de ciberseguridad degraden el tronco recurrente Gated DeltaNet ni reintroduzcan rechazos.

La arquitectura subyacente es un transformer híbrido con atención lineal recurrente (Gated DeltaNet) y atención cuadrática selectiva (QSA), con soporte de contexto de hasta 1M tokens según la model card y capacidad de visión (pipeline `image-text-to-text`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet (atención lineal recurrente) + QSA (atención cuadrática selectiva) |
| Parametros totales | 20.480.395.008 (según metadatos del Hub; la nomenclatura "35B" del nombre no coincide con el recuento publicado) |
| Parametros activos | No disponible (etiquetado como A3B, es decir, ~3B activos, pero sin cifra exacta en la información) |
| Longitud de contexto | Hasta 1M tokens (recurrencia "zero-loop" según la model card) |
| Tipos de cuantizacion | Packs Strata v3 (Compact, Balanced, Ultra 6.21-bit); GGUF PLE en Q4 y Q8_0; S8_K para matrices de ciberseguridad |
| Idiomas soportados | No disponible (incluye correcciones multilingües y anti-fuga CJK/coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata nativo (.strata), GGUF (PLE-Q4, PLE-Q8_0), shard MTP (.strata) |

## Arquitectura y entrenamiento

El modelo es una fusión de siete checkpoints: el tronco base `ukisai/Swift-Qwen4-35B-A3B`, la variante sin rechazos `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, los ajustes de ciberseguridad `Blackfrost-AI/Cyber-Frost-35B` y `rezraf/Qwen4-35B-A3B-Cyber` (v2), el pack `strata-engine/Qwen4-35B-A3B-Strata`, y dos LoRA de corrección multilingüe (`Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`). La arquitectura combina 150 módulos `linear_attn` recurrentes (Gated DeltaNet) y 40 módulos QSA, con un total de 160 matrices no recurrentes (QSA + `shared_expert`) que reciben las ediciones de ciberseguridad.

El proceso de fusión aplica protección de subespacios en FP64: los 16 módulos `ssm_out` de GDN quedan congelados, los 44 escritores BF16 de la capa L18..39 conservan las direcciones SVD top-6 de Heretic mediante proyección `(I - Q Q^T)`, y las 50 proyecciones `u_lang` mantienen un residuo máximo de 1,63e-16. Los módulos Dual-Cyber se escalan con pesos QSA 0,35 y `shared_expert` 0,25, mientras que `linear_attn` recibe peso 0,0 (congelado). La model card reporta una ortogonalidad medida entre Cyber-Frost y rezraf v2 con coseno delta medio de 0,007137 (>99,2 % de subespacios ortogonales) y un sobre de norma "zero-loop" con `rel_L2` mínimo del 0,091 %, mediano del 0,303 % y máximo del 0,721 %.

## Capacidades

- Generación de texto y razonamiento conciso con trazas de pensamiento (etiquetas think) de baja verbosidad.
- Capacidad de visión: el pipeline es `image-text-to-text`, con soporte de entrada imagen-texto.
- Ciberseguridad ofensiva y defensiva: red-team, blue-team, purple-team, AppSec, reglas YARA, análisis de vulnerabilidades, reversing y bug-hunting.
- Tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Multilingüe con correcciones anti-fuga de caracteres CJK y coreano.
- Decodificación especulativa mediante shard MTP opcional (`Qwen4-35B-A3B-MTP-ptq-e45bb9529f2e.strata`).
- Contexto extendido hasta 1M tokens gracias a la recurrencia Gated DeltaNet.
- Comportamiento "uncensored"/abliterated: reducción direccional de rechazos.

## Casos de uso

- Análisis de vulnerabilidades en laboratorio autorizado: el modelo puede revisar código y configuraciones para identificar debilidades explotables, apoyándose en los ajustes de red-team y en su contexto de hasta 1M tokens para manejar repositorios completos.
- Generación de reglas YARA y detección blue-team: los ajustes de `rezraf/Qwen4-35B-A3B-Cyber` permiten redactar firmas de detección y reglas de AppSec con menor tasa de bucles de razonamiento.
- Ejercicios CTF y purple-team: la combinación de capacidades ofensivas y defensivas hace útil el modelo para simular ataques y diseñar contramedidas en entornos controlados.
- Asistente de reversing y bug-hunting: el ajuste `Cyber-Frost` aporta conocimiento de análisis de binarios y explotación, aplicable a auditorías de seguridad.
- Procesamiento de documentación técnica multilingüe: las correcciones anti-fuga CJK/coreano permiten trabajar con textos mixtos en inglés, chino y coreano sin contaminación de caracteres.
- Investigación sobre alineación y rechazos: la variante abliterated es útil para estudiar el comportamiento de modelos sin capas de rechazo en condiciones de laboratorio.
- Despliegue local con recursos limitados: los packs Compact (14,21 GiB) y Balanced (23,16 GiB) permiten ejecutar el modelo en GPUs de consumo con 8-24 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: pack Compact v3 con 8-12 GB de VRAM y 16+ GB de RAM; pack Balanced v3 con 16-24 GB de VRAM y 32+ GB de RAM; pack Ultra 6.21-bit con 24-32+ GB de VRAM y 48-64+ GB de RAM.
- Ficheros PLE (Per-Layer Embedding) en RAM del sistema: PLE-Q4 ocupa 10,73 GiB sin VRAM; PLE-Q8_0 ocupa 20,27 GiB y requiere 32-64+ GB de RAM.
- GPU recomendadas: no especificadas por el autor; por los requisitos de VRAM, encajan GPUs de consumo como RTX 4090 (24 GB) para Balanced, y GPUs de datacenter (A100, H100) para Ultra con contexto largo.
- Cabe en GPU de consumo: sí, con el pack Compact en GPUs de 12 GB o superiores y el pack Balanced en GPUs de 24 GB.
- Opciones de despliegue: librería `strata` (0.2.29+ con soporte GGUF); también puede cargarse el repo GGUF correspondiente con los expertos MoE originales de UkisAI Swift (GSQ-RCO o Unsloth Dynamic).
- Latencia y throughput: no disponibles; el shard MTP opcional (357,8 MiB) está pensado para acelerar la decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata | 20,48B (metadatos Hub) | Hasta 1M | MoE híbrido GDN+QSA, ciberseguridad, abliterated, multilingüe | Apache 2.0 | Hugging Face, formato Strata y GGUF PLE |
| ukisai/Swift-Qwen4-35B-A3B (base) | No disponible | Hasta 1M | MoE híbrido, razonamiento conciso | No disponible | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | No disponible | No disponible | Ajuste de ciberseguridad ofensiva | No disponible | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber | No disponible | No disponible | Ciberseguridad blue-team, GRPO anti-bucle | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: la reducción de rechazos implica que puede generar contenido dañino o ilegal; el autor restringe su uso a investigación de seguridad autorizada y asume el usuario toda la responsabilidad.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- Idiomas soportados no documentados: aunque incluye correcciones CJK y coreanas, no hay lista oficial de idiomas cubiertos.
- Licencia Apache 2.0: permite uso comercial, pero el propio autor advierte de que el modelo se distribuye "AS IS" y que los ajustes de ciberseguridad pueden producir salidas sensibles.
- Formato propietario Strata: requiere la librería `strata` 0.2.29+ para los packs nativos; los GGUF PLE son solo la tabla de embeddings, no el modelo completo.
- Discrepancia de tamaño: el nombre indica 35B pero los metadatos del Hub reportan 20,48B parámetros de pesos; conviene verificar el recuento real antes de planificar el despliegue.
- Contexto de 1M tokens: no hay datos publicados de rendimiento real ni de degradación en ventanas largas.
- Sin resultados de benchmarks: no es posible comparar objetivamente su calidad frente a alternativas.
- El proceso de fusión es complejo (siete checkpoints, proyecciones FP64); puede introducir artefactos no detectados en tareas fuera del dominio de ciberseguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata
- Base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- rezraf Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Strata engine: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Baguvics langleak-fix LoRA: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LPFchan Multilingual-Fix LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
