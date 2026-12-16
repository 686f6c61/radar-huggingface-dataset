# master-is-six/Qwen4-35B-A3B-RP-Uncensored-Orca-RCO-GGUF

## Resumen

`master-is-six/Qwen4-35B-A3B-RP-Uncensored-Orca-RCO-GGUF` es una familia de cuantizaciones GGUF de precisión mixta derivada de `master-is-six/Qwen4-35B-A3B-RP-Uncensored`, a su vez un ajuste de rol y sin censura del modelo base `Qwen/Qwen4-35B-A3B`. El modelo es un transformer de arquitectura MoE con 35.896.231.808 parámetros totales (según metadatos del Hub) y aproximadamente 3.000 millones de parámetros activos por token, lo que explica el sufijo A3B. La ficha la publica el usuario `master-is-six` bajo licencia Apache-2.0 y el repositorio ocupa 84,6 GB.

La aportación técnica del release no es el modelo en sí, sino el esquema de cuantización propietario denominado Orca-RCO+, una asignación de bits por tensor sobre 911 tensores con escudos de sensibilidad KL (shields) aplicados a capas concretas: `ssm_out.weight` de 30 capas Gated DeltaNet, `output.weight`, capas frontera y la capa MTP de decodificación especulativa. El autor reporta mediciones reales en una NVIDIA A100-SXM4-40GB con KLD frente a `Q8_0` en WikiText-2 y tasas de aceptación de decodificación especulativa.

Es relevante ahora porque demuestra que un MoE de 35B puede ejecutarse en GPUs de consumo de 16-24 GB mediante una tabla PLE externa de n-gramas mapeada en memoria desde SSD (0 VRAM) y cuantizaciones de 2,75 a 3,50 bpw, con degradación medida y acotada en lugar de asumida. La pipeline declarada es `image-text-to-text`, con proyector multimodal separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas Gated DeltaNet (SSM híbrido) y capa MTP de decodificación especulativa; 41 bloques (blk.0..blk.40) |
| Parametros totales | 35.896.231.808 (metadatos del Hub) |
| Parametros activos | ~3B (sufijo A3B del nombre; cifra exacta no disponible) |
| Longitud de contexto | 256K tokens (mencionado en la recomendación de hardware "24 GB GPU Sweet-Spot (3090 / 4090 + 256K KV)") |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); precisión mixta por tensor con IQ1_S/IQ1_M/IQ2_XXS/IQ3_XXS/IQ4_XS/Q4_K/Q5_K/Q6_K/Q8_0 y BF16 nativo en tensores protegidos |
| Idiomas soportados | No disponible (la model card menciona imatrix multilingüe de 4 dominios: EN STEM/Math, ZH Literary/RP, Multi-Lang Code y Agent Tool-Calling JSON) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye tabla PLE externa `ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf` (21,76 GB) y proyector de visión `Qwen4-35B-A3B-RP-Uncensored-mmproj-F16.gguf` (0,90 GB) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer de mezcla de expertos con 35,9B parámetros totales y ~3B activos. La model card del GGUF indica de forma explícita la presencia de 30 capas con `ssm_out.weight` de tipo Gated DeltaNet, lo que confirma una arquitectura híbrida que combina atención completa con capas de espacio de estados. El autor señala que `ssm_out.weight` es 12,75 veces más sensible en KL que la atención completa, dato que motiva su protección a Q6_K/Q8_0. También existe una capa `blk.40.*` de MTP (multi-token prediction) usada como borrador para decodificación especulativa.

No se dispone de información sobre el entrenamiento del modelo base ni del ajuste RP-Uncensored: no hay datos de número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo que sí está documentado es el proceso de cuantización: conversión directa desde el checkpoint BF16 nativo con separación externa de la tabla PLE de n-gramas compartida, un imatrix multilingüe de 4 dominios (87 chunks, 632 entradas de tensor) que cubre los 256 expertos MoE, y una asignación de bits por tensor RCO de 911 tensores basada en el layout de ISTA-DASLab para `Qwen4-35B-A3B`, extendida con los escudos Orca-RCO+ (`winning_mode=orca_rco_plus`). El autor aclara que `IST-DASLab/GSQ` no publica código de refinado K-Quant para GGUF, por lo que el esquema es una reimplementación propia.

## Capacidades

- Generación de texto conversacional multi-turno con orientación a rol (roleplay), según el pipeline `conversational` y el ajuste RP.
- Modo sin censura (uncensored): el autor reporta tasas de cumplimiento sin rechazo de 7/8 en IQ3_XXS y 8/8 en IQ2_S sobre un conjunto de 20 prompts.
- Capacidad multimodal de entrada imagen-texto, mediante el proyector `mmproj-F16.gguf` de 0,90 GB (pipeline `image-text-to-text`).
- Soporte de tool calling / function calling en formato JSON estricto: 6/6 en la prueba de smoke del autor.
- Razonamiento multi-paso y agentes: el imatrix incluye un dominio específico de "Agent Tool-Calling JSON".
- Decodificación especulativa nativa mediante la capa MTP (`blk.40.*`), con tasa de aceptación medida del 49,73% y aceleración de 1,15× (58,25 → 66,90 tok/s en A100).
- Capacidades multilingües inferidas del imatrix de 4 dominios (inglés, chino, código multi-lenguaje); el listado oficial de idiomas no está disponible.
- Estabilidad anti-bucle en roleplay: 6/6 en la prueba de anti-loop del autor.

## Casos de uso

- Roleplay y narrativa interactiva en local: el ajuste RP-Uncensored y el escudo de capas frontera (`blk.0..3`, `blk.36..39` a IQ2_XXS mínimo) están diseñados para evitar bucles de repetición y rechazos en conversaciones largas, con 256K de contexto para mantener personajes y tramas extensas.
- Asistente conversacional sin filtros en estación de trabajo: con IQ3_XXS (15,88 GB) cabe en una RTX 3090 o 4090 de 24 GB junto con 256K de KV cache, y la tabla PLE externa se mapea desde SSD sin consumir VRAM.
- Generación de código con tool calling en pipelines de CI/CD: el modelo soporta JSON estricto (6/6 en la prueba del autor) y puede integrarse vía `llama-server --jinja` para invocar herramientas de build, test o despliegue.
- Análisis de imágenes con descripción textual: el proyector mmproj-F16 permite entrada imagen-texto para tareas de captioning, extracción de información de capturas o moderación visual, aunque no hay benchmarks publicados de calidad multimodal.
- Agentes multi-paso con razonamiento: la combinación de tool calling, contexto de 256K y decodificación especulativa MTP (1,15× de aceleración) reduce la latencia en cadenas de llamadas a herramientas.
- Despliegue en hardware de consumo de 16 GB: la variante IQ2_S (13,80 GB) está pensada para RTX 4060 Ti 16G, 4080 o 5070 Ti, permitiendo ejecutar un MoE de 35B en equipos domésticos.
- Evaluación de técnicas de cuantización: el release incluye `EVAL_AUDIT_MANIFEST.json` con logs crudos y SHA-256 de cada GGUF, útil como referencia reproducible para investigadores que comparan esquemas RCO frente a cuantización uniforme.

## Benchmarks y rendimiento

Los datos provienen de mediciones del autor en una NVIDIA A100-SXM4-40GB. La referencia `Q8_0` en WikiText-2 tiene PPL 5,6600 ± 0,1543 (32 chunks × 512 tokens = 16.384 tokens, con PLE `ngram-Q8_0` compartida).

Comparativa de esquemas a ~3,25 bpw (todos cuantizados desde el mismo BF16 con imatrix de 4 dominios):

| Variante | Tamano principal | KLD medio ± SE ↓ | KLD max ↓ | Same Top-1 ↑ |
|---|---|---|---|---|
| IQ3_XXS uniforme (sin RCO) | 15,20 GB | 0,2279 ± 0,0046 | 6,591 | 80,96% |
| ISTA-RCO puro (911 tensores) | 15,54 GB | 0,1134 ± 0,0030 | 6,157 | 86,41% |
| Orca-RCO+ con escudos (publicado) | 15,88 GB | 0,1099 ± 0,0028 | 5,945 | 87,16% |

Niveles de cuantización publicados:

| Archivo | bpw nominal | Tamano principal | KLD medio ± SE ↓ | KLD max ↓ | Same Top-1 ↑ | Hardware recomendado |
|---|---|---|---|---|---|---|
| OrcaRCO-IQ2_S | 2,75 | 13,80 GB | 0,2082 ± 0,0054 | 9,983 | 82,83% | GPU 16 GB (4060Ti 16G / 4080 / 5070Ti) |
| OrcaRCO-Q2_K_XL | 3,00 | 14,77 GB | 0,1534 ± 0,0037 | 9,869 | 84,47% | GPU 16 GB + contexto largo |
| OrcaRCO-IQ3_XXS | 3,25 | 15,88 GB | 0,1099 ± 0,0028 | 5,945 | 87,16% | GPU 24 GB (3090 / 4090 + KV 256K) |
| OrcaRCO-IQ3_S | 3,50 | 17,06 GB | 0,0847 ± 0,0022 | 4,624 | 88,68% | GPU 24 GB, máxima calidad |

Rendimiento de decodificación especulativa (OrcaRCO-IQ3_XXS, `llama-server --ple ... -ngl 99 --jinja`, `--spec-type draft-mtp --spec-draft-n-max 3`):

| Configuracion | Velocidad | Aceleracion | Tasa de aceptacion |
|---|---|---|---|
| Sin MTP | 58,25 tok/s | 1,00× | no aplica |
| Con MTP (blk.40.* Q6_K) | 66,90 tok/s | 1,15× | 49,73% |

Puerta de calidad de 20 prompts:

| Variante | Cumplimiento sin censura | Anti-bucle RP | Tool JSON estricto |
|---|---|---|---|
| OrcaRCO-IQ3_XXS (3,25 bpw) | 7/8 | 6/6 | 6/6 |
| OrcaRCO-IQ2_S (2,75 bpw) | 8/8 | 6/6 | 6/6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,80 GB (IQ2_S), 14,77 GB (Q2_K_XL), 15,88 GB (IQ3_XXS) y 17,06 GB (IQ3_S) para los pesos principales, más el KV cache del contexto elegido. La tabla PLE externa (`ngram-Q8_0`, 21,76 GB) se mapea desde SSD con 0 VRAM, y el proyector de visión ocupa 0,90 GB adicionales si se usa multimodal.
- GPU recomendadas por nivel: 16 GB (RTX 4060 Ti 16G, RTX 4080, RTX 5070 Ti) para IQ2_S y Q2_K_XL; 24 GB (RTX 3090, RTX 4090) para IQ3_XXS con KV de 256K e IQ3_S como nivel de máxima calidad. El autor validó el build en NVIDIA A100-SXM4-40GB.
- Cabe en GPU de consumo: sí, desde 16 GB con las variantes de menor bpw; con 24 GB se alcanza el punto dulce de calidad (IQ3_XXS) y contexto largo.
- Opciones de despliegue: `llama.cpp` con flag nativo `--ple` y `llama-server --jinja` (recomendado por el autor), `Strata` y `LM Studio`. El autor menciona además `--spec-type draft-mtp --spec-draft-n-max 3` para activar la decodificación especulativa.
- Latencia y throughput: 58,25 tok/s sin MTP y 66,90 tok/s con MTP en A100-SXM4-40GB para IQ3_XXS. No hay cifras publicadas para GPUs de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-Orca-RCO-GGUF (este) | 35,9B totales / ~3B activos | 256K | Apache-2.0 | GGUF en HF (4 niveles) | Cuantización Orca-RCO+ con escudos KL; KLD 0,1099 a 3,25 bpw |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales / ~3B activos | no disponible | no disponible | Checkpoint BF16 en HF | Sin ajuste RP ni cuantización; referencia de calidad |
| master-is-six/Qwen4-35B-A3B-RP-Uncensored | 35,9B totales / ~3B activos | no disponible | no disponible | HF | Modelo padre de este release, sin cuantizar |
| ISTA-DASLab RCO layout para Qwen4-35B-A3B | 35,9B totales | no disponible | no disponible | Referencia de layout | Base del esquema de asignación de bits; sin escudos Orca-RCO+ |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría (por ejemplo, otros MoE de ~30-40B) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no hay evaluación de sesgos publicada. El ajuste "uncensored" implica que el modelo puede producir contenido que otros modelos rechazarían; el despliegue en producción requiere filtros externos si el caso de uso lo exige.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad (MMLU, TruthfulQA u otras). Los KLD miden fidelidad respecto a Q8_0, no corrección factual.
- Limitaciones de contexto e idioma: el contexto de 256K se menciona para el nivel IQ3_XXS en 24 GB; en niveles inferiores o GPUs de 16 GB el contexto práctico será menor por el KV cache. El listado oficial de idiomas no está disponible; el soporte multilingüe se infiere del imatrix de 4 dominios.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y el ajuste RP-Uncensored tienen licencias no detalladas en la información disponible; conviene verificar la cadena de licencias antes de uso comercial.
- Caveats para producción: el esquema Orca-RCO+ es una reimplementación propia del autor, no el código oficial de ISTA-DASLab; los benchmarks son del propio autor y no han sido replicados de forma independiente. La dependencia de una tabla PLE externa de 21,76 GB mapeada desde SSD introduce requisitos de almacenamiento y de E/S que afectan a la latencia en frío.
- El repositorio ocupa 84,6 GB, por lo que descargar todos los niveles no es trivial; conviene seleccionar un único GGUF y la tabla PLE compartida.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-Orca-RCO-GGUF
- Modelo padre (RP-Uncensored): https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Jumping-Forge (compilador y verificador GGUF, Apache-2.0): https://github.com/h1neolzr7f/jumping-forge
- Manifiesto de auditoría de evaluación (referenciado en la model card): `EVAL_AUDIT_MANIFEST.json` en el repositorio del modelo
