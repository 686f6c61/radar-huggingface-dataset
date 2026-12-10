# egorsok/gigaam-multilingual-v2-ruen-e2e-rnnt-gguf

## Resumen

GigaAM Multilingual v2 (ru+en) es una conversión no oficial a formato GGUF del modelo de reconocimiento automático del habla (ASR) GigaAM Multilingual v2, desarrollado originalmente por ai-sage. La modificación, publicada por el usuario egorsok, introduce un único cambio en el embedding de idioma del encoder: la fila correspondiente a ruso (`ru`) se sustituye por la media aritmética de los embeddings de ruso e inglés, de modo que seleccionar ruso condiciona al modelo hacia habla rusa con términos ingleses intercalados en alfabeto latino (code-switching ru-en). El resto de los tensores, metadatos y tokenizador son idénticos byte a byte a los ficheros de origen.

El modelo base es un sistema ASR end-to-end con arquitectura RNNT (Recurrent Neural Network Transducer) y un encoder condicionado por un embedding de idioma de 21 lenguas. Con 776 083 099 parámetros totales, está pensado para dictado y transcripción multilingüe en entornos de escritorio, y esta conversión GGUF permite ejecutarlo en builds de transcribe.cpp (motor 0.6.0 o superior), lo que facilita su integración en aplicaciones de dictado como el fork klava-nevinovata, basado en Handy.

La relevancia de esta ficha radica en que documenta una variante de nicho pero técnicamente muy precisa: no es un modelo nuevo, sino un parche determinista sobre una fila de 512 bytes de una tabla de embeddings, con verificación criptográfica de que ningún otro byte cambia. Es útil para quien necesite transcripción de habla rusa salpicada de terminología técnica en inglés sin perder la grafía latina de dichos términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (transducer) end-to-end con encoder condicionado por embedding de idioma |
| Parametros totales | 776 083 099 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (no hay F32 en el repo) |
| Idiomas soportados | ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt (21 en total) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base GigaAM Multilingual v2 es un sistema ASR end-to-end de tipo RNNT, en el que un encoder procesa la señal acústica y un predictor junto con un joint network generan la secuencia de tokens. La particularidad arquitectónica relevante para esta ficha es el condicionamiento por idioma: el encoder recibe un embedding de 32 dimensiones extraído de una tabla F32 de 128 × 32 (`lang.embed.weight`), donde la ranura 0 corresponde a `auto` y la ranura *i*+1 al código de idioma `stt.gigaam.language.codes[i]`, de modo que `ru` ocupa la ranura 1 y `en` la ranura 2. transcribe.cpp pasa un único idioma y consulta una sola fila de esa tabla.

La modificación de egorsok reescribe exclusivamente la fila de `ru` como `(E_ru + E_en) / 2`, replicando el comportamiento que el paquete Python de referencia consigue con la etiqueta compuesta `"ru-en"`, que transcribe.cpp no soporta de forma nativa. El script `make_ruen_gguf.py` (solo biblioteca estándar de Python) realiza la reescritura y verifica que ningún byte fuera de esa fila difiera del fichero de origen, rechazando el resultado en caso contrario; la salida es determinista. Por fichero cambian 465 de los 512 bytes de la fila, y la nueva fila es idéntica en todas las cuantizaciones (sha256 de fila `e3c93df484d3dc4b98f3f17f4602d5605c99dda2ac5cad79ae221ec3a505fe5d`). No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) end-to-end multilingüe en 21 idiomas.
- Modo `ru` modificado: transcripción de habla rusa preservando términos ingleses en alfabeto latino (code-switching ru-en), orientado a terminología de TI.
- Modos `en`, `auto` y los otros 19 idiomas sin cambios respecto al modelo original.
- Puntuación en la salida (el corpus de evaluación incluye una métrica de puntuación).
- Preservación de términos (EPI): puntuación ponderada que valora mantener los términos ingleses de referencia en grafía latina, con crédito parcial para transliteraciones y aceptación de grafías cirílicas para préstamos establecidos.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo puramente ASR.
- No se documentan capacidades de visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado de desarrolladores en ruso con jerga técnica inglesa: la razón de ser de esta variante; al seleccionar `ru`, el modelo tiende a mantener términos como nombres de frameworks, comandos o siglas en latín en lugar de transliterarlos al cirílico, lo que reduce la corrección manual posterior.
- Integración en aplicaciones de dictado de escritorio: los ficheros cargan en cualquier build de transcribe.cpp que acepte los originales (motor 0.6.0 o superior), lo que permite sustituirlos directamente en el fork klava-nevinovata o en Handy sin cambios de código.
- Transcripción de charlas técnicas y ponencias: el corpus de evaluación del autor incluye una charla larga por hablante, un escenario representativo de conferencias donde aparecen nombres de herramientas y siglas en inglés dentro de discurso ruso.
- Notas de reuniones de equipos bilingües ru-en: al conservar los términos ingleses en su grafía original, las transcripciones resultan más legibles y buscables para equipos que trabajan con documentación en inglés.
- Despliegue en hardware modesto: con cuantizaciones desde Q4_K_M (465 MB) hasta F16 (1,55 GB), el modelo cabe en equipos de consumo y puede ejecutarse en CPU o en GPU vía Vulkan, según la medición del autor.
- Pipeline de subtitulado o indexación de audio multilingüe: para contenido mayoritariamente ruso con incrustaciones de inglés; para contenido en otros idiomas se usarían los modos sin modificar del mismo fichero.
- Evaluación y auditoría de conversiones GGUF: el repositorio sirve como referencia reproducible de modificación mínima y verificable de pesos, útil para quien necesite auditar o replicar parches sobre ficheros GGUF.

## Benchmarks y rendimiento

El autor publica una medición sobre un corpus privado y pequeño, no un benchmark general: dictado en ruso con términos de TI en inglés de dos hablantes (una charla larga de cada uno, una grabación media y 37 dictados cortos en directo). La puntuación es `q = 0,65·(1 − WER) + 0,10·puntuación + 0,25·EPI`. Solo se evaluó Q8_0, en GPU (Vulkan) dentro de klava-nevinovata 0.10.3-2 (transcribe.cpp 0.6.0), en una pasada, el 9 de diciembre de 2026. No se proporcionan los valores numéricos de WER, puntuación ni EPI en la información disponible, por lo que no se presenta tabla comparativa.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni resultados de WER sobre conjuntos públicos para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como orientación por tamaño de fichero, Q4_K_M ocupa 465 MB, Q5_K_M 556 MB, Q6_K 642 MB, Q8_0 828 MB y F16 1 554 MB.
- GPU recomendadas: no se especifican modelos concretos; el autor reporta ejecución en GPU vía Vulkan.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos ~1-2 GB de memoria libre según cuantización, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: transcribe.cpp (motor 0.6.0 o superior), incluyendo su uso dentro de klava-nevinovata y Handy. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica una pasada de evaluación en GPU Vulkan sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| egorsok/gigaam-multilingual-v2-ruen-e2e-rnnt-gguf | 776 M | no disponible | 21 | MIT | GGUF | Variante ru-en del original; sin modo ruso puro |
| handy-computer/gigaam-multilingual-v2-e2e-rnnt-gguf | 776 M | no disponible | 21 | MIT (modelo base) | GGUF | Conversión de origen, sin modificar |
| ai-sage/GigaAM-Multilingual-v2 | 776 M | no disponible | 21 | MIT | safetensors (modelo base) | Modelo original en Python |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la única diferencia funcional documentada es el comportamiento del modo `ru`.

## Limitaciones y advertencias

- Es una modificación no oficial: ni ai-sage ni handy-computer han revisado ni respaldado estos ficheros.
- No existe modo de ruso puro: para habla estrictamente rusa sin palabras latinas conviene usar los ficheros originales.
- El modo `ru` ahora fuerza el condicionamiento ru-en, lo que puede introducir términos ingleses en contextos donde no corresponden.
- Las mediciones provienen de un corpus privado de dos hablantes; no son un benchmark general y no deben extrapolarse.
- Solo se evaluó la cuantización Q8_0; el comportamiento de Q6_K, Q5_K_M y Q4_K_M no está medido.
- Riesgo de alucinación y sesgos: no documentado en la información disponible para el modelo base ni para esta variante.
- Limitaciones de contexto e idioma: no se documenta longitud máxima de audio ni comportamiento detallado por idioma más allá de que los otros 20 modos son idénticos al original.
- Licencia MIT, que permite uso comercial, pero al ser una modificación no oficial conviene verificar la licencia y condiciones del modelo base ai-sage/GigaAM-Multilingual-v2 antes de producción.
- `stt.variant` permanece como `gigaam-multilingual-v2-e2e-rnnt`, por lo que los runtimes tratan los ficheros como el modelo original; esto puede dificultar distinguir la variante en inventarios y pipelines.
- El repositorio no incluye fichero F32; si se necesita, debe generarse a partir del F32 de origen con el script proporcionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/egorsok/gigaam-multilingual-v2-ruen-e2e-rnnt-gguf
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Conversión GGUF de origen: https://huggingface.co/handy-computer/gigaam-multilingual-v2-e2e-rnnt-gguf
- Fork klava-nevinovata: https://github.com/egsok/klava-nevinovata
- Aplicación Handy: https://github.com/cjpais/Handy
