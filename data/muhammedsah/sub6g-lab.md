# muhammedsah/sub6g-lab

## Resumen
SUB6G-Bilge-9B-Talimat-IQ3_M es una cuantización comunitaria no oficial del modelo turco DenizDius/Bilge-9B-Talimat, publicada por el usuario muhammedsah en el marco del proyecto sub6g-lab. El objetivo es claro: ofrecer una variante en formato GGUF cuantizada a IQ3_M que quepa y se ejecute íntegramente en GPU en equipos con 6 GB de VRAM, como portátiles con RTX 3050 Laptop, manteniendo un contexto de 8 K tokens.

El modelo base es un modelo instruct en turco de aproximadamente 9.031 millones de parámetros, basado en la familia Qwen3 y en el checkpoint base BILGEM-AI/Bilge-9B-base, con plantilla de chat Qwen3/ChatML. La relevancia actual de esta ficha radica en que documenta una tubería de cuantización de bajo consumo de VRAM reproducible, con checksums y mediciones propias del autor, pensada para desarrolladores que quieran desplegar modelos turcos locales sin infraestructura de servidor.

El repositorio ocupa 4,2 GB e incluye el archivo GGUF de 4,0 GB, un Modelfile para Ollama, checksums SHA256 y los textos de licencia y aviso legal. No cuenta con descargas ni likes en el momento de la consulta y no se identifican benchmarks formales publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (modelo base Bilge-9B-Talimat); detalles internos de capas, cabezas y atención no disponibles |
| Parametros totales | 9.031.693.312 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 8 K tokens en las mediciones del autor; longitud máxima nativa del modelo base no disponible |
| Tipos de cuantizacion | IQ3_M (única variante publicada en este repositorio); fuente pragmática Q8_0 en una sola pasada con imatrix |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (Apache-2.0 con términos adicionales), © 2026 TÜBİTAK BİLGEM |
| Formato de pesos | GGUF (llama.cpp), compatible con Ollama |
| Tamaño del repositorio | 4,2 GB (GGUF de 4,0 GB) |
| Modelo base | DenizDius/Bilge-9B-Talimat |
| Cuantizador | llama-quantize, llama.cpp 1.2.0-dev build 13368 (commit 7b923e60af) |
| Imatrix | Bilge-9B-Talimat.imatrix.gguf (upstream) |
| Plantilla de chat | Qwen3/ChatML con etiquetas im_start/im_end; token de parada im_end |

## Arquitectura y entrenamiento
La información disponible indica que el modelo base emplea una arquitectura de la familia Qwen3, pero no detalla el número de capas, la configuración de atención, los datos de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de alineamiento como RLHF o DPO. Tampoco se documenta el proceso de entrenamiento del checkpoint Bilge-9B-Talimat más allá de su carácter instruct y su idioma (turco).

La contribución técnica principal de esta publicación no es el entrenamiento, sino la cuantización: se parte de un GGUF de origen Q8_0 y se aplica una única pasada con pérdida controlada a IQ3_M usando una matriz de importancia (imatrix) procedente del modelo upstream. El autor documenta que esta pasada reproducible igualó, sin superar, a una cuantización IQ3_M legada con doble cuantización en pruebas de velocidad y corrección. Es un artefacto orientado a reproducibilidad: los ficheros SHA256SUMS permiten verificar la integridad del binario y el repositorio incluye un ledger de mediciones en docs/MEASUREMENTS.md.

## Capacidades
- Generación de texto conversacional en turco con formato instruct (ChatML).
- Razonamiento aritmético básico: el autor reporta 8/8 aciertos en pruebas de aritmética con instrucción estricta de "escribir solo el número".
- Pruebas de identidad y factualidad: responde con identidad Bilge-9B-Talimat y respuestas en turco.
- Ejecución íntegra en GPU (100 % offload) con cuantización IQ3_M.
- Compatibilidad con Ollama, llama.cpp y endpoints compatibles indicados en los tags del Hub.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento extendido; no disponibles en la información proporcionada.

## Casos de uso
- Oficina técnica o empresa turca con equipos de sobremesa modestos: desplegar un asistente de chat local en turco para redacción de correos, resúmenes y formularios sin salida a la nube, aprovechando que el GGUF de 4,0 GB cabe en 6 GB de VRAM.
- Educación y formación: uso en portátiles de estudiantes con RTX 3050 o similar para prácticas de LLM locales, gracias a la tubería reproducible y a los checksums que permiten auditar el artefacto.
- Desarrollo y pruebas de pipelines llama.cpp/Ollama: validar integraciones con el Modelfile incluido (plantilla ChatML, stop im_end) antes de escalar a modelos mayores o a la versión Q8_0.
- Auditoría y verificación de cuantizaciones: reproducir la pasada Q8_0 a IQ3_M con el imatrix upstream y comparar con los datos de docs/MEASUREMENTS.md.
- Atención al cliente en turco de bajo volumen: conversaciones multi-turno con contexto de 8 K tokens en entornos con recursos limitados y requisitos de datos locales.
- Generación de borradores técnicos o documentación interna en turco para entornos regulados donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor aporta únicamente mediciones propias en un portátil RTX 3050 Laptop (6 GB VRAM, 16 GB RAM) con Ollama y contexto de 8 K:

| Metric | Result |
|---|---|
| Offload | 100 % GPU |
| Velocidad de generación | ~35 tok/s |
| Aritmética estricta | 8/8 |
| Pruebas de identidad/factualidad | Correctas (identidad Bilge-9B-Talimat, respuestas en turco) |

## Requisitos de hardware
- VRAM estimada para inferencia: el autor indica que el modelo se ejecuta íntegramente en GPU con 6 GB de VRAM usando la cuantización IQ3_M; no se publican estimaciones para otras cuantizaciones.
- GPU recomendadas: los datos solo cubren la RTX 3050 Laptop de 6 GB; no hay mediciones publicadas para A100, H100, RTX 4090 u otras.
- Compatibilidad con GPU consumer: sí, en tarjetas de 6 GB o más según las mediciones del autor.
- Opciones de despliegue: Ollama (con el Modelfile incluido), llama.cpp (llama-cli/llama-server) y endpoints compatibles indicados en los tags.
- Latencia y throughput: ~35 tok/s con contexto de 8 K en el portátil de referencia; no se publican cifras de latencia.
- RAM: 16 GB de RAM en el equipo de referencia; no se indica un mínimo para CPU-only.

## Comparativa con modelos similares
No se dispone de modelos comparables documentados en la información proporcionada. Las únicas referencias son el modelo base DenizDius/Bilge-9B-Talimat (mismo número de parámetros, sin cuantizar) y una variante IQ3_M legada con doble cuantización citada en la model card, de la que no se ofrecen detalles técnicos fuera de que igualó la velocidad y corrección de esta versión.

## Limitaciones y advertencias
- No es una versión oficial de TÜBİTAK BİLGEM ni cuenta con aprobación o certificación; la model card lo declara explícitamente.
- Licencia bilge-community-1.0 (Apache-2.0 con términos adicionales): exige que los derivados inicien con un nombre distintivo propio (aquí SUB6G-), conservar el aviso "Built with Bilge", no sugerir respaldo institucional y usar los pesos de forma lícita; es obligatorio distribuir el texto de la licencia.
- Restricciones de uso: no generar contenido ilegal, incitador al odio, violencia o acoso, y no deshabilitar deliberadamente comportamientos de seguridad del modelo.
- Idiomas: solo turco; no se documenta soporte multilingüe.
- Contexto: las mediciones se realizan con 8 K tokens; no se especifica la longitud máxima nativa del modelo y la cuantización IQ3_M puede degradar la calidad frente a Q8_0.
- Riesgo de alucinación: inherente a un modelo de 9 B cuantizado; no hay benchmarks publicados que cuantifiquen la degradación por cuantización más allá de las pruebas anecdóticas del autor.
- Sesgos: no se documenta ningún análisis de sesgos en la información disponible.
- En producción: las mediciones provienen de un único portátil (RTX 3050 Laptop, Ollama, 8 K) y no deben generalizarse; el repositorio tiene 0 descargas y 0 likes al momento de la consulta, sin validación comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/muhammedsah/sub6g-lab
- Modelo base: https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Repositorio del proyecto: https://github.com/msahhf/sub6g-lab
- Licencia: https://bilge.gov.tr/license
- Licencia Bilge (branding): https://bilge.gov.tr/license
