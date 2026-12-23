# moshe-kraft/Soncino_Mini

## Resumen

Soncino_Mini es un modelo de OCR especializado en libros hebreos impresos antiguos, desarrollado por el usuario de Hugging Face moshe-kraft como un fine-tune de Surya OCR 2.5 de Datalab. Con 689 millones de parametros, el modelo esta disenado para transcribir paginas escaneadas en escritura hebrea cuadrada y en escritura Rashi (la tipografia cursiva utilizada en textos rabinicos clasicos), un nicho que los modelos OCR generalistas cubren con una tasa de error notablemente mayor.

El modelo toma como entrada una imagen de pagina y devuelve texto estructurado en bloques con etiquetas, coordenadas (en escala 0-1000) y contenido textual, lo que facilita la reconstruccion del orden de lectura en paginas de doble columna. Su nombre homenajea a la familia Soncino, que imprimio la primera Biblia hebrea completa en 1488.

Es relevante porque aborda un problema poco atendido: la digitalizacion de corpus rabinicos historicos impresos, donde la variabilidad tipografica, el desgaste del papel y la mezcla de escrituras cuadrada y Rashi degradan gravemente el rendimiento de los OCR convencionales. El modelo se distribuye bajo licencia OpenRAIL-M modificada de AI Pubs, con restricciones comerciales especificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (image-text-to-text) basada en Surya OCR 2.5; solo el modelo de lenguaje fue fine-tuneado, el codificador visual permanece sin cambios |
| Parametros totales | 689.356.864 (~689 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 24.576 tokens en despliegue con vLLM (`--max-model-len 24576`); `max_new_tokens` recomendado de 12.288 |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones GGUF o AWQ) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | OpenRAIL-M modificada de AI Pubs (misma que Surya OCR 2.5) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

Soncino_Mini hereda la arquitectura de Surya OCR 2.5: un modelo multimodal de tipo image-text-to-text que combina un codificador visual con un modelo de lenguaje que genera la transcripcion estructurada. El fine-tuning se aplico unicamente al modelo de lenguaje; el codificador visual no fue modificado respecto al modelo base. La generacion se realiza con decodificacion determinista (`do_sample=False`, temperatura 0 en vLLM) y un prompt especifico incluido en `soncino.py`.

El entrenamiento utilizo aproximadamente 3.400 escaneos de paginas procedentes de 176 libros rabinicos, con 375 paginas de 20 libros adicionales reservadas para validacion. El texto objetivo proviene de ediciones digitales revisadas de la Dicta Library, alineadas con los escaneos. El modelo base es `datalab-to/surya-ocr-2.5`. No se documenta el uso de RLHF, DPO ni datos sinteticos. Los cambios respecto al modelo base se limitan a los pesos del modelo de lenguaje en `model.safetensors` y a la incorporacion de `soncino.py` y la model card.

## Capacidades

- OCR de libros hebreos impresos antiguos en escritura cuadrada y en escritura Rashi.
- Salida estructurada por bloques: cada bloque incluye etiqueta (por ejemplo `<|Page-Header|>` o `<|Text|>`), caja delimitadora en escala 0-1000 y texto en HTML (`<p>...</p>`).
- Reconstruccion del orden de lectura en paginas de doble columna mediante la funcion `to_text` de `soncino.py`, que coloca la columna derecha antes de la izquierda.
- Extraccion de texto plano sin titulos de pagina ni numeracion mediante `to_text(raw)`.
- Acceso a etiquetas, cajas y textos por separado mediante `blocks(raw)`.
- Procesamiento de imagenes con redimensionado controlado (`fit`) y rango de pixeles configurable (min_pixels 3136, max_pixels 6.291.456).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de OCR, no un asistente conversacional general.
- Capacidad multilingue limitada al hebreo; no se han probado otros idiomas.

## Casos de uso

- Digitalizacion de corpus rabinicos historicos: el modelo transcribe paginas escaneadas de libros impresos antiguos en escritura cuadrada y Rashi con un CER medio del 11,44 %, frente al 15,81 % del modelo base, lo que lo hace adecuado para proyectos de preservacion digital de bibliotecas judaicas.
- Construccion de bibliotecas digitales de texto completo: procesando lotes de paginas con vLLM y `to_text`, se obtiene texto plano indexable para motores de busqueda academica sobre literatura rabinica.
- Investigacion academica en estudios judaicos: investigadores pueden obtener transcripciones de ediciones historicas para analisis textual, busqueda de citas y comparacion de variantes entre ediciones.
- Reconstruccion de paginas de doble columna: la combinacion de cajas delimitadoras y `to_text` permite reordenar columnas correctamente, reduciendo el CER del 11,44 % al 7,53 % en el benchmark del autor.
- Control de calidad de ediciones digitales existentes: comparando la salida del OCR con ediciones revisadas de la Dicta Library se pueden detectar discrepancias y priorizar paginas para revision humana.
- Extraccion de regiones especificas: la salida etiquetada por bloques (cabeceras, texto) permite filtrar titulos de pagina y numeracion, o aislar unicamente el cuerpo de texto para pipelines posteriores.
- Procesamiento por lotes con vLLM: el autor documenta el despliegue con vLLM 0.25.1 y temperatura 0 para procesar muchas paginas con mayor velocidad que la inferencia con Transformers.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el benchmark Historical Hebrew Print OCR (31 paginas, conjunto de test; CER sobre letras hebreas, menor es mejor). Ningun libro del benchmark esta en los datos de entrenamiento. Los resultados no estan verificados de forma independiente (`verified: false`).

| Metrica | Surya OCR 2.5 | Soncino_Mini |
|---|---:|---:|
| CER, todas las paginas | 15,81 % | 11,44 % |
| CER, escritura Rashi (16 paginas) | 19,30 % | 13,40 % |
| CER, escritura cuadrada (15 paginas) | 8,29 % | 7,20 % |
| CER, pagina mediana | 6,02 % | 3,64 % |
| CER, todas las paginas con columnas ordenadas por las cajas del modelo | – | 7,53 % |

Nota del autor: el resultado de una pagina puede variar entre ejecuciones. Una segunda ejecucion de los archivos publicados dio 10,00 % en todas las paginas y 6,09 % con las columnas ordenadas; la tabla y el leaderboard conservan la primera ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: con 689 M de parametros en bfloat16, los pesos ocupan aproximadamente 1,4 GB; sumando el codificador visual, el procesador de imagenes y las cache KV para 24.576 tokens de contexto, se estima un rango de 3-6 GB de VRAM (estimacion propia, no documentada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el autor ejecuta el ejemplo con `cuda` sin especificar modelo de GPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: Transformers (con `transformers>=5.12,<5.18`, `accelerate`, `torchvision` y `pillow`) y vLLM 0.25.1 (documentado por el autor con `--max-model-len 24576` y `--mm-processor-kwargs`). No se documentan despliegues con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que vLLM es mas rapido para procesar muchas paginas, pero no publica cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (todas las paginas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soncino_Mini | 689 M | hasta 24.576 tokens (vLLM) | 11,44 % | OpenRAIL-M modificada | Hugging Face |
| Surya OCR 2.5 (modelo base) | no disponible | no disponible | 15,81 % | OpenRAIL-M modificada | Hugging Face |
| Otros OCR generalistas multilingues | no disponible | no disponible | no disponible | variable | no disponible |

La unica comparativa con datos publicados es frente a su modelo base Surya OCR 2.5, sobre el que mejora en todas las metricas del benchmark del autor (CER global de 15,81 % a 11,44 %; Rashi de 19,30 % a 13,40 %; cuadrada de 8,29 % a 7,20 %). No se dispone de resultados de otros modelos OCR en el mismo benchmark.

## Limitaciones y advertencias

- En paginas de dos columnas el modelo a veces lee primero la columna izquierda; `to_text` corrige este problema a partir de las cajas delimitadoras.
- Las cajas delimitadoras son menos fiables que el texto: en 6 de las 31 paginas del benchmark dos bloques recibieron la misma caja.
- Los errores mas frecuentes son letras visualmente similares: ב/כ, ח/ת, ד/ר, ו/י, ט/ע. El resultado suele ser una palabra hebrea valida, por lo que un corrector ortografico no lo detectara.
- Las paginas densas en baja resolucion degradan mucho el rendimiento: las peores paginas del benchmark tienen un CER del 20-28 %.
- El modelo puede entrar en bucles de repeticion en paginas largas; es necesario limitar la longitud de salida (`max_new_tokens`).
- Entrenado solo con libros rabinicos impresos: no se han probado manuscritos, texto vocalizado, documentos modernos ni otros idiomas.
- Restricciones de licencia: uso libre para investigacion y uso personal, y para empresas con menos de 5 millones de dolares de ingresos y financiacion. No puede ser usado por quien ofrezca un producto que compita con Datalab. Las restricciones de uso del Anexo A se aplican al usuario y a sus usuarios finales.
- El benchmark fue creado por el autor del modelo y los resultados no estan verificados de forma independiente.
- Requiere `transformers` en version inferior a 5.18; versiones posteriores cargan el tokenizador de forma incorrecta.
- El modelo no esta hecho ni respaldado por Datalab.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moshe-kraft/Soncino_Mini
- Demo (Space): https://huggingface.co/spaces/moshe-kraft/Soncino_Mini
- Leaderboard del benchmark: https://huggingface.co/spaces/moshe-kraft/historical-hebrew-print-ocr
- Dataset del benchmark: https://huggingface.co/datasets/moshe-kraft/historical-hebrew-print-ocr
- Modelo base Surya OCR 2.5: https://huggingface.co/datalab-to/surya-ocr-2.5
- Dicta Library (fuente de los textos objetivo): https://library.dicta.org.il
- Script de inferencia `soncino.py`: https://huggingface.co/moshe-kraft/Soncino_Mini/blob/main/soncino.py
- Licencia: https://huggingface.co/moshe-kraft/Soncino_Mini/blob/main/LICENSE
