# Maximilian228/Geode-Gemma-4-E2B

## Resumen

Geode-Gemma-4-E2B es un paquete de pesos cuantizados del modelo multimodal Gemma 4 E2B de Google, empaquetado por Maximilian228 para su uso exclusivo en Geode, una aplicación Android que ejecuta modelos de lenguaje íntegramente en el teléfono, sin nube ni cuenta de usuario. El modelo base es `google/gemma-4-E2B-it-qat-q4_0-unquantized`, la variante instruida de Gemma 4 con entrenamiento consciente de cuantización (QAT) en 4 bits. El pack incluye el modelo de lenguaje, embeddings por capa, codificador de visión, codificador de audio, un borrador de predicción multi-token (MTP) y el tokenizador.

El modelo es "any-to-any": procesa texto, imágenes, vídeo y audio, y es capaz de invocar herramientas del agente. Geode no utiliza LiteRT-LM sino un motor propio, y los pesos no están en formato GGUF ni cargan en otros runtimes. El pack Q4 ocupa 3,2 GB en disco (2,94 GiB), con 1,3 GB en memoria, ya que los embeddings por capa se leen desde el almacenamiento flash según se necesitan.

La relevancia actual del pack reside en que demuestra inferencia multimodal de un modelo de Google en hardware móvil de gama media y alta, con aceleración por NPU Hexagon y GPU Adreno, y con decodificación especulativa que duplica la velocidad en algunos escenarios. Está publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any) con codificadores de visión y audio, y borrador MTP para decodificación especulativa |
| Parametros totales | 12.288 (según safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 con búsqueda de escala por cada 16 valores; codificadores de visión y audio en 8 bits; borrador MTP en 8 bits |
| Idiomas soportados | no disponible (la model card menciona pruebas en inglés y ucraniano) |
| Licencia | Apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Formato propio de Geode (`dense.bin`, `ple.bin`, `vision.bin`, `audio.bin`, `drafter.bin`, tokenizador); no es GGUF |
| Tamano del repo | 5,6 GB |
| Tamano del pack Q4 | 3,2 GB (2,94 GiB); 1,3 GB en memoria |
| Pipeline | any-to-any |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 E2B en su variante instruida, entrenada por Google con cuantización consciente (QAT) en 4 bits. El pack de Geode aplica sobre esos pesos QAT una búsqueda de escala por cada 16 valores que reduce el error respecto al redondeo Q4_0 original de Google: la divergencia KL frente a BF16 baja de 0,244 a 0,213, y el top-1 se mantiene en el 85,1 %. Sobre los pesos originales sin QAT, la misma búsqueda daría KL 0,296. No se ha reentrenado ni ajustado el modelo; el trabajo del autor es de empaquetado y cuantización.

La arquitectura es un transformer multimodal con codificadores separados: visión (fotos y fotogramas de vídeo a 70 tokens cada uno), audio (hasta 30 s de sonido, un token cada 40 ms) y un borrador de predicción multi-token derivado del modelo asistente QAT de Google. El pack incluye además embeddings por capa (`ple.bin`) que se leen desde flash a demanda, lo que reduce la huella en memoria. Opcionalmente se puede añadir un segundo borrador, DFlash2 de rasyosef (arquitectura de Z Lab, licencia MIT), que lee los estados ocultos de cuatro capas y propone hasta 7 tokens por pasada, verificados en una sola pasada por el modelo principal.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (etiquetas think), con la posibilidad de desactivarlo.
- Comprensión de imágenes: codificación de fotos y fotogramas de vídeo (70 tokens por fotograma).
- Comprensión de audio: hasta 30 s de sonido, con un token por cada 40 ms.
- Llamada a herramientas del agente (tool calling) integrada en Geode.
- Decodificación especulativa con borrador MTP de Google y, opcionalmente, con DFlash2 (hasta 7 tokens por pasada).
- Capacidades multilingües: la model card reporta pruebas en inglés y ucraniano, aunque no se especifica la lista completa de idiomas.
- Modo "fewer refusals" opcional: un vector de dirección de rechazo por capa (18-25) que reduce las negativas del modelo actuando sobre las activaciones.
- Ejecución totalmente local en Android, sin conexión ni cuenta.

## Casos de uso

- Asistente personal offline en Android: el modelo gestiona conversaciones multi-turno con texto, imágenes y audio sin enviar datos a la nube, adecuado para usuarios preocupados por la privacidad.
- Accesibilidad para personas con discapacidad visual: descripción de fotos y vídeo en tiempo real en el propio teléfono, con codificación de una foto en ~0,9 s en Snapdragon 8 Elite.
- Transcripción y comprensión de audio: procesamiento de hasta 30 s de sonido por consulta (0,3 s de codificación en NPU), útil para notas de voz o identificación de sonidos.
- Agente local con tool calling: integración con las herramientas de Geode para tareas como consultar la agenda, enviar mensajes o buscar en archivos locales, sin depender de servicios externos.
- Generación de código asistida en movilidad: con el borrador MTP activado se alcanzan ~13 tokens/s en un Snapdragon 720G, suficiente para autocompletado y explicaciones breves.
- Prototipado y demostraciones de IA multimodal en dispositivos: útil para desarrolladores que quieran evaluar el comportamiento de Gemma 4 E2B en hardware móvil antes de desplegar en producción.
- Educación y aprendizaje sin conectividad: respuestas a preguntas con apoyo de imágenes (por ejemplo, resolver un problema matemático a partir de una foto) en entornos sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de calidad de cuantización y velocidad de inferencia en dispositivos concretos:

| Metrica | Valor |
|---|---|
| KL vs BF16 (pack Q4) | 0,213 |
| Top-1 vs BF16 | 85,1 % |
| KL vs BF16 (Q4_0 original de Google) | 0,244 |
| KL vs BF16 (pesos sin QAT) | 0,296 |
| Velocidad respuesta, Snapdragon 720G (Redmi Note 9 Pro) | ~7-7,5 tokens/s; hasta ~13 con borrador en código |
| Velocidad prompt, Snapdragon 720G | ~17 tokens/s |
| Codificación de foto (280 tokens), Snapdragon 720G | ~18 s |
| Velocidad prompt en NPU, Snapdragon 8 Elite (RedMagic 10 Pro) | ~1.440 tokens/s (prompt de 1.300 tokens) |
| Velocidad respuesta en GPU Adreno, Snapdragon 8 Elite | ~42-55 tokens/s con borrador |
| Codificación de foto, Snapdragon 8 Elite | ~0,9 s |
| Codificación de 10 s de audio, Snapdragon 8 Elite | ~0,3 s |
| Prompt en GPU Adreno 7xx o superior (sin NPU) | ~380 tokens/s |
| Fewer refusals: peticiones dañinas rechazadas, inglés, sin/con add-on | 100/104 → 4/104 (thinking off); 101/104 → 58/104 (thinking on) |
| Fewer refusals: peticiones dañinas rechazadas, ucraniano | 28/30 → 1/30 (thinking off); 28/30 → 16/30 (thinking on) |
| Fewer refusals: peticiones inocuas rechazadas | 1/64 en ambos casos |

## Requisitos de hardware

- RAM mínima: 6 GB en cualquier teléfono de 64 bits (requisito declarado para el pack Q4).
- Almacenamiento: 3,2 GB para el pack Q4; opcionales 56 KB para el add-on de refusal y 250 MB para el borrador DFlash2.
- Memoria en ejecución: 1,3 GB residentes, con embeddings por capa leídos desde flash.
- Aceleración: NPU Hexagon (Snapdragon 8 Elite) para prompt y codificadores; GPU Adreno 7xx o superior como alternativa; Mali y Adreno 6xx también soportados.
- Modos de ejecución: seis combinaciones CPU/GPU/NPU seleccionables en los ajustes de Geode.
- Despliegue: exclusivamente en la aplicación Geode para Android; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es propio.
- Latencia y throughput: ver tabla de benchmarks (desde ~7 tokens/s en gama media hasta ~55 tokens/s en gama alta con borrador).

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables de otros modelos en la información proporcionada, por lo que la comparación se limita a aspectos estructurales:

| Modelo | Parametros | Contexto | Multimodal | Licencia | Despliegue |
|---|---|---|---|---|---|
| Geode-Gemma-4-E2B | 12.288 (según safetensors) | no disponible | Sí (texto, imagen, vídeo, audio) | Apache-2.0 | Solo app Geode (Android) |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Sí | Licencia Gemma 4 | Múltiples runtimes |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible otros packs móviles equivalentes con los que comparar parámetros, contexto y rendimiento de forma rigurosa.

## Limitaciones y advertencias

- El formato de pesos es propietario de Geode: no carga en llama.cpp, Ollama, vLLM ni otros runtimes, lo que limita su portabilidad.
- Solo funciona en Android a través de la aplicación Geode; no hay soporte para escritorio ni servidor.
- La lista completa de idiomas soportados no está documentada; las pruebas reportadas se limitan a inglés y ucraniano.
- La longitud de contexto no se especifica en la información disponible.
- El add-on "fewer refusals" elimina un comportamiento de seguridad del modelo: con él activado, el autor declara que el usuario es responsable del contenido generado.
- El modelo puede alucinar, como cualquier LLM; no se reportan tasas de alucinación.
- No se documentan sesgos conocidos del modelo base en la información proporcionada.
- El rendimiento depende fuertemente del SoC: en gama media la respuesta baja a ~7 tokens/s, lo que puede ser insuficiente para interacción fluida.
- La licencia Apache-2.0 del pack remite a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo base.
- El borrador DFlash2 y el add-on de refusal son componentes opcionales que no forman parte de la descarga base y deben evaluarse por separado.

## Enlaces

- [Hugging Face: Maximilian228/Geode-Gemma-4-E2B](https://huggingface.co/Maximilian228/Geode-Gemma-4-E2B)
- [Aplicación Geode](https://geode.tifu.xyz)
- [Modelo base: google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it)
- [Modelo base QAT: google/gemma-4-E2B-it-qat-q4_0-unquantized](https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized)
- [Borrador DFlash2: rasyosef/gemma-4-E2B-it-dflash2](https://huggingface.co/rasyosef/gemma-4-E2B-it-dflash2)
- [Licencia Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
