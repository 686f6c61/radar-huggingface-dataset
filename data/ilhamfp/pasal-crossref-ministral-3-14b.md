# ilhamfp/Pasal-CrossRef-Ministral-3-14B

## Resumen

Pasal-CrossRef-Ministral-3-14B es un adaptador LoRA de tipo PEFT publicado por el usuario ilhamfp sobre el modelo base mistralai/Ministral-3-14B-Instruct-2512-BF16 de Mistral AI. Su proposito es muy concreto: extraer de forma estructurada las referencias cruzadas entre articulos de la legislacion indonesia (los denominados "Pasal"), emitiendo JSON validado contra un esquema que clasifica cada vinculo legal (merujuk, mengubah, mencabut, mengubah_sebagian, mencabut_sebagian) junto con una cita textual exacta ("evidence") verificada de forma determinista.

El adaptador se entrena con la herramienta White Circle Halo 1.3.1 sobre una unica GPU H200, aplicando LoRA exclusivamente a las capas del language_model (r=64, alpha=128) y excluyendo el torre de vision Pixtral y el proyector multimodal del modelo base. El resultado es un adaptador BF16 de unos 488 MB y 560 tensores, aproximadamente 55 veces mas pequeno que los pesos completos del modelo base (27 GB), lo que lo hace muy ligero de distribuir y desplegar.

La relevancia del modelo reside en su dominio de aplicacion: el corpus legal indonesio (226.798 regulaciones indexadas en Pasal.id) y su rendimiento declarado frente a baselines frontier evaluados via OpenRouter. Segun el autor, supera a GPT-4.1, Claude Haiku 4.5, DeepSeek V3.2 y Mistral Large 2512 en la tarea de extraccion de referencias cruzadas sobre un benchmark post-cutoff de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral Ministral 3) con adaptador LoRA PEFT |
| Parametros totales | No disponible (adaptador de 487.672.408 bytes; modelo base de 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador publicado en BF16; el base admite las cuantizaciones habituales de Mistral) |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral-3-14B-Instruct-2512-BF16, un transformer decoder-only de Mistral AI con torre de vision Pixtral. El LoRA se restringe mediante regex a las capas `language_model.layers.N` (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj), con `lora_r=64`, `lora_alpha=128` y `lora_dropout=0.0`. Esto garantiza que no se adaptan los pesos de vision, el proyector multimodal ni los embeddings atados, y que el adaptador contiene exactamente 560 tensores BF16 con SHA-256 verificado.

El entrenamiento se realizo con White Circle Halo 1.3.1 sobre una GPU H200, con una etapa de seleccion por dev-set y una etapa 2 de DPO balanceado combinada con una ablacion de pila exacta `r=96`. El dataset de entrenamiento (ilhamfp/PasalCrossRef-Train-ID) congela leyes promulgadas hasta 2024, mientras que el benchmark (ilhamfp/PasalCrossRef-Bench-2026) se construye con legislacion posterior al corte, con 487 articulos y 416 familias disjuntas, para evitar fuga de datos. La evaluacion se hace con 3 semillas (42/43/44), BF16, batch_size=32, temperatura 0.2, top_p 0.95 y top_k 64.

## Capacidades

- Extraccion estructurada de referencias cruzadas legales en articulos indonesios, con salida JSON validada contra esquema.
- Clasificacion de tipos de vinculo legal: merujuk, mengubah, mencabut, mengubah_sebagian, mencabut_sebagian.
- Generacion de citas textuales exactas ("evidence") verificables de forma determinista contra el texto fuente.
- Procesamiento de bloques `Mengingat`, `Ketentuan Penutup` y `Pasal Perubahan` ademas del articulo individual.
- Capacidades heredadas del modelo base Ministral 3 14B Instruct: generacion de texto, razonamiento, codigo y matematicas (no evaluadas especificamente en este adaptador).
- Soporte multilingue limitado a indonesio e ingles segun la model card.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Indexacion legal automatizada: procesar el catalogo de 226.798 regulaciones de Pasal.id y generar el grafo de referencias cruzadas entre articulos, sustituyendo el regex web actual que obtiene solo 21,86% de exactitud grounded.
- Publicacion de enlaces verificados: usar la cita "evidence" y la validacion determinista para publicar solo vinculos con respaldo textual, reduciendo enlaces erroneos (83,8 por 1k frente a 847,3 del regex web).
- Deteccion de derogaciones y modificaciones: identificar vinculos operativos de tipo mencabut y mengubah que el regex web no detecta (263,5 por 1k frente a 0,0), utiles para mantener la vigencia normativa al dia.
- Asistencia a juristas y estudiantes de derecho indonesio: dado un articulo, devolver automaticamente las normas relacionadas y su fundamento textual para revision humana.
- Auditoria de consistencia normativa: detectar articulos que citan normas derogadas o modificadas y alertar sobre posibles incoherencias en el ordenamiento.
- Pipeline de ingestion documental: integrar el adaptador en flujos ETL que parsean PDFs o HTML de boletines oficiales y necesitan normalizar referencias entre leyes.
- Investigacion juridica comparada: construir datasets de relaciones entre normas para analisis empirical del derecho indonesio.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre PasalCrossRef-Bench-2026 (test_gold, n=334; 3 semillas). Las metricas no estan verificadas de forma independiente.

| Sistema | GrndEM | SemEM | Micro-F1 | Hard EM | reserve_gold (n=105) | firecrawl_live (n=48) | Combined 487 GrndEM | Enlaces rotos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pasal.id web regex | 21,86% | 21,86% | 13,17% | 12,31% | 20,00% | 41,67% | 23,41% | 91 |
| OpenRouter ministral-14b-2512 | 52,99% | 59,88% | 72,45% | 41,03% | 60,95% | 68,75% | 56,26% | 27 |
| Ministral-3-14B base local (3 semillas) | 54,59% | 63,67% | 73,40% | 40,85% | 57,78% | 74,31% | 57,22% | 94 |
| OpenRouter deepseek-v3.2 | 63,77% | 68,86% | 78,91% | 57,95% | 69,52% | 72,92% | 65,91% | 4 |
| OpenRouter mistral-large-2512 (675B) | 65,27% | 70,06% | 78,45% | 52,82% | 64,76% | 77,08% | 66,32% | 35 |
| OpenRouter gpt-4.1 | 70,36% | 72,75% | 84,78% | 63,08% | 71,43% | 85,42% | 72,07% | 2 |
| upgraded_regex_v3 | 72,46% | 72,46% | 84,96% | 60,00% | 74,29% | 79,17% | 73,51% | 0 |
| OpenRouter claude-haiku-4.5 | 72,75% | 75,75% | 83,17% | 63,08% | 78,10% | 77,08% | 74,33% | 18 |
| **Pasal-CrossRef-Ministral-3-14B** | **88,92%** | **92,22%** | **94,55%** | **82,56%** | **92,06%** | **89,58%** | **89,66%** | **0** |

Bootstrap agrupado por familia legal (test_gold, 301 familias, B=5.000): +34,33 pp [+29,41; +39,34] frente al base local (133W/198T/3L, p=0,0000); +35,93 pp frente a ministral-14b-2512; +23,65 pp frente a mistral-large-2512; +25,15 pp frente a deepseek-v3.2; +18,56 pp frente a gpt-4.1; +16,17 pp frente a claude-haiku-4.5; +16,47 pp frente a upgraded_regex_v3.

## Requisitos de hardware

- El adaptador pesa unos 488 MB en BF16, pero requiere cargar el modelo base Ministral-3-14B-Instruct-2512-BF16 (27 GB en BF16) para inferencia.
- VRAM estimada: aproximadamente 28-30 GB en BF16 para pesos mas overhead de activaciones; en cuantizacion 4-bit puede reducirse a unos 8-10 GB, aunque no se documentan cuantizaciones oficiales del adaptador.
- GPU recomendadas: H200 (usada en entrenamiento), A100 80GB, H100 80GB. En consumer, una RTX 4090 (24 GB) no cabe en BF16 completo, pero podria ejecutar el base en 4-bit.
- Opciones de despliegue: vLLM, TGI y llama.cpp mediante conversion del base a GGUF y aplicacion del adaptador; el autor menciona despliegue via OpenRouter en los baselines, no para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GrndEM (bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasal-CrossRef-Ministral-3-14B | 14B (base) + LoRA | No disponible | 88,92% | Apache-2.0 | Hugging Face, adaptador PEFT |
| Ministral-3-14B-Instruct base | 14B | No disponible | 54,59% | Mistral (no disponible en la ficha) | Hugging Face |
| Mistral Large 2512 | 675B | No disponible | 65,27% | Mistral (no disponible) | OpenRouter |
| GPT-4.1 | No disponible | No disponible | 70,36% | Propietaria | OpenRouter |
| Claude Haiku 4.5 | No disponible | No disponible | 72,75% | Propietaria | OpenRouter |

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en extraccion de referencias cruzadas legales indonesias; no es un modelo generalista y su uso fuera de ese dominio degradara su rendimiento.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo `verified: false` en el model-index).
- El benchmark se construye sobre legislacion posterior a 2024, pero el rendimiento puede no generalizar a otros paises, idiomas o tradiciones juridicas.
- Sesgos conocidos no documentados en la informacion disponible.
- Riesgo de alucinacion en la cita "evidence": aunque se valida de forma determinista contra el texto fuente, el modelo podria generar citas invalidas que el validador rechace, produciendo falsos negativos.
- La licencia Apache-2.0 aplica al adaptador; conviene verificar la licencia del modelo base Ministral-3-14B antes de uso comercial.
- El adaptador excluye el torre de vision, por lo que no procesa imagenes aunque el base sea multimodal.
- La fecha de creacion (2026-12-13) y el benchmark post-cutoff 2026 indican un contexto temporal que debe tenerse en cuenta al evaluar su vigencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilhamfp/Pasal-CrossRef-Ministral-3-14B
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Demo interactiva: https://huggingface.co/spaces/ilhamfp/PasalCrossRef-Ministral
- Dataset de entrenamiento: https://huggingface.co/datasets/ilhamfp/PasalCrossRef-Train-ID
- Benchmark: https://huggingface.co/datasets/ilhamfp/PasalCrossRef-Bench-2026
- Pasal.id: https://pasal.id
