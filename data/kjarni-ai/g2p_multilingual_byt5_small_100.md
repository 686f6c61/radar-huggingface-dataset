# kjarni-ai/g2p_multilingual_byT5_small_100

## Resumen

El modelo `kjarni-ai/g2p_multilingual_byT5_small_100` es una adaptación del modelo CharsiuG2P de conversión grafema-fonema (G2P) multilingüe, desarrollado originalmente por Jian Zhu, Cong Zhang y David Jurgens. Su función es transformar una palabra escrita en su representación fonética en el Alfabeto Fonético Internacional (IPA), en aproximadamente 100 idiomas. La versión de kjarni-ai es un reempaquetado del modelo original `charsiu/g2p_multilingual_byT5_small_100` con los pesos convertidos de `pytorch_model.bin` a safetensors, sin cambios en los pesos, más los ficheros del tokenizador ByT5 de `google/byt5-small`.

El modelo se basa en la arquitectura ByT5-small, un transformer encoder-decoder que opera directamente sobre bytes UTF-8 en lugar de tokens subword, lo que le permite manejar alfabetos y sistemas de escritura sin un vocabulario predefinido. Con 299.637.760 parámetros y un tamaño de repositorio de 1,2 GB, está pensado para ejecutarse localmente mediante el runtime Kjarni. La entrada es un código de idioma seguido de una palabra (por ejemplo `<eng-us>: barbecued` → `ˈbɑɹbɪkˌjud`).

Su relevancia radica en que proporciona una solución ligera y local para G2P multilingüe, una tarea fundamental en síntesis de voz (TTS), reconocimiento de voz (ASR) y sistemas de pronunciación. Al estar empaquetado para Kjarni y con licencia MIT, resulta atractivo para integraciones en producción sin dependencias de servicios en la nube, aunque la propia librería Kjarni aún no expone una llamada pública para este modelo (el issue kjarni-ai/kjarni#393 lo rastrea).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5 (transformer encoder-decoder sobre bytes UTF-8) |
| Parametros totales | 299.637.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | aproximadamente 100 idiomas (códigos de idioma listados en CharsiuG2P) |
| Licencia | MIT |
| Formato de pesos | safetensors (convertido desde pytorch_model.bin) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ByT5-small, una variante de T5 que tokeniza la entrada a nivel de byte en lugar de usar un vocabulario de subpalabras. Esta decisión de diseño permite que el modelo procese cualquier sistema de escritura sin necesidad de un vocabulario específico, lo que resulta especialmente adecuado para una tarea multilingüe como la conversión grafema-fonema. La entrada se construye con un código de idioma entre paréntesis angulares seguido de dos puntos y la palabra, y la salida es la transcripción IPA.

Los pesos son idénticos a los del modelo original `charsiu/g2p_multilingual_byT5_small_100` de CharsiuG2P; la contribución de kjarni-ai se limita a la conversión de formato (de `pytorch_model.bin` a safetensors) y al empaquetado con los ficheros del tokenizador ByT5 de `google/byt5-small`. El modelo original fue entrenado por Zhu, Zhang y Jurgens y publicado en el artículo "ByT5 model for massively multilingual grapheme-to-phoneme conversion" (arXiv:2204.03067). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Conversión grafema-fonema (G2P): transforma palabras escritas en su transcripción IPA para aproximadamente 100 idiomas.
- Soporte multilingüe amplio mediante códigos de idioma (por ejemplo `<eng-us>`, `<ice>`).
- Manejo de sistemas de escritura diversos gracias a la tokenización a nivel de byte de ByT5.
- Generación de texto secuencia a secuencia (pipeline text2text-generation).
- Ejecución local mediante el runtime Kjarni (modelo `byt5-g2p` desde la versión 0.8.4).
- No se ha documentado soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Síntesis de voz (TTS): el modelo proporciona la transcripción fonética necesaria para alimentar un sintetizador a partir de texto en cualquiera de los idiomas soportados, lo que permite construir pipelines TTS multilingües sin depender de diccionarios de pronunciación manuales.
- Reconocimiento de voz (ASR): se puede emplear para generar léxicos de pronunciación que ayuden a los decodificadores fonéticos en sistemas ASR, especialmente en idiomas con pocos recursos.
- Enseñanza de idiomas: genera transcripciones IPA para mostrar la pronunciación correcta de palabras a estudiantes, integrándose en aplicaciones educativas que ya usan Kjarni localmente.
- Sistemas de pronunciation scoring: permite comparar la pronunciación de un usuario con la transcripción de referencia en aplicaciones de evaluación de acento o dicción.
- Normalización fonética en pipelines de datos: convierte grandes volúmenes de palabras a IPA para entrenar o evaluar modelos de voz, aprovechando que el modelo corre localmente y con licencia MIT.
- Investigación lingüística: facilita el análisis fonológico comparado entre idiomas al generar transcripciones IPA homogéneas para corpus multilingües.
- Integración en herramientas de accesibilidad: puede alimentar lectores de pantalla o sistemas de comunicación aumentativa que requieran representaciones fonéticas de palabras.

## Benchmarks y rendimiento

Los resultados publicados por los autores originales (CharsiuG2P README) sobre palabras de test reservadas, 500 por idioma, para los idiomas con más de 3000 entradas de diccionario:

| Modelo | PER | WER |
|---|---|---|
| g2p_multilingual_byT5_tiny_8_layers_100 | 0,107 | 0,314 |
| g2p_multilingual_byT5_tiny_12_layers_100 | 0,098 | 0,287 |
| g2p_multilingual_byT5_tiny_16_layers_100 | 0,096 | 0,281 |
| g2p_multilingual_byT5_small_100 (este modelo) | 0,089 | 0,261 |

Aproximadamente uno de cada once fonemas es incorrecto y alrededor de una de cada cuatro palabras contiene al menos un error. La precisión varía notablemente según el idioma: los idiomas con escritura latina obtienen los mejores resultados, mientras que las variedades del chino, el japonés, el vietnamita y la mayoría de los idiomas asiáticos presentan mayor dificultad. Los pesos son los originales sin modificar, por lo que las cifras se aplican tal como se publicaron.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 299,6 millones de parámetros, el modelo en precisión completa ocuparía aproximadamente 1,2 GB, y menos con cuantización, aunque no se documentan formatos cuantizados.
- GPU recomendadas: no disponible; por su tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como en A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no se confirma en la documentación.
- Opciones de despliegue: runtime Kjarni (modelo `byt5-g2p` desde la versión 0.8.4); al ser safetensors compatible con transformers, también podría cargarse con la librería transformers, aunque la model card solo garantiza que la salida greedy coincide con la original en transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PER / WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| g2p_multilingual_byT5_small_100 (este) | 299,6 M | no disponible | 0,089 / 0,261 | MIT | Hugging Face, Kjarni |
| g2p_multilingual_byT5_tiny_16_layers_100 | no disponible | no disponible | 0,096 / 0,281 | MIT | Hugging Face (CharsiuG2P) |
| g2p_multilingual_byT5_tiny_12_layers_100 | no disponible | no disponible | 0,098 / 0,287 | MIT | Hugging Face (CharsiuG2P) |
| g2p_multilingual_byT5_tiny_8_layers_100 | no disponible | no disponible | 0,107 / 0,314 | MIT | Hugging Face (CharsiuG2P) |

Las alternativas comparables son las variantes tiny del mismo proyecto CharsiuG2P, que ofrecen menor precisión pero presumiblemente menor coste computacional. No se dispone de datos de otros modelos G2P multilingües en la información proporcionada.

## Limitaciones y advertencias

- Precisión limitada: aproximadamente uno de cada once fonemas es erróneo y una de cada cuatro palabras contiene al menos un error (PER 0,089, WER 0,261).
- Diferencias notables por idioma: los idiomas con escritura latina funcionan mejor; las variedades del chino, el japonés, el vietnamita y la mayoría de los idiomas asiáticos son más difíciles.
- Idiomas no entrenados: el rendimiento es deficiente en idiomas no vistos durante el entrenamiento, y los sistemas de escritura no vistos fallan.
- Datos incorrectos en uzbeko: los autores advierten que los datos de uzbeko (`uzb`) son incorrectos, por lo que su salida no debe confiarse.
- Sin llamada pública en Kjarni: el runtime ejecuta el modelo desde la versión 0.8.4, pero aún no expone una API pública (issue kjarni-ai/kjarni#393).
- Licencia MIT: permite uso comercial, pero se recomienda mantener la atribución a los autores originales de CharsiuG2P.
- No se documentan sesgos específicos más allá de las limitaciones por idioma ni riesgos de alucinación en el sentido generativo habitual, al tratarse de una tarea de conversión acotada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/g2p_multilingual_byT5_small_100
- Modelo base original: https://huggingface.co/charsiu/g2p_multilingual_byT5_small_100
- Tokenizador ByT5: https://huggingface.co/google/byt5-small
- Repositorio CharsiuG2P: https://github.com/lingjzhu/CharsiuG2P
- Resultados de CharsiuG2P: https://github.com/lingjzhu/CharsiuG2P#results
- Artículo: https://arxiv.org/abs/2204.03067
- Kjarni: https://kjarni.ai
- Issue de Kjarni: https://github.com/kjarni-ai/kjarni/issues/393
