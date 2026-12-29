# ahmedashraaff/SKU-Gemma-300M

## Resumen
SKU-Gemma-300M es un encoder de frases derivado de google/embeddinggemma-300m, ajustado por ahmedashraaff para la resolucion de entidades y el emparejamiento de productos (SKU matching) en catalogos en ingles, con enfasis en hardware informatico. El modelo transforma titulos de producto en embeddings normalizados y se utiliza para recuperar candidatos que luego se revisan antes de fusionar registros.

Se trata de un fine-tuning completo de todas las capas con una perdida de ranking de negativos multiples enmascarada, entrenado sobre 6.350 ejemplos positivos limpios del conjunto WDC Computers (WDC Products). Su utilidad practica es directa: sustituye heuristicas de coincidencia textual (TF-IDF, n-gramas de caracteres) por similitud semantica, mejorando el Recall@1 de 44,9% a 69,4% en WDC Computers y de 73,3% a 93,7% en el subconjunto Hardware.

El modelo es relevante por su tamano reducido (300M de parametros en la base) y las exportaciones compactas disponibles (ONNX INT8/INT4 y GGUF), que permiten ejecutarlo en CPU. Es un caso de uso especializado, no un modelo generativo: asigna vectores, no genera texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (gemma3_text) con pooling por media y proyecciones |
| Parametros totales | 300M (modelo base google/embeddinggemma-300m; recuento no verificado en el repositorio) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible como maxima del modelo; en entrenamiento y uso exportado se trunca a 128 tokens |
| Tipos de cuantizacion | ONNX INT8 (dinamica), ONNX INT4 (cuantizacion por bloques), GGUF F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma |
| Formato de pesos | Sentence Transformers (safetensors), ONNX, GGUF |

## Arquitectura y entrenamiento
El modelo reutiliza el encoder gemma3_text de embeddinggemma-300m y aplica pooling por media seguido de proyeccion para generar embeddings de frases. Se anade un prompt simetrico propio al encoder guardado (por defecto "sku" en la libreria Sentence Transformers, aunque en los ejemplos de exportacion aparece como "task: sentence similarity | query: "), que debe anteponerse exactamente una vez a ambos titulos.

El ajuste fino cubre todas las capas y emplea una perdida de ranking de negativos multiples enmascarada (masked multiple-negatives ranking loss), con negativos minados y conflictos sinteticos de capacidad (por ejemplo, 500GB frente a 1TB). Se entrenaron 6.350 positivos de WDC Computers con tamano de lote 16, tasa de aprendizaje 2e-05 y longitud maxima de 128 tokens. El checkpoint seleccionado corresponde a la epoca 5 de la ejecucion E4, con 850 negativos sustituidos por conflictos sinteticos de capacidad; la seleccion se hizo con la F1 de validacion de la categoria Computers. El umbral de coseno 0.7008 maximizo la F1 de validacion en WDC Computers.

## Capacidades
- Extraccion de embeddings de titulos de producto en ingles para similitud semantica.
- Emparejamiento de SKU y resolucion de entidades entre catalogos con denominaciones heterogeneas.
- Deteccion de conflictos de capacidad (p. ej. 500 GB frente a 1 TB, 500GB frente a 1 TB) gracias a los negativos sinteticos.
- Enfasis especial en hardware informatico (SSD, componentes) segun la evaluacion MaDI hardware.
- Recuperacion de candidatos para revision humana antes de fusionar registros.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso
- Deduplicacion de catalogo de e-commerce: se generan embeddings de todos los titulos y se ordenan por similitud de coseno; los pares por encima del umbral calibrado (por defecto 0.7008) se envian a revision humana antes de fusionar fichas.
- Sugerencia de candidatos en busqueda interna: a partir de un titulo del proveedor, se recuperan los N vecinos mas cercanos del catalogo propio para revisar capacidad, numero de pieza del fabricante y tamano de lote.
- Conciliacion de inventario entre proveedores y ERP: se comparan descripciones de facturas y albaranes con el catalogo maestro usando similitud semantica en lugar de coincidencia exacta de cadenas.
- Deteccion de duplicados en ingestion de feeds: el pipeline descarta o marca como sospechosos los articulos nuevos que superan el umbral con registros existentes.
- Control de variantes de capacidad: los negativos sinteticos permiten distinguir variantes como "SN580 500GB" y "SN580 1TB", reduciendo falsos positivos duros (10,6% frente al 48,6% de TF-IDF).
- Indexacion de catalogos de hardware para recuperacion semantica: se sirve via Text Embeddings Inference o ONNX Runtime y se consulta con un vector por titulo.
- Despliegue en CPU sin GPU: con ONNX-INT8 (310,4 MB) se logran 81,3 titulos/s en un Xeon a 2,20 GHz con 4 hilos, lo que permite procesar catalogos de decenas de miles de SKU en minutos.
- Evaluacion offline de pipelines de matching: se recalibra el umbral con el conjunto de validacion propio y se comparan recall y falsos positivos.

## Benchmarks y rendimiento

| Ejecucion | WDC R@1 | Hardware R@1 | Hardware F1 | Falsos positivos duros | Victorias en variantes |
|---|---:|---:|---:|---:|---:|
| TF-IDF (n-gramas de caracteres) | 44,9% | 73,3% | 68,6% | 48,6% | 0/8 |
| E0 (encoder original) | 61,1% | 87,0% | 70,1% | 15,8% | 4/8 |
| E4 (modelo final) | 69,4% | 93,7% | 82,2% | 10,6% | 7/8 |

| Build | MB | Titulos/s | Coseno frente a FP32 | WDC R@1 | Hardware R@1 | Falsos positivos duros | Victorias en variantes |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sentence Transformers | 1269,6 | 34,4 | 1,0000 | 69,4% | 93,7% | 10,6% | 7/8 |
| ONNX-INT8 | 310,4 | 81,3 | 0,9864 | 70,7% | 93,3% | 10,1% | 7/8 |
| ONNX-INT4 | 174,6 | 39,7 | 0,9744 | 69,9% | 93,3% | 11,2% | 6/8 |
| GGUF-F16 | 621,9 | 28,5 | 1,0000 | 69,4% | 93,7% | 10,6% | 7/8 |
| GGUF-Q8_0 | 333,6 | 21,9 | 0,9998 | 69,8% | 93,7% | 10,5% | 7/8 |
| GGUF-Q5_K_M | 250,0 | 24,2 | 0,9971 | 69,9% | 93,7% | 10,4% | 7/8 |
| GGUF-Q4_K_M | 239,0 | 26,4 | 0,9910 | 69,8% | 93,7% | 10,7% | 6/8 |

Notas de evaluacion: WDC Products usa 500 candidatos y el split de 80% corner-case y 100% no visto; MaDI hardware usa 50 candidatos por comparacion de origen y deriva de WDC. Las puntuaciones de recuperacion promedian ambas direcciones. La tasa de falsos positivos duros se calcula con 3.000 negativos duros etiquetados de WDC. Las victorias en variantes corresponden a ocho diagnosticos escritos manualmente. Las mediciones de tiempo se hicieron en un Intel Xeon CPU a 2,20 GHz con 4 hilos, 3.036 titulos unicos en lotes ordenados por longitud de hasta ocho, excluyendo arranque y tokenizacion, y con sobrecarga HTTP en GGUF.

## Requisitos de hardware
- VRAM estimada: el modelo cabe holgadamente en los 8 GB de una GPU de consumo; el build Safetensors de 1.269,6 MB ocupa aproximadamente 1,3 GB en FP32, por debajo de los 2 GB de VRAM si se carga en GPU.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente; no se requieren A100 ni H100. Funciona igualmente en CPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4070 o RTX 4090, aunque el rendimiento en CPU ya es alto para este tamano.
- Opciones de despliegue: Sentence Transformers, ONNX Runtime (INT8/INT4 comprobado con version 1.32.0), llama.cpp para GGUF, Text Embeddings Inference segun las etiquetas del repositorio.
- Latencia y throughput medidos: 81,3 titulos/s con ONNX-INT8 y 34,4 titulos/s con Sentence Transformers en Xeon a 2,20 GHz con 4 hilos; GGUF entre 21,9 y 28,5 titulos/s.
- Nota de formato: el tamano del archivo de pesos no es identico al recuento de parametros; el recuento de parametros del repositorio no esta verificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKU-Gemma-300M (este) | 300M (base, no verificado) | truncado a 128 tokens en uso exportado | SKU matching, hardware, ingles | Gemma | Hugging Face, ONNX, GGUF |
| google/embeddinggemma-300m | 300M | no disponible en la informacion | Embeddings generales multilingues | Gemma | Hugging Face |
| TF-IDF (n-gramas de caracteres) | no aplica | no aplica | Matching lexico | no aplica | Librerias estandar |

Frente a su modelo base, SKU-Gemma-300M eleva el Recall@1 en WDC Computers de 61,1% (E0) a 69,4% (E4) y reduce los falsos positivos duros de 15,8% a 10,6% en el mismo dominio. No se dispone de comparativas con otros modelos de matching especializados en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgo de dominio: entrenado exclusivamente con WDC Computers y centrado en hardware informatico; su rendimiento en otras categorias (moda, alimentacion, etc.) no esta medido.
- Solo ingles: el modelo declara un unico idioma (en).
- Truncamiento a 128 tokens: los titulos mas largos se recortan, lo que puede perder informacion relevante de la descripcion.
- Solapamiento de datos: los productos de entrenamiento y test de WDC Computers se solapan; se excluyeron titulos externos por texto normalizado exacto, pero pueden existir alias solapados. Las puntuaciones pueden diferir de catalogos reales.
- Etiquetas debiles: las anotaciones de WDC pueden fusionar variantes distintas, de modo que el modelo puede heredar errores de etiquetado.
- Umbral calibrado en un dominio concreto: el valor 0.7008 se ajusto en WDC Computers y debe recalibrarse en el catalogo propio.
- Uso de prompt: el prefijo debe aplicarse exactamente una vez a ambos titulos; en exportaciones ONNX y GGUF la tokenizacion corre a cargo del usuario con el tokenizer del repositorio, incluyendo tokens especiales.
- Licencia Gemma: existen terminos y condiciones de uso especificos que deben revisarse antes de un despliegue comercial.
- Riesgo de falsos positivos en conflictos de capacidad: la tasa de falsos positivos duros es del 10,6%, por lo que se recomienda revision humana antes de fusionar registros.
- Repositorio con metricas de comunidad nulas (0 descargas, 0 likes) y creacion muy reciente; conviene validar la reproducibilidad de los resultados en un entorno propio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ahmedashraaff/SKU-Gemma-300M
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset WDC Products en Hugging Face: https://huggingface.co/datasets/wdc/products-2017
- Web Data Commons WDC Products: https://webdatacommons.org/largescaleproductcorpus/wdc-products/
- MaDI-Bench (hardware): https://wbsg-uni-mannheim.github.io/MaDI-Bench/
- llama.cpp: https://github.com/ggml-org/llama.cpp/tree/7635c1fd4ea1183536bbef
- ONNX-INT8: https://huggingface.co/ahmedashraaff/SKU-Gemma-300M/resolve/main/onnx/model_int8.onnx
- ONNX-INT4: https://huggingface.co/ahmedashraaff/SKU-Gemma-300M/resolve/main/onnx/model_int4.onnx
- GGUF-F16: https://huggingface.co/ahmedashraaff/SKU-Gemma-300M/resolve/main/gguf/SKU-Gemma-300M-F16.gguf
- GGUF-Q8_0: https://huggingface.co/ahmedashraaff/SKU-Gemma-300M/resolve/main/gguf/SKU-Gemma-300M-Q8_0.gguf
- GGUF-Q5_K_M: https://huggingface.co/ahmedashraaff/SKU-Gemma-300M/resolve/main/gguf/SKU-Gemma-300M-Q5_K_M.gguf
- GGUF-Q4_K_M: https://huggingface.co/ahmedashraaff/SKU-Gemma-300M/resolve/main/gguf/SKU-Gemma-300M-Q4_K_M.gguf
