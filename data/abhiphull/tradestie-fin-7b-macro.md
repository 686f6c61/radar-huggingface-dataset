# abhiphull/Tradestie-Fin-7B-Macro

## Resumen

Tradestie-Fin-7B-Macro es un modelo de lenguaje de 7.615.616.512 parámetros desarrollado por Tradestie, un fine-tune del modelo base Qwen/Qwen2.5-7B-Instruct. Está especializado en análisis financiero cuantitativo, ingeniería de payoffs de opciones, síntesis de régimen de mercado y tool calling estructurado para aplicaciones de trading. Se distribuye con licencia Apache 2.0 y pesos en formato safetensors bajo la librería transformers.

El modelo aborda un problema concreto: los modelos generalistas cometen errores aritméticos en cálculos de opciones (breakeven, max profit, max loss, return-on-risk) y alucinan retornos con precisión falsa. Tradestie lo corrige mediante un entrenamiento en dos etapas: primero un SFT assistant-only con contexto de 8192 tokens y después una fase de Direct Preference Optimization (DPO), orientadas ambas a producir JSON válido y aritmética exacta en estructuras como Bull Call Debit Spreads, Bear Put Debit Spreads, Cash-Secured Puts, Iron Condors, diagonales financiadas con LEAP y spreads 1x1x1 financiados con puts.

Es relevante para desarrolladores que construyen asistentes financieros, pipelines de análisis de opciones o agentes de trading que necesitan salidas estructuradas fiables y compatibilidad con la API de OpenAI. El modelo solo declara soporte para inglés y su ecosistema de despliegue incluye vLLM, transformers y Ollama con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (contexto de entrenamiento SFT) |
| Tipos de cuantizacion | no disponible en la model card; se menciona GGUF para Ollama |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF para despliegue local |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only de 7.6 mil millones de parámetros. El fine-tune se realizó en dos etapas: una primera de Supervised Fine-Tuning assistant-only con ventana de 8192 tokens, seguida de una etapa de Direct Preference Optimization (DPO). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni los detalles del proceso de anotación de preferencias.

La innovación principal no es arquitectónica sino de alineamiento de comportamiento: el entrenamiento está orientado a forzar JSON válido según esquema estricto, aritmética exacta de payoffs de opciones y disciplina de régimen basada en el llamado "Sector Domino" (fases 1 a 4). Incluye además tool calling nativo compatible con la API de OpenAI para las funciones `get_support_resistance_levels`, `get_sector_domino_context` y `analyze_option_payoff`, con parser `hermes` en vLLM.

## Capacidades

- Generación de texto y razonamiento financiero especializado en renta variable y derivados.
- Cálculo determinista de payoffs de opciones: net debit/credit, breakeven, max profit, max loss, colateral y return-on-risk (ROR %).
- Cobertura de estructuras: Bull Call Debit Spreads, Bear Put Debit Spreads, Cash-Secured Puts, Iron Condors, diagonales OTM financiadas con LEAP (1x1) y spreads 1x1x1 financiados con puts.
- Tool calling / function calling nativo compatible con OpenAI, con tres funciones financieras predefinidas.
- Soporte de conversaciones multi-turno y agentes con razonamiento multi-paso.
- Aplicación de reglas de disciplina de régimen: bloqueo de iniciación bajista en fase 4 (Capitulation Washouts, Domino Score >= 80) y ajuste de stops a 4,0% en Overbought Holdouts.
- Síntesis de probabilidad calibrada por buckets, distancias a Call/Put Gamma Walls e invalidación explícita de riesgo.
- Salida estructurada en JSON con validez de esquema estricta.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Cálculo automatizado de payoffs de opciones: dado un spread concreto (por ejemplo, +1 $140C / -1 $150C a $3,60 de débito neto), el modelo devuelve breakeven, max profit, max loss y ROR en JSON con aritmética exacta, lo que lo hace adecuado para integrarse en calculadoras o pre-trade checks.
- Asistente de mesa de opciones: conversaciones multi-turno donde el usuario pide estructurar spreads definidos por riesgo y el modelo aplica reglas de régimen y gamma walls para validar la operación.
- Generación de JSON estructurado para pipelines: con un 99,6% de validez de esquema declarada, encaja como componente de extracción y normalización en sistemas que alimentan bases de datos o dashboards de riesgo.
- Motor de reglas de disciplina de cartera: el modelo aplica guardarraíles institucionales (bloqueo de shorts en fase 4, ajuste de stops) que se pueden usar como capa de validación previa a la ejecución.
- Agente con tool calling en producción: desplegado con vLLM y `--enable-auto-tool-choice`, puede orquestar llamadas a `get_support_resistance_levels`, `get_sector_domino_context` y `analyze_option_payoff` dentro de un agente mayor.
- Educación y soporte a analistas: explicación razonada de estructuras de opciones y métricas de riesgo para formación interna o documentación.
- Investigación cuantitativa: generación de hipótesis y especificaciones de estrategias con salidas estructuradas que se pueden parsear y evaluar automáticamente.

## Benchmarks y rendimiento

Resultados declarados por el autor en validación cronológica out-of-time con lookahead embargo:

| Dimensión | Qwen2.5-7B-Instruct base | Tradestie-Fin-7B-Macro (SFT + DPO) |
|---|---|---|
| Validez estricta de esquema JSON | 84,2% | 99,6% |
| Exactitud de breakeven y max profit en opciones | 68,5% | 98,9% |
| Cumplimiento de prohibición de shorts en fase 4 | 31,0% | 99,2% |
| Selección direccional Day+1 vs delta de calendario | 54,0% | 96,5% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son internos del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,2 GB solo para pesos, más overhead de KV cache; el repositorio ocupa 15,2 GB.
- En cuantización de 8 bits: en torno a 8 GB de VRAM; en 4 bits: en torno a 4-5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas para producción: A100 40/80 GB, H100, L40S o A10G para bfloat16 con contexto completo de 8192 tokens.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 con margen ajustado; en RTX 3090/4080 conviene usar cuantización 8 o 4 bits.
- Despliegue: vLLM (recomendado por el autor, con `--enable-prefix-caching` y `--tool-call-parser hermes`), transformers, Ollama con GGUF y TGI (tag `text-generation-inference` presente en el Hub).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tradestie-Fin-7B-Macro | 7,6 B | 8192 | Finanzas cuantitativas y opciones | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6 B | 32768 (modelo base) | Propósito general | Apache 2.0 | Hugging Face |
| Modelos financieros abiertos de 7B (categoría general) | ~7 B | variable | Finanzas generales | variable | Hugging Face |

Frente a su modelo base, Tradestie sacrifica parte del contexto nativo (8192 frente a 32768 tokens de Qwen2.5) a cambio de especialización vertical y salidas estructuradas. No se dispone de comparativas publicadas con otros fine-tunes financieros específicos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación en datos de mercado: el autor advierte explícitamente que sustituye retornos ruidosos por buckets calibrados, pero las cifras siguen siendo generadas y deben verificarse contra cotizaciones en vivo.
- No constituye asesoramiento financiero, legal ni fiscal individualizado; los propios benchmarks son internos y no verificados de forma independiente.
- El contexto de 8192 tokens es inferior al del modelo base, lo que limita el análisis de documentos largos.
- El modelo está entrenado para aplicar reglas de régimen concretas (Sector Domino, fases 1 a 4); fuera de ese marco puede comportarse de forma menos fiable.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara el modelo solo para investigación cuantitativa, ingeniería de software financiero y soporte educativo a la decisión.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación comunitaria; conviene tratarlo como artefacto experimental.
- Las opciones conllevan riesgo sustancial de pérdida; verificar cotizaciones, especificaciones de contrato y requisitos de margen antes de cualquier ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Macro
- Página del proyecto Tradestie (developer hub y API): https://tradestie.com/tools/open-source-finance-llm/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
