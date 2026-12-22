# mlboydaisuke/Semantic-DACVAE-Japanese-32dim-Fast-Decoder-LiteRT

## Resumen

Semantic-DACVAE-Japanese-32dim-Fast-Decoder-LiteRT es una conversion no oficial a LiteRT (TFLite) del codec de audio neuronal Semantic-DACVAE-Japanese-32dim-Fast-Decoder de Aratako. El modelo se compone de dos ficheros: un encoder que transforma voz en japones en 25 vectores de 32 dimensiones por segundo (latentes a 25 Hz) y un decoder que reconstruye audio a 24 kHz a partir de esos vectores. La conversion la firma mlboydaisuke y mantiene los pesos en float32, reescribiendo el preprocesado de audio y la STFT inversa en NumPy.

Su relevancia radica en que permite ejecutar un codec neuronal de voz enteramente en dispositivo (on-device), sin GPU, sobre telefonos Android mediante el runtime LiteRT. Los dos ficheros suman unos 146 MB (109 MB el encoder y 37,5 MB el decoder), lo que los hace viables en movil. Ademas, el decoder puede convertir en audio los vectores generados por modelos TTS como Irodori-TTS-v5-Small, que no se incluye en el repositorio.

Se trata de un modelo de audio-a-audio orientado exclusivamente a habla japonesa, con licencia MIT, y con velocidad de inferencia aun en proceso de optimizacion segun el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de codec de audio (encoder/decoder) convertido a LiteRT/TFLite; basado en DACVAE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; latentes de 25 frames por segundo, cada frame de 40 ms |
| Tipos de cuantizacion | float32 (sin cuantizacion adicional en esta conversion) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT (el modelo original deriva de facebook/dacvae-watermarked, Apache 2.0) |
| Formato de pesos | TFLite/LiteRT (`encoder.tflite`, `decoder.tflite`) |

## Arquitectura y entrenamiento

El modelo es un codec de audio neuronal de tipo VAE (DACVAE) con un encoder y un decoder separados. El encoder recibe audio mono a 48 kHz con forma de entrada [1, 1, samples, 1] (15.360 muestras por ventana, o multiplos de 1.920 tras redimensionar) y produce latentes de forma [1, 1, frames, 32], es decir, 25 vectores de 32 dimensiones por segundo. El decoder toma esos latentes con forma [1, 96, 32] junto con una mascara [1, 288, 1] y devuelve un espectro de forma [1, 288, 1282], del que se reconstruye audio a 24 kHz mediante STFT inversa.

La conversion a LiteRT mantiene los pesos en float32 y reescribe en NumPy el preprocesado de audio (promediado de canales, normalizacion de sonoridad a aproximadamente -16 LUFS y padding al siguiente frame de 40 ms) y la `istft()`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada. El modelo original esta vinculado a facebook/dacvae-watermarked, lo que sugiere una base de codec DACVAE con marcado de agua, aunque los detalles de entrenamiento del modelo japones no se detallan.

## Capacidades

- Codificacion de voz japonesa a latentes discretos de 32 dimensiones a 25 Hz (frames de 40 ms).
- Decodificacion de latentes a audio mono de 24 kHz, 16 bits.
- Reconstruccion de audio a partir de latentes generados por modelos TTS externos como Irodori-TTS-v5-Small (no incluido).
- Procesado de entrada flexible: WAV de cualquier frecuencia de muestreo y numero de canales, en PCM de 8 a 32 bits o float de 32/64 bits.
- Ejecucion on-device en CPU mediante LiteRT (probado en Pixel 8a y Pixel 11 Pro con LiteRT 1.4.2).
- No soporta tool calling, agentes, vision, audio generativo de texto ni razonamiento multi-paso; es un codec, no un modelo de lenguaje.

## Casos de uso

- TTS on-device en aplicaciones Android: el decoder convierte los latentes producidos por un modelo TTS japones (por ejemplo Irodori-TTS-v5-Small) en voz sintetizada a 24 kHz sin salir del telefono, lo que permite asistentes de voz sin conexion y sin enviar audio a la nube.
- Compresion de voz para almacenamiento o transmision: el encoder reduce voz japonesa a 25 frames por segundo de 32 valores float, una representacion mucho mas compacta que el PCM a 48 kHz, util para grabar o transmitir voz en dispositivos con poco ancho de banda.
- Reconstruccion de voz en pipelines de investigacion: permite decodificar latentes guardados en `.npy` (forma [1, frames, 32] o [frames, 32]) para evaluar modelos de codificacion o TTS sin depender de PyTorch.
- Prototipado de codecs de voz en movil: sirve como referencia de calidad y latencia para comparar implementaciones LiteRT frente a PyTorch en CPU (SNR de 89 dB o mas frente al original en las pruebas del autor).
- Aplicaciones de accesibilidad en Android: lectura en voz alta de texto japones en local, con latencia baja (decodificar 3,6 s de audio desde latentes tarda 0,3 s en un Intel Core Ultra 9 386H).
- Evaluacion de calidad de audio en entornos sin GPU: el encoder y el decoder corren en CPU con tiempos de 1,0 a 3,8 s para clips de 1,3 a 7,6 s, lo que facilita pruebas automatizadas en servidores sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta metricas de fidelidad frente a la implementacion original en PyTorch (CPU Linux):

| Prueba | Resultado |
|---|---|
| Diferencia maxima por muestra 16-bit frente al original | <= 0,0001 de escala completa |
| SNR frente al original (8 entradas de prueba) | >= 89 dB |
| SNR en Pixel 8a / Pixel 11 Pro (latentes) | 114,7 dB |
| SNR en Pixel 8a / Pixel 11 Pro (audio) | 106,9 dB |
| Tiempo de codificacion+decodificacion (Intel Core Ultra 9 386H, clips de 1,3-7,6 s) | 1,0-3,8 s |
| Tiempo de decodificacion de 3,6 s desde latentes (mismo equipo) | 0,3 s |

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU. El encoder ocupa 109 MB en float32 y el decoder 37,5 MB, por lo que el modelo completo cabe holgadamente en memoria de un telefono.
- GPU recomendadas: no se requiere GPU. En Pixel 8a y Pixel 11 Pro el decoder no cargo en GPU; el autor recomienda usar CPU.
- Cabe en cualquier dispositivo con CPU y al menos ~150 MB de memoria libre, incluidos telefonos Android de gama media.
- Opciones de despliegue: LiteRT (`ai-edge-litert==2.5.0`) con Python 3.12 en Linux x86-64 para pruebas de escritorio; en movil, el runtime LiteRT 1.4.2 en Android (probado en Pixel 8a y Pixel 11 Pro).
- Latencia y throughput: 0,3 s para decodificar 3,6 s de audio desde latentes en un Intel Core Ultra 9 386H; 1,0-3,8 s para codificar y decodificar clips de 1,3 a 7,6 s incluyendo la carga del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Latentes | Frecuencia de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Semantic-DACVAE-Japanese-32dim-Fast-Decoder-LiteRT | Codec VAE LiteRT (on-device) | 32 dim, 25 Hz | 24 kHz | MIT | Hugging Face, conversion no oficial |
| Aratako/Semantic-DACVAE-Japanese-32dim-Fast-Decoder | Codec VAE original (PyTorch) | 32 dim, 25 Hz | 24 kHz | MIT | Hugging Face |
| facebook/dacvae-watermarked | Codec VAE base con marcado de agua | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de comparativas de rendimiento con otros codecs de voz en la informacion proporcionada.

## Limitaciones y advertencias

- Usar CPU: en los dispositivos probados (Pixel 8a y Pixel 11 Pro) el decoder no cargo en GPU.
- Disenado para habla japonesa; la musica y otros idiomas no se comprobaron.
- Las pruebas de calidad del modelo original no se ejecutaron sobre estos ficheros.
- No incluye codigo de aplicacion Android: una app debe portar el preprocesado, el enventanado, el padding y la mascara del decoder, y la `istft()` de `semantic_dacvae_litert.py`.
- No probado en Mac, Windows, iPhone, NPUs ni telefonos distintos de Pixel 8a y Pixel 11 Pro.
- La velocidad de inferencia aun se esta optimizando segun el autor.
- El preprocesado normaliza la sonoridad a aproximadamente -16 LUFS y anade padding al final hasta un frame completo de 40 ms, por lo que la salida puede sonar mas fuerte o mas floja y ser ligeramente mas larga que la entrada.
- Riesgo de alucinacion no aplica en el sentido de modelos de lenguaje, pero la reconstruccion es lossy y puede introducir artefactos en audio fuera de dominio (musica, ruido, otras lenguas).
- Licencia MIT para el modelo convertido; el modelo base deriva de facebook/dacvae-watermarked bajo Apache 2.0, cuyas condiciones deben respetarse al redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Semantic-DACVAE-Japanese-32dim-Fast-Decoder-LiteRT
- Modelo original: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim-Fast-Decoder
- Revision del modelo original usada en la conversion: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim-Fast-Decoder/tree/07a777cadedefe89c69a542abf3299b9f90e98c0
- Modelo TTS complementario (no incluido): https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Modelo base DACVAE con marcado de agua: https://huggingface.co/facebook/dacvae-watermarked
- Licencia del modelo convertido: https://huggingface.co/mlboydaisuke/Semantic-DACVAE-Japanese-32dim-Fast-Decoder-LiteRT/blob/main/LICENSE
- Licencia del modelo base DACVAE: https://huggingface.co/mlboydaisuke/Semantic-DACVAE-Japanese-32dim-Fast-Decoder-LiteRT/blob/main/LICENSE-dacvae
