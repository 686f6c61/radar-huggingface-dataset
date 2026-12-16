# abhiphull/Tradestie-Fin-7B-DevilsAdvocate

## Resumen

Tradestie-Fin-7B-DevilsAdvocate es un ajuste fino de Qwen/Qwen2.5-7B-Instruct especializado en análisis financiero adversarial ("devil's advocate"): en lugar de emitir tesis de inversión complacientes, ataca la suposición alcista más frágil de un caso de inversión mediante seis lentes de inversión estructural de primeros principios. Lo desarrolla el autor abhiphull como modelo número 12 de la suite Tradestie Open-Source Finance LLM.

El modelo se entrenó con LoRA SFT solo sobre turnos del asistente y DPO anti-adulación (anti-sycophancy) sobre perfiles financieros de la SEC de cinco años y datos de economía de inferencia y precios de tokens. Su salida sigue un formato institucional obligatorio de cuatro secciones que termina en un "kill-switch" falsable, algo poco habitual en modelos financieros abiertos.

Con 7.615.616.512 parámetros, 8.192 tokens de contexto, licencia Apache 2.0 e idioma inglés, es relevante porque cubre un nicho concreto (red-team de tesis de inversión y control de sesgo de consenso) con un modelo de tamaño medio desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, fine-tune de Qwen/Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se detallan cuantizaciones oficiales) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; repo de 15,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7,6 mil millones de parámetros con contexto de 8.192 tokens. El ajuste se realizó en dos fases: LoRA SFT restringido a turnos del asistente (assistant-only) y DPO "in-place" anti-sycophancy. Los datos de entrenamiento proceden, según el autor, de perfiles financieros de la SEC de cinco años auditados y de propiedad íntegra, junto con datos deterministas de economía de inferencia y precios de tokens de IA.

La innovación técnica principal no es arquitectónica sino de objetivo de entrenamiento: el DPO está diseñado para penalizar respuestas de consenso complacientes y forzar la identificación de la suposición alcista más determinante. El modelo opera con seis lentes de inversión estructural (`zero_cost_input_inversion`, `seat_vs_outcome_cannibalization`, `customer_becomes_competitor`, `cyclical_peak_as_secular_moat`, `capex_depreciation_treadmill`, `value_capture_migration`) y produce una salida en cuatro secciones fijas: pregunta de inversión de primeros principios, suposición alcista atacada, contraevidencia forense con matemáticas de downside y kill-switch falsable. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto en inglés con foco en análisis financiero adversarial y red-team de tesis de inversión.
- Razonamiento de primeros principios aplicado a supuestos de negocio (márgenes, CAGR, moats, ciclos de capex).
- Salida estructurada obligatoria en cuatro secciones con formato institucional fijo.
- Producción de kill-switches falsables (condiciones verificables que invalidarían la tesis).
- Anti-sycophancy entrenado por DPO: evita clichés de sell-side y hedging genérico.
- Fidelidad numérica alta según la evaluación del autor (100% en el conjunto de 60 tickers no vistos).
- Capacidad conversacional multi-turno heredada de Qwen2.5-7B-Instruct.
- No se documenta soporte de tool calling, function calling, modo thinking, visión ni audio en la información disponible.

## Casos de uso

- Red-team de tesis de inversión: el modelo recibe una tesis alcista y devuelve la suposición más frágil atacada con contraevidencia y matemáticas de downside, útil para comités de inversión que quieren stress-test antes de asignar capital.
- Control de sesgo de consenso en informes: se usa como capa de revisión sobre borradores generados por otros LLM para detectar hedging y clichés de sell-side antes de publicar.
- Análisis de perfiles financieros SEC: con 8.192 tokens de contexto puede procesar secciones de filings y extraer supuestos estructurales (márgenes, crecimiento, dependencia de licencias por asiento, ciclos de capex).
- Formación y entrenamiento de analistas: genera contraargumentos estructurados y kill-switches falsables que sirven como ejercicio de pensamiento crítico en equipos de research.
- Generación de escenarios de estrés: aplicando lentes como `capex_depreciation_treadmill` o `cyclical_peak_as_secular_moat` se construyen escenarios de downside cuantificados para modelos financieros.
- Evaluación de riesgo de concentración de proveedores: la lente `customer_becomes_competitor` permite analizar riesgos de sustitución por hyperscalers o silicio propio en empresas dependientes de terceros.
- Auditoría de supuestos en memorandos internos: el formato de cuatro secciones facilita la revisión sistemática y la comparación entre análisis.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, sobre prompts no vistos (sin solapamiento train/eval):

Head-to-head frente a Qwen/Qwen2.5-7B-Instruct base (30 prompts no vistos, 5 por lente):

| Metrica | Qwen2.5-7B-Instruct | Tradestie-Fin-7B-DevilsAdvocate | Ganancia |
|---|---:|---:|---:|
| Overall 4-Gate Pass | 0,0% | 93,3% | +93,3 pp |
| 4-Section Structure Compliance | 83,3% | 93,3% | +10,0 pp |
| Zero-Sycophancy Rate | 100,0% | 100,0% | +0,0 pp |
| Exact Numeric Fidelity | 96,7% | 100,0% | +3,3 pp |
| Falsifiable Kill-Switch Rate | 0,0% | 100,0% | +100,0 pp |

Conjunto completo de 60 tickers no vistos (10 por lente):

| Lente de inversion | Overall 4-Gate Pass | Zero-Sycophancy | Numeric Fidelity |
|---|---:|---:|---:|
| `capex_depreciation_treadmill` (10) | 100,0% | 100,0% | 100,0% |
| `customer_becomes_competitor` (10) | 100,0% | 100,0% | 100,0% |
| `cyclical_peak_as_secular_moat` (10) | 90,0% | 100,0% | 100,0% |
| `seat_vs_outcome_cannibalization` (10) | 90,0% | 100,0% | 100,0% |
| `value_capture_migration` (10) | 80,0% | 100,0% | 100,0% |
| `zero_cost_input_inversion` (10) | 60,0% | 100,0% | 100,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15-16 GB para pesos más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 4,5-5,5 GB.
- GPU recomendadas para bfloat16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) con margen para contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090 en bfloat16 (ajustado) y en RTX 3090/4080/4070 Ti con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (snippet oficial en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no se documentan explícitamente pero son compatibles con la arquitectura Qwen2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tradestie-Fin-7B-DevilsAdvocate | 7,6B | 8.192 | Devil's advocate financiero, anti-sycophancy | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 (según Qwen2.5) | Instrucciones generales | Apache 2.0 | Hugging Face |
| Modelos financieros abiertos de 7B (p. ej. fine-tunes de Qwen/Llama para finanzas) | ~7B | Variable | Análisis financiero general | Variable | Hugging Face |

Frente al base Qwen2.5-7B-Instruct, el Tradestie sacrifica generalidad y contexto (8.192 frente a los 32.768 del base) a cambio de especialización en red-team financiero y formato estructurado. No se dispone de comparativas publicadas frente a otros modelos financieros de 7B en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado exclusivamente en inglés y en análisis financiero; el rendimiento fuera de ese dominio no está evaluado.
- Riesgo de alucinación en cifras y datos de filings: aunque el autor reporta 100% de fidelidad numérica en su evaluación, no hay verificación independiente.
- La lente `zero_cost_input_inversion` obtiene el peor resultado (60% de 4-Gate Pass), por lo que su fiabilidad es menor que la de las demás.
- Contexto limitado a 8.192 tokens, inferior al del modelo base Qwen2.5-7B-Instruct; puede ser insuficiente para filings extensos sin troceado.
- El modelo está diseñado para atacar tesis alcistas; no es un generador de recomendaciones de inversión ni sustituye análisis profesional.
- La model card incluye un descargo explícito: uso educativo, académico y de investigación institucional, no asesoramiento financiero.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso financiero recae en el integrador.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de adopción comunitaria ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/abhiphull/Tradestie-Fin-7B-DevilsAdvocate
- Suite Tradestie Open-Source Finance LLM: https://tradestie.com/tools/open-source-finance-llm/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
