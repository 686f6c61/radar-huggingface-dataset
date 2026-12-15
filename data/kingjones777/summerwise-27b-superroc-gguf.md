# kingjones777/Summerwise-27B-SuperRoc-GGUF

## Resumen

Summerwise-27B-SuperRoc-GGUF es una cuantización en formato GGUF del modelo multimodal Pleochroic-Ltd/Summerwise-27B, publicada por el usuario kingjones777. Se trata de un build específicamente optimizado para Super Roc, un motor de inferencia local orientado al APU Strix Halo de AMD (Ryzen AI Max+ 395, arquitectura gfx1151), que emplea formatos ROCm-FP4 y decodificación especulativa mediante MTP (multi-token prediction).

El modelo resuelve el problema de ejecutar un modelo de unos 27.000 millones de parámetros con capacidades de visión (pipeline image-text-to-text) en hardware de consumo con memoria unificada, sin necesidad de GPU dedicada de gran VRAM. La cuantización Q4_0 en formato ROCm-FP4 reduce el peso principal a aproximadamente 15,3 GB, lo que permite cargarlo en configuraciones de 128 GB de memoria unificada con contexto de hasta 131.072 tokens.

Su relevancia radica en que demuestra que es viable obtener velocidades de generación utilizables (26-51 tok/s según el tamaño del prompt) en un APU, con soporte de tool calling, modo thinking conmutable y visión, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base transformer multimodal; el nombre indica 27B) |
| Parametros totales | 27B (según el nombre del modelo; no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (cargado y medido en Super Roc) |
| Tipos de cuantizacion | Q4_0 en formato ROCm-FP4 (imatrix); proyector multimodal en BF16 |
| Idiomas soportados | No disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (peso principal) + mmproj GGUF BF16 para visión |

Archivos del repositorio:

| Archivo | Bytes | SHA256 |
|---|---|---|
| Summerwise-27B-MTP-Q4_0-ROCmFP4-FAST-imatrix.gguf | 15.309.796.896 | 18b9f81c20c790441fd41fe4180191c5b5e4b069356068585b3a579b193a16dd |
| mmproj-Summerwise-27B-BF16.gguf | 931.145.760 | e22e85064b019f9cddbcaa8316ca672d3d76e688120ae31c33cc27102f8c62a |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Pleochroic-Ltd/Summerwise-27B en la documentación proporcionada. El pipeline declarado es image-text-to-text, lo que confirma que el modelo acepta entradas de imagen y texto y genera texto, mediante un proyector multimodal separado (mmproj en BF16).

La innovación técnica destacable de esta publicación no está en el entrenamiento, sino en la cuantización y el motor de ejecución: el build emplea formatos ROCm-FP4 desarrollados por el equipo ROCmFPX sobre llama.cpp/ggml, e incluye un drafter MTP (multi-token prediction) para decodificación especulativa. La cuantización se generó con imatrix y mantiene una perplejidad de 5,29 frente a 5,25 del Q4_K_M estándar del mismo modelo sobre un documento técnico en inglés de 11.000 tokens con contexto de 4096, es decir, una degradación mínima.

## Capacidades

- Generación de texto y razonamiento con modo thinking conmutable por petición (chat_template_kwargs.enable_thinking); en el comando de ejemplo se desactiva con --think off.
- Comprensión de imágenes: pipeline image-text-to-text con proyector multimodal BF16; la medición del autor indica "vision: pass".
- Tool calling / function calling: medido 7/8 en modo required y 7/8 en modo auto.
- Generación de código: velocidad medida de 32,7 tok/s (media de dos prompts de código).
- Contexto largo: 131.072 tokens cargados, con caché de prompt (turno 2: 6.961 de 6.986 tokens en caché).
- Decodificación especulativa con drafter MTP (--speculative mtp -d 2 --min-draft-tokens 1).
- Prompt lookup para acelerar la reutilización de contexto.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local de programación en un APU Strix Halo: con 32,7 tok/s en generación de código y 131.072 tokens de contexto, el modelo puede mantener sesiones de refactorización sobre repositorios medianos sin salir del equipo, usando el modo thinking para tareas de diseño y desactivándolo para autocompletado rápido.
- Atención al cliente con imágenes: al aceptar entradas image-text-to-text, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas de pantallas o documentos, con caché de prompt que reutiliza casi todo el contexto entre turnos (6.961 de 6.986 tokens).
- Agentes con tool calling: la tasa medida de 7/8 en llamadas a herramientas lo hace adecuado para flujos agénticos de varios pasos (consulta de APIs, ejecución de búsquedas, encadenamiento de funciones) en entornos locales con requisitos de privacidad.
- Análisis de documentación técnica extensa: con 131.072 tokens de contexto y perplejidad de 5,29 en documentos técnicos, sirve para resumir, extraer y responder preguntas sobre manuales, papers o expedientes largos en una sola pasada.
- Despliegue en estaciones de trabajo con memoria unificada: integrable mediante Lemonade (lemonade pull / lemonade chat) o el servidor Super Roc con API compatible con OpenAI en localhost, útil en equipos sin GPU dedicada.
- Prototipado multimodal offline: para desarrolladores que necesitan probar pipelines de visión-lenguaje (descripción de imágenes, OCR asistido, moderación de contenido visual) sin depender de servicios en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio documenta perplejidad frente a Q4_K_M y velocidades medidas, lo que lo convierte en referencia práctica para medir el impacto de ROCm-FP4 en hardware AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de inferencia y una medida de perplejidad:

| Metrica | Valor |
|---|---|
| Perplejidad (documento técnico inglés de 11K tokens, contexto 4096) | 5,29 |
| Perplejidad de referencia (Q4_K_M estándar del mismo modelo) | 5,25 |
| Tiempo de carga | 14 s |
| Prompt tok/s (p1k) | 587,6 |
| Prompt tok/s (p8k) | 611,9 |
| Generación tok/s (p1k) | 26,12 |
| Generación tok/s (p8k) | 50,98 |
| Generación de código tok/s | 32,7 |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt turno 2 (cached / prompt tokens) | 6.961 / 6.986 |
| Contexto cargado | 131.072 tokens |
| Visión | pass |
| Drafter | mtp |

Condiciones de medida: Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.1, una petición a la vez, medido el 2026-11-23.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el peso principal Q4_0 ROCm-FP4 ocupa aproximadamente 15,3 GB y el proyector multimodal BF16 unos 0,93 GB; el total en disco es de 16,2 GB. En memoria unificada hay que añadir la caché KV para 131.072 tokens, cuyo tamaño exacto no se detalla.
- Hardware objetivo: APU Strix Halo (Ryzen AI Max+ 395, gfx1151) con 128 GB de memoria unificada, configuración en la que se midieron las cifras anteriores.
- GPU dedicadas: no se documentan pruebas en A100, H100 ni RTX 4090; los formatos ROCm-FP4 están orientados a AMD y al motor Super Roc.
- Opciones de despliegue: Super Roc (servidor local compatible con API en localhost:8080), Lemonade (llamacpp.rocm_bin configurado a /opt/superroc/lemonade) y, por ser GGUF, cualquier runtime basado en llama.cpp/ggml que soporte los formatos ROCm-FP4; el drafter MTP y las banderas de decodificación especulativa son específicas de Super Roc.
- Latencia y throughput estimados: según las medidas del autor, 587,6-611,9 tok/s de procesamiento de prompt y 26,12-50,98 tok/s de generación (según el tamaño del prompt), con 32,7 tok/s en código.
- Cabe en GPU de consumo: no hay datos publicados para GPUs de consumo individuales; el diseño apunta a APUs con memoria unificada grande, no a GPUs discretas de 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Summerwise-27B-SuperRoc-GGUF | 27B (según nombre) | 131.072 tokens | GGUF ROCm-FP4 | Apache 2.0 | Optimizado para Strix Halo y Super Roc; multimodal |
| Pleochroic-Ltd/Summerwise-27B | 27B (según nombre) | No disponible | Pesos originales del modelo base | No disponible | Modelo base del que deriva esta cuantización |
| Q4_K_M estándar de Summerwise-27B | 27B (según nombre) | No disponible | GGUF Q4_K_M | No disponible | Referencia de perplejidad 5,25 frente a 5,29 de este build |

No se conocen en la información proporcionada otros modelos comparables de la misma categoría (multimodales de ~27B cuantizados para APU). Indíquese como no disponible cualquier comparación adicional.

## Limitaciones y advertencias

- El recuento de parámetros (27B) procede del nombre del modelo y no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- Las métricas de rendimiento se midieron en un único hardware (Ryzen AI Max+ 395, 128 GB) con una sola petición simultánea; no hay datos de concurrencia ni de otros equipos.
- Los formatos ROCm-FP4 y el drafter MTP requieren Super Roc; en otros runtimes GGUF las velocidades y la decodificación especulativa pueden no estar disponibles.
- La perplejidad se midió sobre un único documento técnico en inglés de 11K tokens con contexto de 4096; no hay evaluación multilingüe ni de otros dominios.
- Idiomas soportados no disponibles: no se puede garantizar calidad fuera del inglés.
- Riesgo de alucinación: no hay benchmarks de fiabilidad ni de tasas de error; como todo modelo generativo, requiere verificación en producción.
- Tool calling con tasa de éxito 7/8: una de cada ocho llamadas falló en las pruebas del autor, por lo que conviene implementar reintentos y validación de argumentos.
- Licencia Apache 2.0 en esta cuantización, pero la licencia y condiciones del modelo base Pleochroic-Ltd/Summerwise-27B no se detallan en la información disponible; conviene verificarlas antes de uso comercial.
- El modo thinking está desactivado por defecto en el comando de ejemplo; debe activarse por petición y puede aumentar la latencia y el consumo de tokens.
- El repositorio tiene 0 likes y 912 descargas en el momento de la consulta: es una publicación reciente con poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Summerwise-27B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Pleochroic-Ltd/Summerwise-27B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Formatos ROCm-FP4 (ROCmFPX): https://github.com/charlie12345/ROCmFPX
