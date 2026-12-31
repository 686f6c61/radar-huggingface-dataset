# kasui-ai/Liberty-Mini

## Resumen
Liberty Mini es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Lempel AI (con identificador en Hugging Face `kasui-ai/Liberty-Mini`). Se construye sobre el modelo base `thinkingmachines/Inkling-2-Mini` (licencia Apache 2.0) y se sometió a post-entrenamiento sobre Lempel Fold, un modelo propietario de Lempel AI derivado de Meta Muse Glimmer 1.5. El modelo tiene 26.400 millones de parámetros totales con 3.400 millones activos por token, y soporta entrada de imagen y texto (`image-text-to-text`).

Con 131.000 tokens de ventana de contexto, visión nativa y cuantización NVFP4/MXFP8, Liberty Mini está empaquetado para caber en una única GPU de consumo de 32 GB como la RTX 5090. Su relevancia radica en que ofrece un MoE multimodal de gran contexto en un formato de pesos cuantizado de 19,53 GB, con velocidad medida de 423 tokens por segundo en RTX PRO 6000. El modelo está orientado a despliegue local, personal y de baja concurrencia, y recomienda el ajuste `reasoning_effort="low"` como la configuración con mejor precisión y menor tiempo hasta el primer token.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal con bucle (inkling2_loop), transformer con visión nativa |
| Parámetros totales | 26.4B |
| Parámetros activos | 3.4B (A3.4B) |
| Longitud de contexto | 131K tokens |
| Tipos de cuantización | NVFP4 (capas L0-L19), MXFP8 (capas L20-L23), BF16 (tronco y visión); también etiquetado como 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Lempel AI Model License — Class A v1.0 (`license: other`); atribución upstream Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 19.53 GB) |

## Arquitectura y entrenamiento
Liberty Mini es un Mixture-of-Experts multimodal con mecanismo de bucle (`inkling2_loop`), con 26.4B parámetros totales y 3.4B activos por token. La visión es nativa, integrada en el tronco, con componentes BF16 para el tronco y la parte visual. La cuantización se aplica de forma diferenciada por capas: NVFP4 en las capas L0 a L19 y MXFP8 en las capas L20 a L23, mediante ModelOpt, manteniendo el tronco y la visión en BF16.

El modelo base es `thinkingmachines/Inkling-2-Mini`, bajo licencia Apache 2.0. El post-entrenamiento se realizó sobre Lempel Fold, un modelo propietario de Lempel AI derivado de Meta Muse Glimmer 1.5. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible. Se recomienda el ajuste `reasoning_effort="low"`, que según las mediciones del autor ofrece el menor tiempo hasta el primer token y la mayor precisión en su barrido de esfuerzos.

## Capacidades
- Generación de texto y razonamiento con ventana de contexto de 131K tokens.
- Comprensión de imágenes nativa (`image-text-to-text`), medida en tareas con PNG reales.
- Razonamiento de varios pasos y tareas de código y ciencia (evaluado en suites como `frontier_code` y `terminal_bench_science`).
- Capacidad de ajuste de esfuerzo de razonamiento mediante `reasoning_effort` (niveles `low`, `medium`, `high`, `xhigh`).
- Capacidades multilingües: no disponible (no se especifican idiomas soportados).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente: evaluado en tareas de terminal y benchmark de agentes (`autobench`), con resultados positivos en `autobench` (90%).
- Capacidades especiales: visión nativa; no se mencionan audio ni modo thinking con etiquetas específicas.

## Casos de uso
- Análisis de documentos extensos: el modelo puede procesar entradas de hasta 131K tokens, como se demuestra en la tarea `aa_briefcase` (60% de acierto con `avg_in=82.7K`), adecuado para revisión de contratos, informes o expedientes largos en local.
- Comprensión de imágenes y PDF convertidos a imagen: su visión nativa permite extraer información de capturas, gráficos y formularios sin OCR externo, como refleja el 100% en `gdp_pdf`.
- Generación y revisión de código en local: el 100% en `frontier_code` con `reasoning_effort="low"` lo hace apto para asistentes de programación en estaciones de trabajo con GPU de 32 GB.
- Automatización de tareas científicas y de terminal: con 80% en `terminal_bench_science`, puede asistir en flujos de análisis reproducible y scripting en entornos aislados.
- Asistente personal o de estudio con visión: al caber en una RTX 5090 y operar a baja concurrencia, sirve como asistente multiuso para consultas, resúmenes y preguntas sobre imágenes en un equipo individual.
- Evaluación de razonamiento y agentes en investigación: sus benchmarks publicados (composite estricto de 60,45%) y su licencia que permite investigación facilitan su uso como sujeto de estudio en laboratorios.
- Despliegue en estaciones de trabajo con RAM unificada (36-64 GB): pensado para servir a 1-4 usuarios concurrentes (`c=1..4`) con baja latencia.

## Benchmarks y rendimiento

Resultados publicados por el autor en `Open Analysis v1.3` (AA v5.1.1, Stirrup 0.2.2), con `n=10` por pilar:

| Pilar | Peso | Liberty Mini (`low`) | Inkling-2-Mini stock (`xhigh`) | Delta |
|---|---:|---:|---:|---:|
| `aa_briefcase` (131K ctx) | 10% | 60.0% | 30.0% | +30.0 pp |
| `gdp_pdf` (visión PNG real) | 5% | 100.0% | 0.0% (solo texto) | N/A |
| `terminal_bench_4_1` | 10% | 0.0% | 0.0% | 0.0 pp |
| `frontier_code` | 15% | 100.0% | 70.0% | +30.0 pp |
| `terminal_bench_science` | 15% | 80.0% | 70.0% | +10.0 pp |
| `autobench` | 10% | 90.0% | 90.0% | 0.0 pp |
| `frontier_physics` | 10% | 10.0% | 10.0% | 0.0 pp |
| `omniscience` (idx / NH) | 10% | -1.1 (88.9% NH) | -67.8 (22.2% NH) | +66.7 idx |
| `hle_diamond` | 15% | 50.0% | 20.0% | +30.0 pp |
| Composite estricto 9 pilares | 100% | 60.45% | 38.61% | +21.84 pp |
| Fair 8 pilares (ex-`gdp_pdf`) | 95% | 58.36% | 40.64% | +17.72 pp |
| Est. AA v5.1.1 [P] | — | ~32.4 AA | 19.01 AA (ancla n=626) | ~+13 AA |

Nota del autor: `n=10` por pilar implica un error estándar binomial de ±12-16 pp; `[P]` indica estimación provisional pendiente de evaluación completa con `n=626`.

Barrido de esfuerzo de razonamiento:

| Esfuerzo | 8 suites (ex-briefcase) | fc | hle | omni_idx (NH) | auto | Total Out Tok | Tiempo |
|---|---:|---:|---:|---:|---:|---:|---:|
| low (recomendado) | 66.05% | 100% | 50% | -1.1 (88.9%) | 90% | 258.8K | 168.9s |
| medium | 58.47% | 90% | 30% | -17.5 (62.5%) | 90% | 294.3K | 208.1s |
| high | 58.77% | 80% | 30% | -12.2 (77.8%) | 90% | 420.9K | 286.9s |
| xhigh | 57.59% | 80% | 20% | -23.3 (66.7%) | 100% | 489.2K | 322.3s |

Velocidad medida por el autor: 423 tokens/s a `c=1` en RTX PRO 6000 (285 conv / 507 struct); proyección de ~450-550+ tokens/s en RTX 5090 (GDDR7, 1.792 GB/s).

## Requisitos de hardware
- VRAM estimada: pesos de 19.53 GB en cuantización NVFP4+MXFP8; encaja en GPU de 32 GB o superior. En GPU de 24 GB quedan solo ~3-4 GB de margen para KV.
- GPUs recomendadas: RTX 5090 (32 GB), RTX PRO 6000, estaciones de trabajo con 36-64 GB de RAM unificada.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB); en 24 GB con margen limitado.
- Opciones de despliegue: compatible con `transformers` (librería declarada) y con `endpoints_compatible`; no se mencionan explícitamente vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia/throughput: 423 tokens/s a `c=1` en RTX PRO 6000; ~450-550+ tokens/s proyectados en RTX 5090. A alta concurrencia (`c ≥ 32`), el autor advierte que las lecturas de expertos de MoE con bucle saturan el ancho de banda de memoria antes que los modelos densos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ruido benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liberty Mini | 26.4B totales / 3.4B activos (MoE) | 131K | Composite 60.45% (n=10) | Lempel Class A (uso comercial bajo $1M ARR) | Hugging Face, safetensors (19.53 GB) |
| Inkling-2-Mini (base) | 26.4B / 3.4B activos | no disponible | Composite 38.61% (n=10) | Apache 2.0 | Hugging Face |
| Otros MoE multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con su base, Inkling-2-Mini, sobre la que Liberty Mini reporta una mejora de +21.84 pp en el composite estricto y vision nativa frente a un base evaluado como solo texto en `gdp_pdf`.

## Limitaciones y advertencias
- Sesgos conocidos: no se detallan en la documentación disponible.
- Riesgo de alucinación: no cuantificado; los benchmarks con `n=10` por pilar tienen un error estándar de ±12-16 pp según el propio autor.
- Limitación de contexto/idioma: soporte multilingüe no declarado; idiomas soportados no disponibles.
- Los benchmarks son evaluaciones propias del autor con `n=10` y una estimación provisional (`[P]`); no equivalen a una evaluación completa con `n=626`.
- `terminal_bench_4_1`: 0% de resolución en tareas reales de Harbor/Docker (mismo resultado que el base).
- Concurrencia: degradación esperada a `c ≥ 32` por saturación de ancho de banda del MoE con bucle.
- VRAM: en 24 GB solo quedan ~3-4 GB para KV, insuficiente para contexto muy largo.
- Licencia: restricciones comerciales (uso libre bajo $1M ARR / 100 empleados); prohibido el hosting en agregadores de API de terceros sin licencia; destilación permitida con tope y excluyendo laboratorios frontier competidores.
- Requiere atribución upstream Apache 2.0 de Inkling-2-Mini.

## Enlaces
- Hugging Face: https://huggingface.co/kasui-ai/Liberty-Mini
- Licencia: https://huggingface.co/lempel/Liberty-Mini/blob/main/LICENSE
- Informe técnico: https://huggingface.co/lempel/Liberty-Mini/blob/main/LIBERTY_MINI_TECHNICAL_REPORT.md
- Contacto: dev@lempel.ai · @lempelai
- Base Inkling-2-Mini: no disponible en la información proporcionada
