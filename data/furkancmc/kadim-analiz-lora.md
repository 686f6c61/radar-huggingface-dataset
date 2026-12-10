# furkancmc/kadim-analiz-lora

## Resumen

KADİM Analysis LoRA (`kadim-analiz-lora`) es un adaptador LoRA desarrollado por el usuario furkancmc sobre el modelo base Qwen2.5-7B-Instruct, en su variante cuantizada a 4 bits de Unsloth. Su funcion es leer una peticion o carta oficial en turco y devolver un analisis estructurado en JSON con el tipo de documento, el tipo de remitente, el tema principal, la accion solicitada, las entidades clave, la informacion ausente y un resumen breve. Forma parte del sistema KADİM (Kamu Dilekçe ve İnceleme Mekanizması), un agente de extremo a extremo para correspondencia del sector publico presentado a la competicion TEKNOFEST 2026 de agentes de lenguaje.

El adaptador se entrena con QLoRA de 4 bits y ajuste supervisado mediante TRL y Unsloth, con rango 16, alpha 16 y dropout 0 sobre los modulos de atencion y MLP del transformer. El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador en safetensors, no el modelo completo, por lo que requiere descargar el base de aproximadamente 7.000 millones de parametros y aplicar el adaptador con PEFT.

Su relevancia practica reside en el dominio acotado: clasifica documentos municipales turcos en 5 tipos de documento, 4 tipos de remitente y 58 temas que se mapean de forma determinista a 11 direcciones municipales. No predice la direccion destino, sino que esa asignacion se resuelve con una tabla fija del repositorio, lo que reduce el riesgo de errores en la derivacion administrativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 7.000 millones (modelo base Qwen2.5-7B-Instruct); adaptador LoRA de rango 16 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | Base en 4 bits (bitsandbytes, `bnb-4bit`); adaptador en safetensors sin cuantizar |
| Idiomas soportados | Turco |
| Licencia | MIT (modelo base Apache-2.0) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atencion por causalidad estandar. El ajuste se realizo con QLoRA a 4 bits, es decir, el base se mantiene cuantizado y se entrenan unicamente las matrices de bajo rango insertadas en `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Los hiperparametros del adaptador son rango 16, alpha 16 y dropout 0, con ajuste supervisado (SFT) mediante TRL y Unsloth. No se menciona en la informacion disponible el uso de RLHF o DPO.

El conjunto de entrenamiento es `furkancmc/kadim-analiz-data`, compuesto por 2.444 documentos sinteticos en turco (1.957 de entrenamiento, 246 de validacion y 241 de prueba) que cubren 58 temas y 11 direcciones municipales. Los datos se generaron con la API de DeepSeek mediante scripts especificos por direccion incluidos en el repositorio del proyecto. Todos los registros son sinteticos y no contienen datos reales de ciudadanos. El adaptador espera un system prompt concreto definido en el repositorio y genera la salida como un unico objeto JSON con un esquema fijo de siete campos.

## Capacidades

- Analisis y clasificacion de documentos: identifica el tipo entre 5 categorias (`TALEP_DILEKCE_BASVURUSU`, `BILGI_TALEBI`, `SIKAYET_IHBAR_BASVURUSU`, `ITIRAZ_IDARI_BASVURU`, `KURUMLAR_ARASI_RESMI_YAZI`).
- Clasificacion del remitente en 4 tipos: ciudadano, institucion publica, entidad privada y organo judicial.
- Clasificacion tematica en 58 temas municipales, con mapeo determinista posterior a 11 direcciones.
- Extraccion de entidades clave en una lista de pares tipo-valor con 16 tipos, entre ellos persona, fecha, numero de documento, numero de expediente, importe y detalle del evento.
- Deteccion de informacion ausente en el expediente, como un numero de parcela que falta en una solicitud urbanistica.
- Generacion de resumen breve del documento y de la accion solicitada en una frase.
- Salida estructurada en JSON, adecuada para su consumo por pipelines posteriores.
- Soporte de conversacion mediante plantilla de chat (formato de mensajes system/user).
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Triage de correspondencia municipal: el adaptador procesa cada peticion entrante y devuelve tipo de documento, tema y remitente, lo que permite encolar el expediente en la bandeja de la direccion correcta mediante la tabla determinista de temas a direcciones.
- Extraccion de entidades para registro documental: los pares tipo-valor (fechas, numeros de expediente, importes) se vuelcan directamente en el sistema de gestion documental, reduciendo la introduccion manual de datos por parte del personal.
- Deteccion de expedientes incompletos: el campo `missing_information` permite generar automaticamente un requerimiento al ciudadano cuando falta un dato obligatorio, como la referencia catastral en una solicitud de licencia.
- Resumen para revision humana: el resumen breve y la accion solicitada sirven como vista previa en la interfaz del funcionario, que revisa el analisis antes de seleccionar la legislacion aplicable.
- Clasificacion de escritos entre administraciones: los documentos de tipo `KURUMLAR_ARASI_RESMI_YAZI` con remitente `KAMU_KURUMU` se pueden enrutar a un flujo distinto del de las peticiones ciudadanas.
- Apoyo en la gestion de reclamaciones y quejas: la distincion entre `SIKAYET_IHBAR_BASVURUSU` e `ITIRAZ_IDARI_BASVURU` permite separar los circuitos de tramitacion y asignar plazos distintos.
- Despliegue en un agente completo: en el sistema KADİM se sirve con vLLM multi-LoRA junto a `kadim-yazi-lora` sobre un unico base Qwen2.5-7B-Instruct compartido, lo que reduce el coste de infraestructura frente a servir dos modelos completos.
- Prototipado de sistemas de analisis documental en turco: al ser un adaptador MIT sobre un base Apache-2.0, sirve como punto de partida para ajustar el esquema a otras administraciones.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de prueba reservado de 241 registros, con el modelo base y el adaptador evaluados en las mismas condiciones:

| Metrica | Modelo base | Adaptador | Ganancia |
|---|---:|---:|---:|
| Precision de `document_type` | 70,1% | 85,5% | +15,4 pts |
| Precision de `sender_type` | 78,0% | 95,4% | +17,4 pts |
| Precision de `missing_information` | 74,3% | 97,9% | +23,6 pts |
| Precision de `primary_topic` (58 clases) | no disponible | 72,2% | no disponible |

La precision de `missing_information` mide la tasa con la que el modelo decide correctamente si al documento le falta informacion requerida. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base en 4 bits ocupa aproximadamente 4-5 GB de pesos; con cache KV y overhead de ejecucion conviene disponer de 8-10 GB para secuencias cortas y de 12-16 GB para contextos largos. El adaptador anade unos pocos cientos de MB.
- GPU recomendadas: A100 o H100 para servir con vLLM multi-LoRA en produccion; L40S o RTX 6000 Ada como alternativas de coste medio.
- GPU de consumo: cabe en RTX 4090 (24 GB) y en RTX 3090 (24 GB) con holgura; en GPUs de 12 GB como la RTX 3060 o la RTX 4070 es viable con cuantizacion del base a 4 bits y contextos moderados.
- Opciones de despliegue: vLLM con soporte multi-LoRA es la opcion documentada por el autor para el sistema completo; PEFT con Transformers y bitsandbytes para pruebas; llama.cpp u Ollama requeririan convertir el adaptador a GGUF, lo que no se documenta en la informacion disponible. TGI no se menciona.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion se realiza con `do_sample=False` y un maximo de 768 tokens nuevos, lo que acota la latencia por documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kadim-analiz-lora | 7.000 M (base) + LoRA r16 | no disponible | Extraccion JSON de documentos municipales turcos | MIT (base Apache-2.0) | Hugging Face |
| Qwen2.5-7B-Instruct | 7.000 M | no disponible en la informacion proporcionada | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| kadim-yazi-lora | 7.000 M (base) + LoRA | no disponible | Redaccion de respuestas administrativas en turco | MIT | Hugging Face |
| kadim-ocr-lora | 7.000 M (base) + LoRA | no disponible | OCR de documentos turcos | MIT | Hugging Face |

La comparacion principal es contra el propio base sin ajustar, que obtiene entre 15 y 24 puntos menos en las metricas de clasificacion del conjunto de prueba. Los adaptadores hermanos del mismo autor cubren tareas complementarias (redaccion y OCR) y comparten el mismo base, por lo que no son alternativas directas sino componentes del mismo sistema.

## Limitaciones y advertencias

- Entrenado exclusivamente con documentos sinteticos: el rendimiento sobre documentos reales escaneados o con ruido puede ser inferior al reportado.
- El alcance se limita a correspondencia municipal turca; el comportamiento sobre otros tipos de texto o instituciones no esta caracterizado.
- La clasificacion tematica sobre 58 clases es el campo mas debil, con un 72,2% de precision, lo que implica que aproximadamente uno de cada cuatro temas puede asignarse de forma incorrecta y, con ello, derivar a la direccion equivocada.
- La salida es JSON generado por un modelo de lenguaje y debe validarse contra el esquema antes de usarse en sistemas posteriores; no hay garantia de que sea JSON parseable en todos los casos.
- El adaptador espera un system prompt concreto; usarlo con otro prompt puede degradar la calidad de la salida.
- Uso previsto como apoyo a la decision, no para decisiones administrativas totalmente automatizadas: requiere revision por un funcionario.
- Riesgo de alucinacion en la extraccion de entidades y en el resumen, especialmente con documentos ambiguos o incompletos.
- No se documentan sesgos especificos, pero al entrenarse con datos generados por un modelo comercial puede heredar sesgos de ese generador.
- Licencia MIT para el adaptador y Apache-2.0 para el base: ambas permiten uso comercial, aunque conviene revisar las condiciones del base y de los datos sinteticos.
- El repositorio tiene un numero muy bajo de descargas (7) y ninguna valoracion, por lo que no hay evidencia de uso independiente en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/furkancmc/kadim-analiz-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/furkancmc/kadim-analiz-data
- Repositorio del proyecto: https://github.com/furkancmc/teknofest-kadim-kamu-evrak-ajani
- Adaptador de redaccion: https://huggingface.co/furkancmc/kadim-yazi-lora
- Adaptador de OCR: https://huggingface.co/furkancmc/kadim-ocr-lora
