# MobiusQuant/MobiusDM-v2-Pro-4B

## Resumen

MobiusDM-v2-Pro-4B es un modelo de lenguaje especializado en finanzas cuantitativas desarrollado por MobiusQuant, una organizacion dedicada a APIs de datos de mercado e investigacion de indicadores cuantitativos. Se construye mediante fine-tuning supervisado sobre Qwen/Qwen3-4B-Base y su proposito es realizar evaluaciones end-to-end de velas japonesas (K-line) en crudo, combinando el par objetivo con contexto macro de BTC para emitir planes de ejecucion deterministas en formato JSON.

El modelo ingesta cuatro flujos de datos OHLCV sin procesar (objetivo en 1H y 15M, mas BTCUSDT en 1H y 15M) a traves de un proyector lineal de un solo nivel que genera 97 soft tokens (2,42 MB), sin indicadores tecnicos externos ni cabezas ONNX independientes. Completa una evaluacion cuantitativa en tres etapas (razonamiento de 6 pasos, informe estructurado y plan de ejecucion de 21 claves) en aproximadamente 34 segundos.

Su relevancia radica en el enfoque de filtrado de alta selectividad: en el benchmark ciego MobiusDM-Bench-2026 (N=200, 80 pares) descarta el 87,0% de las barras con expectativa negativa y solo opera en el 13,0% de mayor conviccion, logrando +0,2208R neto medio con una tasa de acierto del 50,0% y un profit factor de 1,417. Con 4.022 millones de parametros y licencia Apache 2.0, es desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con proyector lineal de parches OHLCV |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer decoder-only denso de 4.022 millones de parametros, y anade un proyector de parches lineal de un solo nivel que transforma las velas OHLCV en crudo en 97 soft tokens (2,42 MB). El diseno es deliberadamente minimalista: cero capas ocultas en el proyector, cero activaciones no lineales, cero indicadores externos y cero cabezas ONNX independientes. El modelo procesa conjuntamente cuatro flujos de velas sincronizadas (objetivo 1H/15M y BTCUSDT 1H/15M), lo que permite capturar fuerza relativa, arrastre de beta macro y expansion de volatilidad entre activos de forma end-to-end.

El entrenamiento se realizo mediante fine-tuning sobre el modelo base con datos de mercado y un esquema de razonamiento en tres etapas: un razonamiento cuantitativo de 6 pasos delimitado por etiquetas think propias, un informe estructurado y un plan de ejecucion JSON de 21 claves con decision determinista (NO_TRADE, LIGHT, PASS o STRONG), direccion, multiplicador de posicion, niveles de entrada/SL/TP y diez probabilidades calibradas en dos horizontes (48H y 12H). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Razonamiento cuantitativo multi-paso sobre estructura de velas japonesas en crudo (OHLCV) sin indicadores tecnicos externos.
- Analisis de fuerza relativa entre un par objetivo y el regimen macro de BTC mediante ingesta dual-stream.
- Evaluacion de volatilidad, friccion por comisiones y comprobacion de estres en escenarios alcistas y bajistas.
- Estimacion de probabilidades de victoria calibradas y monotonas en dos horizontes (48H y 12H).
- Generacion de informes cuantitativos estructurados con geometria estandar de stop-loss a 1,5 ATR y take-profit con ratio 1:1,5.
- Emision de planes de ejecucion deterministas en JSON de 21 claves con niveles de entrada, SL y TP.
- Filtrado de selectividad: descarte de barras con expectativa negativa y activacion solo en senales de alta conviccion.
- Soporte bilingue en chino y ingles.
- Integracion nativa con MobiusDM-Console (v1.1.0+) con conmutacion de modelos en navegador y obtencion automatica de velas BTCUSDT sincronizadas.
- Compatibilidad con text-generation-inference y endpoints compatibles.

## Casos de uso

- Filtrado de senales en trading de altcoins: el modelo evalua cada par objetivo junto con el contexto macro de BTC y descarta el 87,0% de las barras con expectativa negativa, dejando pasar solo el 13,0% de mayor conviccion para ejecucion manual o algoritmica.
- Generacion de planes de ejecucion automatizados: emite JSON determinista de 21 claves con niveles de entrada, stop-loss a 1,5 ATR y take-profit 1:1,5, integrable directamente en sistemas de gestion de ordenes.
- Analisis de fuerza relativa frente a BTC: al ingestar simultaneamente velas del par objetivo y de BTCUSDT en 1H y 15M, permite identificar divergencias de fuerza y alineacion con el regimen macro.
- Investigacion cuantitativa reproducible: el benchmark ciego MobiusDM-Bench-2026 y el workbench MobiusDM-Console permiten replicar evaluaciones sobre datos no vistos de 2026.
- Calibracion de probabilidades para gestion de riesgo: las diez probabilidades duales (48H/12H) alimentan modelos de dimensionamiento de posicion y control de exposicion.
- Monitorizacion de regimen de volatilidad: la comprobacion de expansion de volatilidad cross-asset ayuda a detectar cambios de regimen antes de operar.
- Backtesting y validacion de estrategias: el formato JSON estructurado facilita el registro y la auditoria de decisiones para analisis posterior.

## Benchmarks y rendimiento

Resultados del benchmark ciego fuera de muestra MobiusDM-Bench-2026 (N=200, 80 pares, datos de 2026 no vistos):

| Metrica | MobiusDM-v2-Pro-4B | MobiusDM-v2-Lite-4B |
|---|---|---|
| Trades activos | 26 (13,0%) | 39 |
| R neto medio | +0,2208R | +0,0624R |
| Tasa de acierto | 50,0% | no disponible |
| Profit factor | 1,417 | 1,105 |
| AUC medio | no disponible | 0,5756 |
| Brier | no disponible | 0,2351 |
| Filter Edge | +0,2801R | no disponible |
| Barras negativas filtradas | 174/200 (87,0%), -0,0593R, PF 0,908 | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8-9 GB para los 4.022 millones de parametros, mas el proyector de parches (2,42 MB) y el contexto de velas.
- En cuantizacion de 8 bits: aproximadamente 4-5 GB de VRAM.
- En cuantizacion de 4 bits: aproximadamente 2,5-3 GB de VRAM.
- GPU recomendadas: A100 o H100 para despliegue de produccion con alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en FP16 y en GPUs de 8 GB o menos con cuantizacion de 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama mediante conversion a GGUF, y MobiusDM-Console para el flujo especifico de trading.
- Latencia: aproximadamente 34 segundos por evaluacion completa de tres etapas segun la model card; el throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobiusDM-v2-Pro-4B | 4.022 M | no disponible | OHLCV dual-stream objetivo + BTC, plan JSON determinista | Apache 2.0 | Hugging Face |
| MobiusDM-v2-Lite-4B | 4.022 M (base Qwen3-4B) | no disponible | OHLCV mono-moneda, ranking y calibracion amplia | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base | 4.022 M | no disponible | LLM generalista multilingue | Apache 2.0 | Hugging Face |

La comparativa con modelos financieros especializados de otros desarrolladores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente para dominios de velas OHLCV y contexto BTC; no es un LLM generalista y su rendimiento en tareas de texto general sera limitado.
- Solo soporta chino e ingles; el castellano no esta entre los idiomas declarados.
- Riesgo de alucinacion en las probabilidades y niveles generados: las salidas JSON deben validarse antes de cualquier ejecucion real de ordenes.
- El benchmark reportado (N=200) es de tamano reducido y procede del propio autor; no hay validacion independiente disponible.
- Sesgos potenciales derivados de la composicion del dataset de entrenamiento y del periodo de mercado cubierto, no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias sobre resultados financieros; el uso en produccion con capital real requiere validacion propia.
- No se documentan la longitud de contexto ni los tipos de cuantizacion soportados oficialmente.
- La dependencia de datos sincronizados de BTCUSDT en 1H y 15M anade un requisito de infraestructura de datos en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MobiusQuant/MobiusDM-v2-Pro-4B
- Modelo Lite de la familia: https://huggingface.co/MobiusQuant/MobiusDM-v2-Lite-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio MobiusDM-Console: https://github.com/MobiusQuant/MobiusDM-Console
- Sitio web oficial: https://www.mobiusquant.ai
- Discord: https://discord.com/invite/eYR75gBq6Z
- Telegram: https://t.me/+QsEYULjEJB8wZmVk
- X (Twitter): https://x.com/MobiusQuantAI
