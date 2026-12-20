# empiriolabsai/text-language-id

## Resumen

Text Language ID es un modelo de clasificación de texto para identificación de idioma en 89 lenguas, desarrollado por EmpirioLabs AI. Está afinado a partir de `jhu-clsp/mmBERT-base` y devuelve, para cada entrada, el código ISO 639 más probable junto con su puntuación. Cubre desde consultas de búsqueda muy cortas hasta documentos de hasta 8.192 tokens (incluidos tokens especiales), lo que lo hace adecuado para enrutado de tickets, indexación de corpus y agrupación documental por idioma.

El modelo se distribuye en formato safetensors y ONNX (FP32 e INT8), con soporte para `transformers`, `transformers.js` y ONNX Runtime. Su relevancia actual radica en el equilibrio entre cobertura lingüística amplia, contexto largo y tamaño moderado (unos 307,6 millones de parámetros), lo que permite desplegarlo en CPU o GPU de consumo sin renunciar a precisión en textos breves.

Según la model card, alcanza un macro F1 del 99,82 % en oraciones y del 96,27 % en extractos cortos de tres a seis palabras sobre 89 lenguas, superando a fastText y GlotLID en la mayoría de las pruebas reportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-base`) |
| Parametros totales | 307.598.681 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens, incluidos tokens especiales |
| Tipos de cuantizacion | FP32 y INT8 (ONNX); `q8` en transformers.js; safetensors en precisión nativa |
| Idiomas soportados | 89 lenguas (af, am, ar, as, ast, az, be, bg, bn, ca, ceb, ckb, cs, cy, da, de, el, en, es, et, fa, fi, fil, fr, ga, gl, gu, ha, he, hi, hu, hy, id, ig, it, ja, jv, ka, kk, kn, ko, ky, lg, lt, luo, lv, mk, ml, mn, mr, ms, mt, my, nb, ne, nl, nso, ny, oc, or, pa, pl, ps, pt, ro, ru, sd, sk, sl, sn, so, sr, sv, sw, ta, te, tg, th, tr, uk, ur, uz, vi, wo, xh, yo, yue, zh, zu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder tipo ModernBERT multilingüe, y se ha afinado para la tarea de clasificación de idioma (`pipeline_tag: text-classification`). La salida es una distribución sobre 89 clases correspondientes a códigos ISO 639, de modo que el usuario obtiene el código predicho y su score aplicando softmax sobre la última dimensión de los logits.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a una tarea de clasificación supervisada). Sí se documenta la evaluación comparativa realizada por EmpirioLabs AI el 2026-12-20 frente a Papluca XLM-R, Meta fastText y GlotLID sobre los mismos textos, así como la equivalencia de la exportación ONNX: sobre 1.248 entradas, el ONNX FP32 coincidió con la etiqueta de PyTorch en el 100,00 % de los casos y el ONNX INT8 en el 99,60 %.

## Capacidades

- Identificación de idioma en 89 lenguas, devolviendo código ISO 639 y puntuación de confianza.
- Manejo de entradas muy cortas (consultas de búsqueda, extractos de tres a seis palabras) y de documentos largos de hasta 8.192 tokens.
- Distinción entre variedades relacionadas, como `zh` (chino) y `yue` (cantonés).
- Clasificación multilingüe con vocabulario completo de salida en todas las lenguas soportadas.
- Exportación ONNX (FP32 e INT8) para inferencia en CPU y en el navegador mediante transformers.js.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles según los metadatos del Hub.
- No es un modelo generativo: no ofrece tool calling, agentes, razonamiento multi-paso ni capacidades de visión o audio.

## Casos de uso

- Enrutado de tickets de soporte: el modelo clasifica cada mensaje entrante y asigna el idioma para dirigirlo al equipo o cola correspondiente; su ventana de 8.192 tokens permite procesar el hilo completo sin truncar.
- Indexación de corpus multilingües: etiquetar documentos antes de indexarlos en un motor de búsqueda para aplicar analizadores y filtros por idioma (`zh` frente a `yue`, por ejemplo).
- Moderación y analítica de contenido: agrupar reseñas, comentarios o publicaciones por idioma para segmentar métricas y activar políticas específicas.
- Detección de idioma en pipelines de traducción: elegir el modelo o la ruta de traducción adecuada antes de invocar un sistema de traducción automática.
- Procesamiento de documentos largos: la ventana de 8.192 tokens permite clasificar informes o artículos completos; en la prueba de documentos de más de 2.048 tokens reporta un 99,45 % de accuracy.
- Ejecución en el navegador o en el borde: la variante ONNX INT8 (369,6 MB) y el soporte de transformers.js permiten clasificar texto en cliente sin enviar datos a un servidor.
- Filtrado previo en datasets de entrenamiento: separar por idioma grandes volúmenes de texto antes de construir corpus específicos.

## Benchmarks y rendimiento

Resultados reportados por EmpirioLabs AI el 2026-12-20 sobre los mismos textos para los cuatro modelos:

| Test | Text Language ID | Papluca XLM-R | Meta fastText | GlotLID |
|---|---:|---:|---:|---:|
| Sentence macro F1 | 99,82 % | 11,68 % | 98,98 % | 98,17 % |
| Sentence accuracy | 99,82 % | 21,96 % | 98,91 % | 98,48 % |
| Sentence macro recall | 99,82 % | 22,45 % | 98,93 % | 98,52 % |
| Short excerpts, macro F1 | 96,27 % | 11,48 % | 93,07 % | 94,98 % |
| Prose, macro F1 | 95,51 % | 12,33 % | 95,82 % | 99,17 % |
| Shared 20, macro F1 | 99,99 % | 99,90 % | 99,35 % | 99,98 % |
| Document accuracy | 99,45 % | 15,47 % | 100,00 % | 99,45 % |

Notas de las pruebas: oraciones y textos cortos cubren 29.382 oraciones distintas y 29.372 extractos de tres a seis palabras en 89 lenguas; "Shared 20" cubre las 6.459 oraciones en las 20 lenguas soportadas por Papluca XLM-R; "Prose" cubre 7.042 pasajes en 88 lenguas; la prueba de documentos cubre 362 textos de más de 2.048 tokens en 89 lenguas (Papluca XLM-R solo lee los primeros 512 tokens).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB para los pesos (ONNX FP32: 1.231,0 MB), más overhead de activaciones y runtime.
- VRAM estimada en INT8: aproximadamente 370 MB para los pesos (ONNX INT8: 369,6 MB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP32; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100. Al ser un encoder de ~308 M de parámetros, también es viable en CPU.
- Cabe en GPU de consumo: sí, en toda la gama actual, incluso en modo INT8 para entornos con memoria limitada.
- Opciones de despliegue: `transformers` (Python), `transformers.js` (JavaScript, `dtype: "q8"`), ONNX Runtime (FP32 o INT8), `text-embeddings-inference` y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño del repo es de 2,8 GB, lo que incluye los distintos formatos de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cobertura | Rendimiento destacado |
|---|---|---|---|---|---|
| Text Language ID | 307,6 M | 8.192 tokens | Apache 2.0 | 89 lenguas | 99,82 % macro F1 en oraciones; 96,27 % en extractos cortos |
| Papluca XLM-R | No disponible | 512 tokens | No disponible | 20 lenguas | 99,90 % macro F1 en "Shared 20"; 11,68 % en el conjunto de 89 lenguas |
| Meta fastText | No disponible | No aplica (modelo de bolsa de n-gramas) | No disponible | No disponible | 98,98 % macro F1 en oraciones; 100,00 % accuracy en documentos |
| GlotLID | No disponible | No disponible | No disponible | No disponible | 99,17 % macro F1 en prosa; 94,98 % en extractos cortos |

La comparativa se basa en las pruebas publicadas por EmpirioLabs AI; los datos de parámetros, contexto y licencia de los modelos alternativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo siempre elige una de las 89 lenguas soportadas: nombres propios, números, préstamos lingüísticos y lenguas estrechamente relacionadas pueden resultar ambiguos.
- Para contenido multilingüe, la model card recomienda puntuar cada pasaje por separado.
- Los documentos más largos que la ventana deben dividirse antes de la inferencia.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en entradas muy cortas o ambiguas.
- La cuantización INT8 introduce una pequeña pérdida de fidelidad: 99,60 % de coincidencia con PyTorch frente al 100,00 % en FP32.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Los benchmarks reportados han sido medidos por el propio autor del modelo; no se dispone de evaluaciones independientes en la información proporcionada.
- El modelo no genera texto ni ofrece capacidades de razonamiento, visión o audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empiriolabsai/text-language-id
- Configuración del modelo: https://huggingface.co/empiriolabsai/text-language-id/blob/main/config.json
- Organización en Hugging Face: https://huggingface.co/empiriolabsai
- Web de EmpirioLabs AI: https://empiriolabs.ai
- Plataforma: https://platform.empiriolabs.ai
- Documentación: https://docs.empiriolabs.ai
- Discord: https://discord.gg/bM52azW4ZD
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Papluca XLM-R (comparativa): https://huggingface.co/papluca/xlm-roberta-base-language-detection/tree/9865598389ca9d95637462f743f683b51d75b87b
- Meta fastText (comparativa): https://huggingface.co/facebook/fasttext-language-identification/tree/3af127d4124fc58b75666f3594bb5143b9757e78
- GlotLID (comparativa): https://huggingface.co/cis-lmu/glotlid/tree/3895306d5b941d8847d61ab162f68be3aac1964e
