# ma7moud3othman/namaa-capture-270m

## Resumen

Namaa-capture-270m es un modelo de lenguaje de muy pequeno tamano (268 millones de parametros) desarrollado por ma7moud3othman como componente especializado de la aplicacion de finanzas personales Namaa. Se trata de un fine-tuning mediante LoRA del modelo base google/functiongemma-270m-it, una variante de FunctionGemma orientada a function calling, distribuido en formato GGUF con cuantizacion Q8_0 (285 MB). Su funcion es procesar mensajes SMS de bancos y carteras digitales egipcias, en arabe o ingles, para extraer informacion financiera estructurada en JSON.

El modelo resuelve un problema muy concreto: distinguir movimientos de dinero reales de codigos de verificacion, anuncios, ofertas, pagos fallidos, avisos de seguridad y recordatorios de facturas. Ademas, normaliza nombres de comercios (por ejemplo, "CARREFOUR MAADI" a "Carrefour") y determina si dos mensajes cercanos describen la misma transaccion. Se ejecuta como segunda capa despues de los parsers basados en reglas de la aplicacion, lo que lo convierte en un componente de desambiguacion semantica ligero y desplegable en dispositivo.

La relevancia del modelo reside en su enfoque: un LLM minusculo, cuantizado y ejecutable localmente con llama.cpp, disenado para una tarea de extraccion de informacion acotada en un dominio financiero regional. No compite en capacidades generales, sino en precision y bajo coste computacional dentro de un pipeline de finanzas personales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3 / FunctionGemma 270M) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (configuracion recomendada en llama-server; contexto nativo del base no disponible) |
| Tipos de cuantizacion | Q8_0 (GGUF, 285 MB) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Gemma Terms of Use (licencia gemma) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, una variante de FunctionGemma de 270 millones de parametros orientada a function calling. Sobre esa base se aplico un fine-tuning con LoRA para especializarlo en la lectura de SMS financieros egipcios. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO adicionales.

Los datos de entrenamiento fueron anonimizados: nombres, numeros de cuenta, tarjeta y telefono, referencias e importes fueron sustituidos. El conjunto se amplio con mensajes inventados para comercios egipcios comunes. Segun el autor, no se publica texto real de mensajes. La innovacion tecnica principal no esta en la arquitectura, sino en el diseno de la tarea: salida JSON estricta con campos is_transaction, direction, amount, fee, merchant y person, mas un segundo modo de uso para la comprobacion de duplicados con salida {"same_event": true|false}. La aplicacion mantiene dos salvaguardas: un importe solo se acepta si aparece literalmente en el mensaje y un nombre de comercio solo si el mensaje lo contiene.

## Capacidades

- Clasificacion de mensajes SMS financieros: distingue transacciones reales de codigos de un solo uso, anuncios, ofertas, promesas de cashback, pagos fallidos o rechazados, avisos de inicio de sesion o seguridad, recordatorios de facturas, avisos solo de saldo y cargos de recarga de movil.
- Extraccion estructurada en JSON: devuelve direccion del movimiento (out, in, none), importe en EGP, comision separada y nombre del comercio o persona.
- Normalizacion de nombres de comercio: limpia mayusculas, sucursal, ciudad y codigos, conservando nombres arabes en arabe.
- Deteccion de duplicados: compara dos mensajes cercanos con el mismo importe y determina si describen un unico movimiento real, incluidos los dos lados de una transferencia entre cuentas propias.
- Soporte bilingue arabe-ingles en el mismo modelo.
- Ejecucion en dispositivo mediante llama.cpp con plantilla Jinja (--jinja).
- No dispone de capacidades generales de razonamiento, codigo, matematicas, vision ni audio; su alcance es la tarea de extraccion descrita.

## Casos de uso

- Clasificacion de SMS bancarios en la app Namaa: el modelo se ejecuta tras los parsers de reglas para decidir si un mensaje corresponde a un movimiento de dinero real, filtrando codigos y avisos con contexto de 2048 tokens.
- Extraccion de importes y comercios: convierte el texto libre del SMS en campos JSON (amount, merchant, fee) que la aplicacion registra directamente en el libro de finanzas personales.
- Deduplicacion de notificaciones: cuando llegan dos SMS con el mismo importe en pocos minutos, el modelo decide si son el mismo evento (mensaje duplicado, version en arabe e ingles o los dos lados de una transferencia interna) y evita registros dobles.
- Normalizacion de comercios para analitica de gasto: al limpiar nombres como "CARREFOUR MAADI" a "Carrefour", permite agrupar gastos por comercio y generar informes de categorias.
- Procesamiento offline en el dispositivo: al ser un GGUF Q8_0 de 285 MB, puede ejecutarse en moviles sin enviar SMS financieros a servidores externos, lo que reduce riesgos de privacidad.
- Filtrado de mensajes fraudulentos o publicitarios: descarta ofertas, promesas de cashback y avisos de seguridad que de otro modo contaminarian el historial de transacciones.
- Prototipado de asistentes financieros regionales: sirve como ejemplo de fine-tuning LoRA sobre FunctionGemma para dominios de nicho con presupuesto de computo minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB con la cuantizacion Q8_0 (285 MB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso CPU; el modelo esta pensado para ejecucion en dispositivo.
- Cabe en practicamente cualquier GPU consumer y en moviles de gama media mediante llama.cpp.
- Opciones de despliegue: llama.cpp con llama-server (comando documentado por el autor: llama-server -m namaa-capture-fg270m-q8_0.gguf --jinja -c 2048), y potencialmente otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia muy baja en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| namaa-capture-270m | 268 M | 2048 (recomendado) | GGUF Q8_0 | Gemma Terms of Use | Extraccion de SMS financieros egipcios |
| google/functiongemma-270m-it (base) | 270 M | no disponible | safetensors / GGUF | Gemma Terms of Use | Function calling general |
| Gemma 3 270M | 270 M | no disponible | safetensors / GGUF | Gemma Terms of Use | Modelo general pequeno |

La comparativa se limita al modelo base y a la familia Gemma 3 de tamano similar, ya que no se dispone de datos de benchmarks ni de alternativas especializadas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo procesa SMS financieros egipcios en arabe o ingles; no es un modelo de proposito general.
- Riesgo de alucinacion en la extraccion de campos: aunque la aplicacion aplica salvaguardas (importe y comercio deben aparecer en el mensaje), el modelo podria generar valores incorrectos en mensajes atipicos.
- Cobertura limitada a comercios y formatos vistos en entrenamiento; mensajes de entidades no representadas pueden degradar la precision.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datos anonimizados y mensajes inventados, puede reflejar los patrones de los bancos y carteras incluidos.
- Restricciones de licencia: se distribuye bajo Gemma Terms of Use, incluida la Gemma Prohibited Use Policy; el uso comercial esta sujeto a dichos terminos.
- Contexto limitado (2048 tokens recomendados), suficiente para SMS pero no para documentos largos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de su calidad.
- No se publican datos de evaluacion ni cifras de precision, por lo que la fiabilidad en produccion debe validarse con un conjunto propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ma7moud3othman/namaa-capture-270m
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
