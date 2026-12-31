# IntrinsicBitsResearch/QuantSparrow-Q4-Qwen3.5-4B-GGUF

## Resumen

QuantSparrow Q4 (S4.gguf) es una cuantización a GGUF Q4_K_M del modelo Qwen3.5-4B, publicada por IntrinsicBitsResearch el 28 de diciembre de 2026. Se trata de una release de solo texto en formato GGUF pensada para equipos con 8 o 16 GB de VRAM, y se distribuye bajo licencia Apache 2.0. El nombre "Q4" hace referencia al tamaño del modelo (aproximadamente cuatro mil millones de parámetros), mientras que Q4_K_M es el formato de cuantización.

El archivo principal, S4.gguf, ocupa 2.741.249.440 bytes (unos 2,55 GiB) y el repositorio completo suma 2,7 GB. El modelo base de pesos completos declarado en los metadatos del Hub es de 4.205.751.296 parámetros. La model card documenta pruebas reales en GPUs de consumo: en una RTX 4060 de 8 GB, con 131.072 tokens de entrada, se midió una mediana de 32,32 tok/s de decodificación y 2,75 tok/s de extremo a extremo.

La relevancia de esta release es práctica: permite ejecutar Qwen3.5-4B en hardware doméstico con un pico de memoria de 5,891 GiB, aunque con resultados de calidad por debajo del BF16 en las pruebas publicadas (160/200 frente a 165/200 en IFEval, 172/200 frente a 174/200 en GSM8K) y con una compatibilidad con clientes estándar que el autor declara no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; no se detalla en la informacion disponible) |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens verificados en pruebas del autor |
| Tipos de cuantizacion | Q4_K_M (formato de la release; no se publican otras variantes) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo S4.gguf) |

## Arquitectura y entrenamiento

La model card no incluye detalles de arquitectura más allá de indicar que el modelo deriva de Qwen3.5-4B: IntrinsicBitsResearch convirtió a GGUF el componente de texto de Qwen3.5-4B y lo cuantizó a Q4_K_M para producir S4.gguf. Los metadatos del GGUF listan Qwen3.5-4B-Base como modelo padre, y el registro de conversión no fija un commit concreto del repositorio upstream.

No se ha publicado información en la model card sobre la arquitectura interna (tipo de atención, capas, dimensiones), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas propias más allá del propio pipeline de conversión y cuantización.

## Capacidades

- Generación de texto en chino e inglés, con formato conversacional (tag `conversational`).
- Razonamiento y matemáticas básicas: la model card reporta 172/200 en GSM8K con el archivo cuantizado.
- Seguimiento de instrucciones: 160/200 en IFEval con puntuación estricta a nivel de prompt.
- Modalidad exclusivamente de texto; esta release no incluye visión ni audio.
- Contexto largo: se ha probado con 131.072 tokens de entrada reales en la RTX 4060.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades de tool calling, function calling y agentes: no disponibles en la información proporcionada.

## Casos de uso

- Resúmenes y consultas sobre documentos extensos en hardware de consumo: el modelo acepta 131.072 tokens de entrada y se ha medido en una RTX 4060 de 8 GB con 5,891 GiB de pico, lo que permite procesar informes largos sin GPU de datacenter.
- Preguntas y respuestas cortas en chino para aplicaciones locales: la model card documenta 59 respuestas correctas de 100 preguntas en chino en una RTX 3070, un escenario adecuado para asistentes domésticos o sistemas de consulta con vocabulario controlado.
- Extracción de datos estructurados de registros o tablas con paso previo de búsqueda: aunque la prueba de búsqueda de registros en un ledger dio 12/30 aciertos con 32K y 1/30 con 128K, la recomendación del autor es localizar primero por clave completa y usar el modelo solo para resumir o redactar el resultado.
- Prototipado y evaluación de pipelines de generación de texto en un único equipo: la cuantización Q4_K_M reduce el peso a 2,74 GB, lo que permite iterar localmente antes de mover el flujo a infraestructura mayor.
- Despliegue de chat en entornos con GPU de 8 o 16 GB: los tags `endpoints_compatible` y `conversational` indican compatibilidad declarada con servidores de endpoints, aunque con la advertencia de compatibilidad no verificada con clientes estándar.
- Pruebas de seguimiento de instrucciones en aplicaciones con idioma mixto chino-inglés: con 160/200 en IFEval, el modelo sirve para evaluar formularios y prompts estructurados bilingües antes de fijar una versión en producción.

## Benchmarks y rendimiento

| Modelo | IFEval | GSM8K |
|---|---:|---:|
| Qwen3.5-4B BF16 | 165/200 | 174/200 |
| QuantSparrow Q4_K_M (S4) | 160/200 | 172/200 |
| Unsloth Q4_K_M | 165/200 | 174/200 |

Condiciones declaradas: 200 ítems por tarea en una sola H100, IFEval con puntuación estricta a nivel de prompt y límite de 1.024 tokens de generación; GSM8K con verificación del valor numérico final y límite de 512 tokens. Las respuestas truncadas se contabilizan tal como se devolvieron.

Otras mediciones publicadas por el autor:

| Prueba | Resultado |
|---|---|
| Preguntas cortas en chino, RTX 3070 | 59/100 correctas al primer intento |
| Subtema de tiempo y agenda (mismas 100 preguntas) | 3/20 correctas |
| Búsqueda de registros en ledger, 32K, RTX 3070 | 12/30 aciertos |
| Búsqueda de registros en ledger, 128K, RTX 3070 | 1/30 aciertos |

## Requisitos de hardware

- VRAM estimada: un archivo Q4_K_M de 2.741.249.440 bytes cabe holgadamente en 8 GB; en pruebas con 131.072 tokens de entrada el pico medido en una RTX 4060 de 8 GB fue de 5,891 GiB.
- Compatibilidad con GPU de consumo: verificada en RTX 4060 8 GB (contexto de 128K) y RTX 3070 (benchmarks y pruebas de ledger). El autor orienta la release a GPUs de 8 y 16 GB.
- GPUs de datacenter: no se indican recomendaciones específicas, aunque los benchmarks de IFEval y GSM8K se ejecutaron en una sola H100.
- Opciones de despliegue: el autor recomienda el ejemplo S4 del QuantAll Runtime (preview), que requires un paquete de preview y un backend llama.cpp personalizado descargados aparte. La compatibilidad con clientes estándar de GGUF/llama.cpp no está verificada.
- Latencia y throughput con 131.072 tokens de entrada y 256 de salida en RTX 4060 (mediana de cinco ejecuciones): 85,31 s hasta el primer token, 32,32 tok/s de decodificación y 2,75 tok/s de extremo a extremo.
- No hay datos de throughput para lotes, servidores multi-GPU ni motores como vLLM o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QuantSparrow Q4_K_M (S4) | 4.205.751.296 | 131.072 tokens | 160/200 | 172/200 | Apache 2.0 | GGUF, repo propio |
| Qwen3.5-4B BF16 | no disponible | no disponible | 165/200 | 174/200 | Apache 2.0 (heredada) | Modelo base en Hugging Face |
| Unsloth Q4_K_M | no disponible | no disponible | 165/200 | 174/200 | Apache 2.0 (heredada) | GGUF de tercero, referenciado en la model card |

Los datos de contexto y parámetros del modelo base y de Unsloth Q4_K_M no se detallan en la información disponible; solo se ofrecen los resultados de IFEval y GSM8K para la misma batería de 200 ítems.

## Limitaciones y advertencias

- Calidad inferior al BF16 y a Unsloth Q4_K_M en las pruebas publicadas: 160/200 frente a 165/200 en IFEval y 172/200 frente a 174/200 en GSM8K.
- Fiabilidad muy baja en preguntas de tiempo y agenda: 3/20 aciertos; la model card recomienda verificar las fechas de forma independiente.
- Recuperación de registros en contexto largo degradada: 12/30 con 32K y 1/30 con 128K; el propio autor aconseja buscar primero con la clave completa y usar el modelo solo para resumir.
- Latencia de primer token muy alta en contexto máximo: 85,31 s de mediana con 131.072 tokens de entrada en una RTX 4060, lo que invalida casos de uso interactivos con contexto lleno.
- Compatibilidad con clientes GGUF estándar no verificada; se requiere un runtime y un backend llama.cpp personalizados para el ejemplo recomendado.
- Idiomas únicamente zh y en; no se documenta soporte para castellano.
- Solo texto: no hay capacidades de visión, audio ni multimodalidad en esta release.
- Trazabilidad de la conversión: los metadatos del GGUF listan Qwen3.5-4B-Base como padre y el registro de conversión no fija una revisión concreta del repositorio upstream, lo que dificulta reproducir exactamente el artefacto.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar el aviso NOTICE facilitado por el autor.
- Con 700 descargas y 1 like en el Hub, la base de usuarios que valide el modelo es todavía muy pequeña.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IntrinsicBitsResearch/QuantSparrow-Q4-Qwen3.5-4B-GGUF
- Archivo S4.gguf: https://huggingface.co/IntrinsicBitsResearch/QuantSparrow-Q4-Qwen3.5-4B-GGUF/blob/main/S4.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Colección QuantSparrow: https://huggingface.co/IntrinsicBitsResearch/QuantSparrow
- Informe bilingüe (PDF): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantSparrow/QuantSparrow-Report.pdf?v=20261229#page=10
- Sitio web (castellano-inglés): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantSparrow/?lang=en
- Sitio web (chino): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantSparrow/?lang=zh
- QuantAll Runtime (preview, en): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=en#sparrow
- QuantAll Runtime (preview, zh): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=zh#sparrow
- Informe de backends QuantAll Runtime: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/QuantAll-Runtime-Report.pdf?v=20261229#page=12
- Vídeo bilingüe de 60 segundos: https://kelvinfkr.github.io/IntrinsicBitsResearch/?cut=bi#quantall
