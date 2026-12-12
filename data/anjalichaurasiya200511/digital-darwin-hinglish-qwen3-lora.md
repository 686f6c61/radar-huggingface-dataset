# AnjaliChaurasiya200511/digital-darwin-hinglish-qwen3-lora

## Resumen

Digital Darwin Hinglish Qwen3 LoRA es un adaptador LoRA de precision FP16 publicado por Anjali Chaurasiya como candidatura a la seccion B del programa Digital Darwin. Se construye sobre el modelo base Qwen/Qwen3-0.6B y se especializa en una unica tarea: la extraccion estructurada de seis campos a partir de mensajes de atencion al cliente de supermercado, en ingles y en hinglish (romanizacion informal del hindi con mezcla de ingles).

El adaptador no pretende ser un modelo generalista, sino un ajuste fino de proposito muy concreto que transforma el comportamiento del modelo base en la generacion de JSON valido con un esquema fijo. La relevancia practica esta en la mejora medida: el modelo base apenas producia JSON valido en el 3,50 % de los casos, mientras que el adaptador alcanza un 100 % de JSON valido y un 99,50 % de cumplimiento estricto del esquema sobre el conjunto de test sintetico congelado.

Con solo 0,6 mil millones de parametros en el modelo base, el adaptador es ligero (repositorio de aproximadamente 0,1 GB) y esta pensado para ejecutarse en hardware modesto, incluso en una unica GPU T4 como la empleada durante el entrenamiento. La licencia Apache 2.0 facilita su reutilizacion comercial, aunque el alcance real del modelo queda limitado a la tarea y al dominio de datos sinteticos con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-0.6B |
| Parametros totales | 0,6 mil millones en el modelo base (tamano del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la informacion) |
| Tipos de cuantizacion | Entrenado en FP16; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles y hinglish (segun datos de entrenamiento); lista oficial no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA / alpha / dropout | 16 / 32 / 0,05 |
| Revision del modelo base | c1899de289a04d12100db370d81485cdf75e47ca |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica mediante LoRA de rango 16 y alpha 32 con dropout 0,05 sobre el modelo Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El entrenamiento se realizo en una unica GPU T4 en precision FP16 durante 2 epocas, con calculo de perdida unicamente sobre los tokens del asistente (assistant-only loss), lo que concentra el ajuste en la salida estructurada y no en el prompt de entrada.

Los datos de entrenamiento son sinteticos: mensajes en ingles y hinglish que cubren ocho intenciones de reclamacion y tres sentimientos, repartidos en 1.500 filas de entrenamiento, 200 de validacion y 200 de test. La tarea consiste en extraer seis campos estructurados de cada mensaje. No se documenta el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO; el ajuste es de tipo supervisado (SFT) sobre instrucciones y salidas estructuradas.

## Capacidades

- Extraccion estructurada de seis campos a partir de mensajes de atencion al cliente de supermercado, con salida en JSON.
- Generacion de JSON valido y conforme a un esquema estricto en el 100 % y 99,50 % de los casos respectivamente sobre el test sintetico.
- Comprension de mensajes en ingles y en hinglish romanizado (mezcla informal de hindi e ingles).
- Clasificacion implicita de intencion de reclamacion (ocho categorias) y sentimiento (tres categorias) como parte de la extraccion.
- Generacion de texto conversacional heredada del modelo base Qwen3-0.6B, aunque no es el objetivo del ajuste.
- Soporte de tool calling y function calling: no documentado para este adaptador.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, vision o audio: no disponibles en este adaptador.

## Casos de uso

- Triaje automatizado de tickets de soporte: el adaptador convierte un mensaje libre de un cliente en un JSON con seis campos normalizados, lo que permite enrutar la reclamacion al equipo adecuado sin intervencion manual.
- Extraccion de entidades en bandejas de correo de atencion al cliente: se procesan lotes de mensajes en ingles y hinglish para poblar un CRM o una base de datos de incidencias con campos estructurados.
- Normalizacion de datos para analitica: al transformar texto no estructurado en registros con esquema fijo, facilita agregaciones y metricas sobre volumen de reclamaciones por intencion y sentimiento.
- Prototipado rapido en entornos con recursos limitados: al pesar unos 0,1 GB y ejecutarse sobre una T4, permite desplegar un extractor especializado en maquinas modestas o incluso en entornos de desarrollo con GPU de gama baja.
- Clasificacion de sentimiento y priorizacion: el campo de sentimiento extraido permite priorizar mensajes negativos en colas de soporte y medir la satisfaccion de forma automatica.
- Base para ajustes posteriores en dominios concretos: al ser un adaptador LoRA ligero sobre Qwen3-0.6B, sirve como punto de partida para reentrenar con datos reales de un negocio especifico manteniendo el mismo esquema de seis campos.
- Evaluacion comparativa de pipelines de extraccion: util como referencia de linea base especializada frente al modelo base sin ajustar en tareas de structured output.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de test sintetico congelado, con ajustes de generacion identicos entre modelo base y adaptador:

| Metrica | Qwen3-0.6B original | Adaptador LoRA FP16 |
|---|---:|---:|
| JSON valido en bruto | 3,50 % | 100,00 % |
| Esquema estricto en bruto | 3,50 % | 99,50 % |
| F1 de campo (micro) | 7,09 % | 97,27 % |
| Exact match | 0,50 % | 87,00 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,6 mil millones de parametros en FP16 ocupa aproximadamente 1,2 GB de pesos; con overhead de activaciones y cache KV, un despliegue tipico requiere del orden de 2 a 4 GB de VRAM, aunque no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizo en una unica T4.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3050, RTX 3060, RTX 4060 o superiores, asi como en GPUs integradas con suficiente memoria compartida en cuantizacion.
- Opciones de despliegue: PEFT con Transformers (carga del adaptador sobre el modelo base), y potencialmente llama.cpp u Ollama tras fusionar el adaptador y convertir a GGUF; vLLM y TGI son viables si se fusionan los pesos, aunque no se documenta soporte explicito del adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Digital Darwin Hinglish Qwen3 LoRA (este) | 0,6 B (base) | No disponible | Extraccion estructurada hinglish/ingles | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-0.6B (base sin ajustar) | 0,6 B | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de extraccion sobre modelos pequenos | Variable | Variable | Structured output | Variable | No disponible |

La comparacion directa con alternativas especializadas en extraccion hinglish no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia medida en el test sintetico es sustancial en las cuatro metricas de la tabla de benchmarks.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: los escenarios no reflejan necesariamente la variabilidad real de mensajes de clientes, y los limites de entidades, intenciones ambiguas, romanizacion informal y formatos numericos pueden diferir en produccion.
- El rendimiento medido (97,27 % de F1 micro, 87 % de exact match) corresponde a un unico conjunto de test sintetico congelado; no hay validacion sobre datos reales.
- Riesgo de alucinacion y de campos mal delimitados en mensajes fuera de distribucion, especialmente con hinglish muy coloquial o con mezcla de idiomas no representada.
- Cobertura linguistica limitada a ingles y hinglish; otros idiomas no estan soportados de forma fiable.
- El adaptador debe cargarse junto con la revision exacta del modelo base indicada (c1899de289a04d12100db370d81485cdf75e47ca); otras revisiones pueden degradar el comportamiento.
- Licencia Apache 2.0 permisiva para uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de entrenamiento.
- Sin descargas ni likes en el momento de la consulta, y sin documentacion sobre sesgos especificos; se recomienda auditar antes de cualquier despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnjaliChaurasiya200511/digital-darwin-hinglish-qwen3-lora
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio PEFT: https://github.com/huggingface/peft
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este adaptador.
