# Kewalb/adaption_indian_bank_sms_parsing

## Resumen

`Kewalb/adaption_indian_bank_sms_parsing` es un adaptador LoRA sobre el modelo base `Qwen/Qwen3.5-2B` disenado para convertir mensajes SMS de transacciones bancarias, de tarjeta y de UPI de la India en un objeto JSON estructurado con un esquema fijo de diez campos. Lo desarrolla el autor independiente Kewalb para el Adaptive Intelligence Challenge de Adaption (HackCulture, diciembre de 2026), y el entrenamiento se realizo integramente con herramientas de Adaption (Adaptive Data para el dataset y AutoScientist para el ajuste supervisado).

El modelo resuelve un problema muy concreto de ingenieria: la extraccion determinista de entidades financieras a partir de texto no estructurado y heterogeneo (distintos bancos, formatos de fecha, simbolos de moneda y mensajes Hinglish). Frente al modelo base, el adaptador mejora la tasa de acierto en la tarea del 27 al 73 por ciento segun la evaluacion head-to-head de AutoScientist, con una perdida de entrenamiento de aproximadamente 0,2.

Es relevante porque demuestra un patron de adaptacion de bajo coste (LoRA de rango 16 sobre 2.000 pares sinteticos) para una tarea de extraccion JSON en un dominio regulado, con un modelo base de 2B parametros que cabe en GPU de consumo. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre Qwen3.5-2B; el modelo base es multimodal imagen+texto |
| Parametros totales | No disponible (modelo base de 2B parametros; el adaptador LoRA ocupa 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles e Hinglish (la model card declara `en` y `hi`; solo se entrenan esos dos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT); requiere cargar el base `Qwen/Qwen3.5-2B` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B`, un modelo multimodal de 2B parametros. El ajuste es un SFT con LoRA en formato chat, calculando la perdida solo sobre las completions. La configuracion de LoRA es rango 16, alpha 32 y dropout 0, con modulos objetivo q, k, v, o, gate, up y down projections. El entrenamiento duro 3 epocas con tasa de aprendizaje 1e-5, schedule coseno, 3 por ciento de warmup, ratio minimo de LR 0,1 y gradient clipping de 1,0.

El dataset consta de 2.000 pares instruccion-respuesta sinteticos generados con Adaption *Invent a Dataset*, sin datos reales de clientes. La cobertura incluye SMS con estilos de multiples bancos y emisores de tarjeta indios, importes escritos como Rs., Rs, INR o el simbolo de rupia (con y sin comas), cuatro formatos de fecha, aproximadamente un 20 por ciento de Hinglish, y casos dificiles como reembolsos, reversiones, transacciones fallidas, OTP y mensajes promocionales que parecen transacciones. La distribucion es de un 65 por ciento de debitos y un 35 por ciento de creditos en 16 categorias. Existe un conjunto de test separado de 200 filas generado con un prompt mas estricto y nunca usado en entrenamiento.

Un hallazgo documentado por el autor: un primer experimento que anadio unas 5.000 filas de expansion de dominio de Adaption (6.992 filas en total) produjo respuestas mucho mas largas (428 palabras de media frente a 23 de esta tarea), una tasa de acierto inferior (35 a 66) y una perdida de aproximadamente 1,1. El modelo publicado entrena solo con las 2.000 filas con la forma exacta de la tarea.

## Capacidades

- Extraccion de JSON estructurado a partir de SMS financieros en un esquema fijo de diez campos: `type`, `amount`, `currency`, `account_last4`, `merchant_or_party`, `channel`, `category`, `date`, `available_balance` y `reference_id`.
- Clasificacion de transacciones en 16 categorias (alimentacion, comestibles, compras, viajes, combustible, facturas, alquiler, salario, transferencia, prestamo/EMI, inversion, ocio, salud, retirada de efectivo, reembolso y otras).
- Identificacion del canal de pago entre UPI, tarjeta, NEFT, IMPS, RTGS, ATM, banca electronica, domiciliacion y otros.
- Normalizacion de fechas a formato `YYYY-MM-DD` y de importes a numero, con deteccion de simbolos de moneda variados.
- Deteccion de mensajes no transaccionales (OTP, promociones) devolviendo `type: null`.
- Manejo de cuentas enmascaradas del tipo `XX4417`.
- Procesamiento de texto en ingles y Hinglish.
- Generacion de texto conversacional heredada del modelo base, aunque el adaptador esta especializado en la tarea de extraccion.
- No dispone de soporte documentado de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Clasificacion automatica de gastos en aplicaciones de finanzas personales: el modelo recibe el texto del SMS y devuelve directamente un JSON con importe, comercio, categoria y fecha, que se inserta en la base de datos del usuario sin necesidad de parseo adicional. Es adecuado porque el esquema de salida es fijo y validable.
- Conciliacion de movimientos bancarios en herramientas de contabilidad: los SMS de debito y credito se convierten en registros estructurados con `reference_id` y `available_balance`, lo que permite cruzar operaciones con extractos bancarios.
- Deteccion de suscripciones y cargos recurrentes: al extraer `merchant_or_party` y `channel` de forma consistente, se pueden agrupar pagos periodicos por comercio y detectar cargos no reconocidos.
- Motores de presupuesto con reglas por categoria: los 16 valores de `category` permiten aplicar umbrales de gasto por area (por ejemplo, alertar cuando `food` supera un limite mensual) sin modelos adicionales.
- Enrutado de notificaciones en sistemas de alerta: los mensajes OTP o promocionales se descartan con `type: null`, evitando falsos positivos en paneles de transacciones.
- Procesamiento por lotes de historicos de SMS para investigacion o analisis de consumo: el modelo cabe en GPU de consumo y el adaptador de 0,2 GB permite ejecutar inferencia sobre miles de mensajes en una sola tarjeta.
- Extraccion de datos para demos y pruebas de integracion: al entrenarse solo con datos sinteticos y no requerir datos reales de clientes, es util para prototipar pipelines de ingesta financiera sin exponer informacion personal.

## Benchmarks y rendimiento

Los unicos datos publicados son las tasas de acierto head-to-head medidas por Adaption AutoScientist sobre evaluaciones held-out derivadas del dataset:

| Evaluacion | Qwen3.5-2B base | Este modelo |
|---|---|---|
| Tasa de acierto en el dataset de la tarea | 27 | 73 |
| Tasa de acierto en la categoria de finanzas personales | 40 | 70 |

La perdida de entrenamiento descendio hasta aproximadamente 0,2. El autor menciona tambien un experimento previo con 6.992 filas que alcanzo una tasa de 35 a 66 y una perdida de aproximadamente 1,1.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El repositorio incluye `eval.py`, que calcula tasa de JSON valido, coincidencia exacta y precision por campo sobre el conjunto de test de 200 filas, pero no se publican sus cifras absolutas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 2B parametros; en float16 requiere aproximadamente 4-5 GB de VRAM, y en cuantizacion de 4 bits (GGUF o AWQ) puede bajar a unos 1,5-2 GB. El adaptador LoRA anade solo 0,2 GB. Estas cifras son estimaciones a partir del tamano del modelo base, no datos publicados.
- GPU recomendadas: el autor demuestra la evaluacion en una GPU T4 gratuita de Kaggle, lo que indica que el modelo funciona en tarjetas de gama media-baja. Para produccion con mayor throughput, una RTX 4090 o una A10G son suficientes; no se requiere A100 ni H100.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM en float16 (RTX 3060, RTX 4060, RTX 4070) y en tarjetas con 4 GB si se cuantiza el base.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `AutoModelForImageTextToText` y `peft.PeftModel`. Para servir en produccion seria necesario fusionar el adaptador con el base y exportar a un formato compatible con vLLM, TGI o llama.cpp/Ollama; el autor no documenta estas rutas.
- Latencia y throughput estimados: no disponible.
- Nota critica de carga: el modelo base debe cargarse con `AutoModelForImageTextToText`, no con la clase solo-texto. Si se usa la clase de texto, las capas se renombran y PEFT deja silenciosamente los pesos LoRA a cero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kewalb/adaption_indian_bank_sms_parsing | Base 2B + LoRA | No disponible | Extraccion JSON de SMS bancarios indios | Apache 2.0 | Hugging Face, 37 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Modelo multimodal generalista | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de extraccion JSON genericos | Variable | No disponible | Extraccion estructurada generica | Variable | Hugging Face |

La comparativa mas directa es con el propio modelo base: el adaptador mejora la tasa de acierto en la tarea del 27 al 73 y en la categoria de finanzas personales del 40 al 70, a cambio de especializarse y perder generalidad fuera del dominio de SMS bancarios indios. No se dispone de datos publicados de otros adaptadores especializados en SMS bancarios indios para una comparacion numerica.

## Limitaciones y advertencias

- Entrenado exclusivamente con mensajes sinteticos; los formatos reales de SMS bancarios cambian con el tiempo y pueden incluir patrones no cubiertos por el dataset.
- Los campos `category` y `channel` se infieren a partir del texto y pueden ser incorrectos cuando el mensaje es ambiguo.
- No es un detector de fraude ni de OTP: solo estructura lo que el mensaje dice. No debe alimentarse con OTP reales ni numeros de cuenta completos en registros de produccion.
- Solo soporta ingles e Hinglish; otras lenguas indias quedan fuera del alcance.
- El modelo base es multimodal imagen+texto; cargarlo con la clase de texto de `transformers` deja los pesos LoRA a cero sin aviso, lo que produce salidas incorrectas silenciosamente.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el tratamiento de datos financieros personales recae en el integrador.
- No hay datos publicados sobre longitud de contexto efectiva, cuantizaciones soportadas ni rendimiento en benchmarks estandar.
- El modelo tiene 37 descargas y 0 likes en Hugging Face, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kewalb/adaption_indian_bank_sms_parsing
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption (plataforma usada para dataset y entrenamiento): no disponible
- Repositorio de codigo de evaluacion (`eval.py`, `score_bank_sms_parser.ipynb`): no disponible como URL independiente; se menciona en la model card del repositorio de Hugging Face
- Paper o blog tecnico: no disponible
