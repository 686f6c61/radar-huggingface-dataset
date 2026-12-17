# abhiphull/Tradestie-Fin-7B-Valuation

## Resumen

Tradestie-Fin-7B-Valuation es un modelo de lenguaje de 7.615 millones de parametros especializado en valoracion de renta variable, desarrollado por Tradestie (abhiphull) mediante ajuste fino supervisado (SFT) y optimizacion por preferencias (DPO) sobre Qwen/Qwen2.5-7B-Instruct. Su proposito concreto es ejecutar analisis Reverse DCF deterministas, analisis de sensibilidad ante shocks de WACC, razonamiento sobre la tasa de crecimiento compuesto (CAGR) implicita del flujo de caja libre a cinco anos y encuadre de primas o descuentos frente a multiplos de comparables.

El modelo se entrena con un corpus de 1.065 registros de valoracion sin fuga de datos (900 de SFT y 165 de DPO) que cubren 50 acciones del S&P 500 en 18 regimenes distintos de WACC, compresion de multiplos, minimos de FCF y casos de FCF negativo. La relevancia actual radica en que ofrece un comportamiento numerico determinista (fidelidad numerica exacta del 99,3% en tareas Reverse DCF frente al 34,0% del modelo base) en un ambito donde los LLM generalistas fallan sistematicamente por alucinacion de cifras y objetivos de precio.

Es un modelo de texto, solo en ingles, con licencia Apache 2.0, publicado en formato safetensors con cuatro shards (~15 GB en bf16). Forma parte de una familia abierta de modelos financieros de Tradestie que incluye variantes de 3B, 7B y 8B para extraccion JSON de informes SEC, macro, estructura de mercado y orquestacion de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, ajustado sobre Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (4 shards, ~15 GB en bf16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only heredada de Qwen2.5-7B-Instruct, con 7.615 millones de parametros densos y pesos distribuidos en cuatro shards de safetensors en precision bf16 (tamano total del repositorio: 15,2 GB). No se documenta en la informacion disponible ninguna modificacion arquitectonica respecto al modelo base, ni el numero de tokens de entrenamiento totales, ni la composicion detallada del dataset.

El ajuste se realizo en dos fases: 900 registros de SFT y 165 de DPO, sobre un total de 1.065 registros de valoracion sin fuga de datos, abarcando 50 acciones del S&P 500 y 18 regimenes distintos de WACC, compresion de multiplos, minimos de FCF y casos de FCF negativo. Las barreras de DPO se orientan explicitamente a imponer monotonicidad en el WACC, marcar de forma limpia los casos no aplicables por FCF negativo y rechazar objetivos de precio inventados. El modelo forma parte de una familia de cinco modelos financieros abiertos de Tradestie, donde ocupa la posicion de especialista numero 2: traduce valor empresarial, flujo de caja libre y matrices de sensibilidad de WACC en memorandos de valoracion.

## Capacidades

- Generacion de texto conversacional en ingles orientada a analisis financiero.
- Razonamiento cuantitativo determinista sobre valoracion por Reverse DCF: calculo de CAGR implicita del FCF a cinco anos y verificacion de coherencia numerica.
- Analisis de sensibilidad ante shocks de WACC con monotonicidad impuesta por DPO.
- Encuadre de primas y descuentos frente a multiplos de comparables (peer valuation spread).
- Gestion explicita de casos no aplicables: deteccion y marcado limpio de escenarios con FCF negativo.
- Rechazo de objetivos de precio inventados (guardrail de DPO).
- Extraccion de JSON valido en tareas de informes SEC 10-K (76,0% de adherencia en validacion, frente al 60,0% del base).
- Capacidad de orquestacion autonoma en tareas numericas (100,0% de fidelidad numerica exacta en la tarea de orquestador autonomo de 12 tareas).
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Valoracion de acciones cotizadas por Reverse DCF: el modelo recibe valor empresarial, flujo de caja libre y matriz de sensibilidad de WACC, y devuelve la CAGR implicita del FCF a cinco anos con fidelidad numerica exacta del 99,3% en validacion, lo que lo hace adecuado para generar memorandos de valoracion reproducibles en lugar de estimaciones aproximadas.
- Analisis de sensibilidad ante shocks de WACC: dado un rango de tasas de descuento, el modelo produce la variacion implicita de valoracion respetando monotonicidad (a mayor WACC, menor valor), gracias a las barreras de DPO entrenadas especificamente para ello.
- Comparacion de multiplos entre pares (peer valuation spread): el modelo encuadra primas o descuentos de una accion frente a comparables del sector, util en pantallas de cribado de renta variable y en informes de cobertura.
- Generacion de memorandos de investigacion de nivel institucional: integrado como especialista numero 2 en un flujo de investigacion, transforma datos estructurados de valoracion en texto analitico con formato de memo financiero.
- Deteccion de casos no aplicables en pipelines de valoracion: cuando una empresa presenta FCF negativo, el modelo marca el escenario como no aplicable en lugar de forzar un resultado, evitando propagar cifras invalidas aguas abajo.
- Extraccion estructurada de informes SEC 10-K: con un 76,0% de adherencia a JSON valido en validacion, puede usarse como extractor de campos financieros en pipelines de ingestion documental, aunque conviene validar la salida con un esquema estricto.
- Agente de orquestacion en tareas numericas: en la tarea de orquestador autonomo de 12 tareas alcanza el 100,0% de fidelidad numerica exacta, lo que permite encadenar pasos de calculo financiero con verificacion intermedia.
- Analisis macro y de credito a seis meses: el modelo tambien cubre tareas de regimen macro y credito con 100,0% de fidelidad numerica exacta y 100,0% de precision de regimen en validacion, util para contextualizar la valoracion con el entorno de tipos y spreads.

## Benchmarks y rendimiento

Evaluacion determinista sobre 87 tareas de validacion estrictamente reservadas (sin solapamiento con entrenamiento, decodificacion greedy):

| Dominio (tareas reservadas) | Metrica | Qwen 2.5 base | Tradestie-Fin | Ganancia |
|---|---|---|---|---|
| Orquestador autonomo (12 tareas) | Fidelidad numerica exacta | 10,4% | 100,0% | +89,6 pp |
| Reverse DCF (25 tareas) | Fidelidad numerica exacta | 34,0% | 99,3% | +65,3 pp |
| Reverse DCF (25 tareas) | Precision del veredicto de valoracion | 40,0% | 100,0% | +60,0 pp |
| Macro y credito a 6 meses (25 tareas) | Fidelidad numerica exacta | 81,6% | 100,0% | +18,4 pp |
| Macro y credito a 6 meses (25 tareas) | Precision de regimen macro | 84,0% | 100,0% | +16,0 pp |
| JSON de SEC 10-K (25 tareas) | Adherencia a JSON valido | 60,0% | 76,0% | +16,0 pp |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB de pesos mas el overhead de activaciones y cache KV, lo que situa el requisito practico en torno a 18-20 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; en GPUs de 16 GB es necesario cuantizar.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) mediante cuantizacion a 8 bits o 4 bits.
- Opciones de despliegue: transformers con `device_map="auto"` (documentado en la model card), vLLM y TGI para servicio de alto rendimiento, llama.cpp/Ollama si se generan pesos GGUF (no publicados oficialmente en el repositorio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tradestie-Fin-7B-Valuation | 7,6B | No disponible | Reverse DCF, WACC, multiplos de pares | Apache 2.0 | Hugging Face (abhiphull) |
| Tradestie-Fin-7B-Macro | 7B | No disponible | Curva de tipos a 6 meses, spreads de credito, capex hyperscaler | No disponible | Hugging Face (abhiphull) |
| Tradestie-Fin-3B-JSON | 3B | No disponible | Extraccion JSON de SEC 10-K/10-Q y peer spread | No disponible | Hugging Face (abhiphull) |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | No disponible | Proposito general, conversacional | Apache 2.0 | Hugging Face (Qwen) |

Frente al modelo base, la ganancia medida en fidelidad numerica exacta para Reverse DCF es de +65,3 puntos porcentuales (34,0% a 99,3%), a costa de especializacion: el modelo deja de ser un asistente generalista. Frente a los otros especialistas de la misma familia, Tradestie-Fin-7B-Valuation se centra en valoracion por DCF y sensibilidad de WACC, mientras que las variantes Macro, JSON y Orchestrator cubren otras etapas del flujo de investigacion.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza calidad en otros idiomas.
- Corpus de entrenamiento pequeno (1.065 registros) y limitado a 50 acciones del S&P 500: la generalizacion a mercados no estadounidenses, small caps o sectores no representados no esta validada.
- Riesgo de alucinacion en cifras fuera del dominio de entrenamiento; las barreras de DPO reducen la invencion de objetivos de precio, pero no la eliminan en escenarios no vistos.
- La adherencia a JSON valido en tareas SEC 10-K es del 76,0%, insuficiente para produccion sin validacion de esquema y reintentos.
- No es un asesor financiero: las salidas son analisis generado y requieren supervision humana antes de cualquier decision de inversion.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse la del modelo base sin verificacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; revisar obligaciones de la licencia en despliegues derivados.
- No se documentan pesos cuantizados oficiales (GGUF, AWQ, GPTQ); el despliegue en hardware limitado exige cuantizacion propia.
- El modelo se publico en diciembre de 2026 con 58 descargas y 0 likes: comunidad y validacion externa practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Valuation
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Plataforma Tradestie: https://tradestie.com/
- Centro de LLM financieros open source de Tradestie: https://tradestie.com/tools/open-source-finance-llm/
- Tradestie Smart Alerts: https://tradestie.com/apps/alerts/
- Sector Domino Tracker: https://tradestie.com/tools/sector-domino-tracker/
- Tradestie-Fin-3B-JSON: https://huggingface.co/abhiphull/Tradestie-Fin-3B-JSON
- Tradestie-Fin-7B-Macro: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Macro
- Tradestie-Fin-8B-Instruct: https://huggingface.co/abhiphull/Tradestie-Fin-8B-Instruct
- Tradestie-Fin-8B-Orchestrator: https://huggingface.co/abhiphull/Tradestie-Fin-8B-Orchestrator
