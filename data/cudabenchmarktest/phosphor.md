# cudabenchmarktest/Phosphor

## Resumen

Phosphor es un asistente de voz local publicado por el usuario cudabenchmarktest en Hugging Face. Se presenta como un sistema de extremo a extremo que combina reconocimiento de voz, un modelo de lenguaje de 9B parámetros (8.953.803.264 parámetros reales según los pesos safetensors), un proyector acústico y pesos de síntesis de voz en streaming, todo empaquetado para ejecutarse en hardware local, con especial atención a NVIDIA Jetson Orin. El pipeline declarado es audio-to-audio, es decir, entrada de voz y salida de voz.

El modelo resuelve el problema de construir un asistente conversacional por voz totalmente local que, además de hablar, sea capaz de invocar herramientas estructuradas: descubre esquemas de herramientas, usa los resultados de una llamada en llamadas posteriores y verbaliza una respuesta fundamentada en esos resultados. El repositorio incluye además una cuantización GGUF, lo que apunta a despliegue en entornos con recursos limitados.

La relevancia actual viene de su enfoque en tool calling sobre voz en dispositivo (on-device) y de su catálogo autenticado de 48 esquemas de herramientas. No obstante, la información publicada es escasa: no se detallan composición del dataset, número de tokens de entrenamiento ni resultados de benchmarks convencionales, y el modelo acumula 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor describe un "backplane" de 9B con proyector acústico y pesos de voz en streaming; no se especifica la familia de arquitectura) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizado (el autor indica "quantized 9B backplane"); incluye artefactos GGUF e imatrix; niveles concretos no disponibles |
| Idiomas soportados | no disponible (la model card está en inglés; no se declara cobertura multilingüe) |
| Licencia | component-terms (license: other), con enlace a LICENSE.md y NOTICE.md |
| Formato de pesos | safetensors y GGUF |
| Pipeline | audio-to-audio |
| Tamano del repo | 12,7 GB |

## Arquitectura y entrenamiento

La model card describe el sistema como un "backplane" de 9B parámetros cuantizado acompañado de un proyector acústico y de los pesos completos de voz en streaming, con una voz por defecto integrada en dichos pesos. La captura y la reproducción de voz son por turnos (turn-based), no full-duplex. No se especifica si el backplane es un transformer denso, un MoE o una arquitectura híbrida, ni se detalla la longitud de contexto.

No hay información publicada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas de decodificación. Lo único verificable sobre el entrenamiento y la evaluación es el conjunto de pruebas de herramientas incluido en el repositorio (tool-evaluation.json), ejecutado sobre hardware real (Jetson AGX Orin) con el reconocedor en dispositivo, el modelo, la API de herramientas autenticada y el worker de voz.

## Capacidades

- Asistente de voz de extremo a extremo: entrada de audio y salida de voz sintetizada con la voz por defecto incluida en los pesos.
- Tool calling estructurado: descubrimiento de esquemas de herramientas, invocación y uso de resultados en llamadas de seguimiento.
- Catálogo autenticado de 48 esquemas de herramientas.
- Llamadas múltiples en una sola respuesta (el caso de reloj y calculadora emitió ambas llamadas en una misma respuesta).
- Conversación multi-turno por voz con respuestas fundamentadas en resultados de herramientas.
- Solicitud de aprobación local para acciones sensibles mediante el harness de micrófono.
- Reconocimiento de voz en dispositivo (on-device) integrado en el flujo de evaluación.
- Capacidades de texto y razonamiento del backplane: no documentadas de forma independiente.

## Casos de uso

- Asistente de voz para consultas de hora y fecha: el modelo invoca la herramienta de reloj y verbaliza el resultado, un caso validado en la evaluación publicada.
- Cálculo hablado: peticiones aritméticas que se resuelven delegando en una herramienta de cálculo y leyendo la respuesta en voz alta.
- Consulta de noticias por voz: el modelo llama a la herramienta de noticias y sintetiza un resumen hablado fundamentado en el resultado.
- Memoria conversacional: almacenamiento y recuperación de información del usuario entre turnos mediante la herramienta de memoria.
- Búsqueda en documentos: localización de pasajes en documentos mediante la herramienta de document lookup, útil en asistentes de consulta interna.
- Descubrimiento dinámico de herramientas: el modelo consulta el catálogo de esquemas para decidir qué herramienta usar cuando la petición no mapea directamente a una conocida.
- Automatización de acciones sensibles con aprobación: flujos donde el harness solicita confirmación local antes de ejecutar una herramienta con efectos.
- Despliegue en robótica y edge con Jetson Orin: ejecución local del stack completo (backplane, voz y herramientas) en un dispositivo embebido, sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de evaluación es la prueba de herramientas por voz sobre Jetson AGX Orin:

| Metrica | Resultado |
|---|---|
| Peticiones de herramientas habladas superadas | 7 de 8 |
| Herramientas verificadas con exito | reloj, calculo, noticias, memoria, busqueda en documentos, descubrimiento de herramientas |
| Llamada multiple en una respuesta | reloj + calculadora, ambas emitidas correctamente |
| Caso fallido | URL hablada, por error de reconocimiento (el acceso directo a la URL exacta si funciono) |
| Control de conversacion | respondio sin invocar herramienta |
| Esquemas en el catalogo autenticado | 48 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~8,95B parámetros, una cuantización de 4 bits rondaría los 5-6 GB de pesos, y 8 bits en torno a 9-10 GB, sin contar el proyector acústico ni los pesos de voz.
- GPU recomendadas: el autor valida el sistema en NVIDIA Jetson AGX Orin; no se publican requisitos para A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamaño, un backplane cuantizado de 9B podría caber en GPUs de consumo con suficiente VRAM, pero no hay validación publicada.
- Despliegue: runtime de voz fijado (sophon-standalone-harness v0.2.0) con dependencias CUDA y de audio; servidor CUDA compilado desde la release. Incluye pesos GGUF, por lo que llama.cpp u Ollama podrían servir para el backplane, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (asistentes de voz locales con tool calling) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La captura y reproducción de voz son por turnos; no hay conversación full-duplex.
- El único caso fallido de la evaluación se debió a un error de reconocimiento de una URL hablada, lo que señala fragilidad ante entidades poco frecuentes dictadas por voz.
- No se declaran idiomas soportados; la model card y la evaluación están en inglés.
- No se especifica la longitud de contexto, lo que impide planificar conversaciones o documentos largos.
- Licencia "component-terms" (other): es imprescindible revisar LICENSE.md y NOTICE.md antes de cualquier uso comercial; los términos pueden variar por componente (backplane, proyector, voz).
- No hay información sobre sesgos, alineación ni tasas de alucinación.
- El modelo tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026 según los metadatos; la madurez y el soporte de la comunidad no están contrastados.
- El despliegue depende de un runtime fijado a una release concreta y de compilar un servidor CUDA, lo que añade complejidad operativa.
- El catálogo de 48 herramientas es autenticado y específico del harness; integrarlo en producción requiere adaptar la autenticación y los esquemas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cudabenchmarktest/Phosphor
- Licencia: https://huggingface.co/cudabenchmarktest/Phosphor/blob/main/LICENSE.md
- Avisos requeridos: https://huggingface.co/cudabenchmarktest/Phosphor/blob/main/NOTICE.md
- Evaluación de herramientas: https://huggingface.co/cudabenchmarktest/Phosphor/blob/main/tool-evaluation.json
- Runtime de voz (release v0.2.0): https://github.com/robit-man/sophon-standalone-harness/releases/tag/v0.2.0
- Dependencias CUDA y de audio: https://github.com/robit-man/sophon-standalone-harness/blob/ab675997e7e2b83871e63aa44ef205257cc2231e/README.md#prepare-the-shared-runtime
