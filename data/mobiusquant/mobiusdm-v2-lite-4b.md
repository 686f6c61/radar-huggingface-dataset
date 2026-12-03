# MobiusQuant/MobiusDM-v2-Lite-4B

## Resumen

MobiusDM-v2-Lite-4B es un modelo de lenguaje especializado en razonamiento cuantitativo sobre series temporales financieras, desarrollado por MobiusQuant. Se construye mediante ajuste fino supervisado sobre Qwen/Qwen3-4B-Base y está diseñado para operar directamente sobre velas OHLCV en bruto (marcos temporales de 1 hora y 15 minutos) de un único activo, sin depender de indicadores técnicos externos ni de contexto entre activos. El modelo produce una evaluación estructurada de operaciones de trading en aproximadamente 30 segundos.

La propuesta diferencial es el llamado "deep-think" financiero: el modelo genera un razonamiento paso a paso en etiquetas think, seguido de un informe cuantitativo conciso y, finalmente, un plan de ejecución en JSON de 21 campos con niveles de entrada, stop-loss, take-profit, tamaño de posición y probabilidades de acierto calibradas a 48 y 12 horas. Está pensado para traders individuales e investigadores que ejecutan modelos en GPU de consumo (6-12 GB de VRAM), de ahí la elección deliberada de una base de 4B parámetros en lugar de modelos de 8B o superiores.

Con licencia Apache 2.0, pesos en safetensors y compatibilidad con transformers y text-generation-inference, el modelo se posiciona como una alternativa abierta y ligera frente a soluciones propietarias de análisis técnico automatizado. Su repo ocupa 8,1 GB y acumula 403 descargas desde su publicación el 30 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo, 8-bit, 4-bit NF4 (mencionados en la model card) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modalidad de entrada | OHLCV de velas 1H y 15M (texto estructurado) |
| Salida estructurada | JSON de 21 campos (decision_json) |
| Tamano del repo | 8,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer decoder-only denso de 4.022 millones de parametros. Sobre esa base se aplica un ajuste fino supervisado orientado a la percepcion de velas OHLCV en bruto y a la generacion de tres bloques de salida encadenados: razonamiento en etiquetas think, informe cuantitativo y plan JSON estructurado. La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion figura como no disponible.

La innovacion tecnica principal es el tratamiento de las velas como modalidad de entrada de primera clase: el modelo es invariante a la escala de precios y no requiere preprocesado de indicadores tecnicos como RSI, MACD o medias moviles. Internamente aprende a deducir estructura de mercado, comportamiento volumen-precio, coste de volatilidad, probabilidades duales a 48 y 12 horas y retorno neto esperado antes de emitir una decision. El entrenamiento se centra en un unico activo por inferencia (single-coin), sin dependencia de BTC como contexto.

## Capacidades

- Generacion de razonamiento paso a paso sobre estructura de mercado en etiquetas think.
- Emision de un informe cuantitativo conciso con regimenes de mercado, tasas de acierto calibradas y niveles de bracket estandar.
- Salida de un plan de ejecucion JSON de 21 campos con nivel de accion (NO_TRADE, LIGHT, PASS, STRONG), direccion, tamano, stop-loss, take-profit y probabilidades calibradas.
- Percepcion directa de velas OHLCV en bruto en marcos de 1H y 15M, sin indicadores externos.
- Prediccion de probabilidades de acierto monotonas en horizontes de 48H (ratios 1:1, 1:1.5, 1:2) y 12H (ratios 1:1, 1:1.5).
- Descuento del coste estimado de comisiones de ida y vuelta en el calculo de retorno neto.
- Filtrado activo de regimenes de baja ventaja mediante la etiqueta NO_TRADE.
- Generacion de texto en ingles y chino, con streaming token a token desde el primer segundo.
- Compatibilidad con text-generation-inference y endpoints compatibles.

## Casos de uso

- Analisis tecnico automatizado de un activo: el modelo recibe las velas 1H y 15M en bruto y devuelve en unos 30 segundos una evaluacion estructurada con niveles de entrada, stop-loss y take-profit, util para traders que quieren una segunda opinion cuantitativa sin construir su propio pipeline de indicadores.
- Filtrado de operaciones de baja ventaja: gracias a la etiqueta NO_TRADE y al descuento de comisiones, puede integrarse en un bot de ejecucion que descarte configuraciones de mercado sin ventaja estadistica y reduzca el sobretrading.
- Escaneo de listas de seguimiento multi-simbolo: con el workbench mobiusdm-console, el modelo procesa varios activos en lote (menos de 4 segundos por moneda en modo batched) para priorizar cuales merecen atencion manual.
- Investigacion cuantitativa reproducible: investigadores pueden usar el benchmark out-of-sample MobiusDM-Bench 2026 y el modelo como linea base para comparar estrategias de percepcion de velas en bruto frente a enfoques con indicadores.
- Despliegue local en equipos de consumo: al caber en aproximadamente 3,5 GB de VRAM en 4-bit NF4, es viable en portatiles con RTX 3060, 4060 o 4070 y en Macs con Apple Silicon, lo que permite operar sin infraestructura de centro de datos.
- Generacion de informes en ingles y chino para equipos distribuidos: la salida en prosa y el JSON estructurado facilitan la integracion en paneles web o APIs REST/SSE del workbench para equipos que trabajan en ambos idiomas.
- Backtesting y validacion de planes de ejecucion: el JSON de 21 campos puede registrarse y compararse contra resultados reales de mercado para calibrar la confianza en las probabilidades emitidas por el modelo.

## Benchmarks y rendimiento

La model card menciona un benchmark out-of-sample denominado MobiusDM-Bench 2026, pero no incluye en la informacion proporcionada cifras numericas de MMLU, HumanEval, GSM8K ni de rendimiento financiero cuantificado. Los unicos datos de rendimiento disponibles son de latencia.

| Metrica | Valor |
|---|---|
| Latencia BF16 nativo en una GPU de consumo | ~34 segundos |
| Latencia con vLLM | ~12-15 segundos |
| Latencia en modo batched | menos de 4 segundos por moneda |
| VRAM en BF16 | ~8,4 GB |
| VRAM en 8-bit | ~5,2 GB |
| VRAM en 4-bit NF4 | ~3,5 GB |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,4 GB en BF16, 5,2 GB en 8-bit y 3,5 GB en 4-bit NF4.
- GPU recomendadas: RTX 3060, 4060 y 4070 (escritorio y portatil) para cuantizacion 4-bit u 8-bit; A100 o H100 para despliegues de mayor throughput en BF16.
- Cabe en GPU de consumo: si, en toda la gama RTX 30 y 40 con al menos 6 GB de VRAM en cuantizacion 4-bit, y en Apple Silicon.
- Opciones de despliegue: transformers, text-generation-inference, vLLM y endpoints compatibles; el workbench mobiusdm-console ofrece APIs REST y SSE.
- Latencia: aproximadamente 34 segundos en BF16 nativo en una GPU de consumo, 12-15 segundos con vLLM y menos de 4 segundos por moneda en modo batched.
- Throughput: no disponible de forma agregada; el dato batched por moneda es el unico referencia disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobiusDM-v2-Lite-4B | 4,02B | no disponible | Razonamiento cuantitativo sobre OHLCV en bruto | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base | 4B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Qwen3-8B | 8B | no disponible | Modelo generalista de mayor tamano | Apache 2.0 | Hugging Face |
| Alternativas financieras especializadas | no disponible | no disponible | Analisis tecnico con indicadores | no disponible | no disponible |

La comparacion directa con modelos financieros especializados no esta disponible en la informacion proporcionada. Frente a su base Qwen3-4B-Base, la diferencia es la especializacion en velas en bruto y la salida estructurada; frente a Qwen3-8B, la ventaja es el menor requisito de VRAM a costa de capacidad generalista.

## Limitaciones y advertencias

- Sesgos conocidos: la model card no documenta sesgos especificos; al entrenarse sobre datos de mercado, puede heredar sesgos de los periodos y activos cubiertos.
- Riesgo de alucinacion: las probabilidades de acierto y los niveles de bracket son predicciones del modelo, no garantias; el propio autor enfatiza la disciplina de riesgo y la etiqueta NO_TRADE, lo que sugiere que las salidas requieren validacion externa.
- Limitaciones de contexto e idioma: solo soporta chino e ingles; la longitud de contexto no esta documentada, lo que limita la planificacion de entradas largas.
- Alcance restringido: disenado para un unico activo por inferencia y sin contexto entre activos, por lo que no captura correlaciones de mercado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no constituye asesoramiento financiero y su uso en produccion con capital real exige validacion independiente.
- Caveat de produccion: la latencia de aproximadamente 34 segundos en BF16 puede ser excesiva para estrategias de alta frecuencia; se recomienda vLLM o modo batched para escaneos.
- Datos de entrenamiento no publicados: la ausencia de detalle sobre el dataset impide evaluar la cobertura de regimenes de mercado extremos.

## Enlaces

- Hugging Face: https://huggingface.co/MobiusQuant/MobiusDM-v2-Lite-4B
- README en chino: https://huggingface.co/MobiusQuant/MobiusDM-v2-Lite-4B/blob/main/README_ZH.md
- Web oficial: https://www.mobiusquant.ai
- Repositorio del workbench: https://github.com/MobiusQuant/mobiusdm-console
- Discord: https://discord.com/invite/eYR75gBq6Z
- Telegram: https://t.me/+QsEYULjEJB8wZmVk
- X (Twitter): https://x.com/MobiusQuantAI
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
