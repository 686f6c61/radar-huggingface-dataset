# abhiphull/Tradestie-Fin-3B-JSON

## Resumen

Tradestie-Fin-3B-JSON es un modelo de lenguaje de 3.085 millones de parametros especializado en extraccion de datos financieros estructurados en formato JSON. Lo desarrolla Tradestie (plataforma de analisis bursatil) mediante fine-tuning de Qwen2.5-3B-Instruct, y esta orientado especificamente a la extraccion de cifras auditadas de informes SEC 10-K y 10-Q, calculo de margenes comparativos entre empresas del mismo sector y generacion de salidas JSON validas para pipelines de investigacion cuantitativa.

El modelo se presenta como el primer especialista de una familia de LLM financieros open source de Tradestie, con un enfoque claro en la fidelidad numerica: el entrenamiento incluye una etapa de DPO (Direct Preference Optimization) disenada para penalizar la invencion de cifras. Con 3.085 millones de parametros y un peso aproximado de 6 GB en bf16, esta pensado para despliegues ligeros donde la velocidad y la precision de extraccion importan mas que el razonamiento abierto.

Es relevante ahora porque los modelos generalistas de 3B suelen fallar al producir JSON estricto a partir de documentos financieros largos y tienden a alucinar cifras cuando no encuentran el dato; este modelo ataca precisamente ese cuello de botella con datos de entrenamiento muy acotados (2.792 registros) y una evaluacion declarada sobre tareas retenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos en bf16 en 2 shards safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (2 shards, ~6,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only denso de la familia Qwen2.5 con 3.085 millones de parametros. Sobre esa base se aplico un fine-tuning en dos etapas: una primera fase de SFT con 2.560 registros y una segunda fase de DPO con 232 pares de preferencia. El corpus total de entrenamiento suma 2.792 registros "zero-leak", compuestos por 50 informes CompanyFacts de empresas del S&P 500, 20 comparativas de margenes entre pares sectoriales, 300 articulos de investigacion financiera cuantitativa y 15 comunicaciones de la Reserva Federal.

La innovacion tecnica declarada por el autor es la etapa DPO orientada a rechazar numeros alucinados, con una perdida DPO de 0,118, un 100% de precision de recompensa y un margen de recompensa de +7,66. No se mencionan tecnicas como decodificacion especulativa, atencion lineal ni arquitecturas hibridas; el modelo hereda la arquitectura estandar de Qwen2.5 sin modificaciones estructurales. No se indica el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla del desglose por tipo de documento.

## Capacidades

- Generacion de texto y conversacion en ingles con formato instructivo heredado de Qwen2.5-3B-Instruct.
- Extraccion de JSON estructurado a partir de informes SEC 10-K y 10-Q, con campos como ingresos, margenes bruto, operativo y neto, intensidad de I+D y CapEx.
- Calculo de spreads de margenes en puntos basicos entre empresas comparables del mismo sector.
- Razonamiento financiero cuantitativo acotado: valoracion DCF inversa, analisis macro y de credito a 6 meses.
- Fidelidad numerica reforzada por DPO para reducir la invencion de cifras.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada (el autor lo describe como "Specialist #1" dentro de un orquestador, pero sin detallar mecanismos de agente).
- Capacidades multilingues: limitadas al ingles segun los metadatos del Hub.
- Capacidades especiales: no se declaran modos de pensamiento, vision ni audio.

## Casos de uso

- Extraccion automatizada de estados financieros de informes SEC: el modelo convierte secciones de 10-K y 10-Q en JSON con campos auditados (ingresos, margenes, I+D, CapEx), lo que permite alimentar bases de datos financieras sin parseo manual.
- Comparativa de margenes entre pares sectoriales: dado un conjunto de empresas del mismo sector, el modelo calcula spreads en puntos basicos entre margenes brutos y operativos, util para screener de inversion cuantitativa.
- Generacion de informes JSON para pipelines de research: integrado en un ETL que procesa CompanyFacts y produce registros normalizados listos para un data warehouse.
- Valoracion DCF inversa asistida: el modelo extrae los inputs necesarios (crecimiento implicito, WACC, margenes) y devuelve un veredicto de valoracion en JSON, adecuado para prototipos de analisis fundamental.
- Analisis macro y de credito a 6 meses: extraccion de indicadores de la curva del Tesoro y spreads de credito a partir de comunicaciones de la Fed y papers, para seguimiento de regimen macro.
- Orquestacion como especialista en un sistema multi-modelo: el modelo actua como extractor de primera etapa dentro de un research desk automatizado, donde un orquestador de mayor tamano consume su salida JSON.
- Validacion de datos financieros en auditoria interna: el modelo puede contrastar cifras reportadas en distintos documentos y marcar discrepancias, aprovechando su entrenamiento anti-alucinacion.

## Benchmarks y rendimiento

El autor publica resultados sobre 87 tareas de validacion retenidas, con decodificacion greedy y sin solapamiento con el entrenamiento:

| Dominio (tareas retenidas) | Metrica | Qwen 2.5 base | Tradestie-Fin | Ganancia |
|---|---|---|---|---|
| Orquestador autonomo (12 tareas) | Fidelidad numerica exacta | 10,4% | 100,0% | +89,6 pp |
| Valoracion DCF inversa (25 tareas) | Fidelidad numerica exacta | 34,0% | 99,3% | +65,3 pp |
| Valoracion DCF inversa (25 tareas) | Precision del veredicto | 40,0% | 100,0% | +60,0 pp |
| Macro y credito a 6 meses (25 tareas) | Fidelidad numerica exacta | 81,6% | 100,0% | +18,4 pp |
| Macro y credito a 6 meses (25 tareas) | Precision de regimen macro | 84,0% | 100,0% | +16,0 pp |
| SEC 10-K JSON (25 tareas) | Adherencia a JSON valido | 60,0% | 76,0% | +16,0 pp |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son autoinformadas por el autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,2 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica, entre 8 y 10 GB para contexto moderado.
- VRAM estimada en cuantizacion 4-bit (si se generan pesos GGUF/AWQ, no publicados por el autor): alrededor de 2 a 2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090 y RTX 3090 para inferencia en una sola tarjeta sin cuantizar.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion, en tarjetas de 8 GB como RTX 3070 o RTX 4060 Ti.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM, TGI, llama.cpp y Ollama una vez convertidos los pesos a GGUF (no se distribuyen pesos GGUF en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tradestie-Fin-3B-JSON | 3,09B | no disponible | Extraccion JSON financiera SEC | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3,09B | 32.768 tokens (segun documentacion de Qwen) | Instrucciones generales | Apache 2.0 | Hugging Face |
| Tradestie-Fin-7B-Valuation | 7B | no disponible | DCF inverso y multiples | no disponible | Hugging Face |
| Tradestie-Fin-8B-Orchestrator | 8B | no disponible | Orquestacion de research | no disponible | Hugging Face |

El modelo base Qwen2.5-3B-Instruct es la referencia directa: comparte arquitectura y licencia, pero carece del fine-tuning financiero y de la etapa DPO anti-alucinacion. Los modelos hermanos de la familia Tradestie cubren tareas adyacentes (valoracion, macro, orquestacion) con mayor numero de parametros. No se dispone de comparativas con otros modelos financieros open source como FinGPT o BloombergGPT en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al estar entrenado solo con datos de empresas del S&P 500 y comunicaciones de la Fed, puede sesgarse hacia el contexto del mercado estadounidense de gran capitalizacion.
- Riesgo de alucinacion: el autor afirma una reduccion fuerte mediante DPO, pero las cifras son autoinformadas y la adherencia a JSON valido en tareas SEC 10-K solo alcanza el 76%, lo que deja un 24% de salidas no validas.
- Limitaciones de contexto: la longitud de contexto no se declara en la ficha; se hereda de Qwen2.5-3B-Instruct, pero no hay confirmacion de que el fine-tuning la preserve.
- Limitaciones de idioma: solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y el autor no ofrece soporte ni SLA.
- Caveats para produccion: el tamano del dataset de entrenamiento (2.792 registros) es muy reducido, lo que puede limitar la generalizacion a empresas fuera del S&P 500 o a formatos de informe distintos; no hay pesos cuantizados publicados ni benchmarks independientes; el modelo no debe usarse como fuente unica de decision financiera sin validacion humana.

## Enlaces

- Hugging Face: https://huggingface.co/abhiphull/Tradestie-Fin-3B-JSON
- Plataforma Tradestie: https://tradestie.com/
- Centro de LLM financieros open source: https://tradestie.com/tools/open-source-finance-llm/
- Tradestie Smart Alerts: https://tradestie.com/apps/alerts/
- Sector Domino Tracker: https://tradestie.com/tools/sector-domino-tracker/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo hermano 7B Valuation: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Valuation
- Modelo hermano 7B Macro: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Macro
- Modelo hermano 8B Instruct: https://huggingface.co/abhiphull/Tradestie-Fin-8B-Instruct
- Modelo hermano 8B Orchestrator: https://huggingface.co/abhiphull/Tradestie-Fin-8B-Orchestrator
