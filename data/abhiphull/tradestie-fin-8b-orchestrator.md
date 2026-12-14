# abhiphull/Tradestie-Fin-8B-Orchestrator

## Resumen

Tradestie-Fin-8B-Orchestrator es un modelo de lenguaje de 8.000 millones de parámetros especializado en finanzas, desarrollado por Tradestie y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tune) de Tradestie-Fin-8B-Instruct, que a su vez deriva de la familia Qwen 2.5, y está diseñado para actuar como "editor jefe" autónomo de un escritorio de investigación de renta variable institucional.

El modelo resuelve un problema concreto: sintetizar las salidas de cuatro modelos especialistas del ecosistema Tradestie (extracción JSON de informes SEC 10-K/10-Q, valoración DCF inversa determinista, macro y crédito a seis meses, y estructura de mercado con muros gamma de opciones) en informes completos de investigación de renta variable, sin depender de APIs comerciales. Es relevante porque demuestra un patrón de orquestación multi-agente sobre un modelo base abierto de 8B, con énfasis en fidelidad numérica determinista.

El modelo se entrenó con 800 registros de síntesis institucional de formato largo (650 de SFT y 150 de DPO), con pesos en formato safetensors (cuatro shards, aproximadamente 15 GB en bf16) y un tamaño de repositorio de 15,2 GB. Solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 2.5, según tags del Hub) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; cuantizaciones GGUF/AWQ no indicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, ~15 GB en bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo denso basado en Qwen 2.5 (los tags del Hub indican `qwen2`), con 7.615.616.512 parámetros y pesos en bf16 distribuidos en cuatro shards safetensors. No se ha publicado información sobre la longitud de contexto nativa, el número total de tokens de entrenamiento ni la composición detallada del dataset.

El ajuste fino se realizó sobre Tradestie-Fin-8B-Instruct con un corpus de 800 registros de síntesis institucional de formato largo: 650 ejemplos de SFT y 150 de DPO. Cada registro empareja cuatro memorandos de dominio verificados (SEC 10-K/10-Q auditado, DCF inverso determinista, macro y crédito a seis meses, y muros gamma de opciones en vivo / efecto dominó sectorial) con un informe completo de investigación de renta variable. El DPO se orientó a alinear el comportamiento del modelo en cuatro guardarraíles: abrir siempre con "Key Takeaways (30-Second Brief)", preservar la matemática determinista y las distancias exactas de los muros de opciones, completar las secciones de riesgos alcistas y bajistas sin truncamiento, y rechazar objetivos de precio inventados o texto de tipo "banner de IA". No se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés con registro financiero institucional.
- Orquestación multi-agente: sintetiza las salidas de cuatro modelos especialistas en un único informe coherente.
- Fidelidad numérica determinista en cálculos de valoración (DCF inverso), macro y crédito, y estructura de mercado.
- Extracción y adherencia a JSON válido en el dominio SEC 10-K (según los benchmarks del autor).
- Razonamiento financiero estructurado: secciones de Key Takeaways, tesis alcista y bajista, riesgos y catalizadores.
- Cumplimiento de guardarraíles DPO: rechazo de objetivos de precio inventados y de texto de banner de IA.
- No se documenta soporte de tool calling / function calling, agentes con herramientas externas, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Generación automatizada de informes de investigación de renta variable: el modelo sintetiza memorandos de especialistas (SEC, DCF, macro, opciones) en un informe completo con Key Takeaways, tesis alcista y bajista y riesgos, sustituyendo la redacción manual inicial de un analista.
- Orquestación de un pipeline multi-agente financiero: actúa como capa final que agrega las salidas de Tradestie-Fin-3B-JSON, 7B-Valuation, 7B-Macro y 8B-Instruct en un único documento, sin APIs comerciales.
- Validación de fidelidad numérica en valoraciones: al preservar la matemática determinista del DCF inverso y las distancias de los muros gamma, sirve para generar borradores auditables que un analista revisa antes de publicar.
- Resúmenes ejecutivos de 30 segundos: su alineación DPO para abrir con "Key Takeaways" lo hace adecuado para briefings rápidos dirigidos a comités de inversión.
- Extracción estructurada de informes SEC: con una adherencia a JSON válido del 76 % en el benchmark del autor, es útil como primer paso de un pipeline de extracción que luego valida un parser.
- Investigación de régimen macro y crédito: sintetiza curvas de tesorería a seis meses, diferenciales de crédito y capex de hiperescalares en un apartado coherente del informe.
- Prototipado de herramientas de análisis financiero open source: al ser Apache 2.0 y de 8B, permite experimentar con orquestación multi-agente en entornos con presupuesto limitado.

## Benchmarks y rendimiento

El autor publica resultados en 87 tareas de validación estrictamente reservadas (sin solapamiento con entrenamiento, decodificación greedy):

| Dominio (tareas reservadas) | Métrica | Base Qwen 2.5 | Tradestie-Fin | Ganancia |
|---|---|---|---|---|
| Orquestador autónomo (12 tareas) | Fidelidad numérica exacta | 10,4 % | 100,0 % | +89,6 pp |
| DCF inverso (25 tareas) | Fidelidad numérica exacta | 34,0 % | 99,3 % | +65,3 pp |
| DCF inverso (25 tareas) | Precisión del veredicto de valoración | 40,0 % | 100,0 % | +60,0 pp |
| Macro y crédito a 6 meses (25 tareas) | Fidelidad numérica exacta | 81,6 % | 100,0 % | +18,4 pp |
| Macro y crédito a 6 meses (25 tareas) | Precisión del régimen macro | 84,0 % | 100,0 % | +16,0 pp |
| SEC 10-K JSON (25 tareas) | Adherencia a JSON válido | 60,0 % | 76,0 % | +16,0 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~15 GB en bf16 para los pesos; en cuantización de 8 bits rondaría los 8 GB y en 4 bits los 4-5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) cabe en bf16 con margen ajustado.
- GPU de consumo: cabe en RTX 4090 en bf16; en GPUs de 8-12 GB requeriría cuantización a 4/8 bits.
- Opciones de despliegue: transformers (según el quick start del autor); vLLM, llama.cpp, Ollama y TGI son compatibles en principio con la arquitectura Qwen 2.5, aunque el autor no las documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tradestie-Fin-8B-Orchestrator | ~7,6B | No disponible | Orquestación de investigación de renta variable | Apache 2.0 | Hugging Face (45 descargas) |
| Tradestie-Fin-8B-Instruct | 8B | No disponible | Estructura de mercado, muros gamma, catalizadores | Apache 2.0 | Hugging Face |
| Tradestie-Fin-7B-Valuation | 7B | No disponible | DCF inverso determinista, WACC, múltiplos | Apache 2.0 | Hugging Face |
| Tradestie-Fin-3B-JSON | 3B | No disponible | Extracción JSON de SEC 10-K/10-Q | Apache 2.0 | Hugging Face |

Los cuatro modelos pertenecen a la misma familia Tradestie y cubren especialidades complementarias; el Orchestrator es el único orientado a síntesis multi-agente. No se dispone de comparativas con modelos financieros externos (por ejemplo, de otras familias) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La longitud de contexto no está publicada, lo que impide planificar casos de uso con documentos largos sin validación previa.
- La adherencia a JSON válido en SEC 10-K es del 76 % en el benchmark del autor: requiere validación con un parser en producción.
- Riesgo de alucinación en objetivos de precio y texto de banner de IA, mitigado parcialmente por el DPO pero no eliminado; los guardarraíles son estadísticos, no deterministas.
- Entrenado con 800 registros, un corpus pequeño; el rendimiento fuera del dominio de investigación de renta variable institucional no está evaluado.
- Los benchmarks son autoinformados por el autor en 87 tareas reservadas; no hay evaluación independiente ni comparación con modelos financieros de terceros.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no constituye asesoramiento financiero y sus salidas deben ser revisadas por un profesional.
- 45 descargas y 0 likes en el Hub: adopción muy baja, sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/abhiphull/Tradestie-Fin-8B-Orchestrator
- Modelo base: https://huggingface.co/abhiphull/Tradestie-Fin-8B-Instruct
- Tradestie-Fin-3B-JSON: https://huggingface.co/abhiphull/Tradestie-Fin-3B-JSON
- Tradestie-Fin-7B-Valuation: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Valuation
- Tradestie-Fin-7B-Macro: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Macro
- Plataforma Tradestie: https://tradestie.com/
- Centro de LLM financieros open source: https://tradestie.com/tools/open-source-finance-llm/
- Smart Alerts: https://tradestie.com/apps/alerts/
- Sector Domino Tracker: https://tradestie.com/tools/sector-domino-tracker/
