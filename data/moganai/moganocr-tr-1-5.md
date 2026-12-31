# moganai/MoganOCR-TR-1.5

## Resumen

MoganOCR-TR-1.5 es un modelo de visión-lenguaje (VLM) de 2.000 millones de parámetros especializado en OCR y comprensión de documentos en turco, desarrollado por moganai. Su tarea es convertir la imagen de una página en Markdown completo respetando el orden de lectura, con tablas en HTML y fórmulas en LaTeX. Se presenta como reemplazo directo de MoganOCR-TR: mismo tamaño, mismo prompt y mismo formato de salida.

La versión 1.5 se obtiene mediante ajuste fino con GRPO (pérdida DAPO, TRL + vLLM) sobre el modelo base MoganOCR-TR, con el codificador visual congelado, seguido de un SFT corto y un promediado de pesos al 50 %. Las mejoras declaradas son la eliminación de texto memorizado en páginas en blanco, la reducción de bucles de repetición hasta el límite de tokens y una mejora sustancial en tablas (TEDS de 82,5 a 86,9) y en páginas escaneadas.

En TurkishOCR-Bench (488 páginas difíciles, 10 categorías) alcanza una puntuación global de 91,9 frente a 89,9 de la versión anterior. Está publicado bajo licencia Apache 2.0, con pesos en safetensors y soporte para transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM sobre backbone qwen3_5 (image-text-to-text) |
| Parametros totales | 2B (según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuración recomendada en vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tr (turco), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales: tamaño del repositorio 10,0 GB; pipeline `image-text-to-text`; límite de imagen del procesador 4.194.304 píxeles; hasta 8.000 tokens nuevos de decodificación; cabeza MTP incluida en `mtp.safetensors` (no reentrenada para 1.5).

## Arquitectura y entrenamiento

El modelo parte de MoganOCR-TR, un VLM de 2B parámetros con backbone de la familia qwen3_5 y pipeline image-text-to-text. El entrenamiento de la versión 1.5 se realizó con el codificador visual congelado en tres fases: primero GRPO con pérdida DAPO (TRL + vLLM), 125 pasos con 8 páginas × 8 muestras por paso, seleccionando páginas donde las muestras del propio modelo discrepaban; la recompensa combina similitud de texto, F1 de filas y números de tabla, salida vacía en páginas en blanco y penalización cero para bucles y salidas truncadas. Después, un SFT corto de una época sobre 1.086 páginas (páginas en blanco que el RL no corrigió más salidas propias de alta puntuación en páginas de texto para evitar olvido). Por último, promediado de pesos 50 % modelo RL + 50 % modelo SFT, ya que el SFT por sí solo corregía las páginas en blanco pero omitía cerca del 5 % de páginas de texto.

La innovación técnica destacable es el uso de GRPO con pérdida DAPO para un problema de OCR estructurado, con recompensas específicas de documento (TEDS de tabla, CDM de fórmula, detección de bucles) en lugar de un simple ajuste supervisado. El modelo incluye además una cabeza MTP para decodificación especulativa, aunque su velocidad no se ha vuelto a medir para 1.5.

## Capacidades

- OCR de página completa en turco: lee una imagen de página y escribe todo el contenido en orden de lectura como Markdown.
- Tablas: las convierte a HTML; el rendimiento en TEDS sube de 82,5 a 86,9 respecto a la versión anterior.
- Fórmulas: salida en LaTeX; CDM de 97,8, igual que la versión previa.
- Manejo de páginas en blanco: devuelve salida vacía o solo lo realmente presente (número de página, `<figure/>`, casillas de formulario), sin texto memorizado.
- Estabilidad de generación: sin bucles de repetición hasta el límite de tokens en el conjunto de evaluación (de 2 a 0 en TurkishOCR-Bench; de 8 a 0 en páginas de texto del conjunto retenido).
- Páginas escaneadas: la usabilidad del texto sube de 71,0 a 78,4.
- Multilingüe limitado: turco e inglés (etiquetas `tr`, `en`).
- Modo thinking desactivado por defecto en la plantilla de chat; el uso recomendado es decodificación greedy con `temperature: 0` y hasta 8.000 tokens nuevos.
- No se documentan capacidades de tool calling, agentes, visión general fuera de OCR ni audio.

## Casos de uso

- Digitalización de archivos turcos: procesar lotes de páginas escaneadas y convertirlas a Markdown estructurado con tablas HTML y fórmulas LaTeX, aprovechando la mejora en usabilidad de texto en escaneos (78,4 frente a 71,0).
- Extracción de tablas para análisis de datos: convertir tablas impresas o escaneadas a HTML con TEDS de 86,9, apto para pipelines que luego parsean la tabla a CSV o base de datos.
- Procesamiento de documentación científica en turco: las fórmulas se emiten en LaTeX con CDM de 97,8, lo que permite reutilizar directamente el contenido matemático en editores o publicaciones.
- Ingesta de documentos para RAG: generar Markdown limpio en orden de lectura para indexar corpus turcos en sistemas de recuperación, con salida vacía fiable en páginas en blanco que evita contaminar el índice con texto inventado.
- Automatización de formularios y documentos administrativos: el modelo reconoce casillas de formulario y números de página, útil para clasificar o extraer metadatos de páginas de trámites.
- Sustitución directa en producción: al mantener tamaño, prompt (`Sayfayı markdown olarak yaz.`) y formato de salida, se puede desplegar como reemplazo de MoganOCR-TR sin cambiar el pipeline, con la ventaja de cero bucles en el conjunto de evaluación.
- Servicio de OCR vía API compatible con OpenAI: el ejemplo de la model card usa vLLM con `/v1/chat/completions` e imagen en base64, lo que facilita integrarlo en servicios existentes.

## Benchmarks y rendimiento

TurkishOCR-Bench: 488 páginas difíciles, 10 categorías, evaluadas con el pipeline publicado (`oku_puanla.py` + `tob_v3.py`, CDM incluido), imágenes de hasta 4.194.304 píxeles y hasta 8.000 tokens nuevos.

| Metrica | MoganOCR-TR | MoganOCR-TR-1.5 |
|---|---|---|
| Puntuacion TOB | 89,9 | 91,9 |
| Text_TR | 89,4 | 91,0 |
| Table (TEDS) | 82,5 | 86,9 |
| Formula (CDM) | 97,8 | 97,8 |
| Paginas limpias | 65,8 % | 68,3 % |
| Paginas no fiables | 26,8 % | 24,7 % |
| Pruebas de caracteres turcos | 97,6 | 99,2 |
| Paginas con bucle hasta el limite de tokens | 2 | 0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; el repositorio ocupa 10,0 GB en safetensors y el modelo tiene 2B parámetros según la model card. No se infiere el tamaño de pesos ni la VRAM a partir del recuento de parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (`vllm serve moganai/MoganOCR-TR-1.5 --max-model-len 32768 --limit-mm-per-prompt '{"image": 1, "video": 0}'`) y transformers (`AutoModelForImageTextToText` con `dtype="bfloat16"` y `device_map="auto"`).
- Decodificación especulativa: cabeza MTP en `mtp.safetensors`, activable con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`; la mejora de velocidad no se ha vuelto a medir para 1.5.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TOB score | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoganOCR-TR-1.5 | 2B | 32.768 | 91,9 | Apache 2.0 | Hugging Face |
| MoganOCR-TR | 2B | no disponible | 89,9 | Apache 2.0 | Hugging Face |
| Otros modelos OCR de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa documentada es con su versión anterior, MoganOCR-TR, sobre la que mejora 2,0 puntos en TOB, 4,4 en TEDS de tabla y elimina los bucles de repetición. No se dispone de datos de benchmarks frente a otros modelos OCR en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: la versión anterior tendía a escribir texto memorizado en páginas en blanco y a entrar en bucles; la 1.5 corrige estos casos en el conjunto de evaluación, pero el 24,7 % de páginas sigue clasificado como "no fiables" y solo el 68,3 % como "limpias" en TurkishOCR-Bench.
- Limitaciones de idioma: solo turco e inglés; el prompt recomendado está en turco y el modelo está especializado en documentos turcos.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Caveats para producción: usar el prompt exacto `Sayfayı markdown olarak yaz.`, mantener thinking desactivado, decodificación greedy (`temperature: 0`) y hasta 8.000 tokens nuevos; conservar el límite de imagen del procesador de 4.194.304 píxeles, ya que los resultados se midieron con esa configuración. La cabeza MTP no se reentrenó para 1.5 y su ganancia de velocidad no está verificada. El modelo está orientado exclusivamente a OCR de páginas, no a conversación general ni a otras tareas de visión.

## Enlaces

- Hugging Face: https://huggingface.co/moganai/MoganOCR-TR-1.5
- Página del modelo: https://moganai.com/en/models/moganocr-tr-1-5
- Paper: https://arxiv.org/abs/2612.41708
- Benchmark TurkishOCR-Bench: https://huggingface.co/spaces/moganai/TurkishOCR-Bench
- Versión anterior MoganOCR-TR: https://huggingface.co/moganai/MoganOCR-TR
- Apoyo al autor: https://buymeacoffee.com/moganai
