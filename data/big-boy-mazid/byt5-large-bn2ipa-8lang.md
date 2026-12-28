# big-boy-mazid/byt5-large-bn2ipa-8lang

## Resumen

ByT5-large-bn2ipa-8lang es un ajuste fino de google/byt5-large, publicado por big-boy-mazid, que traduce texto en bengalí (Bangla) a transcripción fonética en Alfabeto Fonético Internacional (IPA) para ocho lenguas de Bangladés: asamés, urdu de Dacca, garo (variedades A'beng, Atong y Megam), kokborok (Tripura), marma y santali. Un único modelo cubre las ocho variedades mediante una etiqueta de lengua al inicio de la entrada.

El modelo se presenta como un trabajo de investigación sobre qué puede aprender un traductor neuronal a partir de un corpus elicitado de menos de 2.000 pares por lengua, no como un traductor utilizable en producción. Con 1.227.593.728 parámetros y arquitectura T5 codificador-decodificador sobre bytes UTF-8 (sin tokenizador de subpalabras), el modelo reproduce la arquitectura y el tamaño de su base.

Es relevante para investigadores en lenguas de bajos recursos y en fonética computacional, porque documenta resultados reproducibles sobre un conjunto de datos muy pequeño (14.609 pares de entrenamiento en total) y compara contra basuras como recuperación por similitud o un LLM grande con ejemplos en contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder) sobre bytes UTF-8 (ByT5), sin tokenizador de subpalabras |
| Parámetros totales | 1.227.593.728 (~1,23 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ByT5-large soporta entradas de hasta 1.024 bytes según la arquitectura base; el autor no lo especifica) |
| Tipos de cuantización | no disponible en la información proporcionada; al ser safetensors en transformers, es compatible con cuantización estándar (por ejemplo, 8 bits, 4 bits) mediante herramientas externas |
| Idiomas soportados | bn (entrada), y como salida IPA para as, grt (garo_abeng, garo_attong, garo_megum), trp (kokborok_tripura), rmz (marma), sat (santali), ur (dhakaiya_urdu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/byt5-large, un T5 codificador-decodificador que opera directamente sobre bytes UTF-8 en lugar de tokens de subpalabras, lo que le permite representar cualquier escritura sin vocabulario específico. El ajuste fino se realizó sobre los ocho idiomas del Multilingual Cloud Corpus (Rashid, 2026, arXiv:2603.05272), con 14.609 pares de entrenamiento en total, que incluyen oraciones y entradas de diccionario (palabras sueltas y frases cortas). La partición train/dev/test es única y compartida por todas las lenguas, definida según el prompt en bengalí.

La tarea se formula como traducción texto-a-texto: la entrada es "<etiqueta_de_lengua> texto en bengalí" y la salida es la transcripción IPA de la lengua objetivo. Las etiquetas de lengua disponibles son assamese, dhakaiya_urdu, garo_abeng, garo_attong, garo_megum, kokborok_tripura, marma y santali. No se documenta el uso de RLHF, DPO ni ninguna técnica de alineación adicional; el entrenamiento es supervisado sobre pares de traducción.

## Capacidades

- Traducción de texto en bengalí a transcripción IPA en ocho lenguas distintas mediante una etiqueta de lengua en la entrada.
- Generación de texto condicionada a una etiqueta de lengua, en formato texto-a-texto (pipeline `translation`).
- Manejo de oraciones, palabras sueltas y frases cortas, dado que el corpus incluye entradas de diccionario.
- Funciona sobre bytes, por lo que no depende de un vocabulario de subpalabras y puede representar caracteres de las escrituras implicadas.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Soporte multilingüe limitado a las ocho lenguas de salida y la entrada en bengalí.

## Casos de uso

- Investigación en traducción a IPA para lenguas de bajos recursos: el modelo sirve como referencia reproducible de un sistema ByT5 ajustado sobre un corpus elicitado pequeño, con métricas y configuración publicadas en el repositorio.
- Estudio de métodos de adaptación con corpus limitados: permite comparar el ajuste fino frente a recuperación por similitud o prompting de LLM grandes, tal como hace el artículo asociado.
- Generación de borradores de transcripción fonética para el desarrollo de recursos lingüísticos, siempre con revisión humana, ya que el modelo es de investigación.
- Evaluación de la cobertura de vocabulario en corpus elicitados: sus métricas de exact match y CER sirven para cuantificar cuánto aprende un modelo con menos de 2.000 pares por lengua.
- Experimentos de prototipado en fonética computacional para lenguas del norte de Bangladés (garo, marma, santali, kokborok), donde no hay sistemas comerciales disponibles.
- Base para trabajos futuros de aumento de datos o destilación hacia modelos más pequeños en el dominio de transcripción IPA desde bengalí.

## Benchmarks y rendimiento

Resultados en el conjunto de test (1.649 ítems, las ocho lenguas):

| Métrica | Valor |
|---|---:|
| chrF++ ↑ | 36,41 |
| CER ↓ | 49,16 |
| Exact match % ↑ | 13,22 |

Comparación con sistemas alternativos según el autor:

| Sistema | chrF++ ↑ |
|---|---:|
| Respuestas aleatorias de entrenamiento | 8,5 |
| Recuperación del ejemplo de entrenamiento más similar | 22,2 |
| Qwen2.5-14B con ejemplos en contexto | 26,5 |
| ByT5-large (media de tres entrenamientos, artículo) | 36,2 |
| Este modelo (test) | 36,41 |

Los resultados por lengua se encuentran en `metrics_test.json` y la configuración de entrenamiento en `train_config.json` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): unos 5 GB para los 1,23 mil millones de parámetros, más memoria de activaciones; en fp16/bf16, unos 2,5 GB de pesos.
- Cabe en GPU de consumo con al menos 6-8 GB de VRAM en fp16/bf16 (por ejemplo, RTX 3060, RTX 4060, RTX 4070, RTX 4090) con lote pequeño; en cuantización de 8 bits o menos, el requisito baja a unos 2 GB de pesos.
- GPU de mayor gama (A100, H100) permiten lotes mayores y mayor throughput, pero no son necesarias para inferencia.
- Opciones de despliegue: transformers, text-generation-inference (el repositorio figura como `endpoints_compatible`), y conversión a GGUF para llama.cpp u Ollama mediante herramientas externas, aunque el autor no documenta esta última.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La decodificación en ByT5 opera a nivel de byte, lo que suele implicar secuencias de salida más largas que con un tokenizador de subpalabras.
- El repositorio ocupa 4,9 GB, lo que permite ejecutarlo en CPU con suficiente RAM para pruebas puntuales.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Notas |
|---|---:|---|---|---|
| byt5-large-bn2ipa-8lang | 1,23 mil millones | entrada bn; salida IPA en 8 lenguas | apache-2.0 | Ajuste fino específico para bengalí a IPA; chrF++ 36,41 en test |
| google/byt5-large | 1,23 mil millones | multilingüe general | apache-2.0 | Base; no está especializado en IPA ni en bengalí a lenguas de bajos recursos |
| Qwen2.5-14B (prompting con ejemplos) | 14 mil millones | multilingüe general | no disponible en la información | chrF++ 26,5 en la tarea, según el artículo |
| Recuperación del ejemplo más similar | no aplica | 8 lenguas | no aplica | chrF++ 22,2 como referencia en el artículo |

No se identifican en la información proporcionada otros modelos especializados en transcripción IPA desde bengalí para comparar directamente.

## Limitaciones y advertencias

- El autor advierte explícitamente de que es un modelo de investigación y no un traductor utilizable: no debe usarse su salida como traducción.
- Alrededor del 71% de las respuestas de palabras sueltas en el test no aparecen en los datos de entrenamiento, y el modelo rara vez las acierta.
- El corpus se elicitó con una única plantilla, por lo que el modelo funciona mejor en las formas verbales repetidas de la plantilla y peor en vocabulario nuevo.
- La etiqueta de lengua marma cubre dos variedades distintas bajo una sola etiqueta.
- Las métricas son bajas en exact match (13,22%), lo que refleja una tasa alta de errores caracter a caracter (CER 49,16).
- Los datos del corpus no se distribuyen con el modelo; la licencia sigue la del modelo base (apache-2.0) y los términos del corpus de entrenamiento, que el usuario debe verificar.
- Riesgo de alucinación en transcripciones fonéticas no vistas durante el entrenamiento; no hay un mecanismo de verificación.
- No se documentan sesgos específicos, pero el dominio de entrenamiento (lenguas del norte de Bangladés elicitadas con una plantilla) limita la generalización a registros y vocabulario fuera de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/big-boy-mazid/byt5-large-bn2ipa-8lang
- Artículo (PDF): https://drive.google.com/file/d/1beVxoY3p-lgoqh4tjOgeaolV_S4cKIXU/view?usp=drive_link
- Código en GitHub: https://github.com/matnos-lab-git/bangla-ipa-indigenous-mt
- arXiv del corpus: https://arxiv.org/abs/2603.05272
- Modelo base: https://huggingface.co/google/byt5-large
