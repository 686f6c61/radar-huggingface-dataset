# LiamCarter/Qwen2.5-7B-GRASPrune-50pct-20261214

## Resumen

Qwen2.5-7B-GRASPrune-50pct-20261214 es un derivado podado estructuralmente de Qwen/Qwen2.5-7B, publicado por el usuario LiamCarter en Hugging Face. Sobre el checkpoint base se ha aplicado GRASPrune con una tasa nominal de poda del 50%, reduciendo las dimensiones de las capas del transformer original. El proceso de poda se ejecuto el 14 de diciembre de 2026 y duro 644 segundos, segun los registros del autor.

El modelo se distribuye como un state dictionary en safetensors con metadatos de GRASPrune por capa, acompanado de un fichero `meta.json` con las dimensiones resultantes y de `provenance.json` con la revision exacta del modelo base utilizada. No es un checkpoint cargable directamente con `AutoModelForCausalLM`: requiere una utilidad externa de reconstruccion (`rebuild.load_pruned_model`) y un snapshot local de Qwen2.5-7B.

Su relevancia es metodologica: sirve como linea base reproducible de poda estructurada al 50% sobre un modelo de 7B ampliamente conocido, util para investigacion en compresion de modelos. No incluye evaluaciones publicadas ni datos de rendimiento tras la poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivado de Qwen2.5-7B con poda estructural GRASPrune al 50% nominal |
| Parametros totales | No disponible (el checkpoint base tiene ~7.6B; el recuento exacto tras la poda no se publica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen2.5-7B, 131.072 tokens, no verificada en el derivado) |
| Tipos de cuantizacion | No disponible (solo se distribuye en bfloat16/safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`pruned_state_dict.safetensors`) con metadatos por capa; requiere reconstruccion con utilidad GRASPrune |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only con atencion por grupos de consultas (GQA), RoPE y normalizacion RMSNorm, entrenado por Alibaba Qwen con un corpus multilingue de gran escala. Sobre ese checkpoint se aplica GRASPrune, un metodo de poda estructural que elimina canales o dimensiones completas de las capas y registra metadatos por capa para permitir la reconstruccion de la topologia podada.

No se ha realizado un fine-tuning posterior a la poda segun la model card: el checkpoint es el resultado directo del proceso de poda (644 segundos de ejecucion el 14 de diciembre de 2026). No se documentan datos de entrenamiento adicionales, tecnicas de RLHF/DPO propias ni innovaciones como decodificacion especulativa. La carga requiere Transformers 4.51.0, el modulo Python externo GRASPrune y un snapshot local del base en la revision indicada en `provenance.json`.

## Capacidades

- Generacion de texto autoregresiva, heredada del checkpoint base Qwen2.5-7B (capacidad no verificada tras la poda).
- Razonamiento, codigo y matematicas: capacidades del base, sin evaluacion publicada en el derivado.
- Soporte de tool calling / function calling: no documentado en el derivado.
- Soporte de agentes y razonamiento multi-paso: no documentado en el derivado.
- Capacidades multilingues: no documentadas; los idiomas del derivado figuran como no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Carga mediante utilidad de reconstruccion GRASPrune con metadatos por capa.

## Casos de uso

- Investigacion en compresion de modelos: linea base reproducible de poda estructurada al 50% sobre Qwen2.5-7B para comparar metodos de poda (magnitud, Wanda, SparseGPT, GRASPrune) bajo el mismo protocolo.
- Estudio de degradacion por poda: medir la caida de perplejidad, MMLU o HumanEval al reducir dimensiones de capa, usando el base sin podar como referencia.
- Experimentos de recuperacion tras poda: aplicar fine-tuning ligero o destilacion sobre el checkpoint podado para evaluar cuanto rendimiento se recupera.
- Analisis de eficiencia computacional: comparar latencia, memoria y throughput del modelo podado frente al base en un mismo hardware.
- Prototipado de pipelines de inferencia con checkpoints no estandar: validar el flujo de reconstruccion (`load_pruned_model`, `meta.json`, `provenance.json`) antes de integrarlo en un entorno de evaluacion.
- Docencia y formacion: ilustrar el impacto de la poda estructural en un modelo de 7B conocido, con trazabilidad completa del proceso (fechas, duracion, revision base).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia del base Qwen2.5-7B en bfloat16, ~15-16 GB de pesos; el derivado podado al 50% nominal deberia reducir esa cifra, pero el recuento exacto de parametros no se publica.
- GPU recomendadas: no especificadas por el autor. Por tamano del base, A100 40/80 GB, H100 80 GB o L40S para bfloat16 sin cuantizar.
- GPU de consumo: probable en RTX 4090 (24 GB) si el checkpoint podado cabe en bfloat16; no confirmado. No hay versiones GGUF para llama.cpp ni Ollama.
- Opciones de despliegue: carga via Transformers 4.51.0 con la utilidad GRASPrune y snapshot local del base. No hay soporte documentado para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-GRASPrune-50pct | No disponible (base ~7.6B, podado 50% nominal) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, requiere reconstruccion GRASPrune |
| Qwen/Qwen2.5-7B | ~7.6B | 131.072 tokens | Benchmarks publicados por Qwen | Apache 2.0 | Hugging Face, carga estandar con Transformers |
| Qwen/Qwen2.5-7B-Instruct | ~7.6B | 131.072 tokens | Benchmarks publicados por Qwen | Apache 2.0 | Hugging Face, carga estandar con Transformers |
| Derivados podados de Qwen2.5-7B (comunidad) | Variable | Variable | Habitualmente sin publicar | Apache 2.0 | Hugging Face, formatos variables |

## Limitaciones y advertencias

- No es un checkpoint cargable directamente con `AutoModelForCausalLM`: exige la utilidad externa GRASPrune, `meta.json` y un snapshot local de Qwen2.5-7B en la revision de `provenance.json`.
- No se publican evaluaciones de rendimiento tras la poda; la degradacion respecto al base es desconocida.
- El recuento exacto de parametros y la arquitectura resultante no se detallan; solo se indica una tasa nominal del 50%.
- La model card esta parcialmente en chino e ingles; no hay documentacion en castellano.
- Riesgo de alucinacion y sesgos: heredados del base Qwen2.5-7B y potencialmente amplificados por la poda; no cuantificados.
- Sin datos de idiomas soportados en el derivado; no asumir el multilingueismo del base sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se presenta como linea base de investigacion, sin garantias de calidad para produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni soporte documentado.
- No hay versiones cuantizadas (GGUF, AWQ, GPTQ) ni integracion con motores de inferencia habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiamCarter/Qwen2.5-7B-GRASPrune-50pct-20261214
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Metadatos de poda: https://huggingface.co/LiamCarter/Qwen2.5-7B-GRASPrune-50pct-20261214/blob/main/provenance.json
- Checksums: https://huggingface.co/LiamCarter/Qwen2.5-7B-GRASPrune-50pct-20261214/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/LiamCarter/Qwen2.5-7B-GRASPrune-50pct-20261214/blob/main/LICENSE
