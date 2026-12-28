# moshe-kraft/Soncino_Mini

## Resumen

Soncino_Mini es un modelo de OCR especializado en libros hebreos impresos antiguos, tanto en escritura cuadrada como en escritura Rashi. Lo desarrolla moshe-kraft como un ajuste fino (finetune) de Surya OCR 2.5 de Datalab y se distribuye con 689 millones de parámetros en formato safetensors dentro del ecosistema transformers. El nombre rinde homenaje a la familia Soncino, que imprimió la primera Biblia hebrea completa en 1488.

El modelo resuelve un problema concreto: la digitalización fiable de impresos rabínicos históricos, un dominio donde los OCR generalistas cometen numerosos errores por la tipografía, el desgaste del papel y la mezcla de escrituras cuadrada y Rashi. Frente a su modelo base, reduce el error de caracteres (CER) del 15,80 % al 11,42 % en el conjunto de evaluación del autor. Su arquitectura es image-text-to-text con etiquetas think, y devuelve bloques con etiqueta, caja delimitadora (escala 0-1000) y texto, lo que facilita la reconstrucción del orden de lectura en páginas a dos columnas.

Es relevante ahora porque demuestra que un ajuste fino selectivo (solo el modelo de lenguaje, con el codificador visual congelado) sobre unas 3.400 páginas escaneadas puede mejorar de forma sustancial la transcripción de patrimonio hebreo impreso, con despliegue directo en vLLM o transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Image-text-to-text multimodal (codificador visual + modelo de lenguaje tipo Qwen 3.5, según tag `qwen3_5`) |
| Parametros totales | 689.356.864 (~689 M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 24.576 tokens en la configuración vLLM recomendada (`--max-model-len 24576`); no se declara la ventana nativa |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; vLLM lo sirve sin cuantizar por defecto) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | OpenRAIL (AI Pubs OpenRAIL-M modificada, la misma de Surya OCR 2.5) |
| Formato de pesos | safetensors (repo de 1,4 GB) |

## Arquitectura y entrenamiento

Soncino_Mini es un fine-tune de Surya OCR 2.5. Solo se entrenó el modelo de lenguaje; el codificador visual quedó sin cambios. El modelo base pertenece a la familia multimodal de Qwen 3.5 (tag `qwen3_5`), con 689 millones de parámetros en los pesos. La entrada es una imagen de página más un prompt fijado en `soncino.py`; la salida son bloques con etiqueta (por ejemplo `<|Text|>` o `<|Page-Header|>`), caja en escala 0-1000 y texto entre etiquetas `<p>`, con etiquetas think propias del modelo.

El ajuste fino se realizó sobre unas 3.400 páginas escaneadas de 176 libros rabínicos, con 375 páginas de 20 libros distintos reservadas para validación. El texto objetivo procede de ediciones digitales corregidas de la Biblioteca Dicta, alineadas con los escaneos. No se menciona uso de RLHF, DPO ni otros métodos de alineación. La inferencia de referencia se ejecutó con vLLM 0.25.1 a temperatura 0.

## Capacidades

- OCR de libros hebreos impresos antiguos en escritura cuadrada y en escritura Rashi.
- Salida estructurada por bloques: etiqueta de tipo de bloque, caja delimitadora en escala 0-1000 y texto.
- Reconstrucción del orden de lectura mediante `to_text`, que coloca la columna derecha antes de la izquierda.
- Filtrado de títulos corrientes y números de página al usar `to_text`.
- Conversión a texto plano y extracción de bloques con etiquetas y cajas mediante `blocks`.
- Procesamiento de una página por petición con imágenes redimensionadas mediante `fit` (min_pixels 3136, max_pixels 6.291.456).
- Soporte de despliegue en transformers (`AutoModelForImageTextToText`) y en vLLM.
- Sin soporte declarado de tool calling, agentes, matemáticas, código ni otros idiomas distintos del hebreo.

## Casos de uso

- Digitalización de bibliotecas rabínicas históricas: el modelo transcribe páginas escaneadas de impresos con escritura cuadrada y Rashi con un CER del 11,42 % en el conjunto de evaluación, adecuado como primera pasada antes de corrección humana.
- Reconstrucción de ediciones del siglo XV-XIX: al devolver etiquetas de bloque y cajas, permite separar encabezados, texto y comentarios, útil para publicar transcripciones estructuradas de incunables hebreos.
- Procesamiento por lotes con vLLM: para digitalizaciones masivas, se sirve con `--max-model-len 24576` y una página por petición, reduciendo el coste respecto a una transcripción manual.
- Extracción de texto para motores de búsqueda interno: la salida plana de `to_text` sin títulos corrientes ni números de página alimenta índices de búsqueda sobre fondos hebreos antiguos.
- Investigación filológica: el formato de bloques con etiquetas y cajas facilita localizar comentarios frente al texto principal en maquetas a dos columnas.
- Prototipos de investigación sobre OCR histórico: al ser un modelo de 689 M parámetros y 1,4 GB, cabe en una sola GPU de consumo para pruebas y experimentos de ajuste adicional.
- Validación de calidad de escaneos: la comparación entre CER cuadrada (7,19 %) y Rashi (13,38 %) sirve para priorizar qué páginas requieren revisión manual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark Historical Hebrew Print OCR (31 páginas, config `pages`, split `test`). No verificados (`verified: false`). CER sobre letras hebreas; menor es mejor.

| Metrica | Surya OCR 2.5 | Soncino_Mini |
|---|---:|---:|
| Todas las páginas | 15,80 % | **11,42 %** |
| Escritura Rashi (16 páginas) | 19,28 % | **13,38 %** |
| Escritura cuadrada (15 páginas) | 8,27 % | **7,19 %** |
| Mediana de página | 6,02 % | **3,64 %** |
| Todas las páginas con columnas ordenadas por las cajas | – | **7,51 %** |

El benchmark fue creado por el autor del modelo y ninguno de sus libros está en los datos de entrenamiento. El resultado de una página puede variar entre ejecuciones: una segunda pasada de los archivos publicados dio 9,98 % en todas las páginas y 6,08 % con columnas ordenadas; la tabla y el leaderboard mantienen la primera ejecución.

## Requisitos de hardware

- VRAM estimada: 689 M parámetros en bfloat16 suponen del orden de 1,4 GB de pesos; con caché KV para 24.576 tokens y procesamiento de imágenes, se recomienda reservar entre 4 y 8 GB según los límites de píxeles (hasta 6.291.456 por imagen).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 y similares. A100, H100 o L40S para despliegues con muchas páginas concurrentes.
- vLLM: `vllm serve moshe-kraft/Soncino_Mini --max-model-len 24576 --mm-processor-kwargs '{"min_pixels": 3136, "max_pixels": 6291456}'`; fue la configuración usada para evaluar el modelo (vLLM 0.25.1, temperatura 0).
- transformers: requiere `transformers>=5.12,<5.18` (versiones 5.18 o posteriores cargan mal el tokenizador), además de `accelerate`, `torchvision` y `pillow`.
- Latencia y throughput: no disponibles de forma numérica. El autor indica que vLLM es más rápido para muchas páginas, sin cifras concretas.
- Límite de generación recomendado: `max_new_tokens=12288` con `do_sample=False` en el ejemplo oficial, para evitar bucles de repetición en páginas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (páginas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soncino_Mini | 689 M | 24.576 tokens (config vLLM) | 11,42 % | OpenRAIL (AI Pubs) | Hugging Face, transformers y vLLM |
| Surya OCR 2.5 | No disponible en la información | No disponible | 15,80 % | OpenRAIL (AI Pubs) | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no hay en la información proporcionada otros modelos de OCR histórico hebreo ni sus resultados.

## Limitaciones y advertencias

- En páginas a dos columnas el modelo a veces lee primero la columna izquierda; `to_text` corrige el orden usando las cajas.
- Las cajas son menos fiables que el texto: en 6 de las 31 páginas del benchmark, dos bloques recibieron la misma caja.
- Errores frecuentes por letras visualmente parecidas: ב/כ, ח/ת, ד/ר, ו/י, ט/ע. El resultado suele ser una palabra hebrea válida, de modo que un corrector ortográfico no lo detectará.
- Páginas densas y de baja resolución degradan la calidad: las peores páginas del benchmark tienen un CER del 20-28 %.
- Puede entrar en bucles de repetición en páginas largas; hay que fijar un límite de longitud de salida.
- Solo se entrenó y evaluó en libros rabínicos impresos: manuscritos, texto vocalizado, documentos modernos y otros idiomas no fueron probados.
- Los resultados varían entre ejecuciones (11,42 % y 9,98 % en dos pasadas sobre las mismas páginas).
- Licencia: gratuita para investigación, uso personal y empresas con menos de 5 millones de dólares de ingresos y de financiación. Prohibido su uso por quien ofrezca un producto que compita con Datalab. Las restricciones del apéndice A se aplican al usuario y a sus clientes.
- El modelo no está hecho ni respaldado por Datalab.
- Requiere `transformers` anterior a 5.18: versiones posteriores cargan mal el tokenizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moshe-kraft/Soncino_Mini
- Demo (Space): https://huggingface.co/spaces/moshe-kraft/Soncino_Mini
- Leaderboard del benchmark: https://huggingface.co/spaces/moshe-kraft/historical-hebrew-print-ocr
- Dataset del benchmark: https://huggingface.co/datasets/moshe-kraft/historical-hebrew-print-ocr
- Modelo base (Surya OCR 2.5): https://huggingface.co/datalab-to/surya-ocr-2.5
- Script de soporte: `soncino.py` en el repositorio del modelo
- Biblioteca Dicta (fuente del texto objetivo): https://library.dicta.org.il
- Licencia: `LICENSE` en el repositorio del modelo (AI Pubs OpenRAIL-M modificada)
