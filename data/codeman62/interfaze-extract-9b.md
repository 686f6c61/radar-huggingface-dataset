# CodeMan62/interfaze-extract-9b

## Resumen

interfaze-extract-9b es un ajuste fino de Qwen/Qwen3.5-9B orientado a extracción de información estructurada en contexto largo: dado un documento, una pregunta y un esquema JSON, devuelve un único objeto JSON que cumple dicho esquema. Lo desarrolla el usuario CodeMan62 para la Interfaze System-1 Extraction Challenge (BLR 2026), y se publica con licencia Apache 2.0.

El modelo tiene 8.953.803.264 parámetros (8,95B) y es de solo texto: el codificador visual del modelo base se ha eliminado, de modo que los documentos con imágenes deben aportarse como texto OCR. El entrenamiento se realizó con LoRA (r=64, α=128) sobre proyecciones de atención, MLP y atención lineal, posteriormente fusionado, durante 250 pasos y unos 4.000 ejemplos en 8 GPU H100 con Axolotl.

Su relevancia radica en que combina un contexto declarado de 65.536 tokens (según el ejemplo de despliegue con vLLM), salida JSON forzada y una plantilla de chat personalizada que añade cifras de referencia calculadas para tres tipos de documento (extracto bancario, factura GST e hilo de correo de orden de compra). El modo de razonamiento está desactivado por defecto, por lo que una petición estándar de chat-completions devuelve directamente el JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (clase `Qwen3_5ForCausalLM`), con atencion lineal en parte de las proyecciones; encoder de vision eliminado |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de `vllm serve --max-model-len 65536`); la plantilla de chat omite el calculo de cifras de referencia a partir de 120.000 caracteres |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); tamano del repo 17,9 GB |
| Modelo base | Qwen/Qwen3.5-9B |
| Pipeline | text-generation |
| Modo de razonamiento | Desactivado por defecto (etiquetas think no emitidas en peticiones estandar) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y conserva su clase de implementacion `Qwen3_5ForCausalLM`, que combina capas de atencion estandar con proyecciones de atencion lineal. Se ha eliminado el encoder de vision, por lo que el modelo es estrictamente de texto. El ajuste se aplico con LoRA de rango 64 y α=128 sobre las proyecciones de atencion, MLP y atencion lineal, y se fusiono en los pesos finales. El entrenamiento consta de 250 pasos y aproximadamente 4.000 ejemplos sobre 8 GPU H100 con Axolotl.

Los datos de entrenamiento son sinteticos o derivados de fuentes distintas del conjunto SOB: hilos de correo de ordenes de compra, facturas GST y extractos bancarios en formato OCR, y transcripciones de llamadas y reuniones, cada uno con preguntas basadas en esquema y verdad de referencia calculada. Ademas se usaron tareas de extraccion con esquema sobre contextos de entrenamiento de HotpotQA, etiquetados por un modelo maestro mayor, eliminando cualquier contexto que apareciera tambien en SOB. No se usaron datos SOB ni documentos del conjunto de practica para el entrenamiento.

Una innovacion destacable es la plantilla `chat_template.jinja` personalizada: ademas del formato de chat de Qwen, analiza el documento del ultimo mensaje de usuario y anade un bloque de cifras calculadas antes de la generacion. Solo se activa cuando el mensaje tiene la forma `Context:\n<documento>\n\nQuestion: ...`, y queda excluida para documentos de mas de 120.000 caracteres o que no encajen en los tres tipos soportados. Los parsers cubren extractos bancarios (reconstruccion de la cadena de saldo, reparacion de errores tipicos de OCR), facturas GST (comprobacion de la relacion impuesto ≈ base × tipo) e hilos de correo de ordenes de compra (seguimiento de cantidad, precio unitario y cancelacion por articulo). Las cifras se etiquetan como calculos de referencia y se pide al modelo que las verifique.

## Capacidades

- Generacion de texto y extraccion de informacion estructurada: devuelve un unico objeto JSON que cumple el esquema proporcionado por el usuario.
- Salida JSON forzada: compatible con `response_format={"type": "json_object"}` en servidores compatibles con OpenAI; en los conjuntos de evaluacion la tasa de JSON valido fue del 100 % en practica y dev.
- Contexto largo: ventana de hasta 65.536 tokens en el ejemplo de despliegue, adecuada para documentos extensos.
- Razonamiento desactivado por defecto: una peticion de chat-completions estandar devuelve el JSON sin fase de pensamiento previa.
- Calculo de cifras de referencia en plantilla: agregados de debitos, creditos, importes por tramo de GST, valor final de pedido, ahorro por renegociacion, etc., para tres tipos de documento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso explicito: no disponible en la informacion proporcionada (el modelo esta orientado a extraccion en un paso).
- Capacidades multilingues: no disponibles (idiomas no declarados en los metadatos).
- Capacidades de vision y audio: no; el encoder de vision se elimino y los documentos de imagen o audio deben convertirse a texto (OCR o transcripcion) antes de la inferencia.

## Casos de uso

- Extraccion de campos de facturas y extractos bancarios: el modelo recibe el texto OCR del documento, una pregunta y un esquema JSON, y devuelve los campos solicitados. Los parsers de la plantilla reparan errores habituales de OCR (fechas partidas, digitos en superindice, columnas de importe y saldo intercambiadas), lo que mejora la precision en documentos reales digitalizados.
- Automatizacion de cuentas a pagar: a partir de hilos de correo de ordenes de compra, el modelo extrae cantidad final, precio unitario y estado de cancelacion por articulo, y calcula el valor final del pedido y el ahorro por renegociacion. Es adecuado porque la plantilla sigue el hilo en orden cronologico incluso con reenvios encadenados.
- Conciliacion y auditoria de extractos: reconstruye la cadena de saldos y clasifica debitos y creditos (UPI, no UPI, cajero, cargos por SMS), permitiendo generar informes mensuales estructurados sin postprocesado manual.
- Validacion fiscal de facturas GST: comprueba cada linea mediante la relacion impuesto ≈ base × tipo y agrega el GST por tramo, lo que sirve para detectar lineas inconsistentes antes de registrar la factura.
- Enriquecimiento de conjuntos de datos para entrenamiento: extraccion con esquema sobre contextos largos (el modelo se entreno tambien con contextos de HotpotQA), util para construir datasets etiquetados de forma consistente a escala.
- Pipelines RAG con salida estructurada: integrado tras un recuperador, el modelo convierte fragmentos recuperados en JSON tipado para bases de datos o APIs, con la ventaja de que el modo de razonamiento desactivado reduce la latencia por peticion.
- Procesamiento de transcripciones de llamadas y reuniones: a partir del texto transcrito, extrae entidades y campos definidos por esquema (pedidos, incidencias, acuerdos), aunque la precision en audio es la mas baja de las tres modalidades evaluadas.

## Benchmarks y rendimiento

Conjunto de practica (interfaze-ai/system-one-extraction, 130 documentos) y conjunto de desarrollo sintetico propio, no usado en entrenamiento. La metrica global es la metrica del reto (media de seis metricas SOB), ponderada por recuento entre modalidades.

| Configuracion | Global practica | Precision de valor texto / imagen / audio | Global dev |
|---|---|---|---|
| Modelo ajustado, plantilla de chat estandar | 0,7726 | 0,904 / 0,696 / 0,535 | 0,8198 |
| Modelo ajustado + cifras de referencia (este repo) | 0,9020 | 0,990 / 0,939 / 0,535 | 0,8744 |

Todas las respuestas fueron JSON valido en ambos conjuntos.

Conjunto publico SOB completo (5.000 texto, 209 imagen, 115 audio), sin cifras de referencia en ninguna de las 5.324 peticiones:

| Metrica | Texto | Imagen | Audio |
|---|---|---|---|
| Precision de valor | 0,815 | 0,551 | 0,170 |
| JSON valido | 98,3 % | 88,2 % | 82,5 % |

Global SOB con la ponderacion del leaderboard: 0,8554, frente a 0,8361 del Qwen3.5-4B base en el mismo arnes.

Latencia con servidor OpenAI de vLLM, una peticion a la vez, `json_object`, 60 documentos de practica:

| GPU | Media | Mediana | p90 |
|---|---|---|---|
| RTX PRO 6000 Blackwell | 2,12 s | 1,91 s | 3,11 s |
| H100 | 1,21 s | 1,08 s | 1,81 s |
| L40S | 3,99 s | 3,67 s | 5,72 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 8,95B parametros, en precision completa (bf16) los pesos ocupan unos 17,9 GB (coincide con el tamano del repo), por lo que se necesita al menos una GPU de 24 GB para bf16 con margen para la cache KV; con cuantizacion de 8 bits o 4 bits el requisito baja aproximadamente a 9-10 GB y 5-6 GB respectivamente (estimacion, no dato del autor).
- GPU recomendadas segun las pruebas del autor: RTX PRO 6000 Blackwell (2,12 s de media), H100 (1,21 s de media) y L40S (3,99 s de media).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas (por ejemplo RTX 4090 o RTX 3090) en bf16; en tarjetas de 12-16 GB seria necesario cuantizar, aunque el autor no publica pesos GGUF ni cuantizaciones verificadas.
- Opciones de despliegue: vLLM (probado con la version 0.35.0, `vllm serve CodeMan62/interfaze-extract-9b --max-model-len 65536`), con API compatible con OpenAI. Otras opciones como llama.cpp, Ollama o TGI no estan documentadas en la informacion proporcionada.
- Latencia y throughput: latencias medias de 1,21 s (H100), 2,12 s (RTX PRO 6000) y 3,99 s (L40S) por peticion en modo secuencial; no se publica throughput con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SOB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| interfaze-extract-9b (este) | 8,95B | 65.536 tokens | Global SOB 0,8554; practica 0,9020 con cifras de referencia | Apache 2.0 | Hugging Face, safetensors |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Qwen3.5-4B (base) | ~4B | No disponible | Global SOB 0,8361 en el mismo arnes | No disponible en la informacion | Hugging Face |
| Modelo ajustado con plantilla estandar (ablacion) | 8,95B | 65.536 tokens | Practica 0,7726; dev 0,8198 | Apache 2.0 | Misma arquitectura, sin cifras de referencia |

No se dispone de datos de otros modelos comparables de extraccion estructurada en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: el encoder de vision se elimino; las imagenes deben convertirse a texto OCR y el audio a transcripcion, lo que explica la menor precision en imagen (0,551 en SOB) y audio (0,170 en SOB).
- Las cifras de referencia de la plantilla solo se aplican con el formato exacto `Context:\n<documento>\n\nQuestion: ...` y en tres tipos de documento; en cualquier otro caso el prompt no se modifica y el rendimiento cae al de la plantilla estandar.
- Los parsers de la plantilla se desarrollaron sobre los documentos del conjunto de practica; el conjunto de desarrollo se uso solo para comprobarlos, por lo que puede existir sobreajuste a los formatos de practica.
- La plantilla modifica el prompt del usuario anadiendo texto generado por codigo; en entornos con requisitos de trazabilidad o de prompts inmutables conviene tenerlo en cuenta.
- Riesgo de alucinacion en campos no presentes en el documento; el autor recomienda verificar cada cifra de referencia contra el documento.
- No se declaran idiomas soportados ni se han publicado evaluaciones multilingues; los documentos de entrenamiento estan orientados a dominios concretos (facturas GST, extractos bancarios, ordenes de compra).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-9B tiene sus propios terminos que deben revisarse.
- No se han publicado cuantizaciones oficiales ni pesos GGUF; el despliegue documentado se limita a vLLM.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- El modo de razonamiento esta desactivado por defecto; no se documenta el comportamiento si se activa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeMan62/interfaze-extract-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Conjunto de practica: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Conjunto SOB: https://huggingface.co/datasets/interfaze-ai/sob
