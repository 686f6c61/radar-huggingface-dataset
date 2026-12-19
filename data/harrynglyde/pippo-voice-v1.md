# harrynglyde/pippo-voice-v1

## Resumen

Pippo's voice v1 es un paquete de perfiles de voz (voice packs) para el modelo de síntesis de voz Pocket TTS de Kyutai, adaptado por el usuario harrynglyde para la aplicación infantil offline "Pippo". No se trata de un modelo entrenado desde cero, sino de un fine-tuning y una colección de perfiles de voz que reutilizan el modelo base `kyutai/pocket-tts-without-voice-cloning` para generar tres voces sintéticas orientadas a lectura de cuentos y acompañamiento infantil.

El propósito es ofrecer voces estables y ligeras que funcionen completamente en el dispositivo (Windows e iOS), sin conexión a internet una vez descargadas. La relevancia radica en su enfoque práctico: un modelo base compartido entre las tres voces (unos 267 MB en total con todas las expresiones instaladas) y estados emocionales diferenciados (ternura, tristeza, hora de dormir, alegría y juego) que permiten variar la entrega sin recargar el modelo.

Por su tamaño reducido y su licencia permisiva CC-BY-4.0, es un ejemplo de despliegue de TTS neuronal en hardware de consumo para aplicaciones educativas, aunque su alcance es limitado: solo inglés y un caso de uso muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (modelo base de Kyutai); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 (el nombre "Pippo" y su logo quedan excluidos) |
| Formato de pesos | no disponible (el repo ocupa 0.0 GB; los perfiles de voz se distribuyen mediante catálogo con checksums) |

## Arquitectura y entrenamiento

El modelo se basa en Pocket TTS de Kyutai, un sistema de síntesis de voz orientado a ejecución en dispositivo. El autor no documenta la arquitectura interna del modelo base ni el proceso de fine-tuning, por lo que no hay información sobre número de parámetros, tokens de entrenamiento, composición del dataset ni si se empleó RLHF o DPO.

Lo que sí se documenta es la organización del paquete: un único modelo Pocket TTS en inglés compartido por las tres voces, más perfiles de voz y estados expresivos. Cada voz, con todas sus expresiones instaladas, ocupa entre 229 y 245 MB; las tres juntas suman aproximadamente 267 MB. Las voces 1 y 2 incluyen un estado "tender" para consuelo, tristeza y hora de dormir; la voz 3 añade estados "joyful" y "playful". El catálogo (`catalog.json`) incluye checksums, tamaños y ubicaciones de descarga del modelo compartido, el tokenizador y los perfiles de voz.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés.
- Tres voces sintéticas diferenciadas con una misma frase de saludo como muestra.
- Estados expresivos: "tender" (consuelo, tristeza, hora de dormir) en las voces 1 y 2; "joyful" y "playful" adicionales en la voz 3.
- Entrega "everyday" para líneas emocionadas dentro de la aplicación.
- Ejecución completamente offline tras la descarga.
- Cambio de voz sin recargar el modelo compartido en el dispositivo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del inglés.

## Casos de uso

- Lectura de cuentos infantiles offline: las tres voces leen texto en inglés con estados expresivos adecuados para narrar historias, cambiar de personaje y marcar momentos de calma o emoción, sin necesidad de conexión.
- Acompañamiento para la hora de dormir: el estado "tender" de las voces 1 y 2 permite una entrega suave y pausada en rutinas de sueño, con el modelo residente en el dispositivo.
- Aplicaciones educativas en Windows e iOS: el paquete se integra en apps infantiles que requieren voces estables y ligeras (267 MB totales) en equipos de gama media.
- Consuelo y refuerzo emocional en apps de bienestar infantil: los estados de tristeza y ternura permiten modular la respuesta según el contexto emocional detectado por la aplicación.
- Narración de cuentos interactivos con cambio de voz: al compartir el modelo base, la app puede alternar entre las tres voces sin recargar pesos, útil para diálogos entre personajes.
- Distribución de contenido educativo descargable: el catálogo con checksums y tamaños facilita empaquetar y verificar los voice packs en actualizaciones OTA de la aplicación.
- Prototipado de interfaces de voz para niños: como ejemplo de TTS neuronal de bajo peso y licencia CC-BY-4.0, sirve de base para experimentar con perfiles de voz personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 0.0 GB y los perfiles de voz ocupan 229–245 MB por voz (267 MB las tres), pero no se especifica el consumo de memoria del modelo base en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el diseño apunta a ejecución en dispositivo (Windows e iOS), lo que sugiere CPU o aceleradores integrados, pero no se detalla.
- Opciones de despliegue: librería `pocket-tts` (según el campo `library` de Hugging Face); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Tamaño | Notas |
|---|---|---|---|---|---|
| Pippo's voice v1 | TTS (fine-tuning de Pocket TTS) | Inglés | CC-BY-4.0 | ~267 MB (3 voces) | Offline, enfocado a niños |
| kyutai/pocket-tts-without-voice-cloning | TTS base | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Otros TTS open source (p. ej. Piper, Coqui) | TTS | Variable | Variable | Variable | No se dispone de datos comparativos en la información proporcionada |

No hay datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- El alcance es muy específico (voces infantiles para una app concreta), lo que limita su reutilización fuera de ese contexto.
- No se documentan sesgos, pero al ser un modelo entrenado por terceros y fine-tuneado, pueden heredarse sesgos del modelo base.
- Riesgo de alucinación no aplicable en el sentido de texto generado, pero sí posible inestabilidad prosódica o errores de pronunciación no evaluados.
- La licencia CC-BY-4.0 exige atribución; además, el nombre "Pippo" y su logo quedan explícitamente excluidos de la licencia, por lo que no pueden usarse comercialmente sin permiso.
- No hay información sobre calidad objetiva (MOS, WER) ni sobre latencia, lo que dificulta evaluar su idoneidad en producción.
- El repositorio tiene 0 descargas y 1 like, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/harrynglyde/pippo-voice-v1
- Modelo base: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Catálogo de voice packs: `catalog.json` (referenciado en la model card, sin URL directa en la información disponible)
- Previews de voz: `previews/voice-1.wav`, `previews/voice-2.wav`, `previews/voice-3.wav` (referenciados en la model card)
