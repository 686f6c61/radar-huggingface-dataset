# julioalonzom/lector-4b-v2

## Resumen

lector-4b-v2 es un modelo de visión-lenguaje especializado en lectura OCR de impresos latinos escolásticos de los siglos XVI a XX. Lo desarrolla julioalonzom (bajo el sello Schola Thomistica) como un ajuste fino completo sobre lightonai/LightOnOCR-3-4B, un modelo de arquitectura Qwen3.5 con 4.539 millones de parámetros. Su tarea es convertir una imagen de página en un fichero Markdown con transcripción diplomática: respeta la ortografía original, incluida la s larga (ſ), las ligaduras æ/œ, los signos de abreviatura y las llamadas de nota.

La relevancia del modelo está en su especialización extrema: no es un OCR genérico, sino un lector entrenado para un dialecto de transcripción concreto (diplomatic-v1) que codifica notas al pie, notas marginales y notas continuadas entre páginas. Frente a su versión anterior, sustituye la base Qwen3.5-4B genérica por una base especializada en OCR, sube la resolución de lectura de 1280 a 1600 px y casi duplica el volumen de páginas de entrenamiento.

El modelo declara una tasa de error de caracteres (CER) de 0,014 sobre 249 páginas de test, con 0,021 en impresión antigua y 0,006 en impresión moderna. Se distribuye con licencia Apache 2.0 y un tamaño de repositorio de 9,1 GB en bf16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 vision-language (transformer multimodal imagen-texto) |
| Parámetros totales | 4.539.265.536 (4,54B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors bf16) |
| Idiomas soportados | latín (la) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de lightonai/LightOnOCR-3-4B, un modelo de arquitectura Qwen3.5 de tipo vision-language con 4,54B parámetros en bf16 (unos 9 GB). Se trata de un ajuste fino completo (full fine-tune), no de un adaptador. El entrenamiento cubrió 1,2 épocas sobre 6.569 páginas (3.328 de impresión antigua y 3.241 de impresión moderna) más 1.500 líneas, con las páginas leídas a 1600 px. La ejecución interna se identifica como ft7 y ninguna página de entrenamiento fue redactada por un modelo lector anterior.

El procesador utiliza `min_pixels = 256*32*32` y `max_pixels = 1600*1600`. La decodificación recomendada es greedy (temperatura 0, `repetition_penalty=1.0`), bf16, con un máximo de 3.500 tokens nuevos y parada en `<|im_end|>` o eos, usando la plantilla de chat con `enable_thinking=False`. El prompt de entrenamiento se distribuye en el repositorio como `prompt.txt` y debe usarse literalmente como único turno de usuario tras la imagen.

## Capacidades

- Transcripción OCR de páginas de impresión latina escolástica a Markdown en dialecto diplomatic-v1.
- Preservación de la s larga (ſ) tal como aparece impresa, con F1 de 0,996 sobre 22.422 ocurrencias en las páginas de impresión antigua del benchmark.
- Conservación de ligaduras (æ/œ), ampersand, acentos, distinción u/v e i/j y signos de abreviatura.
- Extracción de notas al pie en formato `^[…]`.
- Extracción de notas marginales en formato `^[⟦M⟧ …]`.
- Detección de notas continuadas de la página anterior, emitidas como bloque final con marca `⟦CONTINUED-NOTE⟧`.
- Lectura de páginas individuales en orientación vertical (las dobles páginas deben separarse por el pliegue).
- Normalización de tablas: el dialecto no incluye tablas, y el guardián de bucle elimina líneas que empiecen por `|`.
- No soporta tool calling, agentes ni otras capacidades generales declaradas en la información disponible.

## Casos de uso

- Digitalización de fondos antiguos de teología y filosofía escolástica: el modelo convierte cada página de un impreso de los siglos XVI-XVIII en un fichero Markdown con la grafía original, lo que permite construir corpus diplomáticos sin transcripción manual y conservando la información tipográfica relevante para estudios filológicos.
- Creación de ediciones críticas asistidas: al preservar ſ, ligaduras y abreviaturas, el borrador sirve como testigo inicial que el editor coteja contra el escaneo o contra un segundo lector, tal como recomienda el propio autor para las páginas problemáticas.
- Extracción estructurada de aparato crítico: las notas al pie y marginales se emiten con marcas explícitas, lo que facilita su separación automática del cuerpo de texto en pipelines de publicación o de bases de datos documentales.
- Procesamiento por lotes en bibliotecas digitales: con vLLM el modelo procesa 1,1 páginas por segundo en una GPU L40S, un rendimiento adecuado para digitalizar colecciones completas de cientos o miles de páginas en tiempos razonables.
- Investigación en humanidades digitales: la salida Markdown es directamente indexable y comparable, lo que permite búsquedas sobre corpus latinos con grafía histórica sin normalización previa, dejando la modernización de ſ y la expansión de abreviaturas como paso posterior.
- Reconstrucción de textos con notas continuadas: la marca `⟦CONTINUED-NOTE⟧` permite reensamblar notas que cruzan de una página a la siguiente, útil en ediciones donde el aparato crítico se extiende a lo largo del volumen.
- Verificación cruzada de OCR existente: comparar la salida del modelo con la capa de texto de un escaneo o con otro lector permite detectar bloques omitidos, ya que el autor documenta que dos lectores distintos señalan las ocho páginas de mayor error del benchmark.

## Benchmarks y rendimiento

Conjunto de test: lector-bench v1-pre más páginas fijadas el 2026-12-13, 249 páginas de 36 obras no vistas en entrenamiento. md_cer es el error de caracteres del fichero de página completo contra el gold, con ortografía plegada y ponderación por página.

| Métrica | lector-4b-v1 | lector-4b-v2 |
|---|---|---|
| md_cer, 249 páginas | 0,048 | 0,014 |
| md_cer, impresión antigua (126 páginas) | 0,038 | 0,021 |
| md_cer, impresión moderna (123 páginas) | 0,058 | 0,006 |
| Páginas con omisión de 30+ palabras | 11 | 3 |
| Páginas con invención de 30+ palabras | 8 | 0 |
| Notas al pie encontradas | 155 / 180 | 179 / 180 |
| Notas marginales encontradas | 384 / 555 | 505 / 555 |

Comparación con Gemini 3.8 Flash sobre las 136 páginas con gold verificado contra los escaneos:

| Métrica | lector-4b-v2 | Gemini 3.8 Flash |
|---|---|---|
| md_cer impresión antigua (81 páginas) | 0,022 | 0,022 |
| md_cer impresión moderna (55 páginas) | 0,0045 | 0,0070 |
| F1 de s larga | 0,996 | 0,988 |
| Notas marginales encontradas | 210 / 231 | 220 / 231 |

Obras antiguas no vistas en entrenamiento: Báñez 1602 con 0,029 (v1: 0,114), Hurtado 1624 con 0,019 (v1: 0,081) y Contenson 1681 con 0,008 (v1: 0,010). Precisión, recall y F1 de la s larga sin plegar sobre 22.422 ocurrencias: 0,997 / 0,995 / 0,996. Confusiones f/ſ: 57 de 4.214 f (1,4%). La mediana por página es 0,009 en impresión antigua y 0,004 en moderna.

## Requisitos de hardware

- VRAM estimada: unos 9 GB en bf16 para los pesos; el procesamiento de imágenes a 1600 px añade memoria de activaciones, por lo que se recomienda al menos 16-24 GB para inferencia cómoda.
- GPU recomendadas: L40S (referencia del autor, 1,1 páginas por segundo con vLLM y todas las páginas en vuelo), A100 y H100 para mayor throughput.
- GPU de consumo: cabe en tarjetas con 24 GB o más (RTX 3090, RTX 4090) en bf16; en tarjetas de 16 GB puede requerir cuantización, no documentada en la información disponible.
- Opciones de despliegue: vLLM es el motor recomendado y el usado para las puntuaciones; `transformers.generate` produce la misma calidad pero es mucho más lento. No se documentan otros motores como llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 1,1 páginas por segundo en una L40S con vLLM y procesamiento por lotes.
- Guardián de bucle obligatorio en la salida: eliminar líneas que empiecen por `|` y colapsar repeticiones de un fragmento de 12 a 1500 caracteres repetido tres o más veces.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | CER impresión antigua |
|---|---|---|---|---|---|
| lector-4b-v2 | 4,54B | no disponible | OCR diplomático latín escolástico | Apache 2.0 | 0,021 |
| lector-4b-v1 | no disponible | no disponible | OCR diplomático latín escolástico | no disponible | 0,038 |
| Gemini 3.8 Flash | no disponible (propietario) | no disponible | OCR genérico con prompt diplomático | propietaria | 0,022 |
| LightOnOCR-3-4B | 4,54B | no disponible | OCR general (base del ajuste) | Apache 2.0 | no disponible |

La comparación directa con Gemini 3.8 Flash sobre 136 páginas con gold verificado no muestra una ventaja significativa en impresión antigua (0,022 en ambos) y sí una mejora en impresión moderna (0,0045 frente a 0,0070). El intervalo de confianza al 95% de la diferencia incluye el cero, según el autor. No se dispone de datos de benchmarks de LightOnOCR-3-4B en la información proporcionada.

## Limitaciones y advertencias

- Puede omitir un bloque completo de la página y continuar de forma fluida: 3 de 249 páginas pierden 30 o más palabras (Álvarez 1610 p. 2, Soto 1550 p. 247 y una página leonina). Ocho páginas concentran un tercio del error total y todas son de impresión antigua.
- Las notas marginales se detectan en 505 de 555 casos; en impresión antigua densa falla aproximadamente una de cada ocho.
- Confusión f/ſ del 1,4% en impresión antigua, ya que un solo trazo las distingue y ambas forman palabras válidas.
- No normaliza nada: expandir abreviaturas y modernizar la s larga son pasos posteriores a cargo del usuario.
- El dialecto no admite tablas; el guardián de bucle elimina cualquier línea que empiece por `|`, lo que puede descartar contenido si la página contiene tablas reales.
- Las medias se mueven unos 0,4 puntos entre dos lecturas de las mismas páginas; diferencias menores no son significativas.
- Idioma limitado al latín; no se documenta soporte multilingüe.
- Requiere usar el prompt exacto del repositorio y la resolución de 1600 px; otros prompts o resoluciones pueden degradar la calidad.
- Licencia Apache 2.0, sin restricciones comerciales declaradas, pero conviene verificar las condiciones de la licencia del modelo base y de los datos de entrenamiento antes de un uso comercial a gran escala.
- Riesgo de alucinación: en el test no se detectaron pasajes inventados, pero el autor recomienda mantener el guardián de bucle y cotejar contra un segundo testigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julioalonzom/lector-4b-v2
- Versión anterior: https://huggingface.co/julioalonzom/lector-4b-v1
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-4B
