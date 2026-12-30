# litert-community/MiniCPM-o-5_5

## Resumen

MiniCPM-o 5.5 en formato LiteRT-LM es una conversión cuantizada del modelo multimodal de OpenBMB, orientada a ejecutar inferencia sobre la GPU de equipos Mac con chip Apple M. El modelo original combina comprensión de imágenes, audio y texto con una arquitectura Mixture of Experts (MoE) de 35.000 millones de parámetros totales, y esta versión mantiene las capacidades de visión y escucha (entrada de imágenes y grabaciones) pero elimina la parte de síntesis de voz y conversación en vivo.

La conversión la realiza la comunidad litert-community (tercero independiente, no avalada por OpenBMB) y se distribuye en un único archivo `.litertlm` de 19,5 GB con los pesos del componente lingüístico en 4 bits (tokenizador en 8 bits) y los módulos de visión y audio en 16 bits. Se ejecuta con LiteRT-LM 0.21.0 mediante un solo comando y sin compilación local.

Su relevancia radica en que permite probar un modelo multimodal MoE de 35B en hardware de consumo Apple sin infraestructura de servidor, con una ventana efectiva de 8.128 tokens compartida entre preguntas, respuestas y adjuntos. Es una opción interesante para prototipado local de asistentes visuales y de voz, aunque limitada a macOS con chip M y sujeta a las restricciones de memoria (unos 25 GB en ejecución).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal; conversión LiteRT-LM del modelo MiniCPM-o 5.5 |
| Parametros totales | 35.000 millones (según model card del conversor) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.128 tokens compartidos entre prompt, adjuntos y respuesta |
| Tipos de cuantizacion | Componente lingüístico en 4 bits (redondeo con textos), tokenizador en 8 bits, módulos de visión y audio en 16 bits |
| Idiomas soportados | no disponible (se verificaron respuestas en inglés, japonés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); cuantización int4 |

## Arquitectura y entrenamiento

El modelo base, MiniCPM-o 5.5 de OpenBMB en la revisión `34ee18cb`, es un modelo multimodal con arquitectura Mixture of Experts (etiquetado como `moe` en el repositorio) de 35.000 millones de parámetros que acepta texto, imagen y audio como entrada y produce texto como salida. El original incluye además síntesis de voz y conversación en tiempo real (escucha y observa mientras habla), capacidades que esta conversión no conserva.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La conversión de litert-community aplica cuantización de 4 bits al componente lingüístico (con ajuste basado en textos que identifican qué valores son críticos), mantiene el tokenizador en 8 bits y deja los módulos de percepción visual y auditiva en 16 bits para preservar precisión. El chat template es el original con modificaciones menores para LiteRT-LM.

## Capacidades

- Comprensión de imágenes: descripción de escenas, lectura de texto en fotografías (TextVQA), interpretación de gráficos (ChartQA) y verificación de presencia de objetos (POPE).
- Comprensión de audio: transcripción de grabaciones (WAV, MP3, FLAC) y respuesta a preguntas habladas, incluidas preguntas con opciones múltiples (OpenBookQA en VoiceBench).
- Entrada multimodal combinada: una misma consulta puede incluir varias imágenes (hasta ocho verificadas) o una imagen y una grabación.
- Generación de texto con razonamiento y soporte de tool calling (se verificó manualmente una llamada a herramienta).
- Capacidades multilingües parciales: se confirman respuestas en inglés, japonés y chino; el listado oficial de idiomas no está disponible.
- Modo de conversación interactiva en terminal cuando se omite `--prompt`, adjuntando los archivos al primer mensaje.
- No incluye síntesis de voz, conversación en vivo ni entrada de vídeo.

## Casos de uso

- Asistente local de accesibilidad para usuarios de Mac: describir fotografías y responder preguntas sobre ellas usando la GPU del equipo, sin enviar datos a la nube, gracias a que el modelo carga en unos 25 GB de memoria.
- Transcripción y análisis de notas de voz: convertir grabaciones de reuniones (MP3, FLAC o WAV) a texto y resumir su contenido, con un coste de 10 tokens de contexto por segundo de audio.
- Procesamiento de documentos escaneados y gráficos: extracción de texto en imágenes (79,1 % en TextVQA) y lectura de gráficos (81,3 % en ChartQA) en flujos de extracción local.
- Prototipado de asistentes visuales para Retina: ejecutar experimentos con un único comando `uvx --from litert-lm==0.21.0` sin compilar ni configurar servidores de inferencia.
- Integración de tool calling en scripts de escritorio: el soporte verificado de llamadas a herramientas permite conectar el modelo a acciones locales dentro de un chat de terminal.
- Evaluación comparativa de cuantizaciones: el archivo sirve como referencia para medir el impacto de int4 LiteRT-LM frente a Q4_K_M en llama.cpp (velocidades similares: 128 frente a 117,9 tokens/s de escritura en M4 Max).
- Atención en idiomas asiáticos: respuestas verificadas en japonés y chino para pruebas de viabilidad multilingüe local.

## Benchmarks y rendimiento

Resultados publicados en la model card (400 preguntas, decodificación greedy, comparación del archivo LiteRT-LM con el modelo original de OpenBMB; 80 preguntas por tarea):

| Tarea (80 preguntas cada una) | Original | Este archivo |
|---|---:|---:|
| Texto en fotografías (TextVQA) | 81,6 % | 79,1 % |
| Gráficos (ChartQA) | 80,0 % | 81,3 % |
| ¿Está en la imagen? (POPE) | 82,5 % | 83,8 % |
| Preguntas habladas con cuatro opciones (OpenBookQA en VoiceBench) | 88,8 % | 90,0 % |
| Palabras erróneas en transcripciones (LibriSpeech, menor es mejor) | 1,25 % | 1,19 % |

Rendimiento de generación en M4 Max (turns con archivo Q4_K_M de OpenBMB en llama.cpp b13368 como referencia):

| Métrica | Este archivo | Q4_K_M en llama.cpp |
|---|---:|---:|
| Escritura de 256 tokens | 128,0 tokens/s | 117,9 tokens/s |
| Lectura de 1.024 tokens | 1.641 tokens/s | 1.649 tokens/s |
| Lectura de 2.560 + escritura de 256 | 3,6 s | 3,8 s |

El primer token tras cargar el modelo con una imagen de unos 350 tokens se generó en 0,8 s. Otros resultados del modelo original no se repitieron con este archivo.

## Requisitos de hardware

- Memoria: aproximadamente 25 GB de RAM unificada ocupados por el modelo en ejecución; solo verificado en un Mac M4 Max con 128 GB y macOS 27.
- Disco: 37 GB en total (19,5 GB del archivo más 17,9 GB de caché generada en el primer arranque en `~/.litert-lm/cache/huggingface/litert-community/MiniCPM-o_5_5/`).
- Plataforma: exclusivamente Mac con chip Apple M para ejecución en GPU; no verificado en Mac con menos memoria, en CPU, en Windows ni en teléfonos.
- Arranque: 30 s desde el comando hasta el final de la primera respuesta con el archivo ya en disco; 7 s en repeticiones inmediatas.
- Despliegue: LiteRT-LM 0.21.0 (vía `uvx` o `pip install litert-lm==0.21.0` con Python 3.11 o superior). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- La descarga se reinicia desde cero si se interrumpe; tras Ctrl+C los datos parciales quedan en `~/.litert-lm/downloading/`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento verificado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiteRT-LM MiniCPM-o 5.5 (este) | 35B totales (MoE) | 8.128 tokens | TextVQA 79,1 %; ChartQA 81,3 %; POPE 83,8 %; WER 1,19 % | Apache 2.0 | Formato `.litertlm`, LiteRT-LM 0.21.0 en Mac |
| MiniCPM-o 5.5 original (OpenBMB) | 35B | no disponible | TextVQA 81,6 %; ChartQA 80,0 %; POPE 82,5 %; WER 1,25 % | Apache 2.0 | Pesos originales, incluye voz y conversación en vivo |
| MiniCPM-o 5.5 GGUF Q4_K_M (OpenBMB) | 35B | no disponible | 117,9 tokens/s escritura en M4 Max (llama.cpp) | Apache 2.0 | GGUF para llama.cpp |

## Limitaciones y advertencias

- Es una conversión de terceros (litert-community), no avalada por OpenBMB; no se repitieron con este archivo los resultados de tests del original distintos de los aquí listados.
- No conserva la síntesis de voz ni la conversación en vivo del modelo original.
- No acepta vídeo; solo imágenes y grabaciones.
- Las imágenes se reescalan siempre a 896 x 896 píxeles, lo que degrada la lectura de texto pequeño en imágenes muy anchas o altas (p. ej., horarios de 3.000 x 375 píxeles).
- Formatos no soportados: `.heic` (fotos de iPhone), `.m4a` (Notas de voz) y `.ogg` provocan error; requieren conversión previa con `sips` o `afconvert`.
- Ventana de 8.128 tokens compartida: cada imagen consume unos 331 tokens y cada segundo de audio 10 tokens; al agotarse el contexto el siguiente mensaje devuelve error y obliga a iniciar una conversación nueva.
- Solo verificado en Mac M4 Max con 128 GB y macOS 27; comportamiento desconocido en equipos con menos memoria, en CPU, en Windows, en móviles o con otra versión de LiteRT-LM, así como con competencia de otro programa sobre la GPU.
- No se dispone de información sobre sesgos ni sobre idiomas soportados oficialmente; las pruebas multilingües se limitan a japonés y chino.
- Riesgo de alucinación no cuantificado en la información disponible; la lectura de texto en imágenes tiene una precisión del 79,1 % en TextVQA.
- Uso comercial permitido por la licencia Apache 2.0, con la obligación de conservar avisos de licencia y atribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/MiniCPM-o_5_5
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Revisión del modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5/tree/34ee18cb3b8aa669e401bb21311d606e22bf51d1
- Versión GGUF Q4_K_M: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- LiteRT-LM (GitHub): https://github.com/google-ai-edge/LiteRT-LM
- uv (GitHub): https://github.com/astral-sh/uv
- TextVQA: https://textvqa.org
- ChartQA: https://github.com/vis-nlp/ChartQA
- POPE: https://github.com/AoiDragon/POPE
- OpenBookQA en VoiceBench: https://huggingface.co/datasets/hlt-lab/voicebench
- LibriSpeech: https://www.openslr.org/12
