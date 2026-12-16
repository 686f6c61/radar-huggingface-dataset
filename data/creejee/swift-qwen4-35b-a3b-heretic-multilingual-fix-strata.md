# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata es un modelo derivado (merge) de la familia Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de 35B parámetros totales con aproximadamente 3B activos por token, según la nomenclatura del propio identificador. Lo publica el usuario CreeJee en Hugging Face y combina en un único pase FP32 varios linajes: la base `ukisai/Swift-Qwen4-35B-A3B`, la variante sin rechazos `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, el motor `strata-engine/Qwen4-35B-A3B-Strata` y dos LoRA correctoras (`Baguvics/langleak-fix` y `LPFchan/Multilingual-Fix v3.2`).

El objetivo declarado es doble: por un lado, eliminar o reducir sustancialmente los rechazos integrados de seguridad mediante la técnica "Heretic v3" (ortogonalización de rechazos en 44 tensores de proyección BF16 de las capas 18 a 39, sin tocar los 40 expertos enrutados); por otro, corregir problemas de fuga de idioma ("langleak") y mejorar el multilingüismo, con atención especial al coreano.

Su relevancia práctica radica en el formato de despliegue: se distribuye como paquetes nativos `.strata` (Compact-v3, Balanced-v3 y Ultra) pensados para el runtime Strata 0.2.29+, junto con shards opcionales de MTP (decodificación especulativa), torre de visión y un complemento de bucle de razonamiento en tiempo de inferencia. Está orientado a investigación, evaluación de alineación y experimentación local controlada, no a producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con secciones empaquetadas en formato Strata v3; incluye torre de visión opcional y drafter MTP |
| Parámetros totales | 20.480.395.008 según metadatos del Hub (el nombre comercial indica 35B; no disponible la discrepancia exacta) |
| Parámetros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmación en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Strata nativo: Compact-v3, Balanced-v3 y Ultra (6,21 bits); PLE en GGUF Q4 y Q8_0; sección 1 en S8_K con verificación FWHT-128 |
| Idiomas soportados | No disponibles (se menciona explícitamente coreano y "multilingual-fix") |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (paquetes nativos), `.gguf` (PLE Q4/Q8_0), `.safetensors` (add-on Loop) |

## Arquitectura y entrenamiento

El modelo es un merge de varios linajes, no un entrenamiento desde cero. La columna vertebral es un transformer MoE de la familia Qwen4-35B-A3B, sobre el que se aplican dos LoRA correctoras (langleak-fix con `scale=1.0` y Multilingual-Fix v3.2 con `rank=37, scale=0.80` sobre `lm_head`) y una modificación "Heretic v3" que ortogonaliza 44 tensores de proyección BF16 en las capas 18 a 39 para reducir los rechazos de seguridad. El merge se realiza en un único pase FP32 a partir de pesos BF16 puros. Los 40 expertos enrutados no se modifican.

El formato Strata v3 divide el modelo en secciones: la sección 1 contiene el tronco fusionado (191 tensores limpios más 44 tensores Heretic en S8_K) y la sección 4 aloja a los expertos con cuantización QAT y prefetch predictivo. Cada paquete se validó con verificación de coseno FWHT-128 S8_K (valores entre 0,997063 y 0,999462) y SHA-256 de las seis secciones (6/6 PASS en los tres paquetes). Se incluyen shards opcionales: drafter MTP para decodificación especulativa (357,8 MiB), torre de visión (851,8 MiB) y un add-on de bucle de razonamiento en tiempo de inferencia (140,5 MiB).

## Capacidades

- Generación de texto y razonamiento multi-turno sobre arquitectura MoE.
- Capacidad multimodal imagen-texto a texto mediante el shard `Qwen4-35B-A3B-Vision.strata` (pipeline declarado: `image-text-to-text`).
- Decodificación especulativa mediante drafter MTP opcional.
- Modo de bucle de razonamiento en tiempo de inferencia mediante el add-on `Loop.safetensors`.
- Multilingüismo reforzado (con foco declarado en coreano) gracias a la LoRA Multilingual-Fix v3.2.
- Comportamiento "uncensored": rechazos de seguridad sustancialmente reducidos o eliminados por diseño.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de alineación y robustez de salvaguardas: el modelo permite estudiar cómo cambia la tasa de rechazos tras la ortogonalización Heretic v3 en 44 tensores de proyección, comparando contra la base sin modificar.
- Escritura creativa sin restricciones: útil en entornos controlados donde se necesita narrativa sin filtros de contenido, con la responsabilidad legal y ética asumida por el operador.
- Investigación multilingüe centrada en coreano: la corrección langleak y la LoRA Multilingual-Fix permiten experimentar con generación en coreano sin fugas de idioma.
- Experimentación con decodificación especulativa: el drafter MTP incluido permite medir ganancias de velocidad en decodificación sobre el runtime Strata.
- Despliegue en GPU de consumo con offload de expertos: los paquetes Compact-v3 (14,21 GiB) y Balanced-v3 (23,16 GiB) con PLE en RAM del sistema permiten ejecutar el MoE en GPUs de 8-24 GB.
- Análisis multimodal experimental: con el shard de visión se pueden probar tareas imagen-texto a texto en un MoE de esta familia.
- Pruebas de bucle de razonamiento en tiempo de inferencia: el add-on Loop permite comparar calidad con y sin iteraciones adicionales de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según paquete: Compact-v3 8-12 GB VRAM con 16+ GB RAM; Balanced-v3 16-24 GB VRAM con 32+ GB RAM; Ultra (6,21 bits) 24-32+ GB VRAM con 48-64+ GB RAM.
- PLE (Per-Layer Embedding) en RAM del sistema: `PLE-Q4.gguf` ocupa 10,73 GiB y `PLE-Q8_0.gguf` 20,27 GiB, sin consumo de VRAM.
- GPU recomendadas: en 8-12 GB (p. ej. RTX 3060/4060) usar Compact-v3; en 16 GB (RTX 4060 Ti/4080) Compact-v3 o Balanced-v3; en 24 GB (RTX 4090) Balanced-v3 o Ultra; en 32+ GB (A100/H100) Ultra con PLE-Q8_0.
- Opciones de despliegue: runtime Strata 0.2.26+/0.2.29+ (nativo para `.strata`); los PLE en GGUF son compatibles con el ecosistema llama.cpp/Ollama para la parte de embeddings; no se documentan vLLM ni TGI.
- Latencia y throughput: no disponibles; se menciona que el drafter MTP acelera la decodificación y que los expertos se transmiten por PCIe con `--kv int8 --kv-resident` para contexto largo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata | 20,48B (metadatos) | No disponible | Apache 2.0 | Hugging Face, formato Strata/GGUF |
| ukisai/Swift-Qwen4-35B-A3B (base) | No disponible | No disponible | No disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | No disponible | No disponible | No disponible | Hugging Face |
| strata-engine/Qwen4-35B-A3B-Strata | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: los rechazos de seguridad están sustancialmente reducidos o eliminados; no es apto para producción orientada al público sin filtros adicionales.
- Riesgo elevado de generar contenido dañino, sesgado o inexacto; el autor lo declara estrictamente para investigación y experimentación controlada.
- Los sesgos heredados de la base Qwen4 y de los merges no están caracterizados en la información disponible.
- La discrepancia entre el nombre comercial (35B) y los parámetros reales en metadatos (20,48B) debe verificarse antes de planificar recursos.
- La licencia Apache 2.0 se aplica "AS IS", pero el uso comercial de un modelo sin salvaguardas conlleva riesgos legales y reputacionales que el usuario asume.
- Requiere el runtime Strata 0.2.29+ para los paquetes nativos; fuera de ese ecosistema solo los PLE en GGUF son directamente utilizables.
- Longitud de contexto e idiomas soportados no documentados; no asumir capacidades más allá de lo indicado.
- El shard de visión y el add-on Loop son opcionales y su calidad no está evaluada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata
- Base ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Motor Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
