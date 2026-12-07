# cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-variant

## Resumen

El modelo `cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-variant` es un ajuste fino especializado del modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por cometadata para la extracción estructurada de metadatos de financiación científica. Resuelve un problema muy concreto: a partir de pasajes de agradecimientos en publicaciones académicas, identificar la entidad financiadora, los identificadores de beca o proyecto, el esquema de financiación y el título del premio, emitiendo un JSON compacto de una sola línea. La variante está entrenada y evaluada sobre datos OpenAlex verificados en 24 idiomas, incluyendo pasajes degradados por OCR o PDF.

Técnicamente se trata de un modelo de 26.388.641.280 parámetros (unos 26,4 mil millones), distribuido en safetensors con exportación MXFP8 para vLLM, y afinado mediante una receta de dos etapas: SFT seguido de GRPO con recompensa mixta F0.5 centrada en precisión. La licencia es Apache 2.0 y el checkpoint es autónomo, incluyendo tokenizador, plantilla de chat y el helper `tokenization_h200k_native.py`.

Su relevancia actual radica en que mejora sobre las versiones anteriores (v1 y v2-step180) en métricas macro de Funder F1 y Award ID F1, además de subir notablemente en las suites multilingües recién reservadas y en el benchmark de atribución de cofinanciadores en premios compartidos. Es un modelo de nicho, pero con cifras de precisión altas y un formato de salida pensado para integrarse directamente en pipelines de enriquecimiento de metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Inkling-2-Mini); no se detalla en la model card |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 3...`, truncado en la informacion) |
| Tipos de cuantizacion | MXFP8 (bloques `1 x 32` por fila con escala UE8M0); safetensors en precision completa; se menciona `fp8` en los tags |
| Idiomas soportados | 24 idiomas: bg, ca, cs, de, en, es, fr, gl, hu, id, it, ja, ko, ms, nl, pl, pt, ru, sk, sr, tr, uk, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; exportacion MXFP8 para vLLM |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna del modelo base Inkling-2-Mini (si es transformer denso, MoE o hibrido). Lo que si se documenta es el proceso de ajuste fino sobre ese base. La receta consta de dos etapas. La primera es un SFT de 1 época sobre 20.848 filas con JSON compacto, `lr=5.4e-4`, 163 actualizaciones y selección del paso 150 con `test/nll=0.01909`. La segunda es un GRPO de 265 actualizaciones sobre 4.238 filas, con recompensa F0.5 centrada en precisión para Funder y Award ID (`w_funder=0.50`, `w_id_hier=0.45`, `flat_id=0.05`), `beta=0.5`, `kl=0.03` y `temp=0.8`, seleccionando el paso 220 con `val_reward=0.9235`.

El dataset de entrenamiento se apoya en OpenAlex: 3.208 obras verificadas de 20 idiomas con `frame == "U"`, de las cuales 641 son de test reservado (`topup_multilingual`) y 2.567 de train/val, con 1.681 pasajes contextuales reales y variantes degradadas. Se añadieron 107 obras multilingües verificadas como negativas, generando 546 filas limpias y degradadas. La higiene de datos es explícita: se bloquearon los 6 benchmarks existentes byte a byte, se excluyeron 6 solapamientos transitivos y se mantiene un 0% de datos sintéticos en la etapa GRPO, calibrando el SFT con 1.800 grupos sintéticos no usados. La exportación a MXFP8 usa escalas por fila `1 x 32` con UE8M0, verificada de extremo a extremo en 24 idiomas con `vllm serve`.

## Capacidades

- Extracción de entidades financiadoras (`funder_name`) a partir de pasajes de agradecimientos académicos.
- Extracción de identificadores de beca o proyecto (`award_ids`) preservando ceros iniciales como cadenas.
- Detección de esquema de financiación (`funding_scheme`) y título del premio (`award_title`).
- Atribución de cofinanciadores en premios compartidos (shared-award co-funder attribution).
- Procesamiento de pasajes degradados por OCR o PDF.
- Cobertura multilingüe en 24 idiomas, con especial énfasis en los 21 idiomas no ingleses de las suites `topup_multilingual`.
- Salida en JSON compacto de una sola línea con orden de claves canónico: `funder_name`, `awards`, `award_ids`, `funding_scheme`, `award_title`.
- Manejo de casos negativos verificados (pasajes sin financiación real).
- Soporte de despliegue OpenAI-compatible mediante vLLM con `--reasoning-parser inkling`.
- No se documentan en la informacion disponible capacidades de visión, audio, tool calling genérico ni agentes multi-paso más allá de la extracción estructurada.

## Casos de uso

- Enriquecimiento de metadatos en repositorios académicos: procesar en lote los pasajes de agradecimientos de OpenAlex o Crossref para poblar campos de financiador e identificadores de beca en la base de datos, aprovechando la salida JSON compacta y el orden de claves fijo.
- Monitorización de financiación científica por agencia: agregar los `funder_name` extraídos de miles de publicaciones para medir la producción atribuida a NSF, ERC, DFG u otras agencias, con la precisión F0.5 alta que reporta el modelo.
- Vinculación de publicaciones a proyectos concretos: usar `award_ids` para conectar artículos con números de beca y construir grafos de colaboración financiada, apoyándose en la preservación de ceros iniciales.
- Procesamiento de corpus multilingües: aplicar el modelo a agradecimientos en checo, japonés, coreano, árabe-adyacente (sr, uk) o vietnamita, donde las suites `topup_multilingual` muestran mejoras de +2,10 puntos en Funder F1 y +4,08 en Award ID F1 frente a v2-step180.
- Limpieza de PDFs escaneados: extraer financiación de pasajes degradados por OCR, escenario cubierto explícitamente por las variantes `degraded_openalex` y por la comparativa de recall frente a v1.
- Atribución de premios compartidos: recuperar cofinanciadores en premios con múltiples organizaciones, con una exactitud de conjunto de propietarios del 51,06% y F1 de enlace del 66,30% en el benchmark `award_ownership` de 470 artículos.
- Deduplicación y control de calidad: usar los casos negativos verificados para descartar falsos positivos en pasajes que mencionan una beca sin organización, donde `funder_name` puede ser `null`.

## Benchmarks y rendimiento

| Benchmark | v1 (GRPO step 160) | v2-step180 (GRPO step 180) | Actual v5 (GRPO step 220) |
|---|---|---|---|
| Macro Funder F1, 5 suites (5.305 pasajes) | no disponible | 90,76% | 91,13% |
| Macro Award ID F1, 5 suites | 87,64% | 88,48% | 88,73% |
| Macro Funder precision, 5 suites | 93,38% | no disponible | 94,27% |
| Macro Funder F1, 3 suites `topup_multilingual` (641 obras, 21 idiomas) | no disponible | 89,86% | 91,96% |
| Macro Award ID F1, 3 suites `topup_multilingual` | no disponible | 83,87% | 87,95% |
| `award_ownership`, exact owner-set accuracy (470 papers) | no disponible | 48,51% | 51,06% |
| `award_ownership`, link F1 | no disponible | 63,18% | 66,30% |
| Funder recall en `degraded/test` | 90,67% | no disponible | 89,77% |
| Shared-award ownership recovery | 27,65% | no disponible | 35,29% |
| `test/nll` (SFT, paso seleccionado) | no disponible | 0,02136 (step 100) | 0,01909 (step 150) |
| `val_reward` (GRPO, paso seleccionado) | no disponible | 0,9107 (step 180) | 0,9235 (step 220) |

## Requisitos de hardware

- VRAM estimada para inferencia: con 26,4 mil millones de parámetros, en MXFP8 (≈1 byte por parámetro) se estiman unos 26-30 GB solo de pesos, más overhead de KV cache y activaciones. En precision completa (safetensors) se requerirían del orden de 53 GB o más.
- GPU recomendadas: la model card reporta pruebas en una NVIDIA RTX PRO 6000; por capacidad de memoria, encajan también A100 80 GB, H100 80 GB y L40S 48 GB. En configuraciones MXFP8 podría intentarse en GPUs de 32-48 GB con cuidado en la longitud de contexto.
- Cabe en consumer GPU: una RTX 4090 de 24 GB no parece suficiente para el checkpoint completo en MXFP8 con contexto razonable; sería necesario cuantizar más agresivamente o reducir contexto. No se documentan opciones GGUF ni llama.cpp en la informacion disponible.
- Opciones de despliegue: vLLM (probado con `vllm/vllm-openai@sha256:3f80650e...` y versión `0.34.1rc1.dev353+g94e09ea83`), servidor OpenAI-compatible con `--served-model-name funding --reasoning-parser inkling`. No se mencionan TGI, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (v5, GRPO step 220) | 26,4 B | no disponible | Extracción de financiación, 24 idiomas | Apache 2.0 | Hugging Face + vLLM MXFP8 |
| cometadata v2-step180 | 26,4 B (mismo base) | no disponible | Extracción de financiación, 24 idiomas | Apache 2.0 | Hugging Face (rama `v2-step180`) |
| cometadata v1 | 26,4 B (mismo base) | no disponible | Extracción de financiación, 19 idiomas | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Propósito general | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con modelos de extracción de información de otros autores ni con modelos generalistas de tamaño similar en tareas de extracción estructurada.

## Limitaciones y advertencias

- Modelo de nicho: está especializado en extracción de financiación académica; su rendimiento en otras tareas de generación de texto no está caracterizado y probablemente sea degradado respecto al base.
- Riesgo de alucinación en identificadores de beca: aunque la salida es JSON estructurado, el modelo podría inventar `award_ids` en pasajes ambiguos; conviene validar contra fuentes canónicas.
- Cobertura idiomática limitada a los 24 idiomas listados; otros idiomas no están evaluados.
- El recall de Funder en `degraded/test` baja de 90,67% (v1) a 89,77% en esta versión; si el caso de uso prioriza recall bruto sobre precisión en inglés limpio, v1 puede ser preferible.
- La exactitud de conjunto de propietarios en `award_ownership` es del 51,06%, lo que deja margen de error considerable en la atribución de cofinanciadores.
- El despliegue probado depende de una imagen concreta de vLLM y del helper `tokenization_h200k_native.py`; cambios de versión pueden romper la paridad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` debe verificarse por separado en cuanto a sus propios términos.
- No se documentan sesgos específicos más allá de los inherentes a los datos OpenAlex (sobrerrepresentación de ciertas agencias y regiones).
- La longitud de contexto no está publicada; el ejemplo de despliegue trunca `--max-model-len`, así que conviene fijarla empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-variant
- Rama v2-step180: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-variant/tree/v2-step180
- Versión v1: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-artifact-data-mix-grpo-mixed-reward-multiformat-multilingual
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/cometadata/funding-entity-extraction-dataset-mix-multi-format-multilingual
- Imagen de vLLM probada: `vllm/vllm-openai@sha256:3f80650e404965216b36042caca709598d4163342366d86c4247a06541eca81d`
