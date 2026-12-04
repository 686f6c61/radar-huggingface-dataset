# inference4j/g2p-en-us

## Resumen

`inference4j/g2p-en-us` es un paquete de conversión grafema-fonema (G2P) para inglés estadounidense, empaquetado en formato ONNX y publicado por el proyecto inference4j, una biblioteca de inferencia para Java. No es un modelo generativo de propósito general, sino un componente especializado del pipeline de síntesis de voz: traduce palabras escritas a su representación fonémica en el alfabeto de misaki, el mismo que utilizan Kokoro y Kitten TTS 2. Combina tres lexicones (gold y silver de misaki, más CMUdict convertido) con un BART encoder-decoder en miniatura que adivina la pronunciación de palabras que ningún lexicón contiene.

El componente neuronal es un BART de aproximadamente 0,75 millones de parámetros, con `d_model` de 128, una capa de encoder, una de decoder y una sola cabeza de atención. Trabaja a nivel de carácter: lee una palabra letra a letra y emite fonemas de forma greedy, con un límite de 62 caracteres de entrada y 64 posiciones de contexto. Su función es actuar como último recurso del pipeline, después de los lexicones, porque su precisión con nombres propios es limitada y CMUdict cubre la mayoría de ellos.

La relevancia del paquete es práctica: permite integrar un front-end G2P completo (lexicones más fallback neuronal) en aplicaciones Java mediante inference4j, sin depender de PyTorch ni de transformers en tiempo de ejecución. La licencia Apache-2.0 de los pesos y los lexicones facilita su uso comercial, aunque CMUdict arrastra su propia licencia BSD-style que exige conservar el aviso de copyright.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BART encoder-decoder (transformer), `d_model` 128, 1 capa de encoder + 1 de decoder, 1 cabeza de atención |
| Parámetros totales | ~0,75 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 posiciones (`max_position_embeddings`); entrada máxima de 62 caracteres por palabra |
| Tipos de cuantización | no disponible (se distribuye en ONNX sin cuantización declarada) |
| Idiomas soportados | inglés estadounidense (`en`) |
| Licencia | Apache-2.0 (pesos y lexicones misaki); CMUdict bajo licencia BSD-style con aviso de copyright |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model.onnx`, `decoder_with_past_model.onnx`) más lexicones JSON |
| Vocabulario | 63 ids compartidos entre grafemas y fonemas |
| Tamaño del repositorio | 0,0 GB (componente de muy bajo peso) |
| Librería | onnx |
| Pipeline declarado | text-to-speech |

## Arquitectura y entrenamiento

El núcleo neuronal es un BART encoder-decoder diminuto exportado con Hugging Face Optimum en tres grafos: encoder, decoder para el primer paso y decoder con caché KV para los pasos siguientes. El modelo opera a nivel de carácter: la entrada se construye como `[1] + [grapheme_chars.index(c) for c in word] + [2]`, con los caracteres desconocidos mapeados al id 3, y la salida se decodifica de forma greedy desde `decoder_start_token_id` (1) hasta `eos_token_id` (2), traduciendo cada id superior a 3 mediante `phoneme_chars`. Ambas cadenas de caracteres comienzan con cuatro marcadores `_` para `<pad>`, `<s>`, `</s>` y `<unk>`, de modo que el índice de un carácter en la cadena coincide con su id de token.

Los pesos proceden de `PeterReid/graphemes_to_phonemes_en_us` (Apache-2.0) y son idénticos a los que empaqueta Kitten TTS 2. El entrenamiento, según el script upstream, utilizó los diccionarios gold y silver de misaki para inglés estadounidense, más plurales regulares derivados de WikiText. El paquete añade tres lexicones: `us_gold.json` (unas 90.000 entradas, con homógrafos indexados por etiqueta POS y una clave `DEFAULT`), `us_silver.json` y `cmu_misaki_us.json`, este último una conversión de CMUdict al alfabeto de misaki realizada por KittenML. Los lexicones son copias byte a byte de los ficheros originales. La paridad de exportación está verificada: la decodificación greedy con los grafos ONNX coincide con `transformers` `generate(num_beams=1)` en 1.000 de 1.000 palabras de prueba.

## Capacidades

- Conversión grafema-fonema para inglés estadounidense en el alfabeto de misaki, compatible con Kokoro y Kitten TTS 2.
- Resolución de pronunciación mediante lexicones para palabras frecuentes y conocidas (gold, silver y CMUdict).
- Predicción de pronunciación para palabras fuera de lexicón mediante el BART carácter a carácter (nombres propios, neologismos, términos técnicos).
- Desambiguación de homógrafos por etiqueta POS en el lexicón gold.
- Sustitución de fonemas específicos del pipeline: `ɾ` por `T` y `ʔ` por `t`, la misma que aplica misaki a su propia salida.
- Ejecución en Java mediante inference4j, sin dependencia de PyTorch ni de transformers en runtime.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso: es un componente determinista de un solo paso.

## Casos de uso

- Front-end G2P en un TTS en producción: el paquete encadena lexicón gold, silver, CMUdict y BART para fonemizar cualquier texto inglés antes de pasarlo al modelo acústico de Kokoro o Kitten TTS 2, con cobertura completa del vocabulario.
- Síntesis de voz en aplicaciones Java: inference4j permite cargar los grafos ONNX y los lexicones dentro de un servicio JVM, evitando un microservicio Python separado para la fonemización.
- Lectura de nombres propios y topónimos: cuando el lexicón no contiene una palabra, el BART genera una aproximación fonémica carácter a carácter, útil en asistentes de lectura de noticias o directorios.
- Normalización de pronunciación en pipelines de datos: convertir grandes corpus de texto a fonemas para entrenar o evaluar modelos acústicos, con los lexicones resolviendo la mayoría de tokens y el BART cubriendo el resto.
- Sistemas de accesibilidad y lectores de pantalla: fonemización de contenido dinámico (correos, mensajes, nombres de usuario) que no aparece en diccionarios estáticos.
- Evaluación y depuración de TTS: al ser un componente aislado y determinista, sirve para comparar la salida fonémica con la de misaki o CMUdict y localizar errores de pronunciación en el pipeline.
- Aplicaciones de bajo consumo: con ~0,75 M de parámetros y grafos ONNX ligeros, cabe en entornos con recursos muy limitados donde un modelo G2P mayor sería inviable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es la paridad de exportación: la decodificación greedy con los grafos ONNX coincide con `transformers` `generate(num_beams=1)` en 1.000 de 1.000 palabras (400 de `us_gold.json`, 200 de `us_silver.json`, 250 solo en CMUdict y 150 adicionales).

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB para los grafos ONNX; el componente es prácticamente despreciable frente al modelo acústico del TTS.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU con latencia muy baja dado su tamaño (~0,75 M de parámetros).
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos; no hay requisito de VRAM relevante.
- Opciones de despliegue: ONNX Runtime (integración nativa en inference4j para Java); también puede ejecutarse desde Python con onnxruntime cargando los tres grafos y los lexicones JSON.
- Latencia y throughput: no disponibles de forma publicada; por el tamaño del modelo y la decodificación greedy por palabra, se espera un coste por palabra muy bajo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inference4j/g2p-en-us | ~0,75 M | 64 posiciones (62 caracteres) | Lexicones + BART carácter a carácter, ONNX | Apache-2.0 (CMUdict BSD-style) | Hugging Face, vía inference4j |
| PeterReid/graphemes_to_phonemes_en_us | ~0,75 M (mismos pesos) | 64 posiciones | BART G2P en PyTorch/transformers | Apache-2.0 | Hugging Face |
| misaki (lexicones) | no aplica (basado en diccionarios) | no aplica | Lexicones gold/silver sin fallback neuronal | Apache-2.0 | GitHub, paquete Python |
| CMUdict | no aplica (diccionario) | no aplica | Diccionario de pronunciación estático | BSD-style | GitHub |

La diferencia clave frente a PeterReid es el empaquetado: este repositorio añade los lexicones y la exportación ONNX con caché KV, orientados a inferencia en Java. Frente a misaki o CMUdict por separado, aporta el fallback neuronal para palabras fuera de diccionario.

## Limitaciones y advertencias

- Solo cubre inglés estadounidense; no hay soporte para otros idiomas ni variantes regionales.
- El BART es el último recurso del pipeline y adivina mal los nombres propios; la cobertura depende en gran medida de que CMUdict contenga la palabra.
- Límite estricto de 62 caracteres por palabra en la entrada; palabras más largas requieren truncado o segmentación.
- Decodificación greedy sin búsqueda por haz: no explora alternativas de pronunciación.
- Riesgo de pronunciaciones incorrectas o no naturales en neologismos, siglas y términos extranjeros.
- La licencia Apache-2.0 cubre los pesos y los lexicones misaki, pero `cmu_misaki_us.json` deriva de CMUdict, cuya licencia BSD-style exige conservar el aviso de copyright en redistribuciones.
- El repositorio de misaki no documenta las fuentes de sus diccionarios, lo que limita la trazabilidad de los datos de entrenamiento.
- No es un modelo de texto general: no genera lenguaje, no razona y no admite tool calling; usarlo fuera del pipeline G2P no tiene sentido.
- El pipeline declarado es text-to-speech, pero el artefacto por sí solo no sintetiza audio: solo produce fonemas.

## Enlaces

- Hugging Face: https://huggingface.co/inference4j/g2p-en-us
- inference4j (biblioteca Java): https://github.com/inference4j/inference4j
- Pesos upstream: https://huggingface.co/PeterReid/graphemes_to_phonemes_en_us
- misaki (lexicones y alfabeto): https://github.com/hexgrad/misaki
- Kitten TTS 2 Nano (origen de `cmu_misaki_us.json`): https://huggingface.co/KittenML/kitten-tts-2-nano
- CMU Pronouncing Dictionary: https://github.com/cmusphinx/cmudict
