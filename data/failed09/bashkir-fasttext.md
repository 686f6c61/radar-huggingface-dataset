# failed09/bashkir-fasttext

## Resumen

Bashkir FastText Word Embeddings (300d, Mini Beta) es un conjunto de vectores de palabras estáticos para el idioma baskir (`ba`), desarrollado por el usuario failed09 y publicado en Hugging Face bajo licencia Apache-2.0. No es un modelo generativo ni un transformer: se trata de un modelo FastText con arquitectura skip-gram y subpalabras de caracteres, entrenado sobre un corpus monolingüe en baskir, que produce representaciones densas de 300 dimensiones para palabras y formas morfológicas. Su propósito es servir como base para búsqueda semántica, herramientas léxicas y procesamiento de lenguaje natural ligero en una lengua túrquica de bajos recursos.

La relevancia del modelo reside en su tamaño: 17,01 MB tras aplicar cuantización por producto (product quantization) con codebooks en FP16, lo que permite ejecutarlo en CPU, dispositivos móviles y entornos edge sin GPU. La release es una versión "beta" derivada del modelo completo de 300 dimensiones, con vocabulario podado a las 50.000 palabras y 100.000 subpalabras más frecuentes, conservando la capacidad de sintetizar vectores para formas no vistas (OOV) gracias a los n-gramas de caracteres de longitud 3 a 6.

El modelo no incluye el artefacto completo ni la exportación de vectores de texto; solo se distribuye el binario cuantizado `bashkir_fasttext_300d_mini.bin`, junto con `config.json`, `META.json`, `LICENSE` y `SHA256SUMS`. Está pensado como componente diagnóstico y de bajo coste dentro de un ecosistema más amplio de herramientas para el baskir, que incluye un detector de idioma multiclase y un índice de frecuencias léxicas del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastText skip-gram con subpalabras de caracteres (n-gramas 3–6) |
| Parametros totales | no disponible (modelo de embeddings, no red neuronal profunda con parámetros declarados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vectores de palabras; no procesa secuencias con ventana de contexto) |
| Tipos de cuantizacion | Product Quantization (PQ) con codebooks FP16; exportación a `.bin` mediante `compress-fasttext` |
| Idiomas soportados | baskir (`ba`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `compress-fasttext` / Gensim-compatible (`.bin`) |
| Dimension de embedding | 300 |
| Vocabulario activo | top 50.000 palabras y top 100.000 n-gramas de subpalabras |
| Soporte OOV | sí, vectores sintetizados para formas y sufijos no vistos |
| Tamano del artefacto | 17,01 MB |
| Runtime | CPU; no requiere GPU |
| Version | v0.1-beta |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastText en modalidad skip-gram con información de subpalabras, una variante de word2vec que representa cada palabra como la suma de los vectores de sus n-gramas de caracteres (de 3 a 6 caracteres). Esta decisión es especialmente adecuada para el baskir, una lengua túrquica con morfología aglutinante y alta productividad sufijal: permite relacionar una raíz con sus formas flexionadas, como `мәктәп` → `мәктәптәр` → `мәктәптәребеҙҙә`, y generar vectores para formas nunca vistas durante el entrenamiento. La tokenización aplica normalización Unicode NFC preservando las 9 letras específicas del baskir.

El pipeline de entrenamiento descrito en la model card consta de cuatro pasos: tokenización Unicode NFC del corpus monolingüe limpio, entrenamiento skip-gram de 300 dimensiones con n-gramas de caracteres 3–6, poda del vocabulario a las 50.000 palabras y 100.000 subpalabras más frecuentes, y exportación con cuantización por producto (PQ FP16) al binario compacto. El tamaño del corpus, la fuente concreta y los hiperparámetros de entrenamiento no se detallan en la información disponible; la model card indica que están registrados en `config.json`, pero no se proporciona su contenido. No se menciona el uso de RLHF, DPO ni ajuste supervisado, lo cual es coherente con un modelo de embeddings estáticos entrenado de forma no supervisada.

## Capacidades

- Extracción de características y generación de embeddings de palabras de 300 dimensiones para baskir.
- Representación de formas morfológicas y sufijos no vistos mediante subpalabras (soporte OOV).
- Cálculo de similitud semántica entre palabras (`model.similarity`).
- Búsqueda de vecinos semánticos más cercanos (`model.most_similar`).
- Base para búsqueda semántica y recuperación léxica en baskir.
- Base para corrección ortográfica y herramientas de diccionario, combinada con listas canónicas y frecuencias.
- Ejecución en CPU, móvil y dispositivos edge sin GPU.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento; no es un modelo generativo.
- Capacidad multilingüe limitada al baskir; no se declaran otros idiomas.

## Casos de uso

- Búsqueda semántica en baskir: indexar documentos o artículos y recuperar los más similares a una consulta calculando similitud coseno entre embeddings de palabras o promedios de vectores, aprovechando la ventana de vocabulario y el soporte OOV para consultas con formas flexionadas.
- Corrección ortográfica y sugerencia de palabras: dado un término mal escrito, generar candidatos por vecindad en el espacio de embeddings y reordenarlos con el índice de frecuencias del autor (`failed09/bashkir-frequency-index`) para priorizar formas canónicas.
- Herramientas de diccionario y tesauros: construir listas de sinónimos o relacionados semánticos a partir de `most_similar`, validando manualmente los resultados antes de publicarlos, tal como advierte la model card.
- Normalización y análisis morfológico ligero: agrupar formas flexionadas de una misma raíz mediante la similitud de subpalabras, útil en pipelines de etiquetado o lematización aproximada.
- Filtrado previo en pipelines multilingües: combinado con el detector de idioma `failed09/bashkir-lid-multiclass`, separar texto en baskir, tártaro y ruso antes de aplicar procesamiento basado en embeddings.
- Procesamiento en dispositivos con recursos limitados: desplegar búsqueda léxica o sugerencias en aplicaciones móviles o sistemas embebidos gracias a los 17 MB del binario y a la inferencia solo en CPU.
- Experimentación académica en lenguas de bajos recursos: usar los vectores como baseline o componente en estudios de morfología computacional túrquica, con la cautela de que se trata de una release beta de diagnóstico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que pruebas de estrés independientes mostraron un comportamiento sólido en morfología y OOV, y que las variantes completa y compacta produjeron resultados casi idénticos, pero no se aportan métricas numéricas ni conjuntos de evaluación estandarizados.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU y ocupa 17,01 MB en disco.
- Memoria RAM: no se especifica, pero el tamaño del artefacto y el vocabulario podado sugieren un consumo del orden de decenas de megabytes al cargar el modelo en memoria.
- GPU recomendadas: no aplica; no hay soporte GPU declarado.
- Cabe en cualquier GPU de consumo, pero no la necesita; también cabe en dispositivos móviles y edge.
- Opciones de despliegue: `compress-fasttext` (carga mediante `CompressedFastTextKeyedVectors.load`), Gensim-compatible; descarga vía `huggingface_hub`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension | Idiomas | Licencia | Tamano | Disponibilidad |
|---|---|---|---|---|---|---|
| failed09/bashkir-fasttext | FastText skip-gram con subpalabras, cuantizado PQ | 300 | baskir | Apache-2.0 | 17,01 MB | Hugging Face |
| facebook/fasttext-ba-vectors | FastText oficial de Facebook | no disponible en la información | baskir | no disponible en la información | no disponible en la información | Hugging Face |
| failed09/bashkir-lid-multiclass | Clasificador de idioma (tarea distinta) | no aplica | baskir, tártaro, ruso | no disponible en la información | no disponible en la información | Hugging Face |

La model card cita `facebook/fasttext-ba-vectors` como baseline generalista útil, pero no ofrece una comparación cuantitativa de rendimiento entre ambos. No se dispone de datos de otros modelos comparables de embeddings para baskir en la información proporcionada.

## Limitaciones y advertencias

- Es una release beta de diagnóstico, no un benchmark lingüístico estandarizado; los resultados deben validarse antes de usarse en producción.
- Los corpus web de origen pueden contener vocabulario prestado, nombres extranjeros, términos técnicos, errores de OCR y tokens concatenados.
- Las consultas de vecinos más cercanos pueden devolver titulares concatenados o compuestos con guiones procedentes del texto fuente.
- Las puntuaciones de similitud son estimaciones basadas en embeddings, no juicios humanos.
- Se recomienda combinar el modelo con datos de frecuencia, listas de palabras canónicas y filtrado de idioma en diccionarios, correctores ortográficos y pipelines de producción.
- Cobertura limitada al baskir; no hay soporte declarado para otros idiomas.
- La licencia Apache-2.0 cubre el modelo y el código de la release, pero no reclama la propiedad de los textos fuente; los derechos y condiciones de los materiales de entrenamiento subyacentes siguen aplicándose.
- No se distribuye el modelo completo ni la exportación de vectores de texto, solo el binario cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/failed09/bashkir-fasttext
- Licencia: https://huggingface.co/failed09/bashkir-fasttext/blob/main/LICENSE
- Configuración: https://huggingface.co/failed09/bashkir-fasttext/blob/main/config.json
- Baseline oficial de Facebook: https://huggingface.co/facebook/fasttext-ba-vectors
- Detector de idioma relacionado: https://huggingface.co/failed09/bashkir-lid-multiclass
- Índice de frecuencias relacionado: https://huggingface.co/datasets/failed09/bashkir-frequency-index
