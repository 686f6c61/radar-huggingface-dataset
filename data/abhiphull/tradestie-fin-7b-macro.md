# abhiphull/Tradestie-Fin-7B-Macro

## Resumen

Tradestie-Fin-7B-Macro es un ajuste fino de Qwen/Qwen2.5-7B-Instruct, desarrollado por abhiphull para Tradestie, orientado a analisis macroeconomico y financiero: proyecciones a 6 meses de la curva de tipos del Tesoro estadounidense (2Y, 10Y y spread 2s10s), regimenes de spreads de credito High-Yield e Investment-Grade, transmision de la politica monetaria de la Reserva Federal y ciclos de Capex de los cuatro grandes hiperescaladores por los 12 sectores de renta variable.

El modelo tiene 7.615.616.512 parametros en pesos completos (aproximadamente 7,6 mil millones) y se distribuye en formato safetensors en cuatro shards con un tamano de repositorio de 15,2 GB, lo que corresponde a pesos en bf16. La model card declara un corpus de entrenamiento de 1.143 registros macroeconomicos sin fuga de datos (975 de SFT y 168 de DPO), combinando matrices de transmision sectorial en regimenes restrictivos, de relajacion, de inversion de curva y de estres de credito, junto con literatura de FOMC y finanzas cuantitativas.

Su relevancia radica en que es un ejemplo de especializacion vertical sobre un modelo base abierto con licencia Apache 2.0, con guardrails de DPO disenados para forzar la citacion de cifras concretas (spreads de curva, niveles de HY OAS, tasas de crecimiento de Capex) y rechazar generalidades macroeconomicas sin numeros. Forma parte de una familia de cinco modelos financieros abiertos de Tradestie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, ajuste fino de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni AWQ) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards, ~15 GB en bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-7B-Instruct: transformer decoder-only con atencion por grupos de consultas (GQA), normalizacion RMSNorm y embeddings rotatorios (RoPE). No se documenta en la informacion disponible ninguna modificacion arquitectonica respecto al modelo base; el trabajo se concentra en el ajuste fino supervisado (SFT) y el ajuste por preferencias (DPO).

El entrenamiento se realizo sobre 1.143 registros macroeconomicos sin solapamiento con los conjuntos de validacion: 975 ejemplos de SFT y 168 de DPO. El corpus cubre las 12 matrices de transmision sectorial de renta variable en cuatro regimenes (restrictivo, de relajacion, de curva invertida y de estres de credito), ademas de material de FOMC y literatura de finanzas cuantitativas. Los guardrails de DPO estan orientados a que el modelo cite spreads exactos de la curva, niveles de HY OAS y tasas de crecimiento de Capex, y a penalizar respuestas vagas sin cifras. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional en ingles con foco en analisis macroeconomico y financiero.
- Proyeccion a 6 meses de la curva de tipos del Tesoro (2Y, 10Y y spread 2s10s).
- Clasificacion y descripcion de regimenes de spreads de credito High-Yield e Investment-Grade.
- Analisis de transmision de la politica monetaria de la Reserva Federal (FOMC).
- Modelado de ciclos de Capex de los hiperescaladores y su transmision a los 12 sectores de renta variable.
- Valoracion por DCF inverso (Reverse DCF) con juicio de valoracion, segun los benchmarks declarados.
- Extraccion de JSON a partir de documentos SEC 10-K (adherencia a JSON valido del 76% en el conjunto de validacion).
- Capacidad de orquestacion autonoma en tareas financieras (segun el benchmark de "Autonomous Orchestrator").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Proyeccion macroeconomica para mesas de renta fija: el modelo genera escenarios a 6 meses de la curva 2Y/10Y citando niveles y spreads concretos, lo que permite integrarlo en flujos de trabajo de estrategia de tipos donde se exige trazabilidad numerica.
- Monitorizacion de regimenes de credito: a partir de niveles de HY OAS e IG spreads, clasifica el regimen (estres, inversion, relajacion) y sugiere implicaciones sectoriales, util para informes diarios de riesgo de credito.
- Analisis de transmision sectorial: dada una variacion de tipos o de Capex de hiperescaladores, el modelo recorre las 12 matrices sectoriales y produce un mapa de impacto por sector, adecuado para research de renta variable.
- Generacion de informes de estrategia macro: combinado con datos de mercado, redacta secciones de outlook macro con cifras citadas y veredictos de regimen, reduciendo el tiempo de elaboracion de notas de research.
- Extraccion estructurada de filings SEC: el modelo produce JSON a partir de 10-K con una adherencia del 76% en validacion, util como primer paso de pipelines de extraccion que luego validan el esquema.
- Componente de un sistema multi-agente de research: la model card lo posiciona como "Specialist #3" de una mesa de research, encargado de escribir outlooks macro y de transmision sectorial que otros agentes (valoracion, orquestador) consumen.
- Evaluacion de sensibilidad a shocks de politica monetaria: permite simular el efecto de subidas o bajadas de tipos sobre spreads y sectores, como apoyo a analisis de escenarios.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 87 tareas de validacion estrictamente reservadas, con decodificacion greedy y sin solapamiento con entrenamiento:

| Dominio (tareas reservadas) | Metrica | Qwen 2.5 base | Tradestie-Fin | Ganancia |
|---|---|---|---|---|
| Orquestador autonomo (12 tareas) | Fidelidad numerica exacta | 10,4% | 100,0% | +89,6 pp |
| Reverse DCF (25 tareas) | Fidelidad numerica exacta | 34,0% | 99,3% | +65,3 pp |
| Reverse DCF (25 tareas) | Precision del veredicto de valoracion | 40,0% | 100,0% | +60,0 pp |
| Macro a 6 meses y credito (25 tareas) | Fidelidad numerica exacta | 81,6% | 100,0% | +18,4 pp |
| Macro a 6 meses y credito (25 tareas) | Precision de regimen macro | 84,0% | 100,0% | +16,0 pp |
| JSON de SEC 10-K (25 tareas) | Adherencia a JSON valido | 60,0% | 76,0% | +16,0 pp |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15-16 GB solo para pesos, mas la memoria de la cache KV; en la practica se recomienda al menos 24 GB para contexto moderado.
- En cuantizacion de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits: alrededor de 4-5 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para despliegue en bf16 con contexto largo; RTX 4090 (24 GB) es suficiente para bf16 con contexto moderado o para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16 con contexto limitado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (ejemplo oficial en la model card con `AutoModelForCausalLM` y `device_map="auto"`), vLLM y TGI para servicio en produccion; llama.cpp u Ollama requeririan conversion a GGUF, no documentada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tradestie-Fin-7B-Macro | 7,6B | no disponible | Macro a 6 meses, curva del Tesoro, spreads de credito, Capex | Apache 2.0 | Hugging Face |
| Tradestie-Fin-7B-Valuation | 7B | no disponible | Reverse DCF, shocks de WACC, multiplos comparables | no disponible en la informacion | Hugging Face |
| Tradestie-Fin-8B-Instruct | 8B | no disponible | Estructura de mercado en vivo, gamma walls, catalizadores | no disponible en la informacion | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7,6B | no disponible | Proposito general, conversacional | Apache 2.0 | Hugging Face |

La comparativa con modelos financieros de terceros (por ejemplo, variantes de FinGPT o Llama ajustadas a finanzas) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un ajuste sobre datos macroeconomicos de EE. UU., es previsible un sesgo hacia el contexto regulatorio y de mercado estadounidense.
- Riesgo de alucinacion: el modelo esta entrenado para citar cifras concretas, pero no se documenta verificacion de que esas cifras correspondan a datos reales en el momento de la inferencia; en un dominio financiero esto exige validacion externa de cada numero.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct impone sus propios terminos, que deben revisarse.
- Caveats para produccion: el corpus de entrenamiento es muy pequeno (1.143 registros) y los benchmarks declarados son internos, sobre tareas disenadas por el autor y con 87 ejemplos; no hay evaluacion independiente ni resultados en benchmarks estandar. El modelo no debe usarse como unica fuente para decisiones de inversion.
- La model card incluye enlaces promocionales a la plataforma Tradestie; conviene tratarlos como material comercial y no como evidencia tecnica.

## Enlaces

- Hugging Face: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Macro
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Tradestie-Fin-3B-JSON: https://huggingface.co/abhiphull/Tradestie-Fin-3B-JSON
- Tradestie-Fin-7B-Valuation: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Valuation
- Tradestie-Fin-8B-Instruct: https://huggingface.co/abhiphull/Tradestie-Fin-8B-Instruct
- Tradestie-Fin-8B-Orchestrator: https://huggingface.co/abhiphull/Tradestie-Fin-8B-Orchestrator
- Plataforma Tradestie: https://tradestie.com/
- Centro de LLM financieros open source de Tradestie: https://tradestie.com/tools/open-source-finance-llm/
- Tradestie Smart Alerts: https://tradestie.com/apps/alerts/
- Sector Domino Tracker: https://tradestie.com/tools/sector-domino-tracker/
