# ashwinhegde19/clean-4b-v1-fp8-w2

## Resumen

Clean-4B V1 FP8 W2 es una cuantización en FP8 del modelo Clean-4B V1, desarrollado por el usuario ashwinhegde19. Se trata de un modelo de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) construido sobre la arquitectura Qwen3.5-4B mediante un ajuste LoRA, y especializado en la extracción de información estructurada: convierte documentos de negocio en inglés (correos de pedido, facturas con GST, extractos bancarios, transcripciones de llamadas y notas de reunión) en objetos JSON validables contra un esquema proporcionado por el usuario.

La relevancia de esta versión concreta reside en dos cambios respecto al modelo base. Por un lado, las capas lineales se almacenan en FP8 con bloques de cuantización de 128x128 (formato `float8_e4m3fn`, siguiendo el esquema de las publicaciones oficiales FP8 de Qwen3.5), mientras que los embeddings, la cabeza de salida, las normas y las convoluciones de atención lineal permanecen en BF16; esto reduce el tamaño del repositorio de 8,4 GB a 4,8 GB. Por otro, se modifica la plantilla de chat para introducir un ejemplo resuelto y activar un bloque de razonamiento en consultas de tipo pedido, lo que según las mediciones locales del autor mejora la precisión en modo texto libre.

No hay entrenamiento nuevo en esta variante: es una copia cuantizada del modelo base con una plantilla de chat diferente. El modelo está pensado para despliegue con vLLM y decodificación restringida por esquema, y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-4B (tag `qwen3_5_text`), con atención lineal en determinadas capas y ajuste LoRA sobre el modelo base |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 262.144 posiciones según la configuración del modelo; las evaluaciones locales se realizaron con un límite de 40.000 tokens |
| Tipos de cuantizacion | FP8 (`float8_e4m3fn`) con una escala por bloque de 128x128 en capas lineales; embeddings, cabeza de salida, normas y convoluciones de atención lineal en BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`; compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer de aproximadamente 4,2 mil millones de parámetros que incorpora capas de atención lineal junto con atención estándar. Sobre esa base, el modelo original Clean-4B V1 se obtuvo mediante una única pasada de ajuste LoRA con 3.743 registros: 2.683 documentos de negocio generados por Kimi, 1.020 ejemplos generados localmente y 40 registros adicionales de Liquid (el detalle completo se remite a la model card de Clean-4B V1). No se dispone de información sobre el número total de tokens de entrenamiento ni sobre si se aplicaron fases de RLHF o DPO.

La innovación técnica de esta variante es doble. Primero, la cuantización FP8 por bloques de 128x128 en las capas lineales, que reduce el peso del repositorio de 8,4 GB a 4,8 GB manteniendo en BF16 los componentes sensibles a la precisión (embeddings, cabeza de salida, normas y convoluciones de atención lineal). Segundo, una plantilla de chat específica: para transcripciones con tres o más hablantes se añade la instrucción de limitar cada lista a 10 entradas distintas sin repeticiones; para transcripciones de dos hablantes se añade la instrucción de devolver `null` en los campos de anticipo si la llamada no menciona ninguno. Además, en consultas sobre el valor o el total de un pedido en correos y llamadas de dos hablantes, la plantilla muestra un ejemplo resuelto e inicia un bloque de razonamiento en el que el modelo escribe un libro de cálculo línea a línea (`quantity=… unit_price=… line_amount=… running_total=…`, más una línea `advance=…` cuando procede) antes de emitir el JSON. El modo de razonamiento está desactivado por defecto.

## Capacidades

- Extracción de información estructurada: genera JSON validable contra un esquema proporcionado por el usuario a partir de texto de documentos de negocio.
- Comprensión de documentos en inglés: correos de pedido, facturas con GST, extractos bancarios, transcripciones de llamadas y notas de reunión (previo paso de escaneos y grabaciones a texto).
- Salida estructurada con decodificación restringida por esquema (`response_format` con `json_schema` en la API compatible con OpenAI).
- Razonamiento aritmético guiado mediante libro de cálculo explícito en consultas de valor de pedido sobre correos y llamadas de dos hablantes.
- Gestión de transcripciones multi-hablante con instrucciones específicas de plantilla para reuniones y llamadas.
- Generación de texto conversacional en inglés.
- Compatibilidad con vLLM y con endpoints compatibles con la API de OpenAI.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Extracción de pedidos desde correos: el modelo recibe el texto del correo y un esquema JSON con referencia y unidades, y devuelve el objeto estructurado; la plantilla activa el libro de cálculo cuando se pregunta por el valor total del pedido, lo que según las mediciones del autor corrige totales erróneos.
- Procesamiento de facturas con GST: conversión de facturas en texto a JSON con campos fiscales definidos por esquema, adecuado para pipelines de contabilidad que necesitan datos validables y no texto libre.
- Análisis de transcripciones de llamadas de dos hablantes: extracción de datos de pedido con la salvaguarda de devolver `null` en campos de anticipo cuando la llamada no los menciona, evitando ceros espurios.
- Resumen estructurado de notas de reunión: con transcripciones de tres o más hablantes, la plantilla limita cada lista a 10 entradas distintas y evita repeticiones, lo que facilita la generación de actas con listas controladas.
- Digitalización de extractos bancarios: el modelo puede extraer campos de extractos convertidos a texto, aunque el autor advierte que el enfoque del libro de cálculo empeoró los resultados en este dominio y que las sumas y recuentos filtrados no son fiables.
- Servicio de extracción de baja latencia: al estar cuantizado en FP8 y pesar 4,8 GB, puede servirse con vLLM en una sola GPU para atender volúmenes moderados de documentos con decodificación restringida por esquema.
- Integración en flujos con la API de OpenAI: el ejemplo de la model card usa el cliente oficial de OpenAI contra un servidor vLLM local, lo que permite sustituir un proveedor externo por este modelo en pipelines existentes.

## Benchmarks y rendimiento

Evaluación local del autor con vLLM 0.34.0 en una RTX PRO 6000, decodificación greedy, límite de contexto de 40.000 tokens, hasta 2.048 tokens de salida y el prompt público SOB. Se comparan el modelo base cuantizado (`clean-4b-v1-fp8`) y esta variante en dos modos de decodificación.

| Modo | Plantilla | Correos/llamadas práctica, VA documento | Correos/llamadas Kimi, VA documento | Práctica 130 global | Kimi 310 global |
|---|---|---:|---:|---:|---:|
| Texto libre, JSON extraído del primer `{` al último `}` | clean-4b-v1-fp8 | 87,8% / 73,5% | 90,1% / 86,2% | 72,65 | 84,42 |
| Texto libre, JSON extraído del primer `{` al último `}` | este modelo | 95,3% / 78,6% | 93,4% / 91,6% | 75,33 | 86,48 |
| Decodificación restringida por esquema | clean-4b-v1-fp8 | 87,8% / 73,5% | 89,9% / 86,4% | 74,66 | 84,52 |
| Decodificación restringida por esquema | este modelo | 86,8% / 74,5% | 89,9% / 85,8% | aprox. 74,6 | aprox. 84,4 |

En modo texto libre, el libro de cálculo corrigió 22 de 27 totales de pedido erróneos en el conjunto de práctica y 39 de 72 en el conjunto de validación Kimi. De 238 salidas enrutadas de correos y llamadas, una no produjo JSON válido y ninguna alcanzó el límite de tokens. Bajo decodificación restringida por esquema el modelo no puede escribir el libro de cálculo y los resultados son similares a los del modelo base. El autor indica que estas son mediciones locales sobre conjuntos examinados repetidamente y no una puntuación de competición privada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 4,8 GB en FP8; con overhead de ejecución en vLLM se puede estimar un consumo en torno a 6-8 GB para el modelo, más la caché KV, que crece con la longitud de contexto configurada.
- GPU recomendadas: el autor validó con una RTX PRO 6000; por tamaño, el modelo cabe en GPUs de 16 GB o más, como RTX 4090, RTX 4080, L4 o A10G.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 16 GB de VRAM para contextos moderados; para el contexto máximo de 262.144 posiciones se requiere mucha más memoria de caché KV.
- Opciones de despliegue: vLLM es la vía documentada (`vllm serve ashwinhegde19/clean-4b-v1-fp8-w2`); la librería es `transformers` y el modelo es compatible con endpoints de la API de OpenAI. No se documentan instrucciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica que la versión FP8 busca un servicio más rápido que el modelo base en BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Enfoque |
|---|---|---|---|---|---|
| clean-4b-v1-fp8-w2 (este modelo) | 4,2 mil millones | 262.144 posiciones | FP8 por bloques 128x128 | Apache 2.0 | Extracción JSON de documentos de negocio en inglés con libro de cálculo guiado |
| ashwinhegde19/clean-4b-v1-fp8 | 4,2 mil millones | 262.144 posiciones | FP8 por bloques 128x128 | Apache 2.0 | Misma base sin la plantilla de chat con libro de cálculo; en texto libre obtiene 72,65 y 84,42 en los conjuntos práctica y Kimi frente a 75,33 y 86,48 de esta variante |
| ashwinhegde19/clean-4b-v1 | 4,2 mil millones | 262.144 posiciones | BF16 (8,4 GB) | Apache 2.0 | Modelo original sin cuantizar; referencia de entrenamiento y plantilla base |

No se dispone de datos de benchmarks frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La aritmética exacta de varias líneas no es fiable: los totales de pedido, las sumas y recuentos filtrados de extractos bancarios y los descuentos calculados suelen ser incorrectos; deben recalcularse de forma independiente.
- Las reuniones largas pueden producir entradas repetidas, errores de atribución de hablante y JSON truncado; conviene verificar la completitud de las listas, el motivo de finalización y la validez del esquema.
- El libro de cálculo solo se activa en preguntas sobre el valor de pedido en hilos de correo y llamadas de dos hablantes; otra aritmética (sumas de extractos, descuentos, impuestos) sigue siendo poco fiable.
- Las dos instrucciones de plantilla dependen de etiquetas de hablante con el formato `] SPEAKER_02:`; las transcripciones con otro formato reciben el prompt sin modificar.
- Un objeto JSON válido puede contener valores incorrectos; se recomienda revisión humana en decisiones con consecuencias financieras u operativas.
- La configuración admite 262.144 posiciones, pero los resultados publicados no establecen la precisión ni la latencia a esa longitud.
- El modelo solo está entrenado y evaluado en inglés; no se documenta rendimiento en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento (documentos generados por Kimi y ejemplos locales) deben revisarse por posibles restricciones de procedencia.
- Es una cuantización sin entrenamiento nuevo: las limitaciones del modelo base se heredan íntegramente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwinhegde19/clean-4b-v1-fp8-w2
- Modelo base: https://huggingface.co/ashwinhegde19/clean-4b-v1
- Versión FP8 previa: https://huggingface.co/ashwinhegde19/clean-4b-v1-fp8
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
