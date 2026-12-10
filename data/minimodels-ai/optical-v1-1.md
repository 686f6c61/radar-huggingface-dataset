# minimodels-ai/optical-v1.1

## Resumen

Minimodels Optical v1.1 es un modelo multimodal de decisión calibrado desarrollado por minimodels-ai, publicado bajo licencia Apache 2.0. Se presenta como un sistema autocontenido que combina un codificador de visión en BF16 con un modelo de lenguaje en precisión FP8 (E4M3) y un runtime de decodificación especulativa con CUDA Graphs. Su propósito no es la generación de texto libre, sino la evaluación estructurada de opciones (`choice`, `noul`, `score`) sobre entradas de texto e imagen, con calibración explícita de las puntuaciones.

El modelo emplea una arquitectura derivada de la familia Gemma 4 (tag `gemma4` en Hugging Face) con 31.273.088.876 parámetros totales según los pesos en safetensors, y un repositorio de 73,3 GB que incluye los shards fusionados, el tokenizador, los pesos del borrador especulativo (`speculator/`) y las configuraciones de calibración. Está diseñado para desplegarse como contenedor Docker completamente offline (`--network none`), exponiendo endpoints HTTP propios (`/v1/systemone`, `/systemone`, `/health`) en lugar de la API estándar de chat completions.

Su relevancia actual radica en el enfoque: un modelo de decisión calibrado con presupuesto de tokens de visión adaptativo (560 tokens por defecto, 1.120 en documentos densos), control de latencia de bucle cerrado y límite duro de 7,8 segundos por petición. Es una pieza de infraestructura para sistemas que necesitan puntuar o elegir entre alternativas multimodales de forma determinista, no un asistente conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 (torre de visión BF16 + proyector + LM con proyecciones E4M3 FastFP8) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 (proyecciones del LM), BF16 (torre de visión y proyector); no se documentan GGUF ni otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards fusionados BF16 en el repositorio) |

## Arquitectura y entrenamiento

La arquitectura combina una torre de visión en BF16 de 16 bits y un proyector multimodal adaptados específicamente para razonamiento espacial, conteo, diagramas y documentos (adaptación solo de visión con `r=32`, fusionada en el sitio sin pérdida). El modelo de lenguaje usa proyecciones en Tensor-Core E4M3 FastFP8, RMSNorm fusionado y ejecución con CUDA Graphs y KV estático. Incorpora un borrador especulativo por bloques paralelos (`speculator/`) con verificación contra el modelo objetivo, lo que acelera la decodificación.

El entrenamiento se orienta a la calibración de decisiones: atención bidireccional prompt/opciones con sumidero `<bos>` (implementada con PyTorch SDPA), puntuación de dos órdenes con eliminación del sesgo de posición y calibración en escala ordinal tanto para `score` explícito como para escalas de valoración envueltas en opciones. Un controlador (`CotController`) regula el presupuesto de cómputo y la latencia mediana en bucle cerrado, con protección determinista contra repeticiones y un límite de reloj de pared de 7,8 s por petición. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Evaluación de opciones (`choice`) sobre entradas de texto e imagen.
- Puntuación calibrada (`score`) con escala ordinal y eliminación de sesgo posicional.
- Modo `noul` (sin opciones) para evaluación directa de entradas.
- Razonamiento visual sobre diagramas, tablas financieras, recibos, escaneos de archivo y figuras geométricas.
- Conteo y razonamiento espacial de grano fino gracias a la adaptación de la torre de visión.
- Procesamiento de imágenes en BMP, PNG, JPEG, WEBP, TIFF y GIF, con orientación EXIF, escala de grises de 16 bits y RGBA transparente compuesto sobre blanco.
- Presupuesto de tokens de visión adaptativo: 560 por defecto, 1.120 en consultas densas (≥ 0,75 MP o tiras verticales), reutilizando embeddings de visión en caché entre pasadas.
- Decodificación especulativa con borrador paralelo y verificación del objetivo.
- Despliegue offline autocontenido con endpoints HTTP propios (`/v1/systemone`, `/systemone`, `/health`).
- No se documentan tool calling, function calling, agentes multi-paso ni capacidades de audio en la información disponible.

## Casos de uso

- Moderación y ranking de respuestas: el endpoint `score` permite puntuar alternativas de texto con calibración ordinal, útil para seleccionar la mejor respuesta de un pipeline generativo sin depender de un LLM juez no calibrado.
- Extracción de decisiones sobre documentos: con 1.120 tokens de visión en tablas financieras, recibos y escaneos, el modelo puede elegir entre opciones (por ejemplo, aprobar o rechazar) a partir de la imagen del documento.
- Verificación de diagramas técnicos: la adaptación de visión para figuras geométricas y diagramas permite responder preguntas de opción múltiple sobre esquemas y planos.
- Evaluación de calidad en pipelines de datos: el modo `noul` y la puntuación calibrada sirven para filtrar pares imagen-texto o clasificar muestras según criterios predefinidos.
- Sistemas de decisión con SLA estricto: el límite duro de 7,8 s por petición y el control de latencia en bucle cerrado lo hacen apto para entornos donde la respuesta debe acotarse en tiempo.
- Despliegue en entornos aislados: el contenedor Docker funciona con `--network none`, adecuado para instalaciones sin conectividad (defensa, sanidad, banca) que requieren inferencia local.
- Automatización de conteo y control de calidad visual: el razonamiento de conteo sobre imágenes permite decidir entre opciones en tareas de inspección (por ejemplo, número de piezas en una bandeja).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 73,3 GB con shards BF16; para inferencia se requiere al menos una GPU con memoria suficiente para el modelo completo más el borrador especulativo y las cachés de visión. No se especifica la VRAM exacta en la información disponible.
- GPU recomendadas: no disponibles explícitamente; por el uso de Tensor-Core E4M3 FastFP8 y CUDA Graphs se asume hardware NVIDIA con soporte de FP8 (generación Hopper o posterior, como H100), aunque no se confirma.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU de consumo; el tamaño del repositorio (73,3 GB) y el uso de FP8 con CUDA Graphs sugieren que no cabe en GPU de consumo de 24 GB sin cuantización adicional no documentada.
- Opciones de despliegue: contenedor Docker propio con runtime offline; endpoints `/v1/systemone`, `/systemone` y `/health`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: arranque en frío de aproximadamente 35–90 s hasta que `/health` devuelve `{"ready": true}`; límite duro de 7,8 s por petición. Throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la información proporcionada. La siguiente tabla recoge únicamente lo que puede contrastarse con la información disponible.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Minimodels Optical v1.1 | 31,27 B | no disponible | Apache 2.0 | Decisión multimodal calibrada |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de decisión, no de generación libre: la API expone `choice`, `noul` y `score`, no chat completions estándar; no es adecuado como asistente conversacional.
- Idiomas soportados no documentados: no puede garantizarse un rendimiento multilingüe ni siquiera en castellano.
- Longitud de contexto no disponible: no se puede planificar su uso en documentos o conversaciones largas sin validación previa.
- Riesgo de alucinación en las puntuaciones: la calibración ordinal reduce el sesgo de posición, pero no elimina la posibilidad de puntuaciones erróneas en entradas fuera de distribución.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de equidad; deben realizarse auditorías propias antes de usarlo en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero `NOTICES.md` incluye atribuciones de terceros que deben revisarse y conservarse.
- Dependencia de hardware NVIDIA: el runtime se basa en CUDA Graphs y FP8 E4M3; no se documenta soporte para CPU, AMD ni Apple Silicon.
- Madurez: publicado con 0 descargas y 0 likes en el momento de la consulta; sin benchmarks públicos ni validación externa conocida.
- Límite de 7,8 s por petición: las consultas que excedan ese tiempo se cortan, lo que puede degradar la calidad en entradas especialmente densas.

## Enlaces

- Hugging Face: https://huggingface.co/minimodels-ai/optical-v1.1
- Licencia Apache 2.0: https://huggingface.co/minimodels-ai/optical-v1.1/blob/main/LICENSE
- Atribuciones de terceros: https://huggingface.co/minimodels-ai/optical-v1.1/blob/main/NOTICES.md
