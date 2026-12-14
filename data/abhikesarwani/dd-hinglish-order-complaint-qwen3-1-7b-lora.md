# AbhiKesarwani/dd-hinglish-order-complaint-qwen3-1.7b-lora

## Resumen

El modelo `dd-hinglish-order-complaint-qwen3-1.7b-lora` es un adaptador LoRA publicado por AbhiKesarwani sobre el modelo base Qwen/Qwen3-1.7B. Su funcion es leer una reclamacion de pedido escrita en ingles o hinglish (hindi en alfabeto latino) y devolver un unico objeto JSON con seis campos estructurados: intencion, sentimiento, identificador de pedido, nombre de producto, ciudad y cantidad en rupias. Nace como solucion a un ejercicio practico de extraccion de informacion en el contexto de atencion al cliente para el sector del comercio electronico en la India.

El adaptador es pequeno (unos 70 MB) y se distribuye unicamente como pesos PEFT en safetensors; requiere descargar el modelo base Qwen3-1.7B (aproximadamente 4,1 GB en total con el adaptador). La ventana de contexto heredada del modelo base Qwen3-1.7B es de 32.768 tokens, aunque el caso de uso esta pensado para mensajes cortos de entre 30 y 120 palabras.

Su relevancia actual radica en que demuestra un flujo de trabajo completo de ajuste fino con LoRA sobre un modelo pequeno y de licencia permisiva (Apache 2.0), con evaluacion estricta sobre un conjunto de test sintetico congelado de 240 registros. El autor reporta una mejora sustancial frente al modelo base sin ajustar: el exact match pasa del 33,33 % al 91,67 %, y el F1 de campo (micro) del 82,09 % al 97,99 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-1.7B |
| Parametros totales | No disponible (el adaptador ronda los 70 MB; el modelo base Qwen3-1.7B tiene 1,7 mil millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el modelo base admite cuantizaciones estandar de Qwen3) |
| Idiomas soportados | Ingles (en) e hindi en alfabeto latino, hinglish (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA de rango 16 y alpha no especificado en la informacion disponible, sobre el modelo Qwen3-1.7B en su revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`. Qwen3-1.7B es un transformer decoder-only denso de 1,7 mil millones de parametros con soporte nativo de modo de razonamiento (etiquetas think) que, en este caso, se desactiva durante la inferencia. El adaptador modula los pesos del modelo base para especializarlo en extraccion de informacion estructurada, sin modificar la arquitectura subyacente.

El conjunto de datos de entrenamiento es completamente sintetico: 2.080 reclamaciones en ingles y hinglish (40 % hinglish en cada particion), divididas en 1.600 de entrenamiento, 240 de validacion y 240 de test, con separacion por familia de escenarios. Un catalogo de escenarios con semilla fija determino las etiquetas y Claude Code (claude-sonnet-5-5) genero los mensajes. Solo 121 registros fueron revisados por el desarrollador con etiquetas sugeridas por IA (108 aceptadas, 13 corregidas), lo que constituye una verificacion asistida por IA de una muestra, no una anotacion independiente. No se incluyen datos reales de clientes. El protocolo de inferencia emplea el prompt `extract-v1`, decodificacion greedy, razonamiento Qwen3 desactivado y un maximo de 128 tokens nuevos.

## Capacidades

- Extraccion de informacion estructurada: genera un objeto JSON con exactamente seis claves (`intent`, `sentiment`, `order_id`, `product_name`, `city`, `amount_inr`).
- Clasificacion de intencion en ocho categorias: `late_delivery`, `missing_item`, `damaged_item`, `wrong_item`, `refund_status`, `payment_issue`, `cancel_order`, `other`.
- Analisis de sentimiento en tres clases: `positive`, `neutral`, `negative`.
- Extraccion de entidades: identificador de pedido, nombre de producto, ciudad de entrega y cantidad en rupias (numero JSON sin simbolo ni coma).
- Manejo explicito de valores ausentes: devuelve `null` cuando el mensaje no contiene la entidad, en lugar de inventar valores.
- Procesamiento bilingue: ingles y hinglish (hindi en alfabeto latino).
- Generacion de JSON valido de forma estricta: el 100 % de las respuestas parsean como un unico objeto JSON en la evaluacion reportada.
- No soporta tool calling, function calling, agentes multi-paso, vision ni audio segun la informacion disponible.

## Casos de uso

- Clasificacion automatica de tickets de soporte: el modelo lee la reclamacion y asigna una de las ocho intenciones, lo que permite enrutar el ticket al equipo adecuado (logistica, pagos, devoluciones) sin intervencion manual.
- Extraccion de identificadores de pedido: a partir de mensajes en lenguaje natural, recupera el `order_id` para enlazar el ticket con el pedido en el sistema de gestion, reduciendo errores de transcripcion manual.
- Analisis de sentimiento para priorizacion: el campo `sentiment` permite ordenar la cola de atencion y priorizar los casos negativos, mejorando los tiempos de respuesta en reclamaciones criticas.
- Normalizacion de importes: extrae `amount_inr` como numero JSON, lo que facilita la conciliacion con sistemas de facturacion o pasarelas de pago sin post-procesado de cadenas.
- Soporte multilingue para el mercado indio: al cubrir ingles y hinglish, atiende a clientes que escriben en hindi romanizado, un segmento amplio en el comercio electronico indio.
- Generacion de datos estructurados para analitica: los seis campos extraidos alimentan dashboards de incidencias por producto, ciudad o tipo de problema, permitiendo identificar patrones recurrentes (por ejemplo, retrasos concentrados en una ciudad).
- Preprocesado en pipelines de NLP: el JSON de salida sirve como entrada limpia para sistemas posteriores de resolucion automatica o de enrutamiento basado en reglas, dado que el modelo emite un esquema fijo y validable.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de test sintetico congelado de 240 registros, con puntuacion estricta. El modelo base es Qwen3-1.7B sin ajustar con el mismo prompt, decodificacion, parser y codigo de metrica. No son mediciones sobre reclamaciones reales de clientes.

| Metrica | Modelo base | Modelo ajustado |
|---|---:|---:|
| JSON valido estricto | 100,00 % | 100,00 % |
| Validez de esquema | 99,58 % | 100,00 % |
| F1 de campo (micro) | 82,09 % | 97,99 % |
| Exact match | 33,33 % | 91,67 % |
| Exact match, ingles (n = 144) | 36,81 % | 93,75 % |
| Exact match, hinglish (n = 96) | 28,12 % | 88,54 % |
| Macro-F1 de intencion | 85,24 % | 97,06 % |
| Macro-F1 de sentimiento | 52,41 % | 97,00 % |

Los registros que no alcanzan exact match cayeron de 160 a 20. Las predicciones de entidades no nulas donde el valor de referencia es `null` bajaron de 126 a 1.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en float16 requiere aproximadamente 3,4 GB de VRAM; en float32, unos 6,8 GB. El adaptador anade unos 70 MB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para float16. Una RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes; el modelo es muy ligero.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas de VRAM.
- Opciones de despliegue: el autor proporciona el script `predict.py` del repositorio GitHub; tambien puede cargarse con la libreria PEFT de Hugging Face. No hay confirmacion de soporte especifico para vLLM, llama.cpp, Ollama o TGI con este adaptador.
- Latencia y throughput: en CPU (float32) la generacion tardo aproximadamente 19-20 segundos por reclamacion en una ejecucion de nueve entradas, excluyendo la carga del modelo. La ruta GPU de `predict.py` no fue ejecutada por el autor, por lo que no hay datos de latencia en GPU.
- Nota: en Windows, el `torch==2.15.0` fijado desde PyPI es solo CPU; en Linux es una build CUDA que requiere un driver NVIDIA reciente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dd-hinglish-order-complaint-qwen3-1.7b-lora | 1,7 B (base) + adaptador | 32.768 tokens | Extraccion JSON de reclamaciones en ingles/hinglish | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3-1.7B (base) | 1,7 B | 32.768 tokens | Generacion de texto general, razonamiento | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4 B | 32.768 tokens | Generacion de texto general, razonamiento | Apache 2.0 | Hugging Face |
| Modelos de extraccion de informacion genericos (p. ej. variantes de Qwen2.5 ajustadas) | Variable | Variable | Extraccion estructurada generica | Variable | Hugging Face |

El adaptador se distingue por su especializacion estrecha (seis campos fijos, dos idiomas) y por un exact match del 91,67 % en su dominio, frente al 33,33 % del modelo base. Un modelo mayor como Qwen3-4B tendria mas capacidad general pero no estaria especializado en este esquema ni en hinglish de reclamaciones. No se dispone de datos de benchmarks de los modelos alternativos en esta tarea concreta.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: no se ha evaluado sobre reclamaciones reales de clientes, por lo que el rendimiento en produccion puede diferir del reportado.
- Dominio restringido: solo reclamaciones de pedidos en ingles o hinglish; no esta pensado para otros dominios, idiomas o alfabetos (por ejemplo, devanagari).
- Longitud limitada: disenado para mensajes cortos de 30 a 120 palabras; no para hilos largos de conversacion.
- Requiere el prompt `extract-v1` del proyecto: cargar el adaptador y enviar un mensaje sin ese prompt (por ejemplo, en un chat generico) no reproduce los resultados.
- Riesgo de alucinacion: aunque el modelo devuelve `null` cuando falta una entidad, no hay garantia de correccion; el autor recomienda verificar la salida con codigo o una persona.
- No apto para decisiones automatizadas sin revision: el propio autor lo desaconseja para cualquier uso que requiera correccion garantizada.
- Verificacion de datos limitada: solo 121 registros fueron revisados por el desarrollador con etiquetas sugeridas por IA, lo que no constituye una anotacion independiente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El adaptador solo se publica como pesos PEFT; no se distribuye como modelo completo ni en formatos GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/AbhiKesarwani/dd-hinglish-order-complaint-qwen3-1.7b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio GitHub del proyecto: https://github.com/AbhiKesarwani/Digital-Darwin-Home-Assignment (carpeta `section_b/`)
