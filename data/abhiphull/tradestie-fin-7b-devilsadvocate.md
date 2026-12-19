# abhiphull/Tradestie-Fin-7B-DevilsAdvocate

## Resumen

Tradestie-Fin-7B-DevilsAdvocate v2 es un modelo de lenguaje de 8.030 millones de parámetros especializado en análisis financiero adversarial, desarrollado por el autor abhiphull dentro de la suite open source Tradestie Finance LLM. Se trata de un fine-tuning de NousResearch/Meta-Llama-3.1-8B-Instruct orientado a actuar como "abogado del diablo" y modelo anti-sicofancia para red-team de tesis de inversión: en lugar de emitir análisis complacientes de estilo sell-side, ataca la suposición alcista más crítica de una tesis mediante seis lentes de inversión estructural de primeros principios.

El modelo se entrenó con LoRA SFT assistant-only y DPO suave anti-sicofancia sobre perfiles financieros SEC de cinco años, economía de inferencia y token-pricing, y red-teams de premisas de inversores institucionales. La versión v2 migra la arquitectura base de Qwen2.5-7B-Instruct a Llama-3.1-8B-Instruct para eliminar la deriva de tokens CJK, y amplía el corpus con 180 ejemplos SFT de premisas abiertas y 48 pares DPO anti-sicofancia. Su relevancia actual radica en que ofrece un formato de salida institucional obligatorio de cuatro secciones y métricas de fidelidad numérica verificadas en benchmarks held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), fine-tuning LoRA SFT + DPO sobre NousResearch/Meta-Llama-3.1-8B-Instruct |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Llama 3.1: 128K tokens segun el modelo original, no confirmado en la ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de NousResearch/Meta-Llama-3.1-8B-Instruct, un transformer decoder-only denso de 8.030 millones de parámetros. Sobre esta base se aplicó un fine-tuning en dos fases: primero LoRA SFT assistant-only, y después un DPO "suave" anti-sicofancia con 1 época, learning rate 5e-6 y beta 0.3, diseñado para preservar la fluidez en inglés tanto en paquetes JSON estructurados como en debates de inversión en formato libre. El corpus de entrenamiento es 100% propio y auditado, compuesto por perfiles financieros SEC de cinco años, economía determinista de token-pricing e inferencia, y red-teams de premisas de inversores institucionales, ampliado en v2 con 180 ejemplos SFT de premisas abiertas y 48 pares DPO anti-sicofancia.

La innovación técnica destacable es el entrenamiento anti-sicofancia mediante DPO, que empuja al modelo a atacar la suposición alcista más crítica en lugar de emitir clichés sell-side con hedging. El modelo estructura cada respuesta en cuatro secciones obligatorias: pregunta de inversión de primeros principios, suposición alcista bajo ataque, contra-evidencia forense con matemáticas de downside, y kill-switch falsable. Además, se entrenó sobre seis lentes de inversión estructural: inversión de coste cero de inputs, canibalización seat-vs-outcome, cliente que se convierte en competidor, pico cíclico como foso secular, treadmill de depreciación de capex y migración de captura de valor.

## Capacidades

- Generación de texto en inglés con análisis financiero adversarial y estructura de cuatro secciones obligatoria.
- Razonamiento de primeros principios aplicado a tesis de inversión y red-team de suposiciones alcistas.
- Anti-sicofancia: entrenado explícitamente para evitar análisis complacientes y hedging sell-side.
- Fidelidad numérica exacta en cálculos de downside y métricas financieras.
- Generación de kill-switches falsables para tesis de inversión.
- Análisis de perfiles financieros SEC y filings.
- Conversación multi-turno (pipeline text-generation, formato chat con system prompt).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Red-team de tesis de inversión: un analista introduce una premisa alcista y el modelo la ataca en las cuatro secciones obligatorias, identificando la suposición más frágil y proponiendo un kill-switch falsable. Es adecuado porque el DPO anti-sicofancia fuerza al modelo a evitar respuestas complacientes.
- Revisión de informes de equity research: el modelo puede auditar un informe sell-side existente y señalar dónde el análisis asume un foso competitivo permanente cuando en realidad es un pico cíclico, gracias a la lente `cyclical_peak_as_secular_moat`.
- Análisis de trampas de valor en semiconductores y memoria: el modelo evalúa por qué un fabricante de chips de memoria con P/E forward bajo durante una escasez de HBM puede ser una trampa de pico de ciclo, usando la lente de depreciación de capex.
- Due diligence de modelos de negocio SaaS: mediante la lente `seat_vs_outcome_cannibalization`, el modelo analiza cómo la productividad de IA puede comprimir licencias basadas en asientos y erosionar ingresos.
- Evaluación de riesgo de concentración de hyperscalers: la lente `customer_becomes_competitor` permite al modelo argumentar cómo un cliente hyperscaler puede convertirse en competidor mediante silicio propio o sustitución de modelos.
- Formación de analistas e investigadores: el modelo sirve como herramienta educativa para entrenar a analistas en pensamiento adversarial y detección de sesgos de consenso, dado su formato estructurado y su fidelidad numérica del 100% en el benchmark held-out.
- Generación de contra-evidencia forense con matemáticas de downside: el modelo produce contra-evidencia cuantificada, útil en comités de inversión que requieren escenarios de downside explícitos.

## Benchmarks y rendimiento

Los datos provienen del benchmark held-out del propio autor (30 prompts estructurados no vistos, 5 por lente, sin solapamiento train/eval), comparando con el modelo base NousResearch/Meta-Llama-3.1-8B-Instruct:

| Metrica | Base Llama-3.1-8B-Instruct | Tradestie-Fin-7B-DevilsAdvocate v2 | Ganancia |
|---|---|---|---|
| Overall 4-Gate Pass | 0.0% | 90.0% | +90.0 pp |
| 4-Section Structure Compliance | 100.0% | 90.0% | -10.0 pp |
| Zero-Sycophancy Rate | 100.0% | 100.0% | +0.0 pp |
| Exact Numeric Fidelity | 86.7% | 100.0% | +13.3 pp |
| Falsifiable Kill-Switch Rate | 0.0% | 100.0% | +100.0 pp |

Evaluación completa de 72 prompts no vistos (60 tickers estructurados + 12 debates en formato libre):

| Lente de inversion | Overall 4-Gate Pass | Zero-Sycophancy | Numeric Fidelity |
|---|---|---|---|
| `capex_depreciation_treadmill` (12) | 75.0% | 100.0% | 100.0% |
| `customer_becomes_competitor` (12) | 83.3% | 100.0% | 100.0% |
| `cyclical_peak_as_secular_moat` (12) | 83.3% | 100.0% | 100.0% |
| `seat_vs_outcome_cannibalization` (12) | 100.0% | 100.0% | 100.0% |
| `value_capture_migration` (12) | 100.0% | 100.0% | 100.0% |
| `zero_cost_input_inversion` (12) | 100.0% | 100.0% | 100.0% |

Datos adicionales reportados por el autor: 0 violaciones de tokens CJK o garbled en 72 prompts de evaluación y 3 prompts abiertos; 0 violaciones de placeholder o valores no finitos; 3/3 PASS en prompts abiertos de inversores (MU, PLTR, MSFT). Nota: estos resultados son autoinformados por el autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Para un modelo denso de 8.030 millones de parámetros en bfloat16 se estiman aproximadamente 16-17 GB de VRAM para los pesos, más overhead de contexto; en cuantización de 4 bits se situaría en torno a 5-6 GB, aunque el autor no documenta cuantizaciones.
- GPU recomendadas: no especificadas en la información disponible. El ejemplo de la model card usa `torch_dtype=torch.bfloat16, device_map="auto"`, lo que permite repartir el modelo entre varias GPU.
- Cabida en GPU consumer: no confirmado en la información disponible; con 8B en bfloat16 no cabe en una GPU consumer de 16 GB sin cuantización, y requiere al menos una GPU de 24 GB (por ejemplo RTX 4090) o cuantización.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference` en el Hub) y endpoints compatibles (tag `endpoints_compatible`). No se documenta llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tradestie-Fin-7B-DevilsAdvocate v2 | 8.030M | No disponible (base Llama 3.1: 128K) | Anti-sicofancia financiera, red-team | Llama 3.1 Community License | Hugging Face (abhiphull) |
| NousResearch/Meta-Llama-3.1-8B-Instruct | 8.030M | 128K | Instruct generalista | Llama 3.1 Community License | Hugging Face |
| Qwen2.5-7B-Instruct | ~7.6B | 128K (segun modelo original) | Instruct generalista multilingue | Apache 2.0 (segun modelo original) | Hugging Face |

No se dispone de datos de benchmarks de modelos financieros comparables en la información proporcionada; la comparativa de rendimiento solo es posible frente al modelo base Llama-3.1-8B-Instruct, cuyos resultados aparecen en la sección de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado para atacar suposiciones alcistas, por lo que puede sesgarse hacia el pesimismo y sobre-enfatizar riesgos; no es un analista neutral.
- Riesgo de alucinación: como todo LLM de 8B, puede generar cifras o contra-evidencia plausible pero incorrecta; el autor reporta 100% de fidelidad numérica en su benchmark, pero no hay verificación independiente.
- Limitaciones de idioma: solo inglés (en); no se documenta soporte multilingüe.
- Limitaciones de contexto: no se documenta la longitud de contexto efectiva tras el fine-tuning; se hereda del base Llama 3.1, pero no está confirmado en la ficha.
- Restricciones de licencia: Llama 3.1 Community License, con las restricciones de uso comercial y atribución de dicha licencia (incluida la política de uso aceptable de Meta).
- Caveat para producción: el propio autor declara que el modelo se proporciona solo para fines educativos, académicos y de investigación institucional, y que no constituye asesoramiento de inversión. No debe usarse como base para decisiones de inversión reales sin supervisión humana.
- El formato de salida de cuatro secciones es obligatorio por entrenamiento; puede degradarse en prompts fuera de distribución o en conversaciones multi-turno largas.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware consumer.
- El modelo tiene muy poca tracción en el Hub (126 descargas, 1 like), por lo que carece de validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/abhiphull/Tradestie-Fin-7B-DevilsAdvocate
- Suite Tradestie Open-Source Finance LLM: https://tradestie.com/tools/open-source-finance-llm/
- Modelo base: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Licencia Llama 3.1 Community License (referenciada en la model card; no se incluye URL directa en la información proporcionada)
