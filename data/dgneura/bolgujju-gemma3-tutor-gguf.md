# dgneura/bolgujju-gemma3-tutor-gguf

## Resumen

BolGujju Guru es un modelo de lenguaje derivado de `google/gemma-3-1b-it`, afinado y cuantizado a GGUF Q4_K_M por dgneura para funcionar como tutor trilingüe de gujarati, hindi e inglés en dispositivos móviles sin conexión. El modelo resuelve un problema concreto: ofrecer corrección gramatical del inglés, traducción bidireccional y entrenamiento de pronunciación en gujarati a hablantes nativos que apenas tienen acceso a herramientas de aprendizaje de idiomas offline.

Con 999.885.952 parámetros y un repositorio de 1,6 GB (el archivo GGUF Q4_K_M ocupa 768,7 MB), está pensado para ejecutarse en teléfonos Android con 3 GB o más de RAM mediante `llama.rn` y `llama.cpp`. Su relevancia actual radica en la tokenización de Gemma 3 sobre escrituras índicas: según el autor, el vocabulario SentencePiece de 262 000 entradas requiere 12 subtokens para gujarati frente a 38 fragmentos UTF-8 en modelos byte-BPE, lo que reduce errores ortográficos y de diacríticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma 3 1B IT) |
| Parametros totales | 999.885.952 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Gujarati (gu), hindi (hi), inglés (en) |
| Licencia | Gemma Terms of Use (gemma) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de 1B parámetros con tokenizador SentencePiece de 262 000 entradas. dgneura lo ha afinado para tareas de tutoría lingüística trilingüe (traducción, corrección gramatical, transcripción fonética y diálogos de rol) y lo ha cuantizado a Q4_K_M en formato GGUF para su despliegue en `llama.cpp`.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni si hubo técnicas de entrenamiento adicionales específicas. La model card destaca como innovación práctica la tokenización mejorada para gujarati y devanagari heredada del tokenizador de Gemma 3, que evita la fragmentación excesiva en byte-BPE.

## Capacidades

- Traducción bidireccional gujarati, inglés y hindi de uso cotidiano, con salida en devanagari limpio para hindi y gujarati natural.
- Corrección gramatical del inglés con explicaciones en gujarati (con equivalentes en hindi): tiempos verbales, formas verbales V1/V2/V3, artículos (a/an/the), preposiciones (since/for/in/on/at) y concordancia sujeto-verbo.
- Transcribe fonéticamente en escritura gujarati frases en inglés y hindi, para que principiantes puedan leerlas y pronunciarlas.
- Diálogos interactivos por escenarios cotidianos: mercado, visita a casa, médico, banco/UPI, entrevista de trabajo y viajes.
- Soporte de ejercicios tipo test de gramática, huecos (fill-in-the-blanks) y homónimos, según la model card.
- Generación de texto conversacional en formato de chat de Gemma 3 (etiquetas `start_of_turn`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Corrección de inglés en movilidad: el modelo detecta errores de tiempo verbal, artículos y preposiciones en frases escritas en inglés y los explica en gujarati; está optimizado para ejecutarse offline en Android/iOS con `llama.rn`.
- Aprendizaje de inglés por hablantes de gujarati: ofrece transcripción fonética en gujarati de frases inglesas, lo que permite a usuarios principiantes practicar la pronunciación sin depender de un diccionario externo.
- Traducción cotidiana gujarati-hindi-inglés: conversiones rápidas para usuarios trilingües en contextos de comercio o atención básica, ejecutables sin conexión.
- Simulación de diálogos de rol: escenarios de mercado, médico, banco/UPI, entrevista o viaje permiten practicar inglés hablado en formato multi-turno dentro de la app BolGujju.
- Preparación de ejercicios de gramática: generación de preguntas tipo test, huecos y homónimos a partir de peticiones del usuario, útil en aplicaciones educativas sin red.
- Aplicaciones educativas embebidas: el tamaño Q4_K_M (768,7 MB) permite integrar el modelo en apps móviles de bajo presupuesto que no pueden alojar modelos de 3B+ parámetros.
- Chat offline en teléfonos Android de 3 GB de RAM o más: el modelo cabe en memoria y puede servir como asistente lingüístico personal sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~0,8-1,0 GB para el archivo Q4_K_M (768,7 MB en disco); el modelo está diseñado para dispositivos con 3 GB o más de RAM según la model card.
- GPU recomendadas: no se especifican; el objetivo principal son móviles Android/iOS con `llama.rn` y `llama.cpp` (CPU o GPU móvil).
- Consumer GPU: cabe con holgura en cualquier GPU doméstica (RTX 3060, RTX 4090, Apple Silicon, etc.) dados los ~1 GB de peso.
- Opciones de despliegue: `llama.cpp`, `llama.rn` (Android/iOS), Ollama o cualquier runtime compatible con GGUF; la tarjeta indica `endpoints_compatible`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BolGujju Guru (GGUF) | 999.885.952 | no disponible | gu, hi, en | Gemma Terms | HF (dgneura/bolgujju-gemma3-tutor-gguf) |
| google/gemma-3-1b-it | ~1B | no disponible | multilingüe | Gemma Terms | HF (google) |
| Otros tutor GGUF de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la información disponible alternativas comparables afinadas específicamente para tutoría trilingüe gujarati-hindi-inglés en GGUF; el modelo base `google/gemma-3-1b-it` es la referencia directa para parámetros, licencia y tokenización.

## Limitaciones y advertencias

- Es un afinamiento de un modelo de 1B parámetros; la capacidad de razonamiento y de retención factual es limitada frente a modelos mayores, con riesgo de alucinación en contenidos no cubiertos por el dominio lingüístico.
- La model card advierte de que el modelo no debe adivinar texto ilegible, pero no se documentan mecanismos técnicos de mitigación.
- El contexto máximo no está publicado; no se recomienda asumir ventanas largas.
- Los idiomas soportados son gujarati, hindi e inglés; el rendimiento en otros idiomas o registros formales no está garantizado.
- Licencia Gemma Terms of Use: se aplican restricciones de uso y obligaciones de atribución; cualquier uso comercial debe cumplir los términos de `ai.google.dev/gemma/terms`.
- Es un derivado modificado de Google Gemma 3 1B; la model card incluye un aviso de modificación y cuantización por dgneura.
- No se proporcionan benchmarks públicos que respalden las afirmaciones cualitativas de calidad sobre corrección gramatical o traducción.
- El número de descargas (359) y de likes (0) sugiere una validación de la comunidad todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dgneura/bolgujju-gemma3-tutor-gguf
- Descarga directa GGUF: https://huggingface.co/dgneura/bolgujju-gemma3-tutor-gguf/resolve/main/bolgujju-gemma3-q4_k_m.gguf
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Aplicación BolGujju (paquete indicado en la model card): `com.bolgujju.app`
