# ashwinhegde19/clean-4b-v1-fp8-w3

## Resumen

Clean-4B V1 FP8 (identificador `ashwinhegde19/clean-4b-v1-fp8-w3`) es una versión cuantizada en FP8 del modelo Clean-4B V1, desarrollado por el usuario ashwinhegde19. Se trata de un modelo de 4.205.751.296 parámetros derivado de Qwen3.5-4B mediante un pase de LoRA, especializado en la extracción de información estructurada a partir de documentos de negocio en inglés: correos de pedido, facturas, extractos bancarios, transcripciones de llamadas y notas de reunión. El modelo recibe texto fuente, una pregunta y un esquema JSON, y devuelve un objeto JSON conforme al esquema.

La relevancia de esta variante FP8 reside en dos cambios respecto al modelo base: los pesos de las capas lineales se almacenan en FP8 por bloques (`float8_e4m3fn`, una escala por bloque de 128x128), lo que reduce el tamaño del repositorio de 8,4 GB a 4,8 GB, y se añade una línea al chat template que activa un modo de "libro mayor" (ledger) para correos de pedido y llamadas de dos hablantes. No hay reentrenamiento: es una copia cuantizada con una plantilla de conversación modificada.

El modelo está pensado para servir con vLLM y para integrarse en pipelines de extracción de datos con salida JSON validada contra esquema. Su licencia es Apache 2.0 y solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (tag `qwen3_5_text`), con capas de atención lineal y convolución de atención lineal |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 posiciones según configuración; evaluado localmente con límite de 40.000 tokens |
| Tipos de cuantizacion | FP8 por bloques (`float8_e4m3fn`, escala por bloque 128x128) en capas lineales; embeddings, cabeza de salida, normas y convoluciones de atención lineal en BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer con capas de atención lineal y convoluciones asociadas. La variante FP8 cuantiza únicamente las capas lineales en bloques de 128x128 con formato `float8_e4m3fn`, siguiendo el esquema de las publicaciones oficiales FP8 de Qwen3.5; embeddings, cabeza de salida, normas y convoluciones de atención lineal permanecen en BF16. No se realizó entrenamiento adicional en esta versión.

El modelo base Clean-4B V1 se obtuvo mediante un único pase de LoRA sobre Qwen3.5-4B con 3.743 registros: 2.683 documentos de negocio generados por Kimi y 1.020 registros adicionales (la model card se interrumpe en este punto). La innovación principal de esta variante es la plantilla de conversación: para transcripciones de tres o más hablantes añade la instrucción de limitar cada lista a 10 entradas distintas sin repeticiones; para llamadas de dos hablantes añade la instrucción de devolver `null` en los campos de anticipo si la llamada no menciona ningún pago anticipado. Además, para preguntas sobre valor de pedido, total de pedido o importe de anticipo en correos y llamadas de dos hablantes, la plantilla muestra un ejemplo resuelto inventado e inicia un bloque de razonamiento (etiquetas think) en el que el modelo escribe un libro mayor con líneas `quantity=… unit_price=… line_amount=… running_total=…` y una línea `advance=…` cuando procede, antes de emitir el JSON. El modo thinking está desactivado por defecto.

## Capacidades

- Extracción de información estructurada: convierte texto de documentos de negocio en JSON conforme a un esquema proporcionado por el usuario.
- Comprensión de documentos: correos de pedido, facturas con GST, extractos bancarios, transcripciones de llamadas y notas de reunión (previo paso de OCR o ASR a texto).
- Salida JSON validada por esquema, con soporte de decodificación restringida por esquema (`response_format` con `json_schema`).
- Razonamiento aritmético guiado mediante libro mayor interno para totales de pedido en correos y llamadas de dos hablantes.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de libro mayor activado por plantilla, desactivación de thinking por defecto.
- Capacidades de visión o audio: no disponibles; el modelo es solo texto y requiere transcripción previa.

## Casos de uso

- Extracción de pedidos desde correos: el modelo recibe el cuerpo del correo y un esquema con referencia y unidades, y devuelve el JSON correspondiente. El libro mayor interno corrige totales de pedido calculados a partir de cantidad y precio unitario en correos de pedido.
- Procesamiento de facturas con GST: a partir del texto extraído por OCR de una factura, se solicita un esquema con campos fiscales y el modelo devuelve los valores estructurados para su carga en un ERP.
- Enrutamiento de llamadas de atención al cliente: en transcripciones de dos hablantes, el modelo extrae campos como importe de anticipo, referencia de pedido y estado, devolviendo `null` cuando el anticipo no se menciona, lo que evita falsos ceros en los sistemas posteriores.
- Resumen estructurado de reuniones: con transcripciones de tres o más hablantes, genera listas acotadas a 10 entradas sin repeticiones para actas y seguimiento de acciones.
- Automatización de back office financiero: extracción de datos de extractos bancarios convertidos a texto para conciliación, con la advertencia de que las sumas filtradas y los recuentos son poco fiables y deben recalcularse.
- Servicio de inferencia de alto rendimiento: al estar en FP8 y ocupar 4,8 GB, puede servirse con vLLM en una sola GPU para dar soporte a colas de documentos con baja latencia.
- Integración en pipelines con salida validada: el uso de `response_format` con JSON schema permite rechazar o reintentar salidas inválidas en un pipeline de ingesta documental.

## Benchmarks y rendimiento

Evaluación local del autor con vLLM 0.34.0 en una RTX PRO 6000, decodificación greedy, límite de contexto de 40.000 tokens, hasta 2.048 tokens de salida y el prompt público SOB. Se comparan dos modos de decodificación.

| Modo | Plantilla | Correos/llamadas practice, VA de documento | Correos/llamadas Kimi, VA de documento | Practice 130 global (mezcla de documentos) | Kimi 310 global |
|---|---|---:|---:|---:|---:|
| Texto libre, JSON extraído de la primera `{` a la última `}` | clean-4b-v1-fp8 | 87,8% / 73,5% | 90,1% / 86,2% | 72,65 | 84,42 |
| Texto libre, JSON extraído de la primera `{` a la última `}` | este modelo | 95,3% / 81,9% | 93,4% / 93,8% | 75,44 | 86,66 |
| Decodificación restringida por esquema | clean-4b-v1-fp8 | 87,8% / 73,5% | 89,9% / 86,4% | 74,66 | 84,52 |
| Decodificación restringida por esquema | este modelo | no remedido para el enrutamiento amplio de llamadas; la versión anterior obtuvo ~74,6 | | | ~84,4 |

En modo texto libre, el libro mayor corrigió 22 de 27 totales de pedido erróneos en el conjunto practice y 39 de 72 en el holdout de Kimi. Todas las salidas enrutadas de correos y llamadas produjeron JSON válido y ninguna alcanzó el límite de tokens. Bajo decodificación restringida por esquema el modelo no puede escribir el libro mayor y los resultados son similares a clean-4b-v1-fp8. El mismo enfoque empeoró los resultados en extractos bancarios, por lo que no se enrutan. Son mediciones locales sobre conjuntos examinados repetidamente, no una puntuación de competición privada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,8 GB de pesos en FP8, más overhead de activaciones y caché KV; con contexto de 40.000 tokens y salidas de hasta 2.048 tokens se requiere margen adicional.
- GPU recomendadas: RTX PRO 6000 (usada en la evaluación del autor), A100, H100 y GPUs con soporte de FP8 nativo (Ada Lovelace o Hopper).
- Cabe en GPU de consumo: sí, en GPUs con soporte FP8 como la RTX 4090 (24 GB); en GPUs sin FP8 nativo la cuantización puede requerir de-cuantización a BF16, lo que eleva el requisito a unos 8,4 GB más overhead.
- Opciones de despliegue: vLLM (recomendado, `vllm serve ashwinhegde19/clean-4b-v1-fp8-w3`), transformers; llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles; la model card no publica cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clean-4b-v1-fp8-w3 (este modelo) | 4,21B | 262.144 (config.), evaluado a 40.000 | Extracción JSON con libro mayor en plantilla, FP8 | Apache 2.0 | Hugging Face |
| clean-4b-v1-fp8 | 4,21B | 262.144 (config.) | Extracción JSON, FP8, sin libro mayor | Apache 2.0 | Hugging Face |
| clean-4b-v1 | 4,21B | 262.144 (config.) | Extracción JSON en BF16 (8,4 GB) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | 4B | No disponible en la información | Modelo base generalista | No disponible en la información | No disponible en la información |

Los tres primeros comparten pesos o arquitectura; las diferencias medidas se concentran en la plantilla de conversación y en el formato de pesos. No se dispone de datos de benchmarks frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La aritmética exacta de varias líneas no es fiable: totales de pedido, sumas filtradas de extractos bancarios, recuentos y descuentos calculados suelen ser incorrectos; deben recalcularse de forma independiente.
- Las reuniones largas pueden producir entradas repetidas, errores de atribución de hablante y JSON truncado; conviene comprobar la completitud de las listas, el motivo de finalización y la validez del esquema.
- El libro mayor solo se activa en preguntas sobre valor de pedido en hilos de correo y llamadas de dos hablantes; otra aritmética (sumas de extractos, descuentos, impuestos) sigue siendo poco fiable.
- Las dos pistas de plantilla dependen de etiquetas de hablante con el formato `] SPEAKER_02:`; transcripciones con otro formato reciben el prompt sin modificar.
- Un objeto JSON válido puede contener valores incorrectos; se recomienda revisión humana en decisiones con consecuencias financieras u operativas.
- La configuración admite 262.144 posiciones, pero los resultados publicados no establecen precisión ni latencia a esa longitud.
- Solo soporta inglés; documentos en otros idiomas no están cubiertos.
- Requiere convertir previamente escaneos y grabaciones a texto (OCR/ASR); no procesa imagen ni audio directamente.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y no se ofrece garantía.
- Riesgo de alucinación: el propio autor advierte que los valores extraídos deben validarse contra la fuente antes de usarse en decisiones financieras u operativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwinhegde19/clean-4b-v1-fp8-w3
- Modelo base Clean-4B V1: https://huggingface.co/ashwinhegde19/clean-4b-v1
- Variante FP8 sin libro mayor: https://huggingface.co/ashwinhegde19/clean-4b-v1-fp8
- Papers, blogs, repositorios y demos adicionales: no disponibles en la información proporcionada.
