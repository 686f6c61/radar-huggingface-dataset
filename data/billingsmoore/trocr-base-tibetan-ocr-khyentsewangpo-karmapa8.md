# billingsmoore/trocr-base-tibetan-ocr-khyentsewangpo-karmapa8

## Resumen

TrOCR-base adaptado para OCR de líneas de texto tibetano impreso (tipografía moderna y xilografía). Lo publica billingsmoore como fine-tuning completo de `microsoft/trocr-base-stage1`, un modelo vision-encoder-decoder (encoder BEiT-Base + decoder de 12 capas) de 281,6 millones de parámetros. El problema que resuelve es el reconocimiento de caracteres en un idioma de bajos recursos como el tibetano (`bo`), donde los modelos OCR genéricos fallan por la ausencia de vocabulario y datos de entrenamiento específicos.

La innovación principal es la sustitución del vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos antes del fine-tuning: se redimensionan y reinicializan aleatoriamente `embed_tokens` y `output_projection`, manteniendo el resto de pesos del checkpoint base. Se entrena conjuntamente sobre dos corpus del Buddhist Digital Resource Center (KhyentseWangpo, tipografía moderna, y Karmapa8, xilografía), con 34.648 líneas de entrenamiento y 3.852 de test.

Es relevante ahora porque acompaña a un artículo académico (arXiv:2611.21303) que propone evaluación a nivel de sílaba y palabra para OCR tibetano, con métricas CER, SER, BoTok-SWER, BERT-SWER y Gem-SWER, y porque publica configuraciones cuantizadas en 8 y 4 bits evaluadas de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder: encoder BEiT-Base + decoder transformer de 12 capas |
| Parametros totales | 281.620.224 (281,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (OCR de línea; imágenes redimensionadas a 384x384) |
| Tipos de cuantizacion | FP32/BF16 estándar, 8-bit y 4-bit vía bitsandbytes (cuantización post-entrenamiento en carga, sin pesos separados) |
| Idiomas soportados | Tibetano (`bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR: un encoder visual BEiT-Base procesa la imagen de la línea (redimensionada a 384x384 por el processor del checkpoint base) y un decoder autorregresivo de 12 capas genera la secuencia de caracteres tibetanos. El vocabulario de subpalabras original se reemplaza por un vocabulario de caracteres tibetanos (`char_vocab.json`, tokenizador `TibetanCharTokenizer`), reinicializando las capas de embedding y proyección de salida mientras se conservan el resto de pesos de `microsoft/trocr-base-stage1`.

El fine-tuning es completo, sobre la unión de dos datasets del BDRC: KhyentseWangpo (tipografía moderna) y Karmapa8 (xilografía). Cada dataset se divide 90/10 agrupando por página de origen para evitar fuga entre train y test, resultando en 34.648 líneas de entrenamiento y 3.852 de test. Hiperparámetros: 8.000 pasos, warmup del 12,5 % (1.000 pasos), learning rate 2,5e-5, batch efectivo 16 (2 x 8 de acumulación de gradiente), optimizador AdamW con estados en 8 bits, semilla 42. El presupuesto de pasos se escala con el número de datasets para mantener constante el número de pasadas por ejemplo. La decodificación es greedy, según el script de inferencia publicado.

## Capacidades

- Reconocimiento de texto (OCR) a nivel de línea sobre imágenes de tibetano impreso, tanto tipografía moderna como xilografía.
- Generación de texto a partir de imagen (pipeline `image-to-text`), con salida en caracteres tibetanos.
- Evaluación específica para tibetano a nivel de sílaba (SER, delimitada por tsheg) y de palabra tras segmentación con botok y con `KoichiYasuoka/tibetan-bert-base-upos`.
- Funciona en configuraciones estándar, 8-bit y 4-bit mediante `BitsAndBytesConfig` en tiempo de carga.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni audio: es un modelo OCR especializado de un solo idioma.
- Compatible con `transformers` y con endpoints del Hub.

## Casos de uso

- Digitalización de canon budista tibetano: procesar líneas segmentadas de escaneos de xilografías (como Karmapa8) para generar transcripciones buscables, aprovechando el bajo CER (0,0406) en la configuración estándar.
- Reconocimiento de ediciones tipográficas modernas: digitalizar libros tibetanos impresos tipo KhyentseWangpo con un modelo entrenado específicamente en ese dominio.
- Construcción de corpus para investigación lingüística: generar transcripciones a nivel de línea que luego se segmentan en sílabas y palabras con botok o BERT tibetano para análisis morfológico.
- Pipelines de preservación digital en bibliotecas: integrar el modelo tras un detector de líneas para convertir lotes de imágenes en texto, usando la versión 8-bit si el hardware es limitado.
- Evaluación comparativa de OCR tibetano: servir como línea base reproducible (con script de inferencia y salidas de test publicadas) para comparar futuros modelos en CER, SER y SWER.
- Despliegue en entornos con poca VRAM: la configuración 4-bit permite ejecutar el modelo en GPUs modestas a costa de un CER de 0,1402, aceptable en tareas de triaje o indexación aproximada.
- Anotación asistida de manuscritos y textos impresos: preanotar líneas para revisión humana, reduciendo el esfuerzo de transcripción manual en colecciones de bajos recursos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (3.852 líneas), macro-promediados por línea, con intervalos bootstrap del 95 % (10.000 remuestreos) entre corchetes. SER sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER tras segmentación con botok y `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER con segmentación de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas. Métricas calculadas con el paquete `tibetan-wer`.

| Configuración | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| standard | 0,0406 [0,0373; 0,0455] | 0,0939 [0,0895; 0,1000] | 0,1271 [0,1223; 0,1330] | 0,2130 [0,2065; 0,2198] | 0,5384 [0,4533; 0,6344] |
| 8-bit | 0,0425 [0,0393; 0,0473] | 0,0983 [0,0940; 0,1041] | 0,1333 [0,1283; 0,1391] | 0,2202 [0,2139; 0,2268] | 0,5489 [0,4709; 0,6363] |
| 4-bit | 0,1402 [0,1261; 0,1629] | 0,2707 [0,2534; 0,2967] | 0,3323 [0,3181; 0,3516] | 0,4381 [0,4233; 0,4557] | 0,8808 [0,7860; 0,9851] |

## Requisitos de hardware

- VRAM estimada: en FP32, aproximadamente 1,1 GB de pesos (281,6 M de parámetros); en 8-bit, alrededor de 0,3 GB de pesos; en 4-bit, alrededor de 0,15 GB de pesos, más activaciones del encoder BEiT y del decoder.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP32/FP16; A100, H100 o RTX 4090 sobredimensionadas para este tamaño, útiles solo para alto throughput por lotes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; incluso en 8-bit o 4-bit en GPUs con 4 GB o menos.
- Opciones de despliegue: `transformers` (biblioteca nativa), endpoints de Hugging Face; vLLM, llama.cpp u Ollama no son aplicables de forma estándar a este encoder-decoder de visión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| billingsmoore/trocr-base-tibetan-ocr-khyentsewangpo-karmapa8 | 281,6 M | Imagen 384x384, salida por línea | CER 0,0406; SER 0,0939 (test conjunto) | Apache 2.0 | Hugging Face |
| microsoft/trocr-base-stage1 | 334 M (aprox., checkpoint base) | Imagen 384x384 | No especializado en tibetano | MIT (según repositorio original) | Hugging Face |
| microsoft/trocr-base-handwritten | 334 M (aprox.) | Imagen 384x384 | OCR de escritura manuscrita en inglés | MIT (según repositorio original) | Hugging Face |
| Otros checkpoints de la colección Tibetan OCR de billingsmoore | 281,6 M (familia TrOCR-base) | Imagen 384x384 | No disponibles en esta ficha | Apache 2.0 | Hugging Face (colección) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparación se limita a parámetros, licencia y dominio.

## Limitaciones y advertencias

- Sesgos: entrenado solo con dos corpus del BDRC (KhyentseWangpo y Karmapa8); el rendimiento puede degradarse en otras tipografías, xilografías, estilos caligráficos o manuscritos no representados.
- Riesgo de alucinación: como todo modelo generativo autorregresivo, puede producir caracteres o sílabas plausibles pero incorrectas en líneas degradadas o con ruido.
- Limitaciones de contexto e idioma: solo tibetano (`bo`); no está diseñado para otros idiomas ni para documentos de múltiples columnas sin segmentación previa en líneas.
- Restricciones de licencia: el modelo es Apache 2.0, pero el dataset Karmapa8 no declara licencia en su página; conviene revisar los términos de uso de los datos de entrenamiento antes de uso comercial.
- Caveats para producción: la cuantización 4-bit degrada gravemente la precisión (CER de 0,1402 frente a 0,0406 en estándar); la 8-bit es casi equivalente a la estándar. Las métricas del model-index están marcadas como no verificadas (`verified: false`).
- La evaluación Gem-SWER se realizó sobre un subconjunto de 500 líneas con intervalos de confianza amplios, por lo que es menos fiable que el resto de métricas.
- Requiere preprocesamiento específico (redimensionado a 384x384 y decodificación greedy según el script publicado) para reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/trocr-base-tibetan-ocr-khyentsewangpo-karmapa8
- Artículo: https://arxiv.org/abs/2611.21303
- Salidas de evaluación: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Colección Tibetan OCR: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Bundle de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Modelo base: https://huggingface.co/microsoft/trocr-base-stage1
- Paquete de métricas: https://pypi.org/project/tibetan-wer/
- Tokenizador BERT tibetano: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
