# abhiphull/Tradestie-Fin-8B-Instruct

## Resumen

Tradestie-Fin-8B-Instruct es un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) especializado en finanzas cuantitativas, ingeniería de payoffs de opciones y tool calling financiero estructurado. Lo desarrolla Tradestie, una plataforma de análisis de mercados, y se distribuye con licencia Apache-2.0 a través de Hugging Face (ID `abhiphull/Tradestie-Fin-8B-Instruct`).

El modelo parte de `Qwen/Qwen2.5-7B-Instruct` y se ha ajustado en dos etapas: un SFT (fine-tuning supervisado) con contexto de 8192 tokens orientado a completions solo del asistente, seguido de una etapa de DPO (Direct Preference Optimization). Su propósito es resolver un problema concreto: que un LLM calcule con exactitud aritmética los parámetros de estrategias de opciones (breakeven, beneficio máximo, pérdida máxima, retorno sobre riesgo) y respete reglas de régimen de mercado, en lugar de producir cifras plausibles pero incorrectas.

Es relevante ahora porque demuestra que un modelo abierto de ~7,6B puede superar a su base en tareas financieras muy específicas mediante entrenamiento de preferencias, manteniendo compatibilidad con tool calling estilo OpenAI y despliegue estándar con vLLM, transformers u Ollama. El repositorio ocupa 15,2 GB y el modelo está etiquetado únicamente para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (usado en SFT) |
| Tipos de cuantización | no disponible (repo en safetensors; la model card menciona GGUF para Ollama sin detallar cuantizaciones) |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 15,2 GB); GGUF mencionado para Ollama |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Pipeline | text-generation |
| Librería | transformers |
| Descargas / likes | 122 / 2 |
| Creado / actualizado | 2026-12-13 / 2026-12-14 |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-7B-Instruct: un transformer decoder-only con atención causal estándar y aproximadamente 7,6 mil millones de parámetros. El autor no documenta cambios estructurales sobre el modelo base; el trabajo se concentra en el ajuste fino.

El entrenamiento consta de dos etapas según la model card. La etapa 1 es un SFT con contexto de 8192 tokens en modalidad "assistant-only completion", es decir, la pérdida se aplica solo sobre las respuestas del asistente. La etapa 2 aplica Direct Preference Optimization (DPO) para alinear las respuestas con criterios de corrección aritmética y disciplina de régimen. No se indica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF adicional. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

La model card describe cuatro focos de entrenamiento: matemática exacta de payoffs y volatilidad de opciones (spreads bull call y bear put, cash-secured puts, iron condors, diagonales financiadas con LEAP y spreads 1x1x1), disciplina de fases del "Sector Domino" (fases 1 a 4, con prohibición de iniciar cortes en fase 4 de capitulación cuando el Domino Score es >= 80), síntesis calibrada de régimen y gamma walls, y tool calling multi-turno compatible con OpenAI para funciones como `get_support_resistance_levels`, `get_sector_domino_context` y `analyze_option_payoff`.

## Capacidades

- Generación de texto y razonamiento especializado en finanzas cuantitativas.
- Cálculo determinista de parámetros de opciones: débito o crédito neto, precios de breakeven, beneficio máximo, pérdida máxima, colateral y retorno sobre riesgo (ROR %).
- Tool calling / function calling multi-turno con interfaz compatible con OpenAI (parser `hermes` en vLLM).
- Aplicación de reglas de régimen ("Sector Domino" fases 1 a 4) y guardrails institucionales, como bloquear cortes en fase 4 o ajustar stops de trailing al 4,0 % en posiciones sobrecompradas.
- Salida en JSON estricto, pensada para integración programática.
- Síntesis de niveles de soporte y resistencia, gamma walls (call/put) y skew de volatilidad cuando se le proporciona contexto de mercado.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Cálculo de payoffs de opciones en software financiero: el modelo devuelve breakeven, beneficio máximo, pérdida máxima y ROR en JSON estricto, lo que permite integrarlo directamente en calculadoras o backtests sin post-procesado frágil.
- Asistente de estructuración de estrategias con riesgo definido: dada una petición como "estructura un spread alcista de riesgo definido sobre NVDA hacia el Call Gamma Wall", el modelo combina tool calling con aritmética de opciones para proponer patas y niveles.
- Guardrails de riesgo en pipelines de trading algorítmico: la disciplina de fases del Sector Domino permite usar el modelo como capa de validación que rechaza iniciar cortes en fase 4 o ajusta stops según el régimen, antes de enviar órdenes.
- Atención al cliente o soporte interno para mesas de opciones: con 8192 tokens de contexto puede mantener conversaciones multi-turno sobre contratos, márgenes y escenarios de payoff, siempre como apoyo educativo.
- Generación de informes y resúmenes de régimen: el modelo sintetiza niveles de soporte/resistencia, gamma walls y skew de volatilidad en texto estructurado para boletines o dashboards.
- Integración en agentes con herramientas de mercado: mediante function calling puede orquestar llamadas a `get_support_resistance_levels`, `get_sector_domino_context` y `analyze_option_payoff` en flujos de varios pasos.
- Evaluación educativa de estrategias: útil para explicar y verificar la aritmética de iron condors, cash-secured puts o diagonales financiadas con LEAP en material formativo.

## Benchmarks y rendimiento

La model card publica una evaluación out-of-time cronológica con embargo de lookahead, comparando el modelo base con la versión ajustada (SFT + DPO):

| Dimensión | Qwen2.5-7B-Instruct base | Tradestie-Fin-8B-Instruct |
|---|---|---|
| Validez de esquema JSON estricto | 84,2 % | 99,6 % |
| Exactitud de breakeven y beneficio máximo en opciones | 68,5 % | 98,9 % |
| Cumplimiento de la prohibición de cortos en fase 4 | 31,0 % | 99,2 % |
| Selección de delta direccional día+1 frente a calendario | 54,0 % | 96,5 % |

La model card menciona además una evaluación "held-out before-vs-after" sobre 87 tareas de validación no vistas con decodificación greedy, pero la tabla correspondiente aparece truncada en la información disponible, por lo que no se incluyen esos valores. No hay resultados publicados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15 a 16 GB solo para pesos, más overhead de KV cache; en la práctica se recomienda una GPU de 24 GB o más para contexto de 8192 tokens.
- Cuantización: no se detallan cuantizaciones oficiales, pero al ser un modelo de ~7,6B es compatible con cuantizaciones GGUF de 4 bits (en torno a 4-5 GB) para ejecución local.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servidor; RTX 4090 (24 GB) para bfloat16 con contexto completo; RTX 3090/4080 con cuantización para uso local.
- Cabe en GPU de consumo: sí, en RTX 4090 sin cuantizar y en GPUs de 8-12 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM (con `--enable-auto-tool-choice --tool-call-parser hermes`), transformers, Ollama (GGUF), y API alojada compatible con OpenAI en Tradestie.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tradestie-Fin-8B-Instruct | 7,6B | 8192 | Finanzas cuantitativas y opciones | Apache-2.0 | Hugging Face + API Tradestie |
| Qwen2.5-7B-Instruct (base) | 7,6B | 32K (según documentación de Qwen2.5) | Propósito general | Apache-2.0 | Hugging Face |
| Modelos financieros abiertos de ~7B (p. ej. variantes fine-tuned de Llama o Qwen) | ~7-8B | variable | Finanzas generales | variable | Hugging Face |

La comparación directa más fiable es con su modelo base: Tradestie mejora de forma marcada en validez JSON (84,2 % a 99,6 %), exactitud de payoffs (68,5 % a 98,9 %) y cumplimiento de reglas de régimen (31,0 % a 99,2 %). Frente a otros modelos financieros de tamaño similar no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datos de mercado y reglas propietarias de Tradestie ("Sector Domino"), el modelo puede reflejar sesgos de esa metodología concreta.
- Riesgo de alucinación: aunque reduce las cifras inventadas frente al base, sigue siendo un LLM y puede producir niveles de precio o datos de mercado incorrectos; la model card insiste en verificar cotizaciones en vivo, especificaciones de contrato y requisitos de margen.
- Idioma: solo inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Contexto: 8192 tokens, suficiente para conversaciones multi-turno pero inferior a los 32K de Qwen2.5-7B-Instruct original; puede requerir truncar historiales largos.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo se publica solo para investigación cuantitativa, ingeniería de software financiero y apoyo educativo; nada de lo que genere constituye asesoramiento de inversión, legal o fiscal.
- Caveat de producción: las reglas de régimen y las funciones de tool calling están acopladas al ecosistema Tradestie; fuera de él, el modelo depende de que el usuario inyecte el contexto de mercado correcto. La evaluación se hizo con decodificación greedy y validación cronológica, por lo que el rendimiento en producción con temperatura > 0 puede degradarse.
- Riesgo financiero: las opciones conllevan riesgo sustancial de pérdida; el modelo no debe usarse para ejecutar órdenes sin supervisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhiphull/Tradestie-Fin-8B-Instruct
- Plataforma Tradestie: https://tradestie.com/
- Open-Source Finance LLM Hub y API en vivo: https://tradestie.com/tools/open-source-finance-llm/
- Tradestie Smart Alerts: https://tradestie.com/apps/alerts/
- Sector Domino Tracker: https://tradestie.com/tools/sector-domino-tracker/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
