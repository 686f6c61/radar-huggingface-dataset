# naiss-se/nemochonk-flash-422b-culture-v02

## Resumen

NemoChonk-Flash-422B Culture-LoRA v0.2 es un ajuste fino supervisado sobre el checkpoint `mistralai/NemoChonk-Flash-422B-A24B-Preview`, desarrollado por naiss-se (infraestructura de investigación sueca) con el objetivo de reforzar el conocimiento cultural en sueco. El entrenamiento se realiza con un LoRA BF16 de rango 32 aplicado de forma quirúrgica sobre los 40 módulos FFN densos y de expertos compartidos, manteniendo congelados los 512 expertos enrutados en MXFP4. El checkpoint resultante se publica en formato nativo Mistral 5.

El modelo mantiene la arquitectura MoE del base, con un total de 422 000 millones de parámetros y aproximadamente 24 000 millones activos por token, orientado a tareas de generación de texto en sueco, evaluación lingüística y razonamiento con ventana de contexto amplia. La relevancia actual reside en que muestra una estrategia de post-entrenamiento muy selectiva: en lugar de reajustar todos los expertos, solo se adaptan las capas FFN compartidas y densas, lo que reduce drásticamente el coste frente a un fine-tuning completo.

Los resultados publicados son mixtos y honestos: mejora dominios concretos del benchmark `sv-kulturkanon` (Ekonomi, Lyrik y Uppfinningar con incrementos de hasta 20 puntos), pero muestra regresiones pequeñas dentro del error estándar en `ScaLA-sv` y `SUC3` de EuroEval. Es un checkpoint experimental, con 21 descargas y sin likes en el momento de la consulta, más apropiado para investigación que para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5), con expertos compartidos y expertos enrutados |
| Parámetros totales | 422 000 millones (422B) |
| Parámetros activos | ~24 000 millones (A24B), ~4B en los 40 módulos FFN adaptados |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP4 para los 512 expertos enrutados; BF16 para los módulos FFN y expertos compartidos; no se indica disponibilidad de GGUF |
| Idiomas soportados | Sueco (sv) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (formato nativo Mistral 5, 13 shards, ~258,3 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un modelo Mixture-of-Experts de 422B parámetros con 24B activos, con 512 expertos enrutados cuantizados en MXFP4. El ajuste fino se realiza con un LoRA BF16 de rango 32 (`alpha=32`, 79,95 millones de parámetros entrenables) aplicado sobre 40 módulos FFN: 36 `shared_experts` de capas MoE y 4 `ffn.ffn` densos, distribuidos en 92 capas. Los pesos del LoRA se fusionan nativamente en los 13 shards de safetensors, por lo que el repositorio sigue siendo un checkpoint completo y no un adaptador separado.

El protocolo de entrenamiento es corto y controlado: `lr = 8e-6` con decaimiento coseno, ancla KL a nivel de token (`kl_beta = 0.10`), `grad_accum = 8`, 200 pasos sobre 1600 ejemplos, con restauración del mejor checkpoint por validación (`exact_val_nll` baja de 1,3131 a 1,2635) y una deformación relativa de pesos de 0,00186 (`rel_dW`). Los datos provienen de `RenaissanceLabsEU/sv-foundry-culture-sft-v3` más un SFT disjunto de `sv-kulturkanon` (fuente SOU 2025:92, licencia CC0-1.0) con triple repetición en dominios débiles, y un 50 % de replay de protección en sueco on-policy. El autor documenta concern tokens especiales `[THINK][/THINK]</s>` de Tekken para el modo razonamiento.

## Capacidades

- Generación de texto en sueco con especialización en conocimiento cultural (economía, literatura, inventos, música, derecho, sapere aude y prosa).
- Razonamiento moderado con etiquetas think y niveles de razonamiento configurables (se evalúa con "Low reasoning" en los resultados publicados).
- Respuestas de opción múltiple y tarea de preguntas y respuestas sobre datos abiertos suecos (Kolada, SCB).
- Evaluaciones deterministas de calidad lingüística: métrica LIX (legibilidad), uso de caracteres diacríticos suecos (å, ä, ö) y colación (ordenación alfabética en sueco).
- Capacidad multilingüe limitada: la card solo declara `sv` como idioma soportado.
- No se documenta soporte de tool calling, function calling ni uso de agentes en la model card.

## Casos de uso

- Evaluación lingüística en sueco: el modelo sirve como checkpoint de referencia para medir la degradación que introduce un LoRA quirúrgico en benchmarks generales (Skolprov, MultiWikiQA-sv, swedish-facts, ScaLA-sv, SUC3), y para validar si el post-entrenamiento cultural compensa la ligera pérdida general.
- Enriquecimiento de conocimiento cultural en respuestas de asistentes suecos: gracias al SFT sobre `sv-kulturkanon` (SOU 2025:92) y la triple repetición en dominios débiles, el modelo mejora en preguntas de economía, poesía e inventos del canon cultural sueco en comparación con el base.
- Q&A sobre datos abiertos suecos: el checkpoint obtiene un 85,0 % (51/60) en `sv-open-data`, un conjunto de preguntas basado en Kolada y SCB, por lo que es apto para responder consultas factuales sobre estadísticas oficiales suecas en bruto (sin llamadas a API).
- Generación de texto de opción múltiple para exámenes suecos: `Skolprov` mantiene el 88,12 %, lo que permite usar el modelo como sistema de respuesta en pruebas educativas suecas en un entorno de evaluación, siempre que la latencia y el coste de un 422B sean asumibles.
- Investigación sobre técnicas de post-entrenamiento eficiente: el modelo documenta un caso reproducido de LoRA sobre expertos compartidos, con métricas de deformación de pesos (rel_dW) y ancla KL. Es un caso de estudio útil para experimentos similares en modelos MoE grandes.
- Servicio de inferencia autoalojado con vLLM: la card incluye un comando con `--tensor-parallel-size 4`, `--tokenizer-mode mistral`, `--config-format mistral`, `--load-format mistral` y `--reasoning-parser mistral`, por lo que se puede desplegar en infraestructura con 4× H200 para consultas en sueco.

## Benchmarks y rendimiento

Resultados del autor en EuroEval Swedish, agregados sobre 5 iteraciones con setup emparejado:

| Benchmark EuroEval Swedish (5 iteraciones) | Base Flash-422B | Culture-LoRA v0.2 | v0.2 vs Base |
|---|---:|---:|---:|
| Skolprov Accuracy | 88,12 % ± 5,61 % | 88,12 % ± 5,61 % | 0,00 pp |
| MultiWikiQA-sv F1 / EM | 69,73 % ± 1,16 % / 48,89 % | 69,28 % ± 0,64 % / 49,31 % | -0,45 / +0,42 pp (dentro del error estándar) |
| swedish-facts Accuracy | 71,56 % ± 3,80 % | 70,31 % ± 5,56 % | -1,25 pp (dentro del error estándar) |
| ScaLA-sv Macro F1 | 88,71 % ± 0,77 % | 86,79 % ± 1,45 % | -1,92 pp |
| SUC3 Micro F1 | 79,73 % ± 1,96 % | 76,36 % ± 3,72 % | -3,37 pp |

Evaluaciones adicionales en una pasada determinista (`T=0.0`, razonamiento bajo):

- `naiss-se/sv-kulturkanon-bench-v1` Tier 1 (`n=109`): 59,6 % (65/109) frente a 57,8 % (63/109) del base, +1,8 pp. Subidas por dominio: Ekonomi 20→40 %, Litteratur (lyrik) 40→60 %, Uppfinningar 50→70 %; Prosa 100 %, Sakprosa 80 %, Musik 70 %, Lag & rätt 30 %.
- `sv-open-data` (60 ítems Kolada & SCB RLVR): 85,0 % (51/60), 0,0 pp frente al base.
- Comprobaciones deterministas suecas (LIX_MAE / ADD / Collation): 0,03 / 100 % / 100 %.
- Perplejidad de validación cultural retenida: descendente de 3,718 a 3,538.
- `exact_val_nll`: 1,3131 → 1,2635.

Los benchmarks adicionales publicados son los del propio autor y se comparan únicamente contra el modelo base, no contra terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 258,3 GB en BF16/MXFP4, por lo que la inferencia en precisión completa exige al menos ese orden de memoria distribuida.
- GPU recomendadas: la card incluye un ejemplo de servicio con 4× H200 (comando vLLM con `--tensor-parallel-size 4`). No se documentan otras configuraciones.
- GPU de consumo: no cabe en ninguna GPU de consumo conocida (RTX 4090, 3090, etc.) por el tamaño de 422B y los 258 GB de pesos.
- Opciones de despliegue: vLLM con el plugin/formato `Mistral5-NemoChonk-Preview`, `--tokenizer-mode mistral`, `--config-format mistral`, `--load-format mistral` y `--reasoning-parser mistral`. No se mencionan llama.cpp, Ollama, TGI ni adaptadores GGUF en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Flash-422B Culture-LoRA v0.2 | 422B | ~24B | no disponible | EuroEval 5 iteraciones (tabla anterior), sv-kulturkanon Tier 1 59,6 %, sv-open-data 85,0 % | no disponible | Hugging Face, 21 descargas |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B | ~24B | no disponible | Tabla anterior como columna base: Skolprov 88,12 %, MultiWikiQA-sv 69,73/48,89 %, swedish-facts 71,56 %, ScaLA-sv 88,71 %, SUC3 79,73 %, sv-kulturkanon Tier 1 57,8 % | no disponible | Hugging Face (modelo base) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa disponible es exclusivamente entre el checkpoint ajustado y su base, por lo que no se puede situar el modelo frente a otras alternativas de la misma categoría con datos objetivos.

## Limitaciones y advertencias

- Regresiones medidas: `ScaLA-sv` cae 1,92 pp y `SUC3` 3,37 pp, lo que indica pérdida en tareas de comprensión lectora y corrección gramatical en sueco.
- Alucinación: no se documentan evaluaciones de alucinación específicas; el modelo base y el ajuste no aportan garantías sobre factualidad en dominios fuera del conjunto de SFT.
- Sesgos: la card no incluye evaluaciones de sesgo; el dato de entrenamiento se basa en el canon cultural sueco (SOU 2025:92), lo que puede sesgar respuestas culturales hacia esa selección.
- Idioma: solo se declara `sv`; el uso en otros idiomas no está respaldado por la model card.
- Licencia: no disponible en la información proporcionada; no se puede confirmar si permite uso comercial, por lo que se debe contactar al autor antes de cualquier despliegue en producción.
- Estado experimental: 21 descargas, 0 likes, fecha de creación 2026-12-20 y actualización 2026-12-22. Checkpoint reciente y sin validación independiente de terceros.
- Requisito de hardware: 4× H200 con tensor-parallel size 4 para el ejemplo oficial; no cabe en GPU de consumo.
- Uso de etiquetas think: la card menciona los tokens `[THINK][/THINK]`, por lo que el pipeline de inferencia debe configurarse con `--reasoning-parser mistral` para evitar la fuga de etiquetas al usuario.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/nemochonk-flash-422b-culture-v02
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Dataset de SFT: `RenaissanceLabsEU/sv-foundry-culture-sft-v3` (referenciado en la card; URL directa no verificada en la información disponible)
- Benchmark cultural: `naiss-se/sv-kulturkanon-bench-v1` (referenciado en la card; URL directa no verificada en la información disponible)
- Fuente normativa del SFT cultural: SOU 2025:92, licencia CC0-1.0 (referencia documental sin URL directa en la información disponible)
