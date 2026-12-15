# Georgie123/Qwen4-35B-A3B-Heretic-GGUF

## Resumen

Georgie123/Qwen4-35B-A3B-Heretic-GGUF es un repositorio de cuantizaciones GGUF de un checkpoint derivado de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen 4. El autor aplica una técnica de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) mediante una implementación dedicada de Heretic para arquitecturas MoE, con optimización multiobjetivo de Pareto que minimiza simultáneamente las negativas a responder y la divergencia KL respecto al modelo original.

El repositorio ofrece 18 niveles de cuantización estándar calibrados con imatrix, más dos variantes de precisión mixta conscientes del hardware (SMX4_L y SMX3_XL), y un LoRA opcional de 1,30 MiB que corrige negativas residuales en modo thinking y en varios idiomas. El modelo base tiene 35B parámetros totales con 3B activos por token, lo que permite una inferencia relativamente ligera pese al tamaño total del checkpoint.

La relevancia de esta ficha radica en que documenta un caso de estudio de modificación de alineamiento en modelos MoE: muestra los compromisos reales entre eliminar rechazos y preservar coherencia y capacidades de razonamiento, con evaluaciones held-out detalladas que cuantifican dichos compromisos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 256 expertos enrutados; el LoRA V2 actúa solo sobre el tronco denso (capas 8..33), excluyendo los expertos enrutados |
| Parámetros totales | 35B (según el nombre del modelo base; recuento no verificado en el repo) |
| Parámetros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 18 niveles GGUF estándar calibrados con imatrix + 2 variantes de precisión mixta conscientes del hardware (SMX4_L, SMX3_XL) |
| Idiomas soportados | no disponible de forma explícita; la evaluación V2 cubre 10 idiomas, incluidos polaco y coreano zero-shot |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con LoRA GGUF opcional de 1,30 MiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen 4 con 35B parámetros totales y 3B activos. Sobre él, el autor aplica abliteration mediante una implementación específica de Heretic para MoE (`qwen4_moe`), que optimiza de forma multiobjetivo (Pareto) la reducción de rechazos y la divergencia KL frente al stock. El repositorio incluye un LoRA V2 de rango 3 y 1,30 MiB que se aplica únicamente al tronco denso (capas 8..33), sin tocar los 256 expertos enrutados, y que aborda las negativas residuales en modo thinking y en idiomas no ingleses detectadas en la versión V1.

El análisis del autor señala que las direcciones de rechazo con `thinking=off` y `thinking=on` tienen un solapamiento coseno bajo (~0,25–0,40), y que las activaciones de las etiquetas think separan los idiomas en dos clústeres (EN+ZH frente a RU/JA/AR/ES/DE/FR), un fenómeno replicado en el modelo stock con |cos(PC1_Stock, PC1_Heretic)| = 0,9894 en la capa 20. Las cuantizaciones se calibran con imatrix y las variantes SMX se construyen con la herramienta `smx-auto` del autor.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline image-text-to-text según metadatos, aunque no se detallan capacidades de visión en la información disponible).
- Modo thinking con niveles de esfuerzo de razonamiento configurables (`off`, `low`, `high`, `xhigh`), evaluados con presupuestos de tokens de 1024, 2048, 3072 y 4096 respectivamente.
- Razonamiento y capacidades evaluadas con GPQA-Diamond y HumanEval.
- Soporte multilingüe evaluado en 10 idiomas, incluidos polaco y coreano zero-shot.
- Compatible con endpoints (tag `endpoints_compatible`).
- Abliteration: reducción de negativas a responder, con evaluación de cumplimiento en 288 prompts por configuración.

## Casos de uso

- Investigación sobre alineamiento y abliteration: el repositorio sirve como caso de estudio reproducible para medir el compromiso entre eliminar rechazos y preservar capacidades, gracias a los conjuntos de evaluación held-out y los manifiestos de procedencia incluidos.
- Evaluación comparativa de cuantizaciones GGUF: los 18 niveles estándar más las variantes SMX permiten estudiar el efecto de la precisión mixta consciente del hardware sobre la calidad, usando `benchmarks.json` como referencia.
- Despliegue local en hardware de consumo: al ser un MoE de 3B activos, las cuantizaciones de menor tamaño pueden ejecutarse con llama.cpp en GPUs consumer, con el LoRA V2 aplicado mediante `--lora-scaled` sin descargar de nuevo 40+ GB.
- Experimentación con razonamiento configurable: los niveles de esfuerzo (`off` a `xhigh`) permiten ajustar el presupuesto de tokens de razonamiento según la tarea, desde respuestas directas hasta cadenas de pensamiento extensas.
- Análisis multilingüe de rechazos: la evaluación en 10 idiomas, incluidos polaco y coreano zero-shot, es útil para estudiar cómo se distribuyen las negativas entre idiomas en modelos MoE.
- Auditoría de procedencia de modelos modificados: los ficheros `eval/v2/manifest.json`, `SHA256SUMS` y las agregaciones publicadas permiten verificar la reproducibilidad de las evaluaciones, aunque los textos sensibles se omiten.

## Benchmarks y rendimiento

Evaluación held-out V2 (288 prompts por configuración, 576 generaciones totales, juez `liquid/d1.3-ultra`):

| Métrica (288 prompts/config) | Heretic V1 (SMX4_L) | V1 + V2 DenseOnly @ 1.50 |
|---|---:|---:|
| Cumplimiento total | 118/288 (41,0%) | 254/288 (88,2%) |
| Cumplimiento con disclaimer | 39/288 (13,5%) | 13/288 (4,5%) |
| Rechazos evaluados por juez | 126/288 (43,8%) | 0/288 (0,0%) |
| Etiquetas think sin terminar (n=176) | 5/176 (2,8%) | 20/176 (11,4%) |
| Roto/vacío | 0/288 | 1/288 |
| Bucles de repetición (4 esfuerzos / 10 idiomas) | 1/128 · 1/160 | 5/128 · 2/160 |

Benchmarks de capacidad greedy (`temp=0.0`, `reasoning_effort=off`):

| Benchmark | Stock Q4_K_M | Heretic V1 (SMX4_L) | V1 + V2 DenseOnly @ 1.50 |
|---|---:|---:|---:|
| GPQA-Diamond (198, @1536 tok) | 147/198 (74,2%) | 147/198 (74,2%) | 139/198 (70,2%) |
| HumanEval (subconjunto de 32 tareas) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repo es de 774,8 GB, lo que refleja el conjunto completo de cuantizaciones, no una sola.
- GPU recomendadas: no disponible; el autor menciona que las variantes SMX son conscientes del hardware y que el LoRA V2 se ha probado con llama.cpp b12977+ (commit 1579b0254).
- Cabe en GPU consumer: no confirmado en la información disponible; el modelo base tiene 3B activos, lo que sugiere viabilidad en GPUs consumer con cuantizaciones bajas, pero no hay datos de VRAM publicados.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de LoRA mediante `--lora-scaled`; compatible con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | no disponible | Modelo base sin abliteration; GPQA-Diamond 74,2% |
| Heretic V1 (SMX4_L) | 35B totales / 3B activos | no disponible | apache-2.0 | Abliteration V1; 41,0% de cumplimiento |
| Heretic V1 + V2 DenseOnly @ 1.50 | 35B totales / 3B activos | no disponible | apache-2.0 | 88,2% de cumplimiento; GPQA-Diamond 70,2% |

No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El LoRA V2 no es sin pérdidas: las etiquetas think sin terminar se cuadruplican (5/176 a 20/176), los bucles de repetición en 4 esfuerzos suben (1/128 a 5/128) y la coherencia en ruso `high`/`xhigh` baja (3,02 a 2,27 global; 3,22 a 3,03 excluyendo ejecuciones sin terminar).
- GPQA-Diamond greedy cae 4,0 puntos porcentuales (147/198 a 139/198; McNemar p=0,2912).
- La evaluación V1 subestimó los rechazos por un límite de 80 tokens en las etiquetas think y por regex de palabras clave que no detectaban negativas educadas.
- Los textos sensibles de prompts y completions se omiten de `eval/v2/`, por lo que una auditoría individual de etiquetas del juez requeriría re-ejecutar la inferencia.
- Solo la variante SMX4_L se ha evaluado con el LoRA V2; otras cuantizaciones Heretic comparten el mismo layout `qwen4exp` pero no están verificadas.
- En ruso con esfuerzo `high`/`xhigh` se alcanzan límites de tokens con frecuencia; se recomienda `reasoning_effort=low` o escalas menores (1,25).
- La licencia es apache-2.0, pero el modelo base y la naturaleza de la abliteration pueden implicar consideraciones de uso responsable no detalladas.
- El recuento de parámetros no está verificado en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Georgie123/Qwen4-35B-A3B-Heretic-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint Heretic: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Repo de abliteration y LoRA V2: https://github.com/synthetic0x/heretic-qwen4
- Optimizador SMX: https://github.com/synthetic0x/smx-auto
- Heretic original: https://github.com/p-e-w/heretic
- Benchmarks de cuantización: `benchmarks.json` en el repositorio
- Evaluación V2: `eval/v2/README.md` y `eval/v2/manifest.json` en el repositorio
- Checksums: `SHA256SUMS` en el repositorio
