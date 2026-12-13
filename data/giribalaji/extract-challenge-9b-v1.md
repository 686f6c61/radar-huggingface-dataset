# giribalaji/extract-challenge-9b-v1

## Resumen

extract-challenge-9b-v1 es un ajuste fino (fine-tune) de Qwen/Qwen3.5-9B orientado a la extraccion de datos guiada por esquema (schema-guided extraction). El modelo recibe tres entradas —un texto (hilo de correo, OCR de factura o extracto bancario, transcripcion de llamada), una pregunta y un esquema JSON— y devuelve un unico objeto JSON valido, sin bloque de razonamiento y sin texto adicional. Lo desarrolla el usuario giribalaji para el System One Extraction Challenge y se distribuye con licencia Apache-2.0.

El checkpoint es de solo texto: se ha eliminado la torre de vision del modelo base (456 millones de parametros) y se conserva intacto el modelo de lenguaje y la capa de salida, con el adaptador LoRA ya fusionado en los pesos. El resultado es un `Qwen3_5ForCausalLM` estandar de 8.953.803.264 parametros (8,95 mil millones) en bf16, aproximadamente 17 GB, que no requiere codigo personalizado para su despliegue.

Su relevancia practica esta en el rendimiento sobre tareas de extraccion estructurada: frente al Qwen3.5-9B sin ajustar con el razonamiento desactivado, mejora la precision de valores y la tasa de respuestas JSON validas, y ademas permite un modo opcional de "trabajo previo" (working first) dentro del bloque de razonamiento que eleva notablemente la precision a costa de latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), checkpoint `Qwen3_5ForCausalLM`; sin torre de vision |
| Parametros totales | 8.953.803.264 (8,95 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en bf16; el modelo base admite cuantizacion estandar, no confirmado para este checkpoint) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); repo de 17,9 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only con capacidad de razonamiento (thinking) activada por defecto. El ajuste se hizo con LoRA (rango 16, alpha 32, dropout 0,05) sobre las capas lineales del modelo de lenguaje, con 37,0 millones de pesos entrenables y perdida calculada solo sobre la respuesta. Tras el entrenamiento, el adaptador se fusiono en los pesos base y se elimino la parte de vision, de modo que el checkpoint final es un modelo de lenguaje puro de 8,95 mil millones de parametros.

Los datos de entrenamiento son 20.000 registros sinteticos generados por codigo (de modo que toda suma, recuento o diferencia de fechas es exacta): 30% facturas GST, 25% llamadas, 25% hilos de pedido por correo y 20% extractos bancarios, cada uno con su propio esquema. Se anadieron 600 ejemplos del split de entrenamiento de texto de SOB. No se usaron facturas, extractos, correos ni llamadas reales, ni registros del conjunto de practica. La mitad de los ejemplos responden solo con JSON y la otra mitad escriben un trabajo breve antes del JSON dentro del bloque de razonamiento. El entrenamiento consistio en una pasada de 4.287 pasos, tasa de aprendizaje 1e-4 con warm-up y decaimiento coseno, 191 minutos en una H200; la perdida por token de respuesta bajo de 0,339 a 0,024.

Como innovaciones de despliegue, la plantilla de chat desactiva el razonamiento salvo que la peticion fije `enable_thinking` a true, y `generation_config.json` fija `do_sample: true` con `top_k: 1` para que una peticion sin temperatura reciba el token mas probable en cada paso.

## Capacidades

- Extraccion de datos guiada por esquema: dado un texto, una pregunta y un esquema JSON, produce un unico objeto JSON conforme al esquema, sin texto adicional ni etiquetas think por defecto.
- Calculo de valores derivados: sumas, recuentos y diferencias de dias a partir del texto de entrada.
- Modo opcional de razonamiento previo (working first): con `chat_template_kwargs: {"enable_thinking": true}` y `--reasoning-parser qwen3`, escribe lineas de trabajo antes del JSON, con mayor precision en valores calculados.
- Cumplimiento de esquema: tasa de respuestas validas del 100% en correos y facturas/extractos del conjunto de practica, y 80% en llamadas y reuniones.
- Procesamiento de documentos textuales: hilos de correo, OCR de facturas y extractos bancarios, transcripciones de llamadas.
- Compatibilidad con la API de chat completions estandar y con vLLM sin flags adicionales.
- Solo texto: no admite entrada de imagenes en este checkpoint.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni multilingues mas alla del ingles.

## Casos de uso

- Extraccion de campos de facturas: a partir del OCR de una factura y un esquema con importes, fechas e identificadores fiscales, el modelo devuelve el JSON con los valores extraidos y calculados (por ejemplo, totales con impuestos). Es adecuado por su entrenamiento especifico en facturas GST (87,9% de precision en el conjunto de practica).
- Procesamiento de hilos de correo de pedidos: dado un hilo de correo y un esquema de lineas de pedido, extrae productos, cantidades y totales; el modelo rinde al 89,8% en correos del conjunto de practica.
- Transcripcion de llamadas a JSON: convierte la transcripcion de una llamada en un objeto estructurado (resumen, acciones, datos del cliente) con un 82,9% de precision en llamadas.
- Enriquecimiento de datos en pipelines ETL: integrado via vLLM con la API de chat completions, permite transformar texto no estructurado en registros JSON validables contra un esquema antes de cargarlos en una base de datos; la tasa de JSON valido del 98,6% en el test SOB reduce reintentos.
- Extraccion con verificacion de calculos: para documentos donde los totales deben cuadrar (extractos, facturas), el modo `enable_thinking` con parser de razonamiento eleva la precision (99,7% en correos, 80,6% en facturas/extractos) a cambio de 2,8 a 5,1 segundos por registro.
- Automatizacion de back-office financiero: extraccion de datos de extractos bancarios para conciliacion, con la advertencia de que los totales sobre muchas filas suelen fallar en el modo por defecto (59,2% en extractos).
- Prototipado de asistentes de captura documental: al ser un checkpoint estandar de transformers con licencia Apache-2.0, sirve para experimentar con extraccion estructurada sin coste de licencia.

## Benchmarks y rendimiento

Resultados con `evaluate.py` de SOB, vLLM 0.27.1 en una NVIDIA H200, una peticion a la vez para los tiempos.

Conjunto de practica `interfaze-ai/system-one-extraction` (130 registros), precision de valores:

| Modelo / modo | Correos (30) | Facturas y extractos (70) | Llamadas y reuniones (30) | Tiempo por registro |
|---|---|---|---|---|
| Este modelo, por defecto (solo JSON) | 89,8% | 73,5% | 46,1% | 0,7 s / 0,8 s / 0,5 s |
| Qwen3.5-9B sin ajustar, sin razonamiento | 73,9% | 53,6% | 40,2% | no disponible |
| Este modelo, working first | 99,7% | 80,6% | 52,1% | 2,8 s / 5,1 s / 2,2 s |

Desglose por tipo de registro en modo por defecto: facturas 87,9%, extractos bancarios 59,2%, llamadas 82,9%, reuniones 9,4%. Respuestas validas para su esquema: 100% en correos, 100% en facturas y extractos, 80% en llamadas y reuniones.

Test de texto SOB (5.000 registros):

| Modelo | Precision de valores | Tasa de JSON valido | Respuestas perfectas | Tiempo por registro |
|---|---|---|---|---|
| Este modelo, por defecto | 82,6% | 98,6% | 52,9% | 357 ms mediana, 608 ms percentil 90 |
| Qwen3.5-9B sin ajustar, sin razonamiento | 81,0% | 97,3% | 49,2% | no disponible |

El checkpoint de solo texto y el checkpoint completo (con vision) dan puntuaciones identicas de siguiente token; en SOB texto obtienen 82,56% y 82,58% respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 17 GB; con cache KV y margen de servicio se recomienda al menos 24 GB de VRAM para bf16.
- GPU recomendadas: NVIDIA H200 (configuracion usada en las mediciones), A100 y H100 para produccion; una RTX 4090 (24 GB) es el limite practico para bf16.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB en bf16; en GPUs de menor VRAM seria necesaria cuantizacion, no documentada para este checkpoint.
- Opciones de despliegue: vLLM (`vllm serve giribalaji/extract-challenge-9b-v1`, sin flags adicionales; para el modo de razonamiento, `--reasoning-parser qwen3`); al ser un checkpoint estandar de transformers, es compatible con el ecosistema habitual, aunque la model card solo documenta vLLM.
- Latencia y throughput: 357 ms de mediana y 608 ms en el percentil 90 por registro en SOB texto; 0,5 a 0,8 s por registro en el conjunto de practica en modo por defecto; el modo working first es de 4 a 6 veces mas lento (2,2 a 5,1 s por registro).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en extraccion (SOB texto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| extract-challenge-9b-v1 | 8,95 mil millones | no disponible | 82,6% valores, 98,6% JSON valido | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (base, sin ajustar, sin razonamiento) | 9,4 mil millones aprox. (incluye vision; 456 M de vision) | no disponible | 81,0% valores, 97,3% JSON valido | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria (extraccion estructurada de ~9B); no disponible.

## Limitaciones y advertencias

- El conjunto de practica es un caso favorable: los datos sinteticos se modelaron sobre su formato, por lo que otros disenos y tipos de documento obtendran puntuaciones mas bajas.
- El conjunto de practica tiene solo 130 registros; los rangos son amplios, de aproximadamente +-4 puntos en documentos y +-13 en llamadas y reuniones.
- Las reuniones no estan cubiertas por los datos de entrenamiento: 9,4% de precision en modo por defecto.
- Los totales sobre muchas filas de extractos bancarios suelen ser incorrectos en el modo por defecto (59,2% en extractos).
- Solo texto: no es posible la entrada de imagenes con este checkpoint.
- El modelo esta entrenado unicamente en ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en valores calculados o no presentes en el texto, especialmente sin el modo de razonamiento previo.
- Sin parser de razonamiento, el modo `enable_thinking` devuelve el trabajo y una etiqueta think de cierre antes del JSON, lo que rompe el contrato de salida JSON pura.
- No se documentan sesgos especificos; al derivar de Qwen3.5-9B, hereda los del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre exactitud en produccion; conviene validar contra esquema y verificar calculos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giribalaji/extract-challenge-9b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Conjunto de practica: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Dataset de entrenamiento citado: interfaze-ai/sob (referenciado en la model card; sin URL directa en la informacion disponible)
