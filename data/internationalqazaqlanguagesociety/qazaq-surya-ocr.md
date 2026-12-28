# InternationalQazaqLanguageSociety/Qazaq-Surya-OCR

## Resumen

Qazaq-Surya-OCR es un ajuste fino del modelo de OCR de páginas completas Datalab Surya OCR 2.5, desarrollado por la International Qazaq Language Society (Халықаралық «Қазақ тілі» қоғамы). Resuelve la lectura de páginas impresas en kazajo en dos sistemas de escritura: cirílico kazajo y töte zhazu, la escritura basada en árabe usada por la comunidad kazaja en China. El modelo recibe una imagen de página completa y devuelve los bloques de contenido en orden de lectura, cada uno con etiqueta de tipo, caja delimitadora y texto transcrito.

La relevancia principal está en el rendimiento sobre töte zhazu: según la model card, reduce los errores de palabra unas 13 veces respecto al Surya OCR 2.5 original en el mismo conjunto de 100 páginas de validación (0,51 % de WER frente a 6,59 %). El modelo tiene 689.356.864 parámetros, ocupa 2,8 GB en el repositorio y se distribuye en formato safetensors para la librería transformers, con soporte de la pipeline image-text-to-text y etiquetas de tipo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura en el Hub: qwen3_5; pipeline image-text-to-text) |
| Parametros totales | 689.356.864 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | kk (kazajo), en escritura cirilica y arabe (töte zhazu) |
| Licencia | openrail |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de datalab-to/surya-ocr-2.5 mediante ajuste fino (relación `finetune`). Surya OCR es un sistema de OCR de páginas completas que combina detección de layout con transcripción de texto; en este checkpoint la arquitectura interna no se detalla en la información disponible, aunque los metadatos del Hub la etiquetan como qwen3_5 y el pipeline como image-text-to-text. La salida sigue un formato estructurado con etiqueta de bloque, cuatro coordenadas sobre una rejilla de 0 a 1000 y el texto encerrado en etiquetas `<p>` con separadores `<br/>` para saltos de línea impresos.

El entrenamiento se realizó con dos fuentes de datos: para töte zhazu, 1.969 imágenes procedentes de la parte en escritura árabe del dataset público henrygagnier/kazakh-ocr, presentes en todas las rondas de entrenamiento; para cirílico kazajo, 17.185 páginas escaneadas de libros kazajos de una colección interna, con 2.455 páginas nuevas en cada ronda. Las imágenes de töte zhazu son generadas por ordenador, no escaneos reales. El modelo se entrenó y evaluó solo con texto impreso; no hubo entrenamiento con impresión antigua, escritura manuscrita, tablas, ni alfabeto latino kazajo. La model card no documenta si se emplearon RLHF, DPO u otras técnicas de ajuste por preferencias.

## Capacidades

- OCR de páginas completas impresas en kazajo cirílico y en töte zhazu (escritura árabe kazaja).
- Detección de layout con etiquetas de bloque: Text, List-Group, Section-Header, Page-Header, Page-Footer, Image, Caption y Footnote.
- Devolución de cajas delimitadoras (x0, y0, x1, y1) en rejilla normalizada de 0 a 1000 por página.
- Reconstrucción del orden de lectura de la página (97,6 % de acierto según la model card).
- Transcripción con preservación de saltos de línea impresos y guiones de final de línea.
- Lectura de texto contenido en tablas, aunque lo devuelve como bloques de texto independientes por celda, no como tabla estructurada.
- Sin modo conversacional general documentado, ni tool calling, ni capacidades de agente, ni visión más allá del OCR; la etiqueta `conversational` aparece en los tags del Hub pero no se detalla su uso.

## Casos de uso

- Digitalización de libros kazajos en cirílico: el modelo convierte escaneos de páginas de libros kazajos en texto con estructura de bloques y orden de lectura, aprovechando su entrenamiento sobre más de 17.000 páginas de libros escaneados y su WER del 0,91 % en cirílico.
- Transcripción de material kazajo en töte zhazu: para la comunidad kazaja de China, genera texto legible a partir de páginas impresas de este sistema de escritura con un WER del 0,61 % en 300 páginas de test, la pieza más diferenciada del modelo.
- Extracción de contenido para motores de búsqueda: al devolver bloques con etiquetas de tipo (encabezados, listas, pie de página), se puede indexar mejor el contenido jerárquico de libros y documentos.
- Construcción de corpus lingüísticos: el formato estructurado con cajas y etiquetas permite generar datasets alineados de imagen y texto para investigación en lenguas túrquicas.
- Digitalización de publicaciones periódicas y boletines: los bloques Page-Header y Page-Footer con los números de página y la estructura de bloques facilitan el recorte y el ensamblaje de documentos.
- Guardado y recuperación de archivo cultural: la colección en töte zhazu está menos cubierta por OCR comercial; este checkpoint ofrece una alternativa local y autogestionada para instituciones en la zona.
- Integración en pipelines de gestión documental: mediante el script `read_page.py` y la función `to_blocks`, se puede incorporar como paso OCR dentro de un flujo mayor de conversión a texto o PDF buscable.

## Benchmarks y rendimiento

Conjuntos de test no usados en entrenamiento:

| Conjunto de test | Paginas | WER | CER |
|---|---:|---:|---:|
| Töte zhazu | 300 | 0,61 % | 0,19 % |
| Kazakh Cyrillic | 1.000 | 0,91 % | 0,29 % |

Comparación con el modelo base en 100 páginas de validación por escritura:

| Modelo | Töte WER | Töte CER | Cirílico WER | Cirílico CER |
|---|---:|---:|---:|---:|
| Surya OCR 2.5 original | 6,59 % | 1,13 % | 2,75 % | 0,45 % |
| Qazaq-Surya-OCR | 0,51 % | 0,09 % | 1,04 % | 0,17 % |

Métricas de layout sobre las mismas 1.000 páginas de test en cirílico:

| Metrica | Resultado |
|---|---:|
| Bloques encontrados con solapamiento al menos del 50 % | 96,1 % |
| Bloques encontrados con etiqueta correcta | 97,6 % |
| Solapamiento medio de las cajas encontradas | 96,5 % |
| Páginas con orden de lectura correcto | 97,6 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 689.356.864 parámetros, en fp16 se estiman del orden de 1,4 GB de pesos más activaciones, aunque el repositorio ocupa 2,8 GB en total (pesos, procesador y ficheros auxiliares).
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño de pesos es previsible que quepa en GPU de consumo, pero no hay una lista oficial validada por el autor.
- Opciones de despliegue: la model card indica que se ejecutó únicamente con Transformers, con PyTorch, Pillow y transformers en versión inferior a 5.18 (probado con 5.16.1, por un fallo al cargar el tokenizador en versiones posteriores). No se ha probado con los servidores de inferencia del kit Surya. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qazaq-Surya-OCR | 689.356.864 | no disponible | WER 0,61 % (töte) y 0,91 % (cirílico) | openrail | Hugging Face (transformers) |
| Surya OCR 2.5 (base) | no disponible | no disponible | WER 6,59 % (töte) y 2,75 % (cirílico) en la validación del autor | no disponible | Hugging Face (datalab-to) |
| Otros modelos de OCR kazajo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo texto impreso: no se entrenó con impresión antigua, escritura manuscrita, tablas ni el alfabeto latino kazajo. En el único ejemplo manuscrito de töte descrito, el modelo cometió 21 errores de palabra de 58, frente a 31 del modelo base, pero es un ejemplo anecdótico de una página y un escritor, no un resultado de test.
- Las imágenes de töte zhazu son generadas por ordenador y las de test usan las mismas fuentes que las de entrenamiento, por lo que los resultados en imágenes reales de este sistema de escritura pueden ser peores.
- Las tablas se transcriben como bloques por celda, no como tablas; no es apto para reconstrucción de estructura tabular.
- El test de layout en töte zhazu es limitado: las imágenes contienen un párrafo cada una y no evalúan detectation de layout; las métricas de layout provienen solo de páginas en cirílico.
- El orden de las palabras y los signos puede sufrir errores tipográficos (se muestran ejemplos con confusión de caracteres en la propia model card); conviene validar formatos de puntuación en producción.
- Restricciones de licencia: la licencia es openrail; es necesario consultar el fichero LICENSE para conocer los términos exactos de uso comercial y las restricciones de producción.
- Dependencia de la versión de transformers: versiones 5.18 o superiores cargan mal el tokenizador según la model card; hay que fijar la versión.
- No ha sido validado en los servidores de inferencia de Surya, por lo que el despliegue en producción con ese toolkit puede requerir trabajo adicional.
- Sesgos: no se documentan sesgos explícitos; el corpus de entrenamiento se compone de libros internos y datos sintéticos, sin evaluación de equidad ni de dominio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/InternationalQazaqLanguageSociety/Qazaq-Surya-OCR
- Modelo base: https://huggingface.co/datalab-to/surya-ocr-2.5
- Dataset de töte zhazu: https://huggingface.co/datasets/henrygagnier/kazakh-ocr
- Incidencia de Transformers sobre el tokenizador: https://github.com/huggingface/transformers/issues/50902
