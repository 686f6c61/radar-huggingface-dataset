# MistVVK/Qwen4-35B-A3B-MIX1

## Resumen

Qwen4-35B-A3B-MIX1 es una familia de cuantizaciones de precisión mixta (formato propietario `.mix`) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario MistVVK. No es un modelo entrenado desde cero, sino una reempaquetación determinista del modelo Qwen con asignación de bits por experto y por ranura, pensada para ejecutarse en el runtime XeStrata. El objetivo es ofrecer alternativas de tamaño reducido (de 10,40 a 26,96 GiB de cuerpo) que conserven la calidad del profesor BF16 mejor que los GGUF dinámicos de Unsloth en el mismo rango de tamaño.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización poco habitual (trellis con transformada de Walsh-Hadamard y Viterbi, más GPTQ con act-order de Hessiano completo); por otro, advierte de que se trata de artefactos muy específicos de un runtime externo, sin métricas de benchmarks de tarea publicadas y con un repo de 0 GB en el momento de la consulta.

El modelo base Qwen4-35B-A3B es un transformer MoE de 35B parámetros totales con aproximadamente 3B activos, según la nomenclatura del ID. Los detalles de arquitectura del base (número de capas, dimensión, cabezas de atención) no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda la del base Qwen4-35B-A3B); cuantización trellis IQR-V4 con GPTQ de Hessiano completo |
| Parametros totales | ~35B (según nomenclatura del ID); no confirmado en la model card |
| Parametros activos | ~3B (según nomenclatura del ID); no confirmado en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cinco tiers `.mix`: mix-xl (~6,34 bpw MoE, i8 dense), mix-l (~4,20 bpw, i8), mix-m (~3,30 bpw, u6), mix-s (~2,60 bpw, u5), mix-xs (~2,10 bpw, u4); PLE externo en IQ4_NL GGUF |
| Idiomas soportados | en, ja, zh, ko, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.mix` (RAD v2) + GGUF externo para la tabla PLE; no safetensors, no GGUF del cuerpo completo |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 40 capas y 256 expertos enrutados por capa (10.240 expertos en total, según la tabla de asignación de bits). La cuantización MIX1 v1 combina el layout de contenedor RAD v2 con codificaciones trellis IQR-V4 calculadas por MAD: transformada de Walsh-Hadamard Sylvester de 128 puntos (`fwht128`) seguida de Viterbi con tail-biting sobre la función `val = bytesum(((st * A + B) & 0x3F3F3F3F)) - 126` con anchura de estado `L = 12`. La calibración usa GPTQ con act-order de Hessiano completo.

La asignación de precisión es por experto y por ranura (`GU` para `gate_up`, `DN` para `down_proj`), resuelta contra estadísticas reales de routing de la Pass 1 (`pi`, `n_eff` y energía por capa), priorizando `down_proj` sobre `gate_up`. Las geometrías sensibles (normas, routers, Hyper-Connections, indexadores QSA, parámetros conv/state de GDN y proyecciones PLE de la capa 1) se mantienen en BF16/F32 sin pérdida; embeddings y `lm_head` usan i8 con escalas Group128 en BF16. Cada `.mix` embebe el tokenizer BPE de HF validado (248.077 tokens, `chat_template.jinja`) y el perfil de routing de Pass 1. No se especifican datos de entrenamiento del base (número de tokens, composición, RLHF/DPO).

## Capacidades

- Generación de texto multilingüe en en, ja, zh, ko y fr.
- Razonamiento y matemáticas: el benchmark reporta KL bajo en `math_reason` para todos los tiers.
- Generación de código: KL bajo en `code` en todos los tiers, con especial buen resultado en mix-xl y mix-l.
- Uso estructurado de herramientas: el benchmark incluye una categoría `structured_tool`, aunque con KL más alto que el resto de dominios.
- Conversación multi-turno: el benchmark incluye `en_chat` y `ja_multi`.
- No se documentan capacidades de visión, audio, thinking mode ni agentes multi-paso en la información disponible.

## Casos de uso

- Despliegue en GPUs de consumo con memoria limitada: el tier mix-xs (10,40 GiB) o mix-s (12,44 GiB) permiten servir un MoE de ~35B en tarjetas de 16-24 GB usando el runtime XeStrata, manteniendo KL inferior al GGUF IQ2_XS/IQ1_M de tamaño comparable.
- Servicio de chat multilingüe en japonés: mix-xl reduce el KL en `ja_multi` un 25-43% frente a GGUF de Unsloth del mismo tamaño, lo que lo hace adecuado para asistentes conversacionales en japonés donde la fidelidad al profesor importa.
- Generación de código en pipelines internos: mix-l (18,93 GiB) ofrece KL de 0,0547 en `code`, mejor que UD-Q4_K_XL (0,0579) con menor tamaño; útil para autocompletado y revisión en CI/CD.
- Razonamiento matemático con recursos ajustados: mix-m (15,23 GiB) obtiene KL de 0,0215 en `math_reason`, mejor que UD-Q2_K_XL (0,0385) con tamaño similar.
- Evaluación comparativa de técnicas de cuantización: los cinco tiers con sus SHA-256 permiten reproducir experimentos de KL/PPL frente al profesor BF16 en el split `eval` de 6.483 posiciones.
- Investigación en asignación de bits por experto: la tabla de asignación por línea (u2-u6/i8 por experto y ranura) sirve como referencia para estudiar el impacto de la precisión diferenciada en MoE.
- Uso estructurado con herramientas en entornos controlados: aunque el KL en `structured_tool` es el más alto de todos los dominios, mix-xl (0,3244) sigue siendo mejor que UD-Q6_K (0,3888) en ese eje.

## Benchmarks y rendimiento

Evaluación sobre 6.483 posiciones de next-token del split `eval` (12 documentos, 5 dominios), profesor BF16 con `teacher_ppl = 13,3394`.

| Modelo | Formato | Cuerpo (GiB) | KL ↓ | PPL | Top-1 ↑ | ja_multi KL | en_chat KL | code KL | math_reason KL | structured_tool KL |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| UD-Q6_K | GGUF | 27,18 | 0,07510 | 13,349 | 92,69% | 0,0394 | 0,0349 | 0,0423 | 0,0069 | 0,3888 |
| mix-xl | MIX1 | 26,96 | 0,06379 | 13,369 | 93,18% | 0,0296 | 0,0391 | 0,0304 | 0,0055 | 0,3244 |
| UD-Q4_K_XL | GGUF | 23,02 | 0,09785 | 13,337 | 90,78% | 0,0638 | 0,0554 | 0,0579 | 0,0110 | 0,4420 |
| UD-IQ4_XS | GGUF | 19,11 | 0,10814 | 13,174 | 89,63% | 0,0875 | 0,0607 | 0,0633 | 0,0161 | 0,4443 |
| mix-l | MIX1 | 18,93 | 0,08620 | 13,053 | 91,08% | 0,0550 | 0,0577 | 0,0547 | 0,0098 | 0,3619 |
| mix-m | MIX1 | 15,23 | 0,14307 | 13,359 | 88,45% | 0,1008 | 0,0938 | 0,0830 | 0,0215 | 0,5904 |
| UD-Q2_K_XL | GGUF | 15,05 | 0,18518 | 11,878 | 86,07% | 0,1768 | 0,1207 | 0,1042 | 0,0385 | 0,6451 |
| mix-s | MIX1 | 12,44 | 0,19855 | 13,204 | 84,99% | 0,1858 | 0,1847 | 0,1059 | 0,0387 | 0,5640 |
| UD-IQ2_XS | GGUF | 12,06 | 0,29863 | 11,027 | 81,72% | 0,3220 | 0,1719 | 0,1803 | 0,0600 | 0,9890 |
| mix-xs | MIX1 | 10,40 | 0,29592 | 13,501 | 81,14% | 0,2987 | 0,2755 | 0,1634 | 0,0736 | 0,7614 |
| UD-IQ1_M | GGUF | 10,08 | 0,41697 | 10,509 | 77,87% | 0,5120 | 0,2644 | 0,2441 | 0,1019 | 1,1540 |

No se han publicado resultados en benchmarks de tarea estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el cuerpo `.mix` más el PLE externo compartido de 10,73 GiB. mix-xs ≈ 21,1 GiB totales; mix-s ≈ 23,2 GiB; mix-m ≈ 26,0 GiB; mix-l ≈ 29,7 GiB; mix-xl ≈ 37,7 GiB. Hay que añadir el espacio de activaciones y KV cache, no cuantificado en la información disponible.
- GPU recomendadas: para mix-xl, A100 80 GB o H100; para mix-l y mix-m, A100 40 GB o RTX 6000 Ada 48 GB; para mix-s y mix-xs, RTX 4090 24 GB o L40S 48 GB, con margen ajustado por el PLE externo.
- Cabe en GPU de consumo: sí, mix-xs y mix-s en RTX 4090 24 GB si se deja espacio mínimo para KV cache; mix-m en adelante requiere 32 GB o más.
- Opciones de despliegue: exclusivamente el runtime XeStrata (repositorio `MistVVK/XeStrata`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con el formato `.mix`; el PLE externo sí es un GGUF estándar IQ4_NL.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MIX1 (mix-xl/l/m/s/xs) | ~35B totales, ~3B activos | No disponible | `.mix` + GGUF PLE | Apache 2.0 | HF, runtime XeStrata |
| Qwen4-35B-A3B BF16 (base) | ~35B totales, ~3B activos | No disponible | safetensors | Apache 2.0 | HF |
| Unsloth UD-Q6_K / Q4_K_XL / IQ4_XS / Q2_K_XL / IQ2_XS / IQ1_M | ~35B totales, ~3B activos | No disponible | GGUF | Apache 2.0 (heredada) | HF, llama.cpp/Ollama/vLLM |

La comparativa se limita al eje de calidad de cuantización (KL, PPL, Top-1) frente a los GGUF dinámicos de Unsloth; no hay datos de benchmarks de tarea que permitan comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Formato propietario `.mix`: solo se ejecuta en XeStrata. No es compatible con llama.cpp, vLLM, Ollama, TGI ni transformers estándar, lo que limita su uso en producción fuera de ese runtime.
- Repo de 0 GB en el momento de la consulta: los archivos listados en la model card (26,96 GiB, 18,93 GiB, etc.) no están presentes en el repositorio, por lo que la descarga no es viable actualmente.
- Sin benchmarks de tarea (MMLU, HumanEval, GSM8K): solo hay métricas de fidelidad al profesor (KL, PPL, Top-1) sobre un split `eval` de 6.483 posiciones. No se puede inferir rendimiento en tareas reales.
- PPL no monótona: en varios tiers la PPL frente al profesor empeora (mix-l -2,15%, mix-xs +1,21%) aunque el KL mejore; no usar PPL como única métrica de calidad.
- `structured_tool` es el dominio con mayor KL en todos los tiers (0,3244-0,7614): el uso de herramientas empeora notablemente en cuantizaciones bajas.
- Idiomas: solo en, ja, zh, ko, fr. No se declara castellano; el rendimiento en español no está evaluado y podría degradarse.
- Licencia Apache 2.0 heredada del base, pero la licencia del runtime XeStrata y del formato `.mix` no se detalla en la información disponible; verificar antes de uso comercial.
- Riesgo de alucinación y sesgos del base no documentados en la model card.
- Contexto máximo no especificado; no se puede planificar su uso en conversaciones de contexto largo sin confirmación.
- El PLE externo de 10,73 GiB se comparte entre todos los tiers y debe descargarse aparte; su ausencia impide la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MistVVK/Qwen4-35B-A3B-MIX1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime XeStrata: https://github.com/MistVVK/XeStrata
- Repositorio de herramientas de evaluación (`eval_compare.py`): https://github.com/MistVVK/llm-weight-tools
- Imagen de benchmark KL Pareto: https://huggingface.co/MistVVK/Qwen4-35B-A3B-MIX1/blob/main/benchmark_kl_pareto.jpg
