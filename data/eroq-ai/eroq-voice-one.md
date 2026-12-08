# eroq-ai/eroq-voice-one

## Resumen

eroq Voice One es un motor de síntesis de voz (text-to-speech) orientado a la expresividad, desarrollado por eroq-ai como buque insignia de su estudio de voz. El modelo no se distribuye como pesos abiertos: el repositorio de Hugging Face funciona únicamente como model card, y la inferencia se realiza exclusivamente a través de la plataforma eroq (studio web o API HTTP). Esto lo convierte en un servicio gestionado más que en un modelo descargable.

El sistema ofrece un catálogo curado de 24 voces (entre ellas Aria y Orion), clonación de voz a partir de grabaciones propias de aproximadamente un minuto y asignación de voces a personajes ("Characters") para mantener consistencia vocal entre escenas. La entrega se controla mediante la puntuación del texto y dos parámetros explícitos: velocidad (0,7–1,3) y expresividad (0–1), con salida en MP3.

Es relevante ahora porque cubre el nicho de TTS expresivo multilingüe (13 idiomas) con control fino de la interpretación y clonación, orientado a producción de ficción, audiolibros, doblaje y contenido narrativo. La licencia es propietaria (eroq-terms) y el acceso está restringido a mayores de 18 años con una política de uso aceptable centrada en ficción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (motor propietario; no se publica la arquitectura) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (servicio gestionado; no se distribuyen pesos) |
| Idiomas soportados | 13 (lista concreta no disponible) |
| Licencia | eroq-terms (propietaria, https://eroq.ai/legal/terms) |
| Formato de pesos | no disponible; no se publican pesos. Salida de audio en MP3 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo (si es un transformer autorregresivo, un modelo de difusión acústica, un sistema híbrido o basado en codecs neuronales). La model card no detalla el número de parámetros, la composición del dataset de entrenamiento, el número de tokens ni si se emplearon técnicas de RLHF, DPO u otros ajustes por preferencias.

La información disponible se limita a la capa de control e interfaz: el motor interpreta la puntuación del texto como instrucciones de entrega (comas para pausas, puntos suspensivos para hesitación, guiones para cortes, interrogaciones para elevación tonal) y expone dos controles continuos de velocidad y expresividad. También admite etiquetas entre corchetes que dirigen la interpretación (por ejemplo, etiquetas de susurro o excitación) y que nunca se pronuncian. La clonación requiere una grabación limpia de aproximadamente un minuto, con un solo hablante y sin música. No hay innovaciones técnicas documentadas más allá de estas capacidades de control.

## Capacidades

- Síntesis de voz expresiva en 13 idiomas, con control de velocidad (0,7–1,3) y expresividad (0–1).
- Interpretación dirigida por puntuación: pausas, hesitaciones, cortes y elevaciones tonales.
- Etiquetas de dirección entre corchetes para modular la entrega (susurro, excitación, etc.), no pronunciadas.
- Clonación de voz a partir de audio propio (aproximadamente un minuto, un hablante, sin música).
- Catálogo curado de 24 voces predefinidas (Aria, Orion, entre otras).
- Asignación de voz a personajes ("Characters") para consistencia vocal entre escenas; se invoca con `char:<id>` en la API.
- Salida directa en MP3 lista para usar.
- Acceso vía API HTTP (`/v1/audio/speech`) y vía studio web.
- Integración mediante MCP (`https://eroq.ai/mcp`).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada más allá de la clonación.

## Casos de uso

- Audiolibros y narración larga: el control de velocidad permite un ritmo pausado tipo audiolibro y la expresividad graduable evita una lectura monótona; la puntuación del texto guía las pausas sin necesidad de SSML complejo.
- Ficción y radionovela: las etiquetas de dirección (susurro, excitación) y la expresividad hasta 1 permiten interpretaciones teatrales para escenas de diálogo o monólogos.
- Doblaje y localización de contenido narrativo: con 13 idiomas y voces clonadas, se puede mantener una identidad vocal coherente en distintas lenguas para un mismo personaje.
- Videojuegos y narrativa interactiva: la asignación de voz a personajes (`char:<id>`) garantiza que cada personaje suene igual en cualquier escena, lo que simplifica la generación dinámica de diálogos.
- Podcasts y radio ficción: los ejemplos de la model card (radio nocturna, aparte susurrado) encajan con producciones de audio narrativo donde se requiere matiz emocional.
- Prototipado de voces para animación o cortometrajes: la clonación con un minuto de audio permite crear demos de personajes antes de contratar actores de voz.
- Accesibilidad y lectura de contenido: la salida MP3 y el control de velocidad facilitan generar versiones en audio de textos para consumo offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo no se distribuye; se ejecuta en la infraestructura de eroq).
- GPU recomendadas: no aplica para el usuario final; el cómputo corre en servidores de eroq.
- Ejecución en GPU de consumo: no es posible, ya que no se publican pesos ni artefactos de inferencia (`inference: false` en la model card).
- Opciones de despliegue: únicamente a través de la API de eroq (`https://eroq.ai/v1/audio/speech`), el studio web o MCP. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La respuesta de la API es el propio archivo MP3.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Pesos abiertos | Idiomas | Clonación | Licencia |
|---|---|---|---|---|---|
| eroq Voice One | API gestionada (eroq) | No | 13 | Sí | eroq-terms (propietaria) |
| Alternativas open source de TTS (p. ej. modelos tipo XTTS, Bark, Fish Speech) | Descarga local / API | Sí (en la mayoría) | Variable | Variable | Variable (MIT, CC, etc.) |
| Servicios TTS comerciales en la nube | API gestionada | No | Amplio | Variable | Propietaria |

No se dispone de datos de benchmarks ni de especificaciones técnicas (parámetros, contexto) que permitan una comparación cuantitativa con modelos concretos. La comparativa anterior es estructural; los detalles de las alternativas no están incluidos en la información proporcionada.

## Limitaciones y advertencias

- No se publican pesos: no es posible ejecución local, auditoría del modelo ni despliegue en infraestructura propia.
- Dependencia total del proveedor: disponibilidad, precios y latencia quedan sujetos a la plataforma eroq.
- Licencia propietaria (eroq-terms): el uso comercial está sujeto a los términos de eroq; no es una licencia open source.
- Política de uso restrictiva: solo ficción; prohibido contenido con menores, personas reales identificables sin consentimiento o actividades ilegales; solo para mayores de 18 años. Las solicitudes que incumplen la política se rechazan antes de facturar.
- Riesgo de uso indebido de la clonación de voz: la clonación exige consentimiento y la política prohíbe suplantar personas reales, pero el control depende de la moderación del proveedor.
- Idiomas: se indican 13, pero no se detalla la lista ni la calidad relativa por idioma.
- Sin datos de benchmarks: no hay evidencia publicada de calidad objetiva frente a alternativas.
- La expresividad y el control por puntuación son heurísticos; no se documenta su comportamiento en textos muy largos ni en dominios técnicos.
- Sin información sobre sesgos, alucinaciones acústicas o artefactos en voces clonadas.

## Enlaces

- Hugging Face: https://huggingface.co/eroq-ai/eroq-voice-one
- Studio: https://eroq.ai/studio
- Página del modelo: https://eroq.ai/models/eroq-voice-one
- Documentación de la API: https://eroq.ai/docs
- Referencia de la Speech API: https://eroq.ai/docs/speech
- Endpoint MCP: https://eroq.ai/mcp
- Ejemplos de código: https://github.com/eroqai/eroq-api-examples
- Términos de licencia: https://eroq.ai/legal/terms
- Política de uso aceptable: https://eroq.ai/legal/aup
- Panel de desarrolladores (API key): https://eroq.ai/dashboard/developers
