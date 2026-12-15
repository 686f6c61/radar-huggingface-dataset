# CyberBrainLab/gemma-4-26B-A4B-it-mmproj-Q8_XL-GGUF

## Resumen

`CyberBrainLab/gemma-4-26B-A4B-it-mmproj-Q8_XL-GGUF` no es un modelo de lenguaje completo, sino un proyector de visión (mmproj) cuantizado para Gemma 4 26B-A4B-it, el modelo multimodal de Google. El repositorio contiene un único archivo GGUF (`gemma-4-26B-A4B-it-mmproj-Q8_XL.gguf`, 0,78 GiB) que se carga junto al modelo de lenguaje en llama.cpp para habilitar la entrada de imágenes. Está pensado para usarse con cualquier GGUF derivado de Gemma 4 26B-A4B-it que conserve la torre de visión original, ya sea oficial o afinado.

El autor lo creó en diciembre de 2026 porque, según indica la model card, los repositorios GGUF principales de este modelo solo ofrecían el mmproj en BF16/F16/F32 o como Q8_0 plano con todas las matrices elegibles cuantizadas. La aportación de este "Q8_XL" es aplicar una estrategia similar a los cuantizados UD "K_XL" de Unsloth: cuantizar a Q8_0 las matrices 2-D cuyo ancho de fila es múltiplo de 32, pero mantener en BF16 las capas más sensibles (proyección de entrada al modelo de lenguaje, primeros y últimos bloques de visión y las 27 matrices `ffn_down`), además de dejar sin cambios los tensores F32 (norms, patch embedding, position embedding).

El resultado es una reducción de unos 340 MiB de VRAM frente al mmproj BF16 oficial, con una similitud de texto media de 0,72 respecto a BF16 en una prueba pequeña (4 imágenes x 2 preguntas, greedy, RTX 3090) y coincidencia idéntica en recuentos, colores y posiciones de sujeto. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector de visión (mmproj) para arquitectura Gemma 4 multimodal; torre de visión con 27 bloques (`v.blk.0` a `v.blk.26`) y proyección de entrada al modelo de lenguaje |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | No aplica (el mmproj no es un modelo MoE; el modelo base 26B-A4B sí lo es, pero este repositorio solo contiene el proyector) |
| Longitud de contexto | No disponible (depende del modelo de lenguaje Gemma 4 26B-A4B-it al que se asocia) |
| Tipos de cuantizacion | Q8_0 (150 tensores), BF16 (40 tensores), F32 (166 tensores); `general.file_type` = MOSTLY_Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos derivados de google/gemma-4-26B-A4B-it, bajo Gemma 4 license) |
| Formato de pesos | GGUF (mmproj), 0,78 GiB; el BF16 oficial de referencia ocupa 1,11 GiB |

## Arquitectura y entrenamiento

El archivo es un proyector multimodal (mmproj) que acompaña a la torre de visión de Gemma 4 26B-A4B-it. La model card describe 27 bloques de visión (`v.blk.0.*` a `v.blk.26.*`), una proyección de entrada (`mm.input_projection`) hacia el modelo de lenguaje y 27 matrices `ffn_down` con ancho de fila 4304. No se detalla la arquitectura interna de la torre de visión ni los datos de entrenamiento del modelo base en la información disponible.

El proceso de cuantización parte del mmproj BF16 oficial (mismos tensores y metadatos que la conversión GGUF oficial). Las reglas aplicadas son: cuantizar a Q8_0 toda matriz BF16 2-D cuyo ancho de fila sea múltiplo de 32; mantener en BF16 `mm.input_projection`, todos los tensores del primer y último bloque de visión (`v.blk.0.*`, `v.blk.26.*`) y las 27 matrices `ffn_down` (ancho 4304 no divisible por el tamaño de bloque de Q8_0); y dejar sin cambios los tensores F32 (norms, patch embedding, position embedding). El autor afirma que cada tensor Q8_0 de-cuantiza de vuelta al BF16 original con coseno >= 0,99998, y que los metadatos son los del mmproj oficial con `general.file_type` fijado a MOSTLY_Q8_0 y los campos de modelo base añadidos. No hubo entrenamiento ni modificación de pesos más allá de la recuantización.

## Capacidades

- Permite la entrada de imágenes (image-text-to-text) en llama.cpp cuando se combina con un GGUF de Gemma 4 26B-A4B-it que conserve la torre de visión original.
- Compatible con modelos base oficiales o afinados derivados de Gemma 4 26B-A4B-it, siempre que usen la torre de visión original.
- Descriptores de imagen: la prueba del autor indica que los recuentos, colores y posiciones de sujeto coinciden con el mmproj BF16; las diferencias se concentran en formulación y pequeños detalles de texto.
- No aporta capacidades propias de generación de texto, razonamiento, código ni tool calling: esas dependen exclusivamente del modelo de lenguaje al que se asocia el mmproj.
- No se documentan capacidades de audio, thinking mode ni agentes en este repositorio.

## Casos de uso

- Inferencia multimodal local con llama.cpp: cargar el mmproj junto a un GGUF de Gemma 4 26B-A4B-it mediante `llama-server -m <modelo>.gguf --mmproj gemma-4-26B-A4B-it-mmproj-Q8_XL.gguf` para habilitar preguntas sobre imágenes en equipos con VRAM ajustada, ahorrando unos 340 MiB frente al BF16.
- Despliegue en GPU de consumo: en una RTX 3090 el autor reporta funcionamiento correcto con este mmproj; el ahorro de VRAM permite dejar más espacio para el modelo de lenguaje o para el contexto KV.
- Servicios de descripción de imágenes y VQA en producción: usar el mmproj como componente de visión en un servidor llama.cpp para tareas de captioning o preguntas y respuestas sobre imágenes, aceptando pequeñas diferencias de formulación respecto a BF16.
- Evaluación comparativa de cuantizaciones: servir como referencia "XL" intermedia entre el mmproj BF16 (1,11 GiB) y el Q8_0 plano (que ahorra 369 MiB pero con menor fidelidad, similitud media 0,63 frente a 0,72 de este).
- Prototipado de pipelines image-text-to-text con modelos afinados: al funcionar con cualquier GGUF de Gemma 4 26B-A4B-it que use la torre de visión original, sirve para probar fine-tunes multimodales sin reempaquetar el proyector.
- Integración en entornos con presupuesto de memoria estricto: el archivo de 0,78 GiB reduce el peso del componente de visión frente al BF16 oficial, útil en despliegues donde el modelo de lenguaje ya consume la mayor parte de la VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks formales en la información disponible. La model card incluye una prueba cualitativa pequeña (llama.cpp, modelo Gemma 4 26B-A4B-it, RTX 3090, greedy, 4 imágenes x 2 preguntas) que el propio autor califica como "no es un benchmark":

| mmproj | VRAM vs BF16 | Respuestas idénticas a BF16 | Similitud de texto media vs BF16 |
|---|---|---|---|
| BF16 | - | - | - |
| Q8_XL (este repo) | -340 MiB | 2 / 8 | 0,72 |
| Q8_0 plano (todas las matrices elegibles) | -369 MiB | 1 / 8 | 0,63 |

Según el autor, los recuentos, colores y posiciones de sujeto coincidieron con BF16 en todos los casos; las diferencias fueron principalmente de formulación y pequeños detalles de texto.

## Requisitos de hardware

- VRAM del mmproj: 0,78 GiB en disco para el archivo Q8_XL; el ahorro medido frente al BF16 oficial es de 340 MiB (el BF16 ocupa 1,11 GiB). La VRAM total de inferencia depende del GGUF de Gemma 4 26B-A4B-it y del contexto, no de este repositorio.
- GPU recomendadas: el autor reporta pruebas en una RTX 3090; para el modelo de lenguaje asociado (26B-A4B) se requiere una GPU con VRAM suficiente para el GGUF elegido, dato no disponible en esta ficha.
- GPU de consumo: el mmproj en sí cabe en cualquier GPU de consumo; la viabilidad conjunta depende del GGUF del modelo de lenguaje.
- Opciones de despliegue: llama.cpp, en concreto `llama-server` con `--mmproj`; el formato GGUF mmproj está orientado a llama.cpp y sus derivados.
- Latencia y throughput: no disponibles; solo se conoce el resultado cualitativo de la prueba en RTX 3090 (4 imágenes x 2 preguntas, decodificación greedy).

## Comparativa con modelos similares

| mmproj | Tamaño | VRAM vs BF16 | Fidelidad vs BF16 (prueba del autor) | Disponibilidad |
|---|---|---|---|---|
| BF16 oficial | 1,11 GiB | - | referencia | Oficial (conversión GGUF de Gemma 4 26B-A4B-it) |
| Q8_XL (este repo) | 0,78 GiB | -340 MiB | 2/8 respuestas idénticas, similitud 0,72 | CyberBrainLab, Apache 2.0 |
| Q8_0 plano (ggml-org) | no disponible | -369 MiB | 1/8 respuestas idénticas, similitud 0,63 | ggml-org |

No se dispone de datos de otros mmproj comparables (por ejemplo, cuantizaciones K_XL de Unsloth para este modelo) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un GGUF de Gemma 4 26B-A4B-it que conserve la torre de visión original, el archivo no es utilizable.
- La evaluación de fidelidad es una prueba pequeña y no un benchmark: 4 imágenes x 2 preguntas, decodificación greedy, un único hardware (RTX 3090). La similitud media de 0,72 frente a BF16 implica diferencias de formulación y pequeños detalles de texto.
- Solo 2 de 8 respuestas fueron idénticas al BF16 en la prueba del autor; en tareas sensibles a texto fino (OCR, lectura de detalles pequeños) puede haber degradación.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni mantenimiento demostrado.
- Licencia Apache 2.0 declarada, con pesos derivados de google/gemma-4-26B-A4B-it bajo la Gemma 4 license; conviene revisar los términos de la licencia de Gemma 4 para uso comercial del modelo base.
- Idiomas soportados no disponibles en la información del repositorio.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos de este mmproj; los del sistema completo dependen del modelo de lenguaje Gemma 4 26B-A4B-it.

## Enlaces

- Hugging Face: https://huggingface.co/CyberBrainLab/gemma-4-26B-A4B-it-mmproj-Q8_XL-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
