# hoangkhang26522/MOSS-Audio-Tokenizer-Nano

## Resumen

MOSS-Audio-Tokenizer-Nano es un tokenizador de audio discreto compacto desarrollado dentro del ecosistema MOSS (familia MOSS-TTS) y publicado en Hugging Face por el usuario hoangkhang26522. Se basa en la arquitectura Cat (Causal Audio Tokenizer with Transformer) descrita en el articulo MOSS-Audio-Tokenizer: Scaling Audio Tokenizers for Future Audio Foundation Models (arXiv:2602.10934). Con aproximadamente 22 millones de parametros, es la variante ligera del tokenizador completo y actua como columna vertebral de audio para MOSS-TTS-Nano.

El modelo resuelve el problema de convertir audio estereo de alta resolucion (48 kHz) en una secuencia compacta de tokens discretos que un modelo generativo de habla puede consumir y reconstruir. Frente a codecs neuronales clasicos como EnCodec, DAC o Mimi, mantiene una tasa de frames muy baja (12,5 Hz con un factor de submuestreo de 7.680 muestras) y soporta reconstruccion a bitrate variable entre 0,125 y 2 kbps mediante un cuantizador residual de 16 codebooks.

Su relevancia actual radica en que reduce el coste de despliegue de la interfaz de tokenizacion de audio de la familia MOSS conservando fidelidad de reconstruccion alta en habla, audio general y musica, y permitiendo codificacion y decodificacion en streaming de baja latencia gracias a sus bloques Transformer causales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cat (Causal Audio Tokenizer with Transformer), Transformer causal con encoder/decoder y cuantizador residual |
| Parametros totales | 21.969.664 (aprox. 22M: 10,45M encoder, 10,45M decoder, 1,07M cuantizador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tokenizador de audio, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (evaluado en ingles y chino en habla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Cat, compuesta por un encoder y un decoder Transformer causales de aproximadamente 10,45M de parametros cada uno, mas un cuantizador residual de 1,07M de parametros. El cuantizador emplea una pila de 16 codebooks con 1.024 entradas cada uno; cada codebook aporta unos 0,125 kbps, lo que permite operar en un rango de 0,125 a 2 kbps segun cuantos codebooks se activen. La tasa de frames es de 12,5 Hz con un factor de submuestreo de 7.680 muestras, y el modelo trabaja nativamente a 48 kHz con 2 canales estereo.

No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en un tokenizador). La innovacion tecnica principal es la combinacion de un Transformer causal con modelado estereo nativo a 48 kHz, lo que habilita codificacion y decodificacion en streaming de baja latencia y reduce la perdida de compresion frente a codecs mono de menor frecuencia de muestreo.

## Capacidades

- Tokenizacion y detokenizacion de audio discreto: convierte audio estereo de 48 kHz en secuencias de tokens y las reconstruye.
- Reconstruccion a bitrate variable: de 0,125 a 2 kbps segun el numero de codebooks activados (de 1 a 16).
- Codificacion y decodificacion en streaming de baja latencia gracias a los bloques Transformer causales.
- Modelado estereo nativo a 48 kHz, orientado a preservar calidad de escucha.
- Cobertura de dominios: habla, audio general y musica (evaluado en LibriSpeech, AISHELL-2, AudioSet y MUSDB).
- Interfaz compatible con la familia MOSS-TTS, pensada como backbone de audio para MOSS-TTS-Nano.
- No dispone de tool calling, razonamiento multi-paso ni generacion de texto: es un componente de representacion de audio, no un modelo de lenguaje.

## Casos de uso

- Sintesis de voz con MOSS-TTS-Nano: el tokenizador convierte el audio de referencia y la salida del modelo TTS en tokens discretos y reconstruye la forma de onda final, aprovechando la interfaz comun de la familia MOSS.
- Codec de audio para transmision en tiempo real: su tasa de 12,5 Hz y su naturaleza causal permiten codificar voz en llamadas o reuniones con latencia baja y bitrates de 0,125 a 2 kbps.
- Preprocesado para modelos de audio generativos: sirve como capa de tokenizacion para entrenar o alimentar modelos autorregresivos de audio que operan sobre secuencias discretas.
- Almacenamiento y transmision eficiente de audio: la representacion discreta reduce el ancho de banda necesario frente a PCM de 48 kHz estereo, util en archivos y streaming.
- Experimentacion en investigacion de codecs neuronales: su tamano de 22M y licencia Apache 2.0 lo hacen asequible para reproducir y comparar con EnCodec, DAC o Mimi.
- Prototipado de pipelines de voz en hardware modesto: al ser un modelo pequeno, cabe en GPUs de consumo para pruebas de codificacion/decodificacion de audio.
- Reconstruccion de musica estereo: los resultados en MUSDB indican un uso viable para comprimir y reconstruir pistas musicales con perdida controlada.

## Benchmarks y rendimiento

Resultados de reconstruccion publicados en la model card (habla en LibriSpeech test-clean en ingles y AISHELL-2 en chino, reportado EN/ZH; audio en AudioSet; musica en MUSDB). En habla, mayor es mejor; en audio/musica, menor es mejor.

| Modelo | Params (M) | Muestreo | Canales | bps | Nvq | SIM habla (EN/ZH) | STOI habla (EN/ZH) | PESQ-NB (EN/ZH) | PESQ-WB (EN/ZH) | Mel-Loss audio/musica | STFT-Dist. audio/musica |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mimi VAE | 28 | 24k | 1 | -- | -- | 0,75 / 0,54 | 0,91 / 0,83 | 2,92 / 2,20 | 2,30 / 1,73 | 1,35 / 1,31 | 2,70 / 2,59 |
| DAC | 77 | 44,1k | 1 | 861 | 1 | 0,30 / 0,20 | 0,76 / 0,68 | 1,55 / 1,36 | 1,24 / 1,15 | 1,25 / 1,18 | 2,71 / 2,54 |
| SpeechTokenizer | 120 | 16k | 1 | 1000 | 2 | 0,36 / 0,25 | 0,77 / 0,68 | 1,59 / 1,38 | 1,25 / 1,17 | -- / -- | -- / -- |
| Mimi | 96 | 24k | 1 | 1100 | 8 | 0,74 / 0,59 | 0,91 / 0,85 | 2,80 / 2,24 | 2,25 / 1,78 | 1,24 / 1,19 | 2,62 / 2,49 |
| MOSS-Audio-Tokenizer-Nano | 22 | 48k | 2 | 750 | 6 | 0,64 / 0,61 | 0,90 / 0,85 | 2,65 / 2,28 | 2,11 / 1,87 | 1,04 / 1,01 | 2,42 / 2,27 |
| MOSS-Audio-Tokenizer-Nano | 22 | 48k | 2 | 1000 | 8 | 0,75 / 0,69 | 0,92 / 0,87 | 2,92 / 2,48 | 2,36 / 2,04 | 1,00 / 0,97 | 2,37 / 2,22 |
| EnCodec | 19 | 48k | 2 | 1500 | 1 | 0,35 / 0,30 | 0,76 / 0,75 | 1,54 / 1,60 | 1,25 / 1,32 | 1,25 / 1,05 | 2,73 / 2,30 |
| SpeechTokenizer | 120 | 16k | 1 | 1500 | 3 | 0,52 / 0,38 | 0,84 / 0,75 | 2,00 / 1,60 | 1,57 / 1,33 | -- / -- | -- / -- |
| Mimi | 96 | 24k | 1 | 1512,5 | 11 | 0,82 / 0,67 | 0,92 / 0,88 | 3,10 / 2,50 | 2,54 / 2,00 | 1,19 / 1,14 | 2,55 / 2,42 |
| DAC | 77 | 44,1k | 1 | 1723 | 2 | 0,57 / 0,47 | 0,86 / 0,80 | 2,21 / 1,85 | 1,74 / 1,49 | 1,03 / 0,99 | 2,43 / 2,26 |
| SpeechTokenizer | 120 | 16k | 1 | 2000 | 4 | 0,66 / 0,50 | 0,88 / 0,80 | 2,38 / 1,79 | 1,92 / 1,49 | -- / -- | -- / -- |
| Mimi | 96 | 24k | 1 | 2062,5 | 15 | 0,87 / 0,73 | 0,94 / 0,90 | 3,36 / 2,76 | 2,81 / 2,22 | 1,14 / 1,09 | 2,49 / 2,36 |
| MOSS-Audio-Tokenizer-Nano | 22 | 48k | 2 | 1500 | 12 | 0,84 / 0,77 | 0,94 / 0,90 | 3,25 / 2,77 | 2,71 / 2,31 | 0,95 / 0,91 | 2,31 / 2,14 |
| MOSS-Audio-Tokenizer-Nano | 22 | 48k | 2 | 2000 | 16 | 0,88 / 0,81 | 0,95 / 0,91 | 3,40 / 2,93 | 2,89 / 2,47 | 0,93 / 0,89 | 2,28 / 2,11 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 22M de parametros, los pesos en precision completa ocupan aproximadamente 88 MB (FP32) o 44 MB (FP16/BF16); el consumo real de VRAM depende de la longitud del audio procesado y del tamano de lote.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente; para lotes grandes o audio largo conviene una GPU de datacenter (A100, H100) o una RTX 4090.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer reciente (RTX 3060 en adelante) e incluso en CPU para audios cortos.
- Opciones de despliegue: transformers con `trust_remote_code=True` (implementacion remote-code oficial); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no se publican cifras concretas; la arquitectura causal y la tasa de 12,5 Hz estan disenadas para streaming de baja latencia.

## Comparativa con modelos similares

| Modelo | Params (M) | Muestreo / canales | Bitrate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Audio-Tokenizer-Nano | 22 | 48 kHz / 2 | 0,125-2 kbps | Apache 2.0 | Hugging Face (transformers, remote code) |
| EnCodec | 19 | 48 kHz / 2 | hasta 1,5 kbps (1 codebook en tabla) | no disponible en la informacion | Hugging Face / Meta |
| DAC | 77 | 44,1 kHz / 1 | 861-1723 bps | no disponible en la informacion | Hugging Face / Descript |
| Mimi | 96 | 24 kHz / 1 | 1100-2062,5 bps | no disponible en la informacion | Hugging Face / Kyutai |
| SpeechTokenizer | 120 | 16 kHz / 1 | 1000-2000 bps | no disponible en la informacion | Hugging Face |

En reconstruccion de habla a bitrates comparables (1000-2000 bps), MOSS-Audio-Tokenizer-Nano iguala o supera a Mimi y DAC en SIM, STOI y PESQ, con un tamano mucho menor que Mimi o SpeechTokenizer. En audio y musica obtiene el mejor Mel-Loss y STFT-Dist. de la tabla, con la salvedad de que es el unico con estereo nativo a 48 kHz.

## Limitaciones y advertencias

- Es un tokenizador de audio, no un modelo generativo de texto: no responde preguntas, no razona ni ejecuta tool calling.
- No se documentan sesgos especificos; al evaluarse principalmente en ingles y chino, el rendimiento en otros idiomas no esta caracterizado.
- La reconstruccion es con perdida: a bitrates bajos (0,125 kbps) la fidelidad cae de forma notable respecto a 2 kbps.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- Los enlaces de la model card apuntan al repositorio OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano, mientras que el ID publicado es hoangkhang26522/MOSS-Audio-Tokenizer-Nano; verificar el origen y la integridad de los pesos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar los terminos completos.
- No se publican datos de entrenamiento ni evaluaciones fuera de las metricas de reconstruccion, lo que limita la evaluacion de robustez en dominios no vistos.

## Enlaces

- Hugging Face: https://huggingface.co/hoangkhang26522/MOSS-Audio-Tokenizer-Nano
- Paper de arquitectura: https://arxiv.org/abs/2602.10934
- Segundo paper referenciado en los tags: https://arxiv.org/abs/2603.18090
- Repositorio de referencia citado en la model card: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano
