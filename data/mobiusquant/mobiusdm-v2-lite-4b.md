# MobiusQuant/MobiusDM-v2-Lite-4B

## Resumen

MobiusDM-v2-Lite-4B es un modelo de lenguaje de 4.022 millones de parámetros desarrollado por MobiusQuant, una organización de investigación centrada en datos de mercado, indicadores cuantitativos y modelos fundacionales para trading. Se trata de un ajuste fino del modelo base Qwen/Qwen3-4B-Base orientado a una tarea muy concreta: el razonamiento cuantitativo sobre series temporales financieras, en concreto velas OHLCV crudas en dos marcos temporales (1H y 15M) de un único activo.

A diferencia de los modelos de propósito general, el modelo no recibe indicadores técnicos precalculados ni contexto de otros activos: consume directamente las velas y produce una evaluación estructurada de operación en aproximadamente 30 segundos. La salida se organiza en tres bloques: un razonamiento paso a paso (etiquetas think con el prefijo mobius), un informe cuantitativo conciso y un plan de ejecución en JSON de 21 campos con nivel de acción, dirección, tamaño, stop-loss, take-profit y probabilidades de acierto calibradas.

El modelo es relevante para desarrolladores e investigadores que quieran integrar evaluación de mercado asistida por IA sin dependencias externas de indicadores, con licencia Apache 2.0 y despliegue viable en una sola GPU de consumo. Su familia incluye una variante Pro con doble flujo (activo objetivo más BTC) para filtrado entre activos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; se menciona inferencia nativa BF16 y motores como vLLM) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer decoder-only de 4.022 millones de parámetros, y se ajusta de forma específica para percepción de velas OHLCV. La entrada multimodal se materializa como "soft tokens": 65 tokens que codifican las velas crudas de 1H y 15M de un único activo (aproximadamente 0,99 MB de representación). El modelo es invariante a escala respecto a la magnitud del precio, de modo que funciona igual con activos de precios muy dispares sin normalización manual.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Sí describe el comportamiento entrenado en tres etapas de salida: razonamiento paso a paso (etiquetas think), informe cuantitativo y plan JSON estructurado de 21 campos autoconsistente. El modelo deduce el coste estimado de comisiones de ida y vuelta y filtra regímenes de baja ventaja con la acción NO_TRADE, lo que sugiere un entrenamiento orientado a disciplina de riesgo más que a maximizar frecuencia de operación.

## Capacidades

- Generación de razonamiento multi-paso sobre estructura de mercado, comportamiento volumen-precio, coste de volatilidad, probabilidades en dos horizontes y retorno esperado neto.
- Percepción directa de velas OHLCV crudas en 1H y 15M sin preprocesado de indicadores técnicos.
- Predicción de probabilidades de acierto calibradas y monótonas en horizontes de 48H (ratios 1:1, 1:1.5, 1:2) y 12H (ratios 1:1, 1:1.5).
- Salida estructurada en JSON de 21 campos con nivel de acción (NO_TRADE, LIGHT, PASS, STRONG), dirección, sizing, stop-loss y take-profit.
- Generación de informe cuantitativo conciso con regímenes de mercado y disciplina de riesgo.
- Soporte de streaming token a token desde el primer segundo.
- Capacidades multilingües limitadas a chino e inglés.
- No se documentan tool calling, function calling ni capacidades de agente generalistas en la información disponible.

## Casos de uso

- Evaluación de régimen de mercado en un único activo: el modelo consume las velas 1H y 15M y devuelve un dictamen estructurado con régimen, probabilidades y acción recomendada, útil para paneles de investigación que necesitan una segunda opinión automatizada sobre un gráfico.
- Filtrado previo a la ejecución: integrado en un pipeline de trading, el JSON de 21 campos permite descartar operaciones de baja ventaja mediante NO_TRADE antes de que lleguen al motor de órdenes, reduciendo el sobreoperar.
- Calibración de probabilidades para gestión de riesgo: las probabilidades de acierto en 48H y 12H pueden alimentar modelos de sizing y de asignación de capital, dado que el modelo descuenta el coste de comisiones de ida y vuelta.
- Investigación cuantitativa reproducible: el benchmark ciego fuera de muestra de 2026 (N=200, 80 pares) y los informes estructurados permiten comparar estrategias y variantes del modelo de forma sistemática.
- Despliegue local en estación de trabajo: con aproximadamente 34 segundos en BF16 nativo en una GPU de consumo y 12-15 segundos con vLLM, encaja en flujos de analista individual que no quieren depender de APIs externas.
- Procesado por lotes de carteras: con menos de 4 segundos por moneda en modo batched, sirve para generar informes diarios de decenas de activos en una sola pasada.
- Integración en consola web: la familia MobiusDM se ejecuta de forma nativa en MobiusDM-Console (v1.1.0+) con conmutación entre modelos en el navegador, lo que facilita demos y validación por parte de usuarios no técnicos.

## Benchmarks y rendimiento

El autor publica un benchmark ciego fuera de muestra de 2026 (MobiusDM-Bench-2026) con N=200 y 80 pares. Los resultados del modelo Lite son los siguientes:

| Metrica | Valor |
|---|---|
| Mean AUC | 0,5756 |
| Brier score | 0,2351 |
| Operaciones activas | 39 |
| Retorno medio por operación | +0,0624R |
| Profit factor | 1,105 |

Como referencia, la variante Pro de la misma familia reporta 26 operaciones activas (13,0 %), +0,2208R, 50,0 % de win rate, PF 1,417 y +0,2801R de ventaja de filtrado. No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en BF16 para los 4.022 millones de parámetros más overhead; cuantizaciones de 8 bits o 4 bits reducirían el requisito, aunque no se documentan formatos publicados.
- GPU recomendadas: una sola GPU de consumo es suficiente según el autor; para producción con vLLM se recomienda una GPU con al menos 16 GB (RTX 4090, L40S, A100).
- Cabe en GPU de consumo: sí, el autor cita inferencia nativa BF16 en una única GPU de consumo.
- Opciones de despliegue: transformers, vLLM, text-generation-inference (TGI) y endpoints compatibles; la consola oficial MobiusDM-Console ofrece despliegue en navegador.
- Latencia y throughput: aproximadamente 34 segundos por activo en BF16 nativo en GPU de consumo, 12-15 segundos con vLLM y menos de 4 segundos por moneda en modo batched.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobiusDM-v2-Lite-4B | 4,02 B | no disponible | Velas OHLCV de un activo, 1H + 15M | Apache 2.0 | Hugging Face |
| MobiusDM-v2-Pro-4B | no disponible | no disponible | Doble flujo: activo objetivo + BTC, 1H + 15M | no disponible | Hugging Face |
| Qwen3-4B-Base | 4 B | no disponible | Modelo de lenguaje generalista | Apache 2.0 | Hugging Face |

La comparación con modelos de propósito general no es directa, ya que MobiusDM-v2-Lite-4B está especializado en una tarea de percepción de series temporales financieras y no compite en benchmarks de lenguaje general. No se conocen en la información disponible otros modelos abiertos de tamaño similar entrenados específicamente sobre velas OHLCV crudas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datos de mercado históricos, puede heredar sesgos de régimen (por ejemplo, sobrerrepresentación de tendencias alcistas o de determinados pares).
- Riesgo de alucinación: el modelo genera razonamiento en lenguaje natural y un JSON estructurado; aunque el formato sea autoconsistente, las justificaciones pueden no corresponder a una lógica causal real y las probabilidades calibradas no garantizan resultados futuros.
- Limitaciones de contexto e idioma: solo se declaran chino e inglés, y no se especifica la longitud de contexto, lo que limita su uso en conversaciones largas o documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no incluye garantías y el autor no ofrece avales de rendimiento en mercados reales.
- Caveat para producción: los benchmarks publicados son del propio autor (N=200, 80 pares) y no han sido replicados de forma independiente; el rendimiento en vivo puede diferir del ciego fuera de muestra.
- Dependencia de la calidad de los datos de entrada: la percepción de velas crudas exige OHLCV limpio y con marcas temporales consistentes; huecos o velas corruptas pueden degradar la salida sin aviso explícito.
- No apto como asesor financiero: las salidas son material de investigación y no constituyen recomendación de inversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MobiusQuant/MobiusDM-v2-Lite-4B
- Model card en chino: https://huggingface.co/MobiusQuant/MobiusDM-v2-Lite-4B/blob/main/README_ZH.md
- Variante Pro: https://huggingface.co/MobiusQuant/MobiusDM-v2-Pro-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Consola oficial: https://github.com/MobiusQuant/mobiusdm-console
- Sitio web: https://www.mobiusquant.ai
- Discord: https://discord.com/invite/eYR75gBq6Z
- Telegram: https://t.me/+QsEYULjEJB8wZmVk
- X (Twitter): https://x.com/MobiusQuantAI
