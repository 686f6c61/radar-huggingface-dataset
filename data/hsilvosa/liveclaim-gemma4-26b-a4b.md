# hsilvosa/liveclaim-gemma4-26b-a4b

## Resumen

LiveClaim Gemma-4 26B-A4B es un ajuste fino (post-entrenamiento) del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, desarrollado por el usuario hsilvosa para la competición White Circle Halo (pista `ft-gemma`). Su propósito es muy concreto: verificar en tiempo real afirmaciones habladas durante entrevistas, debates, pódcast y llamadas de resultados, contrastándolas contra fuentes web recuperadas y citando pruebas textuales exactas.

El modelo hereda la arquitectura Gemma-4 en configuración MoE (mezcla de expertos) con aproximadamente 25.800 millones de parámetros totales y unos 4.000 millones activos por token (el sufijo A4B lo indica). Se distribuye en formato safetensors BF16, ocupa 51,6 GB en el repositorio y se publica bajo licencia Apache 2.0, lo que permite uso comercial.

Su relevancia radica en que convierte un modelo generalista en un verificador de hechos especializado con dos modos de tarea bien definidos: `live_triage` (decidir si una intervención merece verificación y extraer la afirmación atómica) y `live_verify` (emitir un veredicto estructurado en JSON con citas literales). El ajuste combina SFT y optimización de preferencias SMPO sobre un conjunto de datos propio de 1.417 filas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), base Gemma-4 |
| Parámetros totales | 25.805.936.206 (~25,8 mil millones) |
| Parámetros activos | ~4 mil millones (configuración A4B) |
| Longitud de contexto | no disponible (el entrenamiento usa `max_length=8192` en SFT y 5120 en SMPO) |
| Tipos de cuantización | no disponible (pesos publicados en BF16; compatible con cuantizaciones estándar vía transformers/vLLM) |
| Idiomas soportados | inglés (entrenamiento y evaluación solo en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer multimodal con mezcla de expertos y capacidad de entrada imagen-texto. El ajuste se realizó en dos etapas con el framework Halo 1.3.0 sobre GPUs H200. La etapa 1 fue un SFT (561,72 s en 2x H200, EP=2) que entrenó adaptadores LoRA sobre las proyecciones de atención (`q/k/v/o_proj`) y sobre los expertos nativos con EP agrupado (`gate_up_proj`, `down_proj`, r=64, alpha=128, lr=8e-5, `max_length=8192`, empaquetado de secuencias) usando 953 filas de entrenamiento balanceadas con sobremuestreo 3x de las clases `CONFLICTING` y `OUTDATED_CLAIM`. Se empleó una plantilla alineada con `enable_thinking=False` para que el SFT coincida con el prefijo de generación de vLLM.

La etapa 2 aplicó SMPO (Smooth Margin Preference Optimization), una optimización de preferencias sin modelo de referencia (1984,65 s en 2x H200), con beta=1.0, margen inicial 0,10 y objetivo 0,35, ratio SFT 0,75, lr=1,5e-5 y `max_length=5120`. Las parejas de preferencia se generaron on-policy: K=6 rollouts con temperatura 0,85 puntuados por un verificador determinista (`verifier.py`), produciendo 957 parejas de entrenamiento (924 on-policy naturales y 33 negativos duros programáticos) y 142 de validación. El dataset `hsilvosa/liveclaim-v1` contiene 1.417 filas verificadas de 54 transcripciones públicas, con 885/191/341 divisiones train/val/test y sin solapamiento de eventos ni URLs entre splits (Jaccard máximo de 8-gramas 0,384615).

## Capacidades

- Triage de afirmaciones en directo (`live_triage`): clasifica cada turno de transcripción como `CHECK` o `SKIP`, con subcategorías como opinión, saludo, pregunta, predicción futura o afirmación vaga no verificable.
- Extracción de citas literales del hablante (`speaker_quote`) y resolución de pronombres en afirmaciones atómicas independientes.
- Generación de 1 a 3 consultas web concisas para la verificación.
- Verificación contra fuentes recuperadas (`live_verify`): contrasta una afirmación con 2 a 5 fuentes (Firecrawl) relativas a una fecha de evento.
- Emisión de JSON estricto con veredicto (`SUPPORTED`, `REFUTED`, `CONFLICTING`, `UNVERIFIABLE`), estado temporal (`CURRENT`, `OUTDATED_CLAIM`, `TIME_UNSPECIFIED`), identificadores de fuentes de apoyo y refutación disjuntos, y citas textuales byte-exactas.
- Generación de una corrección neutra de una frase para veredictos `REFUTED` o `CONFLICTING`.
- Capacidad multimodal heredada del modelo base (entrada imagen-texto), aunque el ajuste se centra en texto.
- Razonamiento y matemáticas generales preservados (GSM8K 0,9567 en la etapa final).

## Casos de uso

- Verificación en directo de debates políticos: el modelo recibe transcripciones por turnos, decide qué afirmaciones verificar y emite veredictos con citas literales, adecuado por su tasa de falsa alarma reducida (0,0132) y su triage especializado.
- Monitorización de llamadas de resultados financieros: contrasta afirmaciones de directivos contra fuentes web fechadas, usando el estado temporal para distinguir datos vigentes de obsoletos.
- Producción de pódcast y entrevistas: integrado en un pipeline de ASR, marca en tiempo real las afirmaciones dudosas y genera correcciones neutrales para el presentador.
- Moderación de contenidos informativos: el modo `live_verify` con citas byte-exactas permite auditar afirmaciones y adjuntar pruebas verificables al revisor humano.
- Herramienta de fact-checking asistido: los veredictos estructurados en JSON se integran en flujos de redacción que requieren trazabilidad de fuentes y estados temporales.
- Investigación en verificación de hechos: el dataset y el verificador determinista permiten reproducir la evaluación y comparar variantes de ajuste.

## Benchmarks y rendimiento

Evaluación a 3 semillas (42, 43, 44) sobre `test_eval.jsonl` (n=341), temperatura 0,2, `max_tokens=1024`, `enable_thinking=false`, backend MoE Triton en vLLM 0.32.0.

| Métrica | Base | SFT | SFT+SMPO |
|---|---:|---:|---:|
| `overall_strict_pass_rate` | 0,747801 | 0,847507 | 0,899316 |
| `mean_reward` | 0,836203 | 0,903054 | 0,920499 |
| `live_triage.strict_pass_rate` (n=216) | 0,770062 | 0,890432 | 0,935185 |
| `live_triage.false_alarm_rate` (↓) | 0,066007 | 0,042904 | 0,013201 |
| `live_triage.transcript_quote_exact_rate` | 0,839506 | 0,922839 | 0,950617 |
| `live_triage.claim_token_f1` | 0,689851 | 0,781759 | 0,804260 |
| `live_verify.strict_pass_rate` (n=125) | 0,709333 | 0,773333 | 0,837333 |
| `live_verify.strict_pass_with_temporal_rate` | 0,536000 | 0,661333 | 0,741333 |
| `live_verify.verdict_macro_f1` | 0,889668 | 0,894365 | 0,931699 |
| `live_verify.per_class_f1.REFUTED` | 0,918033 | 0,945455 | 1,000000 |
| `live_verify.per_class_f1.CONFLICTING` | 0,842105 | 0,858442 | 0,888889 |
| `live_verify.per_class_f1.UNVERIFIABLE` | 0,897436 | 0,871215 | 0,925724 |
| `live_verify.byte_exact_citation_rate` | 0,826667 | 0,890667 | 0,914667 |
| `live_verify.hallucinated_quote_rate` (↓) | 0,164740 | 0,071661 | 0,061158 |
| `live_verify.temporal_accuracy` | 0,712000 | 0,792000 | 0,840000 |
| GSM8K (n=100) | 0,963333 | 0,960000 | 0,956667 |
| Format-IF (n=50) | 1,000000 | 1,000000 | 1,000000 |
| White Circle Policy Audit (150 ítems) | 148/150 | 147/150 | 148/150 |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 52 GB de pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB por GPU para inferencia cómoda sin cuantizar.
- GPU recomendadas: H200 (usadas en el entrenamiento y evaluación), H100 80 GB o A100 80 GB. El entrenamiento se realizó en 2x H200 con EP=2.
- En GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB); requeriría cuantización agresiva (por ejemplo, 4 bits) y no hay datos publicados de calidad en ese régimen.
- Despliegue: vLLM (imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`, con `--moe-backend triton --reasoning-parser gemma4`), transformers con safetensors. Compatible con endpoints estándar.
- Latencia y throughput: no disponibles; el modelo usa `enable_thinking=false` en producción para minimizar tokens generados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| LiveClaim Gemma-4 26B-A4B | ~25,8 B (MoE, ~4 B activos) | no disponible | Verificación de hechos en directo | Apache 2.0 |
| google/gemma-4-26B-A4B-it | ~25,8 B (MoE, ~4 B activos) | no disponible | Modelo generalista multimodal | Gemma (uso condicionado) |
| Modelos de fact-checking especializados | no disponible | no disponible | Verificación estática | variable |

La comparación directa con alternativas especializadas en verificación de hechos no está disponible en la información proporcionada; el único punto de referencia cuantitativo es el modelo base, sobre el que LiveClaim mejora el `overall_strict_pass_rate` de 0,7478 a 0,8993.

## Limitaciones y advertencias

- Entrenamiento y evaluación exclusivamente en inglés (1.417 filas, 54 eventos); no se han evaluado transcripciones habladas en otros idiomas.
- Tasa de citas no literales del 6,12 % en la etapa final (`byte_exact_citation_rate = 0,9147`), lo que implica riesgo de citas inexactas.
- F1 de `CONFLICTING` limitado (0,8889) y un 16 % de fallos en `temporal_status`, concentrados en la frontera entre `CURRENT` y `TIME_UNSPECIFIED`.
- Riesgo de alucinación de citas reducido pero no eliminado (`hallucinated_quote_rate = 0,0612`).
- El modelo está diseñado para un pipeline con recuperación web externa (Firecrawl); su rendimiento depende de la calidad de las fuentes recuperadas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma-4 puede arrastrar condiciones adicionales de Google que conviene revisar antes de producción.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes en el momento de la consulta); es un artefacto de competición, no un modelo con soporte establecido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/liveclaim-gemma4-26b-a4b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset: https://huggingface.co/datasets/hsilvosa/liveclaim-v1
- Demo interactiva: https://liveclaim-demo.lovable.app/
- Informe técnico: https://liveclaim-demo.lovable.app/writeup.html
