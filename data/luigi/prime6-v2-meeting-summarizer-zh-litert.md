# Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT

## Resumen

Prime6 v2 es un modelo de resumen de reuniones ajustado (fine-tune) a partir de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, distribuido en formato LiteRT/TFLite para ejecución local en dispositivos móviles (on-device). Su función es convertir transcripciones de reuniones con marcas de tiempo en resúmenes estructurados en chino tradicional (Taiwán), organizados por temas y con anclas temporales `[mm:ss]` por frase. Es la pieza que impulsa la aplicación Prime Minutes desde la versión 0.59.0.

El modelo procesa hasta 32.768 tokens en una sola pasada, con una ventana de atención deslizante (SWA) de 512 tokens, y requiere aproximadamente 3,7 GB de descarga y un pico de 2,11 GiB de RAM en un Galaxy Note 10+ con contexto de 32k. También admite generación de títulos de reunión y preguntas y respuestas sobre la transcripción ("Ask"). Está publicado por el usuario Luigi bajo licencia OpenMDW-1.1, con 61 descargas y 1 like en el momento de la consulta.

Su relevancia radica en que demuestra un caso de uso de inferencia completamente local para tareas de resumen estructurado en un idioma distinto del inglés, sin depender de la nube, con requisitos de memoria compatibles con teléfonos de gama alta (Android con 7 GiB o más de memoria total; iPhone con 6 GB o más).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención deslizante (SWA de 512 tokens); derivado de NVIDIA Nemotron 3.5 Bolt E4B; formato LiteRT/TFLite |
| Parametros totales | no disponible (el nombre del modelo base indica configuracion "E4B") |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (ventana SWA de 512); salida maxima de 3.000 tokens por segmento, con 256 tokens de margen |
| Tipos de cuantizacion | no disponible en detalle; el artefacto LiteRT ocupa ~3,7 GB |
| Idiomas soportados | chino (zh, variante tradicional de Taiwan) y ingles (en); salida del resumen en chino tradicional |
| Licencia | OpenMDW-1.1 (pesos); Apache-2.0 para el componente upstream Google Gemma 4 E4B; el motor de inferencia usa GPL-3.0 |
| Formato de pesos | LiteRT (`.litertlm`/TFLite), safetensors y otros archivos auxiliares en el repositorio (7,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, una arquitectura transformer de NVIDIA que el autor ha ajustado para la tarea de resumen de actas de reunión. La inferencia utiliza atención deslizante con una ventana de 512 tokens dentro de un contexto total de 32.768, lo que reduce el coste computacional y de memoria en dispositivos móviles. Incluye una operación personalizada denominada `voxsum.split_attn`, que obliga a usar el motor específico Prime6 mfa engine en lugar de un runtime LiteRT genérico.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor sí documenta la plantilla de conversación (estilo Gemma 4 / Nemotron, con `enable_thinking=false` y `add_generation_prompt=true`), los identificadores especiales (BOS ID 2; tokens de parada 1 y 106), y que las transcripciones se formatean como `[M:SS] S1: contenido` (o `[H:MM:SS]` para reuniones de más de una hora).

## Capacidades

- Resumen estructurado de reuniones en chino tradicional, dividido en 3 a 6 temas, con anclas temporales `[mm:ss]` por frase.
- Generación de títulos de reunión.
- Preguntas y respuestas sobre la transcripción (modo "Ask").
- Procesamiento de transcripciones de hasta 32.768 tokens en una sola pasada.
- Ejecución completamente local en dispositivos móviles (on-device), sin conexión a la nube.
- Soporte de plantillas de conversación estilo Gemma 4 / Nemotron.
- Capacidad de razonamiento en modo "thinking" desactivada (`enable_thinking=false`) por defecto.
- No se documentan capacidades de visión, audio ni tool calling.

## Casos de uso

- Actas de reuniones de trabajo en movilidad: el modelo procesa transcripciones con marcas de tiempo de hasta 32k tokens y produce un resumen temático con referencias `[mm:ss]` que permiten verificar cada afirmación contra el audio original, lo que resulta adecuado para equipos que graban reuniones en chino tradicional y no quieren subir contenido a la nube.
- Generación automática de minutos de reunión en aplicaciones de notas: integrado en apps Android o iOS mediante el motor Prime6 mfa engine, el modelo crea títulos y resúmenes estructurados de sesiones de trabajo o legislativas sin coste de API.
- Búsqueda y consulta sobre transcripciones (modo Ask): gracias a la ventana de 32k tokens, el usuario puede formular preguntas sobre una reunión completa y obtener respuestas ancladas a la transcripción, útil en entornos de compliance o auditoría.
- Transcripción de sesiones parlamentarias o legislativas en chino tradicional: el autor evaluó el modelo en 13 sesiones del Yuan Legislativo, lo que demuestra su uso en contextos institucionales con transcripciones largas y formales.
- Resumen de programas financieros o tertulias: el modelo se probó en 10 programas de finanzas; su uso se orienta a generar resúmenes de contenido informativo con referencias temporales.
- Integración en pipelines de terceros con LiteRT: desarrolladores que ya usan el runtime LiteRT pueden incorporar el modelo como componente de resumen en aplicaciones existentes, siempre que añadan el motor Prime6 mfa engine para gestionar la operación personalizada `voxsum.split_attn`.
- Prototipado de asistentes de reunión privados: dado que el modelo corre en el dispositivo y no exporta datos, es adecuado para demostraciones de IA local en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

El autor publica resultados de una evaluación sobre 43 casos de prueba (20 reuniones de trabajo, 13 sesiones legislativas y 10 programas financieros), con un juez de IA ("Gemini Hydrogen") y 577 preguntas de opción múltiple.

| Metrica | Resultado |
|---|---|
| Contradicciones con la transcripcion | 8,12% (2,05 por cada 1000 palabras) |
| Afirmaciones sin respaldo | 0,32% |
| Puntuacion de cobertura de puntos clave (d3, max. 1) | 0,662 |
| Cierre normal de la generacion | 42 de 43 casos |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Pico de RAM de 2,11 GiB con contexto de 32k, medido en un Galaxy Note 10+ (según el autor).
- Android con 7 GiB o más de memoria total (gama de 8 GB); iPhone con 6 GB o más.
- Dispositivos con 4 GB de memoria no son adecuados: en un iPhone 13 la velocidad cae a ~0,3 tokens/s.
- Descarga de ~3,7 GB (excluyendo el archivo `.litertlm` según las instrucciones del autor).
- Opciones de despliegue: LiteRT/TFLite con el motor Prime6 mfa engine; la aplicación Prime Minutes (Android y beta de iPhone vía TestFlight) lo descarga automáticamente.
- No se documentan despliegues compatibles con vLLM, llama.cpp, Ollama ni TGI, ya que el artefacto es LiteRT y contiene una operación personalizada.
- Latencia y throughput: no se publican más datos allá del caso de ~0,3 tok/s en iPhone 13.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Prime6 v2 | no disponible (base "E4B") | 32.768 | LiteRT/TFLite | OpenMDW-1.1 | On-device, chino tradicional; requiere motor específico |
| NVIDIA Nemotron 3.5 Bolt E4B (base) | no disponible | no disponible | BF16/Safetensors | no disponible | Modelo generalista del que parte este ajuste |
| Google Gemma 4 E4B (upstream) | no disponible | no disponible | no disponible | Apache-2.0 | Componente upstream citado en el NOTICE |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas de rendimiento con modelos alternativos de resumen en chino.

## Limitaciones y advertencias

- Riesgo de alucinación medido: 8,12% de afirmaciones contradictorias con la transcripción (2,05 por cada 1.000 palabras); el autor recomienda verificar cifras, decisiones y nombres contra las anclas temporales.
- Cobertura incompleta: la puntuación de cobertura de puntos clave es de 0,662 sobre 1, por lo que el resumen no recoge necesariamente todos los detalles.
- Salida restringida al chino tradicional (Taiwán); no se documenta calidad en otros idiomas ni en chino simplificado.
- Requiere hardware específico: dispositivos con 4 GB de RAM no son aptos; el rendimiento en iPhone 13 es de ~0,3 tokens/s.
- Dependencia de un motor propietario/custom: la operación `voxsum.split_attn` impide usar runtimes LiteRT estándar sin el motor Prime6 mfa engine.
- Restricciones de licencia: los pesos están bajo OpenMDW-1.1, no bajo una licencia permisiva estándar; el motor de inferencia se distribuye bajo GPL-3.0, lo que puede afectar a la distribución de productos derivados.
- El límite de 3.000 tokens de salida por segmento obliga a trocear reuniones muy largas.
- No hay soporte documentado de tool calling, visión ni audio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Motor de inferencia Prime6 mfa engine: https://huggingface.co/Luigi/Prime6-mfa-engine
- Aplicación Prime Minutes (repositorio): https://github.com/vieenrose/PrimeMinutes
- Releases de Prime Minutes para Android: https://github.com/vieenrose/PrimeMinutes/releases/latest
- Beta de Prime Minutes para iPhone (TestFlight): https://testflight.apple.com/join/saH9YxEA
- Documentación de integración: https://github.com/vieenrose/meeting-summarizer/blob/main/docs/voxsumdroid-integration.md
- Informes de evaluación: https://github.com/vieenrose/meeting-summarizer/tree/main/reports/rc2
- Plantilla de conversación: https://huggingface.co/Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT/blob/main/chat_template.jinja
- Formato de entrada: https://huggingface.co/Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT/blob/main/INPUT_FORMAT.md
- Detalles técnicos: https://huggingface.co/Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT/blob/main/DETAILS.md
- Licencia: https://huggingface.co/Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT/blob/main/LICENSE
- Licencia Apache-2.0 upstream: https://huggingface.co/Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT/blob/main/LICENSE-APACHE-2.0
- NOTICE: https://huggingface.co/Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT/blob/main/NOTICE
- Perfil de muestreo del desarrollador: https://huggingface.co/Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT/blob/main/sampler_profile.json
- Prompt de resumen: https://huggingface.co/Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT/blob/main/prompts/summary_prompt.txt
