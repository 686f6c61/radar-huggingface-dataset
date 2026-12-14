# abhiphull/Tradestie-Fin-3B-JSON

## Resumen

Tradestie-Fin-3B-JSON es un ajuste fino del modelo Qwen2.5-3B-Instruct orientado a finanzas cuantitativas, ingeniería de payoffs de opciones y tool calling estructurado en JSON. Lo desarrolla Tradestie, una plataforma de herramientas financieras, y se publica con licencia Apache-2.0 sobre el modelo base de Alibaba. El modelo resuelve un problema concreto: los LLM generalistas fallan al calcular con exactitud primas netas, breakevens, beneficio máximo, pérdida máxima y retorno sobre riesgo en estrategias de opciones, y además producen JSON inválido con frecuencia en pipelines automatizados.

El entrenamiento se realizó en dos etapas sobre Qwen2.5-3B-Instruct: un SFT de completado solo del asistente con contexto de 8192 tokens y una posterior optimización por preferencias directas (DPO). El resultado es un modelo de 3.085.938.688 parámetros que prioriza la validez estricta de esquemas JSON y la aritmética determinista de opciones sobre la generación creativa. Es relevante para equipos que quieran integrar un asistente financiero estructurado en local o vía API compatible con OpenAI sin depender de modelos propietarios.

El modelo incorpora además una lógica propietaria de "Sector Domino Phase 1-4" que impone guardarraíles de amplitud institucional (por ejemplo, bloquear la apertura de cortos o puts en fase de capitulación) y sintetiza niveles de gamma walls y buckets de probabilidad calibrados. Está pensado exclusivamente para inglés y para investigación cuantitativa y soporte a la decisión, no como asesoramiento financiero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino de Qwen2.5-3B-Instruct |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (contexto de entrenamiento SFT) |
| Tipos de cuantizacion | No especificados por el autor; al ser safetensors bfloat16 es convertible a GGUF (se menciona Ollama) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); repo de 6.2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, heredado de Qwen2.5-3B-Instruct, con 3.085.938.688 parámetros. El ajuste se realizó en dos etapas: primero un SFT de completado solo del asistente (assistant-only completion) con contexto de 8192 tokens, y después una optimización por preferencias directas (DPO). No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF adicional más allá del DPO.

La innovación técnica declarada no está en la arquitectura sino en el post-entrenamiento y en el formateo de salida: se fuerza la validez de esquema JSON estricto, se calibra la aritmética de payoffs de opciones (débito/crédito neto, breakevens, beneficio máximo, colateral, pérdida máxima y ROR %) y se incorpora la lógica de "Sector Domino Phase 1-4" con guardarraíles de amplitud institucional. El autor reporta una validación cronológica out-of-time con embargo de lookahead, lo que sugiere que la evaluación evita fuga de información futura. El modelo soporta tool calling nativo con parser tipo Hermes en vLLM.

## Capacidades

- Generación de texto y razonamiento financiero estructurado en JSON con validez de esquema estricta.
- Cálculo determinista de payoffs de opciones: Bull Call Debit Spreads, Bear Put Debit Spreads, Cash-Secured Puts, Iron Condors, LEAP-Funded OTM Diagonals (1x1) y Put-Financed 1x1x1 Bullish Call Spreads.
- Cálculo exacto de breakeven(s), beneficio máximo, pérdida máxima, colateral y return-on-risk (ROR %).
- Tool calling / function calling compatible con OpenAI: `get_support_resistance_levels`, `get_sector_domino_context` y `analyze_option_payoff`.
- Razonamiento multi-turno y soporte de agentes con contexto de 8192 tokens.
- Síntesis de régimen y gamma walls: buckets de probabilidad calibrados y anclas de distancia porcentual a Call/Put Gamma Wall.
- Disciplina de régimen "Sector Domino Phase 1-4" con guardarraíles (bloqueo de cortos en fase de capitulación, ajuste de stops en sectores fracturados).
- Capacidades multilingües: limitadas al inglés.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Cálculo automatizado de payoffs de opciones: el modelo recibe los parámetros de una estrategia (strikes, prima neta, tipo) y devuelve breakeven, beneficio máximo, pérdida máxima y ROR en JSON válido, listo para ingerir en un motor de riesgo o un dashboard.
- Generación de JSON estructurado en pipelines de trading: al garantizar un 99,6 % de validez de esquema estricto, se puede usar como extractor de parámetros de estrategia en un backend sin necesidad de validadores tolerantes a fallos.
- Asistente de mesa de opciones vía API compatible con OpenAI: se integra en aplicaciones existentes que ya usan el SDK de OpenAI, inyectando contexto de mercado en vivo (support/resistance, gamma walls) mediante el parámetro `live_context`.
- Agente de tool calling para consulta de niveles técnicos: el modelo encadena llamadas a `get_support_resistance_levels` y `get_sector_domino_context` para construir una tesis de entrada antes de proponer una estructura.
- Filtro de cumplimiento de reglas de régimen: se usa como capa de validación que bloquea propuestas de cortos o puts cuando el Domino Score indica fase 4 de capitulación, útil en sistemas de señales con guardarraíles.
- Inferencia local en escritorio para investigación: al ser un modelo de 3B, se puede ejecutar con Ollama o llama.cpp en una estación de trabajo para prototipar estrategias sin enviar datos a la nube.
- Generación de documentación y explicaciones de estrategias: produce descripciones estructuradas de estructuras de opciones con sus métricas de riesgo para informes internos o material educativo.
- Backtesting asistido: genera especificaciones de estrategia en JSON que un motor de backtesting puede consumir directamente, reduciendo el error de transcripción manual.

## Benchmarks y rendimiento

Resultados reportados por el autor en validación cronológica out-of-time con embargo de lookahead:

| Dimensión | Qwen2.5-3B-Instruct base | Tradestie-Fin-3B-JSON (SFT + DPO) |
|---|---:|---:|
| Validez estricta de esquema JSON | 84,2 % | 99,6 % |
| Exactitud de breakeven y beneficio máximo en opciones | 68,5 % | 98,9 % |
| Cumplimiento de prohibición de cortos en fase 4 de capitulación | 31,0 % | 99,2 % |
| Selección direccional Día+1 frente a delta de calendario | 54,0 % | 96,5 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,2 GB de pesos más overhead de activaciones y caché KV; en la práctica unos 8-10 GB para contexto de 8192 tokens.
- En cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB (estimaciones, el autor no publica cifras).
- GPU recomendadas: A100, H100 o L40S para servidor de producción con vLLM; RTX 4090 o RTX 3090 para inferencia local en bfloat16.
- Cabe en GPUs de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 y superiores; en 4 bits también en GPUs de 8 GB.
- Opciones de despliegue: vLLM (comando documentado con `--enable-auto-tool-choice --tool-call-parser hermes`), transformers, Ollama (GGUF) y TGI (tag `text-generation-inference`).
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tradestie-Fin-3B-JSON | 3,09 B | 8192 | Finanzas cuantitativas y opciones en JSON | Apache-2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09 B | 32768 (modelo base) | Asistente generalista | Apache-2.0 | Hugging Face |
| Tradestie-Fin-8B-Instruct | 8 B (aproximado) | No disponible | Finanzas cuantitativas (modelo hermano) | No disponible | Hugging Face |

Frente a Qwen2.5-3B-Instruct, el modelo ajustado sacrifica generalidad y longitud de contexto (8192 frente a 32768 del base) a cambio de validez JSON y exactitud aritmética en opciones. Frente al modelo hermano de 8B, el de 3B es más ligero y apto para GPUs de consumo, aunque el autor no publica comparativa de rendimiento entre ambos.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado solo en inglés y sobre un corpus financiero, puede reproducir sesgos de mercado, de sectores o de estilos de inversión presentes en los datos; no se documentan evaluaciones de sesgo.
- Riesgo de alucinación: aunque el autor reporta un 99,6 % de validez de esquema JSON, la validez sintáctica no garantiza la corrección de los datos de mercado; los precios, gamma walls y niveles deben verificarse contra fuentes en vivo.
- Limitación de idioma: solo inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Limitación de contexto: 8192 tokens, inferior a los 32768 del modelo base, lo que restringe conversaciones multi-turno muy largas o documentos extensos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor declara el modelo exclusivamente para investigación cuantitativa, ingeniería de software financiero y soporte educativo a la decisión; no constituye asesoramiento de inversión, legal ni fiscal.
- Caveat de producción: la lógica "Sector Domino Phase 1-4" es propietaria y específica de Tradestie; su comportamiento fuera del ecosistema de la plataforma (sin contexto en vivo) puede degradarse.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.
- Riesgo financiero: las opciones conllevan riesgo sustancial de pérdida; verificar cotizaciones, especificaciones de contrato y requisitos de margen antes de ejecutar cualquier operación.

## Enlaces

- Hugging Face: https://huggingface.co/abhiphull/Tradestie-Fin-3B-JSON
- Plataforma Tradestie: https://tradestie.com/
- Hub de LLM financiero open source y API en vivo: https://tradestie.com/tools/open-source-finance-llm/
- Modelo hermano 8B: https://huggingface.co/abhiphull/Tradestie-Fin-8B-Instruct
- Tradestie Smart Alerts: https://tradestie.com/apps/alerts/
- Sector Domino Tracker: https://tradestie.com/tools/sector-domino-tracker/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
