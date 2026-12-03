# kjarni-ai/g2p_multilingual_byT5_small_100

## Resumen

El modelo `kjarni-ai/g2p_multilingual_byT5_small_100` es una conversión de pesos del modelo CharsiuG2P de Jian Zhu, Cong Zhang y David Jurgens, un sistema de conversión grafema-fonema (G2P, grapheme-to-phoneme) multilingüe construido sobre la arquitectura ByT5-small. Su función es transformar una palabra escrita en su transcripción fonética en el Alfabeto Fonético Internacional (IPA), dado un código de idioma. Por ejemplo, `<eng-us>: barbecued` produce `ˈbɑɹbɪkˌjud` y `<ice>: þjóðvegur` produce `θjouðvɛːɣʏrt`. Cubre aproximadamente 100 idiomas.

La relevancia de esta ficha concreta es de empaquetado: el autor `kjarni-ai` ha convertido los pesos originales de `pytorch_model.bin` a safetensors sin modificarlos, y ha añadido los ficheros del tokenizador ByT5 de `google/byt5-small`, con el objetivo de ejecutar el modelo localmente con la librería Kjarni. La salida con decodificación greedy coincide con la del modelo original en transformers, según indica el autor.

Se trata de un modelo pequeño (299.637.760 parámetros, unos 1,2 GB en el repositorio) orientado a una tarea muy específica: la fonetización. No es un modelo de propósito general ni un generador de texto conversacional, pese a que la pipeline declarada sea `text-generation` y `text2text-generation`. Su utilidad práctica está en pipelines de síntesis de voz (TTS), reconocimiento de voz (ASR), diccionarios de pronunciación y herramientas de aprendizaje de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5 (variante de T5 con tokenización a nivel de byte), encoder-decoder |
| Parametros totales | 299.637.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | aproximadamente 100 idiomas (códigos de idioma definidos en CharsiuG2P) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | charsiu/g2p_multilingual_byT5_small_100 |
| Libreria | kjarni |
| Tamano del repositorio | 1,2 GB |
| Descargas | 348 |

## Arquitectura y entrenamiento

La arquitectura es ByT5, una variante de T5 que opera directamente sobre bytes en lugar de sobre subpalabras, lo que le permite manejar alfabetos y sistemas de escritura sin un vocabulario predefinido. El modelo es un transformer encoder-decoder de tipo T5 pequeño. La entrada combina un código de idioma entre corchetes angulares (por ejemplo `<eng-us>:`) seguido de la palabra; la salida es la secuencia de fonemas IPA.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Según la model card, los datos de referencia provienen del trabajo original CharsiuG2P, que entrena sobre diccionarios de pronunciación por idioma. Los autores señalan que los idiomas con escritura latina obtienen mejores resultados, mientras que las variedades del chino, el japonés, el vietnamita y la mayoría de lenguas asiáticas son más difíciles. Los idiomas no vistos durante el entrenamiento rinden mal y los sistemas de escritura no vistos fallan. La model card advierte además que los datos de uzbeko (`uzb`) son incorrectos y su salida no debe utilizarse.

## Capacidades

- Conversión grafema-fonema (G2P) multilingüe: dada una palabra y un código de idioma, devuelve su pronunciación en IPA.
- Cobertura de aproximadamente 100 idiomas, con códigos de idioma definidos en el repositorio CharsiuG2P.
- Manejo de sistemas de escritura diversos gracias a la tokenización a nivel de byte de ByT5.
- Generación de transcripciones fonéticas aptas para pipelines de TTS y ASR.
- No dispone de tool calling ni function calling.
- No está orientado a agentes ni a razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada a la fonetización; no es un modelo conversacional.

## Casos de uso

- Síntesis de voz (TTS): el modelo convierte el texto de entrada en fonemas IPA que alimentan un sintetizador neuronal, mejorando la pronunciación de palabras ambiguas o poco frecuentes en el diccionario del sistema.
- Reconocimiento de voz (ASR): se emplea para generar léxicos de pronunciación que el decodificador del ASR utiliza como referencia, especialmente en idiomas con pocos recursos.
- Diccionarios de pronunciación automatizados: genera entradas IPA para léxicos que no las tienen, útil en lexicografía y en la creación de datasets de pronunciación.
- Herramientas de aprendizaje de idiomas: una aplicación puede mostrar la transcripción fonética de una palabra introducida por el usuario en cualquiera de los idiomas cubiertos.
- Normalización de pronunciación en pipelines de doblaje y localización: permite verificar o generar la pronunciación de nombres propios y términos extranjeros antes de la grabación.
- Investigación en fonética computacional: sirve como línea base multilingüe para experimentos de G2P y para comparar con sistemas específicos por idioma.
- Preprocesado en sistemas de lectura en voz alta para accesibilidad: fonetiza texto no cubierto por el diccionario del lector de pantalla antes de enviarlo al motor de voz.

## Benchmarks y rendimiento

Los resultados publicados por los autores originales corresponden a la tasa de error de fonemas (PER) y de palabras (WER) sobre palabras de test reservadas, 500 por idioma, para los idiomas con más de 3000 entradas de diccionario:

| Modelo | PER | WER |
|---|---|---|
| g2p_multilingual_byT5_tiny_8_layers_100 | 0,107 | 0,314 |
| g2p_multilingual_byT5_tiny_12_layers_100 | 0,098 | 0,287 |
| g2p_multilingual_byT5_tiny_16_layers_100 | 0,096 | 0,281 |
| g2p_multilingual_byT5_small_100 (este modelo) | 0,089 | 0,261 |

En términos prácticos, aproximadamente uno de cada once fonemas es incorrecto y una de cada cuatro palabras contiene al menos un error. Estas cifras son las publicadas por los autores y se aplican a estos pesos sin cambios.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene unos 300 millones de parámetros, por lo que en precisión completa (fp32) ocupa aproximadamente 1,2 GB de pesos; en fp16 o bf16, alrededor de 0,6 GB. Con overhead de activaciones, es holgado en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: la model card indica que el soporte de ByT5 en Kjarni llegará en la próxima versión. También puede ejecutarse con transformers (el autor confirma que la salida greedy coincide), y potencialmente con otros runtimes que soporten T5/ByT5.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PER / WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| g2p_multilingual_byT5_small_100 (este) | 299,6 M | no disponible | 0,089 / 0,261 | MIT | Hugging Face |
| g2p_multilingual_byT5_tiny_16_layers_100 | no disponible | no disponible | 0,096 / 0,281 | MIT | Hugging Face |
| g2p_multilingual_byT5_tiny_12_layers_100 | no disponible | no disponible | 0,098 / 0,287 | MIT | Hugging Face |
| g2p_multilingual_byT5_tiny_8_layers_100 | no disponible | no disponible | 0,107 / 0,314 | MIT | Hugging Face |

Las tres alternativas son variantes más pequeñas del mismo proyecto CharsiuG2P, con peor precisión pero presumiblemente menor coste computacional. No se dispone de datos de otros sistemas G2P comparables en la información proporcionada.

## Limitaciones y advertencias

- Precisión limitada: aproximadamente un 8,9 % de error de fonemas y un 26,1 % de error de palabras en los idiomas evaluados, con gran variación entre lenguas.
- Rendimiento desigual por idioma: las lenguas con escritura latina funcionan mejor; las variedades del chino, el japonés, el vietnamita y la mayoría de lenguas asiáticas presentan peor rendimiento.
- Idiomas no vistos: el modelo rinde mal en lenguas no incluidas en el entrenamiento y falla ante sistemas de escritura no vistos.
- Dato erróneo conocido: los datos de uzbeko (`uzb`) son incorrectos según los autores, por lo que su salida no debe utilizarse.
- Riesgo de alucinación: como modelo generativo, puede producir transcripciones plausibles pero incorrectas para palabras desconocidas o ambiguas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- Empaquetado específico: la librería `kjarni` aún no soporta ByT5 según la model card; hasta la próxima versión, el uso práctico pasa por transformers u otro runtime compatible.
- No es un modelo conversacional ni de propósito general: la pipeline declarada (`text-generation`) puede inducir a error; su tarea real es la fonetización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/g2p_multilingual_byT5_small_100
- Modelo base: https://huggingface.co/charsiu/g2p_multilingual_byT5_small_100
- Tokenizador ByT5: https://huggingface.co/google/byt5-small
- Repositorio CharsiuG2P: https://github.com/lingjzhu/CharsiuG2P
- Resultados de CharsiuG2P: https://github.com/lingjzhu/CharsiuG2P#results
- Paper: https://arxiv.org/abs/2204.03067
- Kjarni: https://kjarni.ai
