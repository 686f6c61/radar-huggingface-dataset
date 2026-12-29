# KhushiSenghani/indian-sms-extractor-lora

## Resumen

`KhushiSenghani/indian-sms-extractor-lora` es un adaptador LoRA de tipo PEFT construido sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, orientado a la extraccion de informacion estructurada en JSON a partir de mensajes SMS bancarios y de UPI indios, asi como de otros documentos textuales (facturas GST, direcciones, ofertas de empleo). Lo publica la usuaria KhushiSenghani en Hugging Face con licencia Apache 2.0 y el repositorio ocupa unos 0,1 GB.

El adaptador resuelve un problema muy concreto: dado un mensaje de texto y una lista de campos (schema), devuelve un objeto JSON con los valores extraidos y `null` para los campos ausentes. Se distribuye como adaptador sobre el Qwen2.5-1.5B-Instruct, por lo que no requiere un modelo nuevo: se carga el base y se aplica el LoRA mediante la libreria `peft`. El autor informa de mejoras sustanciales sobre el base en su evaluacion propia (92,9% de mensajes completos correctos frente al 20,0% del modelo base en 70 mensajes escritos a mano y reales).

Es relevante para desarrolladores que necesiten un extractor ligero, desplegable en hardware modesto (modelo base de 1.500 millones de parametros) y especializado en un dominio muy vertical como el de los SMS transaccionales indios, sin depender de APIs de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 1.500 millones (1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`); el autor indica ingles y Hinglish en alfabeto latino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.500 millones de parametros de la familia Qwen2.5 de Alibaba. El repositorio solo contiene los pesos del adaptador (tamano 0,1 GB), por lo que en inferencia hay que cargar el modelo base y aplicar el LoRA con `PeftModel.from_pretrained`.

El entrenamiento se realizo con 3.000 documentos **sinteticos** generados por el propio codigo del autor (`generate_data.py` en el repositorio de GitHub), que cubren SMS de UPI y bancarios, facturas GST, direcciones, ofertas de empleo y mensajes no transaccionales como OTP y promociones. No se usaron datos personales reales. Facturas de electricidad y billetes de tren se dejaron fuera del conjunto de entrenamiento para evaluar la generalizacion a tipos de documento no vistos. La evaluacion se hizo con 68 SMS bancarios sinteticos de terceros, 70 mensajes escritos a mano y reales, y 200 documentos sinteticos de tipos no vistos (facturas y billetes). No se informa de tecnicas de RLHF ni DPO ni se detalla el numero total de tokens de entrenamiento.

## Capacidades

- Extraccion de informacion estructurada: convierte un mensaje de texto mas un schema de campos en un objeto JSON.
- Manejo de valores ausentes: devuelve `null` para los campos que no aparecen en el mensaje.
- Dominio especializado en SMS bancarios y de UPI indios (importes, numeros de cuenta enmascarados, referencias UPI, fechas, contrapartes).
- Extraccion en otros documentos textuales: facturas GST, direcciones y ofertas de empleo.
- Deteccion de mensajes no transaccionales (OTP, promociones).
- Ingles y Hinglish en alfabeto latino.
- Salida determinista con decodificacion greedy (`do_sample=False`) en el ejemplo del autor.
- Sin soporte de tool calling, vision, audio ni modo thinking (no mencionado).

## Casos de uso

- **Conciliacion bancaria automatica**: procesar SMS de transacciones de UPI y tarjeta con el schema `upi_sms` para extraer importe, fecha, cuenta y contraparte en JSON, reduciendo el trabajo manual de cuadre en aplicaciones financieras. El adaptador obtiene un 92,9% de mensajes completos correctos en mensajes reales.
- **Enriquecimiento de historiales financieros**: alimentar un pipeline ETL que lea SMS depositados por el usuario en una app de finanzas personales y los convierta en filas estructuradas para analitica.
- **Deteccion de fraude y alertas de pago**: identificar hacia donde va el dinero (pago a terceros, credito NEFT) y cruzar con sistemas de riesgo; util por la salida JSON normalizada y por el bajo coste de ejecucion en local.
- **Extraccion de datos de direcciones y facturas GST**: usar los schemas correspondientes para poblar CRM o sistemas de facturacion desde textos copiados de documentos, con la advertencia de que los tipos de documento no vistos tienen menor precision (84,5%).
- **Filtrado de mensajes OTP y promociones**: clasificar como no transaccionales los SMS que no llevan informacion financiera, para renombrarlos o archivarlos de forma automatica.
- **Procesamiento offline en dispositivos modestos**: al ser un LoRA sobre un modelo de 1.500 millones de parametros, se puede ejecutar en una GPU consumer para procesar lotes de SMS localmente sin enviar datos financieros a servicios externos.
- **Evaluacion de pipelines de extraccion**: servir como linea base reproducible y ligera frente a modelos de mayor tamano (el autor lo compara con GPT OSS 120B) en tareas de extraccion de SMS indios.

## Benchmarks y rendimiento

Resultados informados por el autor en la model card (porcentaje de documentos completamente correctos):

| Test | Base 1.5B | Adaptador | GPT OSS 120B |
|---|---|---|---|
| 68 SMS bancarios sinteticos de terceros | 10,3% | 97,1% (conjunto usado como desarrollo en v4, optimista) | 91,2% |
| 70 mensajes escritos a mano y reales | 20,0% | 92,9% | 95,7% |
| 200 documentos sinteticos de tipos no vistos (facturas, billetes) | 77,0% | 84,5% | No disponible |

El autor senala que la diferencia entre el adaptador y GPT OSS 120B sobre los 138 mensajes no es estadisticamente significativa y recomienda leer estos resultados como evidencia, no como garantia, dado el tamano reducido de las muestras.

## Requisitos de hardware

- El adaptador LoRA ocupa ~0,1 GB; el modelo base `Qwen2.5-1.5B-Instruct` anade sus ~3 GB en fp32 o ~1,5-2 GB en fp16/bf16.
- VRAM estimada: alrededor de 3-4 GB en fp32 para el base mas activaciones de generacion; menos de 2 GB en bf16 (estimacion).
- Cabe en GPU consumer (RTX 3060 12 GB, RTX 4070, RTX 4090); tambien en GPU de datacenter como A100 o H100, aunque sobredimensionadas para este tamano.
- Despliegue: carga directa con `transformers` + `peft` (ejemplo oficial del autor). No se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI; al ser un adaptador LoRA habria que fusionarlo con el base para exportar a GGUF o usar soporte de adaptadores si la herramienta lo permite.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (mencionado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-1.5B-Instruct) | 1.5B base + LoRA | No disponible | 92,9% en 70 mensajes reales; 84,5% en documentos no vistos | Apache 2.0 | Hugging Face + GitHub |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible aqui | 20,0% en los mismos 70 mensajes | Apache 2.0 | Hugging Face |
| GPT OSS 120B | 120B (referencia del autor) | No disponible | 95,7% en 70 mensajes; 91,2% en 68 sinteticos | No disponible aqui | Referencia |
| Otros modelos de extraccion JSON de ~1.5B | No disponible | No disponible | No disponible | No disponible | No disponible |

El adaptador ofrece un rendimiento cercano al modelo de 120B con un coste computacional dos ordenes de magnitud inferior, aunque en un dominio estrecho.

## Limitaciones y advertencias

- Solo texto: no admite imagenes, escaneos ni PDF.
- Solo ingles y Hinglish en alfabeto latino; no cubre otros alfabetos (devanagari) ni otros idiomas indios.
- Una transaccion por mensaje; no extrae lineas detalladas de facturas.
- Las fechas se interpretan dia primero y, si no llevan ano, se devuelve `null`.
- Menor precision en tipos de documento no vistos durante el entrenamiento (nombres de pasajeros en billetes, proveedores en facturas).
- Errores conocidos: en un credito NEFT devolvio "NEFT" como contraparte; algunas formulaciones de direccion ("...ko bheje") se clasificaron mal.
- Uso no recomendado para decisiones legales, fiscales o financieras sin revision humana.
- Conjuntos de evaluacion pequenos (68, 70 y 200 documentos): los resultados son evidencia, no garantia.
- El adaptador es derivado de Qwen2.5-1.5B-Instruct (Apache 2.0); los pesos base deben descargarse aparte y respetar su licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/KhushiSenghani/indian-sms-extractor-lora
- Repositorio GitHub (codigo, generador de datos, evaluacion, `schemas.py` y `SUPPORTED.md`): https://github.com/ksenghani16/indian-sms-to-json
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
