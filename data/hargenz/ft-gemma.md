# HargenZ/ft-gemma

## Resumen

`ft-gemma` (HargenZ/ft-gemma) es un ajuste fino (fine-tuning) del modelo `google/gemma-4-26B-A4B-it`, un transformer de tipo Mixture-of-Experts (MoE) con 25.805.936.206 parámetros totales, desarrollado por el usuario HargenZ para la competición White Circle Halo (track `ft-gemma`). El modelo está especializado en la predicción de resultados de ensayos clínicos (forecasting de outcomes) a partir de preguntas formuladas en inglés sobre protocolos y NCT IDs.

La relevancia del modelo radica en que demuestra que un ajuste fino selectivo sobre un modelo base abierto de 26B parámetros puede mejorar sustancialmente el rendimiento en una tarea de dominio muy específico (predicción de resultados de ensayos clínicos) con un coste de entrenamiento muy reducido: 47,63 minutos en 8×H100 actualizando 115 módulos objetivo, manteniendo intactos los 90 shards del router MoE. El checkpoint seleccionado (`soup/merged`) eleva la precisión en 773 preguntas held-out de 2026 del 54,46% al 72,32% (+17,85 puntos, IC 95% +10,88 a +24,79).

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors, y está orientado exclusivamente a uso de investigación. No debe emplearse como consejo médico ni tiene validación clínica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), basado en `google/gemma-4-26B-A4B-it` |
| Parámetros totales | 25.805.936.206 |
| Parámetros activos | No disponible (el sufijo A4B del modelo base sugiere ~4B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 51,6 GB |
| Modelo base | google/gemma-4-26B-A4B-it |
| Pipeline | text-generation |
| Descargas | 56 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `google/gemma-4-26B-A4B-it`, un transformer con capas Mixture-of-Experts (MoE) de 26B parámetros totales. El ajuste fino se realizó con el framework Halo (https://github.com/whitecircle/halo) sobre el checkpoint `soup/merged`, actualizando 115 módulos objetivo y dejando los 90 shards del router MoE byte-idénticos al modelo base. El entrenamiento completo consumió 47,63 minutos en 8×H100.

El autor indica que se partió inicialmente de `google/medgemma-2-26B-A4B-it` (publicado el 2026-12-03), pero se cambió al base `google/gemma-4-26B-A4B-it` (con corte de pre-entrenamiento declarado en enero de 2025) porque el primero se publicó después de las fechas de los outcomes de 2026 que se querían predecir, lo que habría introducido fuga de información temporal. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El conjunto de entrenamiento consta de 33.233 filas y el de evaluación de 1.630 filas, con una auditoría que reporta 0 solapamientos exactos de prompt, protocolo, NCT ID y alias-group entre ambos.

## Capacidades

- Generación de texto y respuesta conversacional en inglés.
- Predicción de outcomes de ensayos clínicos (forecasting) a partir de preguntas sobre protocolos y NCT IDs.
- Razonamiento de dominio clínico orientado a la tarea de forecasting.
- Soporte de tool calling / function calling: el benchmark BFCL sube del 70,83% al 93,75% tras el ajuste fino.
- Capacidades generales de matemáticas (GSM8K), seguimiento de instrucciones (IFEval) y conocimiento multidisciplinar (MMLU-Pro), aunque con degradación en algunas de ellas.
- Capacidades multilingües limitadas al inglés, según la tarjeta del modelo.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- **Predicción de resultados de ensayos clínicos en fase de diseño**: el modelo puede recibir la descripción de un protocolo y un NCT ID y estimar el outcome binario (éxito/fracaso), útil para priorizar carteras de investigación con 72,32% de precisión en el conjunto held-out de 2026.
- **Análisis retrospectivo de carteras clínicas**: para evaluar qué ensayos históricos habrían sido clasificados correctamente, con 0 solapamientos train-test auditados que respaldan la validez del ejercicio.
- **Asistencia a equipos de investigación traslacional**: como herramienta de exploración para generar hipótesis sobre probabilidad de éxito de un ensayo antes de invertir en fases costosas, siempre con supervisión humana.
- **Integración en pipelines de agentes con tool calling**: el BFCL de 93,75% permite encadenar el modelo con herramientas externas (bases de datos de ClinicalTrials.gov, calculadoras de potencia estadística) en flujos multi-paso.
- **Generación de resúmenes estructurados de protocolos**: el modelo puede transformar descripciones largas de ensayos en campos estructurados (fase, tamaño de muestra, endpoint primario) para alimentar sistemas de gestión de cartera.
- **Evaluación comparativa de modelos en competiciones de forecasting**: sirve como referencia reproducible para otros equipos que participen en el track `ft-gemma` de White Circle Halo, dado que el autor publica el comando de evaluación y los receipts por semilla.
- **Investigación académica sobre ajuste fino selectivo de MoE**: el hallazgo de que actualizar 115 módulos sin tocar los 90 shards del router mantiene la capacidad general del modelo es un caso de estudio replicable.

## Benchmarks y rendimiento

Resultados verificados en 2026 sobre el checkpoint `soup/merged`:

| Benchmark | Base | Fine-tuned | Delta |
|---|---|---|---|
| Pooled 773 preguntas held-out 2026 (274 ensayos, 3 semillas) | 54,46% | 72,32% | +17,85 pp (IC 95% +10,88 a +24,79) |
| Summer 2026 binario (268 preguntas), macro-F1 | 58,43% | 72,12% | +13,69 pp (IC 95% −0,10 a +28,04) |
| Fall 2026 binario (436 preguntas), macro-F1 | 48,82% | 68,60% | +19,78 pp |
| GSM8K (400 preguntas) | 99,00% | 90,67% | −8,33 pp |
| IFEval (400 preguntas) | 94,17% | 92,50% | −1,67 pp |
| BFCL (400 preguntas) | 70,83% | 93,75% | +22,92 pp |
| MMLU-Pro (400 preguntas) | 8,57% | 15,71% | +7,14 pp |
| Agregado de habilidades generales (400 preguntas) | 60,75% | 65,42% | +4,67 pp |

Notas del autor: el MMLU-Pro por debajo del azar en el base refleja una puntuación de letra de respuesta de un solo token sin prefijo de chat; la evaluación se ejecutó una vez por semilla en dos H100, con 62-65 s por semilla tras 133-140 s de setup (límite 7.100 s). Repeticiones cambiaron las puntuaciones de una semilla hasta 0,39 pp, por lo que se conservan los valores originales por semilla.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. Como referencia orientativa, un modelo MoE de 25,8B parámetros totales en safetensors (~51,6 GB de repositorio) requiere al menos ~52 GB en FP16/BF16 para cargar los pesos completos, y menos si se cuantiza, aunque no se documentan cuantizaciones publicadas.
- **GPU recomendadas**: el autor reporta entrenamiento en 8×H100 y evaluación en 2×H100. No se especifican GPUs recomendadas para inferencia.
- **Consumer GPU**: no disponible. Un modelo de este tamaño no cabe en GPUs consumer de 24 GB en FP16 sin cuantización, y no se publican versiones GGUF ni cuantizadas.
- **Opciones de despliegue**: no se documentan en la información disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- **Latencia y throughput**: no disponibles. El único dato temporal es el de entrenamiento (47,63 min en 8×H100) y el de evaluación (62-65 s por semilla tras 133-140 s de setup en 2×H100).

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HargenZ/ft-gemma | 25,8B (MoE) | No disponible | 72,32% pooled held-out 2026 | Apache 2.0 | Hugging Face (56 descargas) |
| google/gemma-4-26B-A4B-it | 25,8B (MoE) | No disponible | 54,46% pooled held-out 2026 (base) | Apache 2.0 | Hugging Face (modelo base) |
| google/medgemma-2-26B-A4B-it | No disponible | No disponible | No disponible | No disponible | Hugging Face (descartado por fuga temporal) |

El modelo base `google/gemma-4-26B-A4B-it` es el comparador más directo: misma arquitectura y licencia, pero 17,85 puntos por debajo en la tarea objetivo. `medgemma-2-26B-A4B-it` se menciona como alternativa descartada por el autor por su fecha de publicación posterior a los outcomes evaluados, no por rendimiento. No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Uso exclusivamente de investigación**: el autor declara explícitamente que los pronósticos no son consejo médico y carecen de uso clínico validado o precisión diagnóstica.
- **Sin revisiones verificadas de White Circle**: el autor indica que no hay revisiones verificadas de White Circle para esta ejecución de entrenamiento.
- **Idioma**: solo inglés; no se documenta soporte multilingüe.
- **Degradación en habilidades generales**: GSM8K cae 8,33 pp y IFEval 1,67 pp tras el ajuste fino, lo que indica un cierto olvido catastrófico en matemáticas y seguimiento de instrucciones.
- **MMLU-Pro muy bajo**: 15,71% en el modelo ajustado (8,57% en el base), por debajo del azar, atribuido por el autor a la metodología de puntuación de un solo token sin prefijo de chat; no debe interpretarse como capacidad de conocimiento general.
- **Riesgo de alucinación**: no se documenta una evaluación específica de alucinación; en una tarea de forecasting clínico, las predicciones erróneas pueden tener consecuencias si se usan sin supervisión.
- **Variabilidad entre semillas**: repeticiones cambiaron las puntuaciones de una semilla hasta 0,39 pp, por lo que las cifras deben interpretarse con ese margen.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial de los pesos, pero el autor restringe el uso a investigación y prohíbe explícitamente el uso como consejo médico.
- **Caveat de producción**: no se documentan cuantizaciones, opciones de despliegue ni latencias, lo que dificulta su integración directa en producción sin trabajo adicional de ingeniería.

## Enlaces

- Hugging Face: https://huggingface.co/HargenZ/ft-gemma
- Writeup de la competición: https://huggingface.co/spaces/HargenZ/whitecircle-halo-1-3-submission
- Explorer: https://hargen-halo-showcase.lovable.app/
- Fork del código: https://github.com/hgnzheng/halo
- Hilo de lanzamiento: https://x.com/yzheng0vg/status/2132359814957461661
- Framework Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
