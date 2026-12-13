# FastFlowLM/D1-2B-NPU2

## Resumen

D1-2B-NPU2 es un paquete de despliegue del modelo de decisión LiquidAI/d1-2B, empaquetado por FastFlowLM para su ejecución sobre la NPU XDNA 2 de los procesadores AMD Ryzen AI (arquitectura Strix Halo). No se trata de un modelo conversacional al uso: implementa la API `system_one`, que responde a conjuntos de preguntas cerradas sobre un estado textual (y opcionalmente imágenes) en una sola pasada, devolviendo probabilidades por respuesta y sin generar tokens de salida. Es, por tanto, un modelo de "System One": clasificación, extracción y decisión rápida, no razonamiento generativo.

El modelo subyacente es LiquidAI/d1-2B (revisión `8d1a2371`), construido sobre el backbone multimodal LFM3-VL-2B de Liquid AI, con 2.000 millones de parámetros y una ventana de entrada de hasta 32.768 tokens por conjunto de preguntas. FastFlowLM ha reempaquetado los pesos en bfp16 (8 bits con exponente compartido por bloque de 8 valores) para que la NPU compute directamente, reduciendo el repositorio de 3,8 GB en BF16 a 2,4 GB.

La relevancia actual es doble: por un lado, demuestra inferencia de un modelo de 2B sobre NPU de consumo con latencias de decenas a cientos de milisegundos; por otro, propone una interfaz de decisión estructurada (tipos `noul`, `choice`, `score`, `text`, `number`, `date`, `box`, `boxes`) que evita la generación libre y sus problemas de formato, algo útil para enrutado, triaje y extracción en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal LFM3-VL-2B (backbone Liquid AI), empaquetado para NPU AMD XDNA 2 |
| Parametros totales | 2B (según modelo base LiquidAI/d1-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32.768 tokens de entrada por conjunto de preguntas |
| Tipos de cuantizacion | pesos lineales en bfp16 (8 bits, exponente compartido por bloque de 8); embeddings, normas y taps de convolución en bf16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (uso gratuito para investigación y para uso comercial por organizaciones por debajo del umbral de ingresos de la licencia) |
| Formato de pesos | safetensors pre-empaquetados en bfp16 (librería `fastflowlm`, requiere runtime FastFlowLM 1.0.17+) |

## Arquitectura y entrenamiento

El paquete no reentrena el modelo: parte de LiquidAI/d1-2B, un modelo de decisión construido sobre el backbone LFM3-VL-2B, que combina una torre de visión con un transformer de lenguaje. La modificación de FastFlowLM es puramente de despliegue: todas las capas lineales del backbone, la torre de visión y su proyector se almacenan pre-empaquetadas en bfp16, el layout nativo de cómputo de la NPU XDNA 2, de modo que no hay conversión en tiempo de carga. El embedding de tokens (atado), las normas y los taps de convolución permanecen en bf16.

Los ficheros de tokenización, plantilla de chat, calibración, configuración del procesador y licencia son idénticos byte a byte a los del modelo upstream. El contrato de inferencia también se mantiene: mismos prompts, mismos token ids, mismos conjuntos de preguntas de 16 elementos, misma lógica de lectura (`readout`) y mismos objetos de respuesta y mensajes de error que el runtime original de Liquid AI. No se documentan en la información disponible detalles sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Clasificación zero-shot y respuesta a preguntas cerradas sobre un estado textual: tipos `noul` (sí/no), `choice` (con o sin `multiple`), `score`, `text`, `number` (con o sin `range`), `date`, `box` y `boxes`.
- Entrada multimodal de imágenes (PNG, JPEG, WebP; hasta 32 MB y 16 MP; las imágenes de más de 1,6 MP se reescalan), con detección y localización de cajas delimitadoras.
- Devolución de probabilidades calibradas por respuesta, sin generación de tokens de salida.
- Procesamiento de hasta 32.768 tokens de entrada por conjunto de preguntas.
- Hasta 16 preguntas por conjunto (contrato de preguntas de 16 según el runtime upstream).
- API HTTP compatible con `system_one(state, questions, media)`: endpoint `/v1/systemone` y alias `/v1/decisions`.
- No soporta vídeo (devuelve HTTP 422) ni audio (se remite a D1-Omni-2B-NPU2).
- Puede ejecutarse junto a un modelo de chat en el mismo servidor (`flm serve lfm3:1.7b --decision d1:2b`).

## Casos de uso

- Triaje de tickets de soporte: enviar el texto del ticket como `state` y un conjunto de preguntas `choice` (equipo responsable: facturación, envíos, técnico) y `noul` (¿pide reembolso?). La latencia de 81-85 ms para 1-4 preguntas permite clasificar en línea sin coste de generación.
- Enrutado de correo o formularios entrantes: extraer campos estructurados (`text`, `number`, `date`) del cuerpo del mensaje en una sola llamada, con probabilidades para aplicar umbrales de confianza y derivar a revisión humana los casos dudosos.
- Extracción de datos de documentos escaneados: pasar una imagen como `media` y preguntar por fechas, importes y números de referencia mediante preguntas `date`, `number` y `text`; útil para digitalización de facturas y albaranes.
- Detección y localización de elementos en imágenes: usar preguntas `box`/`boxes` para obtener coordenadas de objetos (por ejemplo, localizar el sello o la firma en un documento) con IoU verificada frente al modelo de referencia.
- Verificación de condiciones en pipelines de agentes: como paso de decisión determinista tras una etapa generativa, comprobando con preguntas `noul` si una respuesta cumple criterios (¿menciona el importe?, ¿incluye una disculpa?) antes de publicar.
- Moderación y control de calidad: clasificar contenido con preguntas `score` para asignar una puntuación de riesgo y `choice` para la categoría, con probabilidades que permiten calibrar umbrales por política.
- Asistencia en atención al cliente en local: desplegado en un portátil o mini-PC con Ryzen AI, decidir la intención del mensaje y el departamento sin enviar datos a la nube, con 3,1 GB de memoria residente tras la carga.

## Benchmarks y rendimiento

Precisión frente al modelo BF16 upstream (mismo código, 135 peticiones cubriendo todos los tipos de pregunta):

| Conjunto | Peticiones | Respuestas | Misma respuesta | Sin empates |
|---|---:|---:|---:|---:|
| Solo texto | 111 | 264 | 96,2% | 97,2% |
| Con imágenes | 24 | 106 | 96,2% | 97,1% |

Criterios: una estimación (`number` con `range`) cuenta como igual si cae dentro del 5% del ancho del intervalo de referencia; una caja, con IoU ≥ 0,9. Todas las lecturas (`text`, `number`, `date`) y las cajas individuales coinciden; de los 14 fallos, cuatro son casi-empates en sí/no o elección, uno es un `score`, seis son estimaciones (44 de 50 coinciden; se desplazan uno o dos bins al redondear a bfp16) y tres son listas de cajas (9 de 12 coinciden). Las probabilidades difieren de la referencia en unas 0,01 de media.

Latencia sobre AMD Ryzen AI MAX+ PRO 395 (Strix Halo, NPU XDNA 2), Ubuntu 24.04, XRT, FastFlowLM 1.0.17, mediana de 7 ejecuciones:

| Petición (HTTP) | Tokens de entrada | Latencia mediana |
|---|---:|---:|
| 1 pregunta | 59 | 81 ms |
| 1 pregunta | 121 | 82 ms |
| 4 preguntas | 190 | 85 ms |
| 5 preguntas | 1.199 | 225 ms |
| 5 preguntas | 2.107 | 374 ms |
| 16 preguntas | 2.692 | 457 ms |
| 5 preguntas | 5.844 | 0,99 s |
| 5 preguntas | 11.315 | 2,18 s |
| 1 pregunta | 32.739 | 8,98 s |
| Imagen 639x480, 3 preguntas | 462 | 194 ms |
| Imagen 800x600, 5 preguntas | 884 | 307 ms |
| Imagen 640x480, 20 preguntas | 1.625 | 417 ms |

El servidor está listo unos 2 s después del arranque y ocupa 3,1 GB residentes tras la carga, en torno a 4,0 GB en uso y hasta 4,6 GB con peticiones de 32.768 tokens. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU AMD XDNA 2 (Ryzen AI), probado en Ryzen AI MAX+ PRO 395 (Strix Halo) con Ubuntu 24.04 y XRT.
- Runtime FastFlowLM 1.0.17 o superior; el modelo no se ejecuta sobre GPU ni CPU convencionales con este paquete.
- Memoria residente del servidor: 3,1 GB tras la carga, ~4,0 GB en uso, hasta 4,6 GB con peticiones de 32.768 tokens.
- Tamaño del repositorio: 2,4 GB (frente a 3,8 GB del paquete BF16 equivalente).
- Despliegue mediante `flm serve --decision d1:2b`, con endpoint HTTP en `127.0.0.1:52625`; puede convivir con un modelo de chat en el mismo servidor.
- Throughput observado: respuestas en 81-85 ms para peticiones cortas (1-4 preguntas, hasta ~190 tokens) y ~0,46 s para 16 preguntas con 2.692 tokens de entrada.
- No disponible: soporte en otras GPU (A100, H100, RTX 4090) ni en backends como vLLM, llama.cpp, Ollama o TGI para este paquete concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D1-2B-NPU2 (este) | 2B | 32.768 tokens de entrada | Decisión estructurada multimodal sobre NPU AMD | LFM Open License v1.0 | Hugging Face, runtime FastFlowLM |
| LiquidAI/d1-2B (upstream) | 2B | 32.768 tokens de entrada | Decisión estructurada multimodal, BF16 | LFM Open License v1.0 | Hugging Face, código de Liquid AI |
| D1-Omni-2B-NPU2 | no disponible en la información | no disponible | Decisión con entrada de audio | LFM Open License v1.0 (presumible) | Hugging Face, runtime FastFlowLM |

No se dispone de datos de benchmarks comparativos con modelos de clasificación zero-shot de otros fabricantes en la información proporcionada; la única comparación cuantitativa publicada es la precisión frente al modelo BF16 upstream (96,2% de coincidencia).

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo responde a preguntas estructuradas del contrato `system_one`; no sirve para chat ni para redacción.
- No soporta vídeo (HTTP 422) ni audio; para audio hay que usar D1-Omni-2B-NPU2.
- Dependencia de hardware muy específica: requiere NPU AMD XDNA 2 y el runtime FastFlowLM; no hay rutas de despliegue documentadas en GPU NVIDIA o en backends estándar.
- Precisión imperfecta: ~3,8% de respuestas distintas del modelo BF16 de referencia, concentradas en estimaciones numéricas y listas de cajas; las probabilidades se desvían ~0,01 de media, lo que puede afectar a umbrales ajustados.
- Límite de 16 preguntas por conjunto y de 32.768 tokens de entrada; las imágenes por encima de 1,6 MP se reescalan, con posible pérdida de detalle en cajas pequeñas.
- Idiomas soportados no documentados; no se garantiza un comportamiento equivalente fuera del inglés.
- Licencia LFM Open License v1.0: el uso comercial es gratuito solo para organizaciones por debajo del umbral de ingresos indicado; hay que leer el fichero LICENSE antes de desplegar. El runtime FastFlowLM se licencia por separado.
- Riesgo de alucinación estructural: al devolver siempre una respuesta con probabilidad, un umbral mal calibrado puede aceptar respuestas de baja confianza; conviene fijar políticas de rechazo.
- Sesgos del modelo base no documentados en la información disponible.
- Paquete con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario aún inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/D1-2B-NPU2
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Modelo con audio: https://huggingface.co/FastFlowLM/D1-Omni-2B-NPU2
- Runtime FastFlowLM: https://github.com/ROCm/FastFlowLM
- Guía con ejemplos de petición (bash, PowerShell, Python): https://fastflowlm.com/docs/models/d1/
- Resultados de latencia y precisión: https://fastflowlm.com/docs/benchmarks/d1_results/
