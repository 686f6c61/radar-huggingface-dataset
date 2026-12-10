# Egzakta/Kvark-Sparkle-1.0-27B-GGUF

## Resumen

KVARK Sparkle 1.0 27B es un modelo multimodal de tipo image-text-to-text desarrollado por Egzakta, publicado originalmente en pesos BF16 y distribuido aquí en formato GGUF para su uso con llama.cpp, Ollama y LM Studio. Con 27.320.697.856 parámetros totales, está pensado para cargas de trabajo de razonamiento, código y matemáticas con un modo de pensamiento (thinking) explícito, además de entrada de imágenes mediante un proyector de visión separado.

La relevancia de esta versión GGUF radica en su enfoque en eficiencia de razonamiento: según los datos de la model card, el modelo genera entre 2,3 y 3 veces menos tokens de razonamiento que un modelo comparable (Qwen3.8-27B) manteniendo una precisión similar, lo que se traduce en una latencia mediana de respuesta de 13,7 s frente a 28,1 s. Incorpora además un cabezal MTP (multi-token prediction) para decodificación especulativa y cuantizaciones construidas con una importance matrix propia.

El modelo está licenciado bajo Apache 2.0 con uso comercial permitido y sin límite de ingresos, lo que lo hace atractivo para despliegues en producción. Su punto débil documentado es el idioma: solo se declara soporte de inglés. Existe una versión posterior, Kvark-Sparkle-1.5-27B-GGUF, que añade RAG multilingüe para seis lenguas de los Balcanes y pesos sin regla de parada personalizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer con atención lineal y cabezal MTP, según referencias de la model card) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262.144 tokens (tabla de memoria KV); configuración recomendada 65.536 |
| Tipos de cuantizacion | Q8_0 (8,5 bits), Q6_K (6,56 bits), Q5_K_M (5,5 bits), Q4_K_M (4,5 bits), IQ4_XS (4,25 bits); proyector de visión F16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 (uso comercial permitido, sin límite de ingresos) |
| Formato de pesos | GGUF (llama.cpp); pesos BF16 originales en el modelo base |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de referencias a atención lineal (linear-attention state de menos de 0,2 GB independientemente del contexto) y a un cabezal MTP incluido en todos los ficheros GGUF, que habilita decodificación especulativa mediante `--spec-type draft-mtp`. La tabla de memoria KV sugiere una arquitectura híbrida con componentes de atención completa y lineal, dado que el estado de atención lineal no crece con el contexto. El pipeline es image-text-to-text, con un proyector de visión independiente en F16 de 0,9 GB.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La model card menciona que las cuantizaciones usan una importance matrix calculada sobre datos SFT propios (`imatrix.gguf`, incluido en el repo), lo que confirma una fase de fine-tuning supervisado. Los detalles completos de entrenamiento y los pesos BF16 se remiten a la model card del modelo principal.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento explícito; el servidor devuelve el razonamiento en el campo `reasoning_content`.
- Razonamiento matemático y de propósito general (resultados reportados en GPQA Diamond, AIME, MMLU-Pro).
- Generación y razonamiento sobre código (LiveCodeBench).
- Seguimiento de instrucciones (IFEval).
- Entrada de imágenes mediante el proyector de visión (`mmproj`), con opción de desactivarlo para uso solo texto.
- Decodificación especulativa mediante cabezal MTP integrado.
- Servidor compatible con la API de chat de OpenAI en el puerto 8080.
- Capacidades multilingües limitadas al inglés.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de competición y demostraciones paso a paso; su menor número de tokens de razonamiento (5.502 en AIME frente a 14.318 del comparable) reduce el coste por consulta en entornos de cálculo intensivo.
- Generación de código en pipelines de desarrollo: con soporte de llama.cpp y API compatible con OpenAI, puede integrarse como servicio local para autocompletado, revisión y generación de tests, con latencia menor gracias a la decodificación especulativa MTP.
- Análisis de documentos con imágenes: al aceptar entrada image-text-to-text, sirve para extraer información de capturas, diagramas o formularios escaneados y responder preguntas sobre ellos.
- Asistente técnico de atención al cliente en inglés: la ventana de contexto de hasta 262.144 tokens permite mantener conversaciones multi-turno con historial extenso y documentación adjunta.
- Despliegue en estación de trabajo con GPU de consumo: la cuantización Q4_K_M (16,8 GB) está recomendada para tarjetas de 24 GB, lo que permite ejecutar un modelo de 27B en local con contexto de 65.536 tokens.
- Evaluación de modelos y experimentación en investigación: la disponibilidad de cinco cuantizaciones y del proyector de visión facilita comparar precisión frente a coste computacional en un mismo hardware.
- Procesamiento por lotes de preguntas de opción múltiple o verificación factual en inglés, con modo de razonamiento desactivable (`--reasoning off`) para maximizar throughput cuando no se requiere cadena de pensamiento.

## Benchmarks y rendimiento

Datos reportados en la model card (comparación con Qwen3.8-27B). No se indica la metodología exacta de evaluación:

| Benchmark | KVARK Sparkle 1.0 | Qwen3.8-27B |
|---|---|---|
| GPQA Diamond (precisión) | 89,3 | 89,4 |
| AIME (precisión) | 93,3 | 94,0 |
| LiveCodeBench (precisión) | 82,7 | 77,3 |
| IFEval (precisión) | 91,3 | 92,4 |
| MMLU-Pro (precisión) | 83,3 | 84,0 |
| Tokens de razonamiento, GPQA Diamond | 3.122 | 7.854 |
| Tokens de razonamiento, AIME | 5.502 | 14.318 |
| Tokens de razonamiento, LiveCodeBench | 6.664 | 19.950 |
| Tokens de razonamiento, IFEval | 470 | 714 |
| Tokens de razonamiento, MMLU-Pro | 429 | 727 |
| Tiempo mediano hasta la respuesta | 13,7 s | 28,1 s |

## Requisitos de hardware

- VRAM para pesos: Q8_0 29,0 GB; Q6_K 22,4 GB; Q5_K_M 19,5 GB; Q4_K_M 16,8 GB; IQ4_XS 15,3 GB; proyector de visión 0,9 GB adicional.
- Caché KV según contexto (f16 / q8_0): 2 GiB / 1,1 GiB a 32.768 tokens; 4 GiB / 2,1 GiB a 65.536; 8 GiB / 4,3 GiB a 131.072; 16 GiB / 8,5 GiB a 262.144. El estado de atención lineal ocupa menos de 0,2 GB a cualquier contexto.
- GPU de consumo: Q4_K_M está recomendado para tarjetas de 24 GB (por ejemplo RTX 4090); IQ4_XS permite algo más de margen en el mismo segmento. Q8_0 requiere GPU de 40-48 GB o reparto entre varias.
- GPU de datacenter: A100 40/80 GB y H100 para las cuantizaciones mayores o contextos largos con caché KV en f16.
- Despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...`) y LM Studio. No se mencionan vLLM ni TGI.
- Latencia: tiempo mediano hasta la respuesta de 13,7 s según la model card; no se publican cifras de throughput (tokens/s) en la información disponible.
- Ajustes recomendados: temperatura 1.0, top_p 0.95, top_k 20; `-ctk q8_0 -ctv q8_0` para reducir a la mitad la caché KV.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| KVARK Sparkle 1.0 27B | 27,3 B | hasta 262.144 | Apache 2.0 | en | Multimodal, MTP, razonamiento eficiente |
| Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Comparable usado en los benchmarks de la model card; menor eficiencia de tokens de razonamiento |
| KVARK Sparkle 1.5 27B | 27 B (según nombre) | no disponible | no disponible | 6 lenguas balcánicas + en (según la card) | Versión posterior con RAG multilingüe y mejor rendimiento como agente de código |

No se dispone de datos suficientes en la información proporcionada para comparar con otras alternativas de la misma categoría (por ejemplo, otros modelos multimodales de ~27B); se indica "no disponible".

## Limitaciones y advertencias

- Idioma: solo se declara inglés; el rendimiento en castellano u otras lenguas no está garantizado.
- Riesgo de alucinación: no se documentan medidas específicas de mitigación en la información disponible.
- Sesgos: no se publica información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- La model card incluye una regla de parada de prompt personalizada; la versión 1.5 la elimina, lo que puede afectar a la integración con plantillas de chat estándar.
- Los benchmarks comparan con un único modelo (Qwen3.8-27B) y no se detalla la metodología de evaluación; deben tomarse como indicativos.
- El uso de contexto muy largo (262.144 tokens) exige 16 GiB de caché KV en f16, lo que puede superar la VRAM de GPU de consumo.
- Aunque la licencia Apache 2.0 permite uso comercial sin límite de ingresos, conviene verificar las condiciones del modelo base y de los datos SFT propietarios citados.
- El campo `reasoning_content` y las opciones `--reasoning off` dependen de la versión de llama.cpp; es necesario validar la compatibilidad en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-1.0-27B-GGUF
- Modelo base (BF16): https://huggingface.co/Egzakta/Kvark-Sparkle-1.0-27B
- Versión posterior 1.5: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B-GGUF
