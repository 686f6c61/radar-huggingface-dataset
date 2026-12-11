# ArtShtorm/Shtorm_PocketTTS_RU

## Resumen

Shtorm-PocketTTS-RU es un modelo de síntesis de voz (text-to-speech) en ruso, desarrollado por el usuario independiente ArtShtorm como un fine-tuning del modelo pocket-tts de Kyutai Labs. Está diseñado específicamente para la lectura de audiolibros: busca una entonación natural y una cadencia regular de narración, y añade clonación de voz a partir de una referencia corta de audio. Con unos 109,5 millones de parámetros, es un modelo ligero que puede ejecutarse en CPU.

La arquitectura hereda la del pocket-tts original: una red de 6 capas con un tokenizador SentencePiece entrenado sobre un corpus ruso de 4000 tokens. El repositorio distribuye dos variantes de configuración, "fast" y "slow", que difieren en la cadencia de la locución (no en la calidad), además de la versión anterior v1. El modelo solo admite texto en cirílico: la escritura latina y los dígitos deben normalizarse a ruso antes de la síntesis.

Es relevante para quien necesite narración en ruso con voz personalizada en entornos con recursos limitados, ya que el tamaño reducido permite inferencia en CPU sin GPU dedicada. La licencia CC-BY-4.0 facilita su uso comercial con atribución, siempre que se respeten las restricciones éticas sobre clonación de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 6 capas basada en pocket-tts (Kyutai); tokenizador SentencePiece de 4000 tokens |
| Parametros totales | 109.502.146 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (recomendación del autor: fragmentos de ~120-180 caracteres) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (ru) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors |
| Tamano del repositorio | 1,3 GB |
| Modelo base | kyutai/pocket-tts (fine-tuning) |
| Variantes incluidas | fast (config.yaml), slow (config_slow.yaml) y v1 (carpeta v1/) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de pocket-tts de Kyutai, una red de 6 capas y aproximadamente 100 millones de parámetros pensada para síntesis de voz rápida, incluso en CPU. Sobre esa base, el autor ha realizado un fine-tuning para ruso con un tokenizador SentencePiece propio, entrenado sobre un corpus ruso y compartido por las variantes v1 y v2. El texto de entrenamiento estaba anotado con marcas de acentuación (acento agudo, U+0301), de modo que el modelo aprende a colocar el estrés léxico cuando se le indica.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card describe dos configuraciones de inferencia, "fast" y "slow", que ajustan la cadencia de la locución: en una misma capa de prueba la diferencia es de aproximadamente el 7 % en duración (11:01 frente a 11:48). La versión v2 (01.10.2026) mejora la versión v1 (26.09.2026), que se conserva en el repositorio.

## Capacidades

- Síntesis de voz en ruso a partir de texto en cirílico.
- Clonación de voz mediante una referencia de audio de unos 5 segundos con una frase completa; el modelo replica timbre, tempo y banda de frecuencia.
- Dos estilos de locución seleccionables: "fast" (más vivo, con mayor rango de entonación) y "slow" (pausas más amplias y tono más uniforme).
- Control de acentuación léxica mediante el acento agudo (U+0301) en el texto de entrada.
- Orientación específica a lectura de libros: cadencia regular y entonación natural para pasajes largos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No dispone de capacidades multimodales de entrada (visión, audio de entrada salvo la referencia de voz para clonación) ni de modo de razonamiento.

## Casos de uso

- Producción de audiolibros en ruso: el modelo está ajustado para narración de texto largo con cadencia de lectura, por lo que puede sintetizar capítulos por fragmentos de 120-180 caracteres y concatenar el audio resultante.
- Clonación de la voz de un narrador: con una muestra de 5 segundos de una frase completa se puede mantener un timbre consistente a lo largo de todo un libro, siempre con consentimiento del titular de la voz.
- Generación de contenido editorial en ruso: artículos, boletines o notas de prensa convertidos a audio con una voz personalizada de marca.
- Accesibilidad: lectura en voz alta de documentos y contenidos web en ruso para usuarios con discapacidad visual, con despliegue en CPU sin GPU.
- Prototipado y demos de asistentes de voz en ruso: al ser un modelo ligero, permite iterar rápido en entornos de desarrollo sin infraestructura de GPU.
- Localización de material formativo: cursos y manuales en ruso narrados con una voz uniforme, aprovechando las variantes fast y slow para ajustar el ritmo al contenido.
- Síntesis por lotes en servidores sin acelerador: el tamaño de ~100 M de parámetros y la inferencia en CPU lo hacen adecuado para pipelines de generación de audio a gran escala con coste bajo.

## Benchmarks y rendimiento

Datos publicados por el autor para la versión v1, medidos sobre 7 voces y 5 semillas, en un párrafo de libro y en un diálogo:

| Metrica | Parrafo de libro | Dialogo |
|---|---|---|
| CER (inteligibilidad) | 1,6 % | 4,0 % |
| UTMOS (calidad de audio) | 3,64 | 3,52 |
| Cortes o interrupciones | 0 de 70 | 0 de 70 |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en CPU, por lo que no requiere GPU dedicada.
- GPU recomendadas: no aplica de forma estricta; cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero el diseño prioriza CPU.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño de ~109,5 M de parámetros y un repositorio de 1,3 GB.
- Opciones de despliegue: la librería pocket-tts (carga mediante `TTSModel.load_model` con configuración remota `hf://`).
- Latencia y throughput estimados: no disponibles; el autor solo indica que es "rápido" y apto para CPU, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Clonacion de voz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shtorm-PocketTTS-RU | ~109,5 M | Ruso | Sí (referencia de ~5 s) | CC-BY-4.0 | Hugging Face |
| kyutai/pocket-tts (base) | ~100 M | No especificado en la información disponible | No disponible en la información | No disponible en la información | Hugging Face |
| Alternativas TTS multilingües de gran tamano (p. ej. XTTS, Bark) | No disponible en la información | Múltiples | Variable | Variable | No disponible en la información |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- Solo admite texto en cirílico: la escritura latina y los dígitos deben normalizarse a ruso antes de la síntesis; el autor indica que la compatibilidad con latín está en desarrollo.
- Las pausas en los signos de puntuación son en ocasiones demasiado largas.
- En fragmentos largos se produce una atenuación del volumen hacia el final; el autor recomienda fragmentos de 120-180 caracteres y normalización de volumen en la salida.
- La variante "fast" puede acelerar en exceso con voces lentas, y la "slow" puede alargar demasiado con voces lentas; la elección depende de la voz y del criterio del usuario.
- Riesgo de alucinación o artefactos en la prosodia: no se documentan tasas de error más allá del CER de v1 (1,6 % en párrafo y 4,0 % en diálogo).
- Sesgos conocidos: no se documentan en la información disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige citar al autor y el modelo base de Kyutai.
- Clonación de voz restringida: solo con consentimiento explícito del titular de la voz; prohibido su uso para suplantación, desinformación o fines ilícitos.
- Al ser un fine-tuning de un modelo base, hereda las limitaciones del pocket-tts original no documentadas en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArtShtorm/Shtorm-PocketTTS-RU
- Versión v1: https://huggingface.co/ArtShtorm/Shtorm-PocketTTS-RU/tree/main/v1
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Repositorio de pocket-tts: https://github.com/kyutai-labs/pocket-tts
