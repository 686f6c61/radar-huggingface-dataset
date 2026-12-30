# DictionLabs/koasr-nano-engine-coreml

## Resumen

KoASR Nano Engine CoreML es la conversion a Core ML de KoASR-Nano-450M (version V5.1.3), un modelo de reconocimiento automatico del habla (ASR) en coreano desarrollado originalmente por Woonggi Min (`minpeter`) y publicado en formato Core ML por DictionLabs. Su proposito es ejecutar transcripcion de voz en coreano de forma local en iPhone, iPad y Mac, aprovechando el Neural Engine de los chips Apple sin necesidad de conexion a red ni de servidores externos.

El modelo deriva de `CohereLabs/cohere-transcribe-2.0-nano` y contiene aproximadamente 450 millones de parametros, con el encoder y el decoder cuantizados a 8 bits en formato `.mlmodelc`. La conversion no incluye reentrenamiento: los pesos son los mismos del checkpoint original, mas un clip de verificacion (`check.wav`) de 7,0 segundos extraido de FLEURS (coreano) para comprobar que el dispositivo calcula correctamente el modelo tras la carga.

Es relevante ahora porque demuestra un flujo completo de despliegue de ASR neural en dispositivos Apple con requisitos muy bajos (iOS 17 o macOS 14) y licencia Apache-2.0, lo que facilita su integracion comercial en aplicaciones nativas de dictado, subtitulado o transcripcion offline en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR con atencion cruzada y cache de decoder (conversion Core ML del modelo original) |
| Parametros totales | Aproximadamente 450 millones (segun nombre del modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 35 s, pero con limite de 251 tokens generados por ventana; se recomienda procesar en ventanas de 25 s |
| Tipos de cuantizacion | Pesos de encoder y decoder en 8 bits; `cohere_cross_kv` en 16 bits |
| Idiomas soportados | Coreano (ko); puede transcribir palabras en ingles con caracteres latinos en aproximadamente la mitad de los casos |
| Licencia | Apache-2.0 (el clip `check.wav` bajo CC BY 4.0) |
| Formato de pesos | Core ML (`.mlmodelc`), mas `vocab.json` con 16.384 tokens y `check.wav` |

## Arquitectura y entrenamiento

La arquitectura es un encoder-decoder tipo transformer para reconocimiento de voz, heredado de `CohereLabs/cohere-transcribe-2.0-nano` y afinado al coreano por Woonggi Min en el modelo `minpeter/koasr-nano-450m`. El pipeline Core ML divide el modelo en tres componentes: `cohere_encoder_v3.mlmodelc` (recibe caracteristicas mel `[1,128,3500]` y su longitud, y produce `[1,438,1024]`), `cohere_cross_kv.mlmodelc` (calcula las claves y valores de atencion cruzada una vez por ventana) y `cohere_decoder_cache_external_v5_int8.mlmodelc` (decodifica token a token con una cache de 256 posiciones).

La conversion no implica entrenamiento adicional: se cuantizaron los pesos y se exportaron a `.mlmodelc`. No se incluyen las cabezas de timestamps por palabra del modelo original. El prompt de entrada es `13764, 7, 4, 5, 222, 110` (222 para salida limpia, 221 para transcripcion literal, 110 para coreano) y el token de fin es `3`. La lista de datos de entrenamiento del modelo base esta en `DATA_ATTRIBUTION.md` del repositorio original.

## Capacidades

- Transcripcion de voz en coreano a partir de audio mono a 16 kHz, en ventanas de hasta 35 s (recomendado 25 s).
- Generacion de texto limpio o transcripcion literal, seleccionable mediante el prompt.
- Escritura ocasional de palabras en ingles con caracteres latinos (aproximadamente la mitad en pruebas mixtas coreano-ingles).
- Ejecucion local en dispositivo con aceleracion por Neural Engine o por CPU.
- Verificacion de integridad de computo mediante el clip `check.wav` incluido.
- No dispone de salida de timestamps por palabra (cabezas no incluidas en la conversion).
- Sin capacidades de vision, audio bidireccional, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Aplicaciones de dictado en iOS y macOS: integracion en apps nativas que transcriban voz a texto en coreano sin enviar audio a servidores, gracias a la ejecucion con Core ML y al requisito de iOS 17 o macOS 14.
- Subtitulado offline de grabaciones en coreano: procesar audio en ventanas de 25 s para generar subtitulos o transcripciones en dispositivos Apple sin conectividad.
- Transcripcion de notas de voz y reuniones: cortar el audio en segmentos de 25 s en silencios para minimizar la perdida de contenido causada por el limite de 251 tokens.
- Pruebas automaticas de calidad de modelos en dispositivo: usar `check.wav` como test de regresion tras cargar el modelo para comprobar que el Neural Engine produce la transcripcion esperada con 0,00 % de errores.
- Prototipado de asistentes de voz en coreano en entornos Apple: sustituir APIs en la nube por inferencia local cuando la privacidad del audio sea un requisito.
- Investigacion sobre la cuantizacion y el rendimiento de ASR en Neural Engine: comparar resultados entre Neural Engine y CPU con el mismo modelo, como documenta el autor en su tabla de errores.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| FLEURS coreano, test (Mac) | 4,6 % de caracteres erroneos |
| 120 clips de FLEURS y Common Voice (21 con ruido de cafeteria) | 6,5 % de caracteres erroneos |
| Coreano mezclado con ingles (HiKE) | 16,6 % de caracteres erroneos |
| Clip de verificacion `check.wav` (Neural Engine / CPU) | 0,00 % / 0,00 % |
| 32 grabaciones de un hablante, 90-95 s, ventanas de 25 s (161 ventanas, sin cortes) | 5,60 % en Neural Engine, 5,63 % en CPU |
| Las mismas 396 frases una a una | 4,73 % en Neural Engine, 4,76 % en CPU |

Para audio largo (90-95 s de un solo hablante) el autor compara ventanas de 35 s y de 25 s:

| Escenario | Ventanas de 35 s | Ventanas de 25 s |
|---|---|---|
| Velocidad normal, 32 grabaciones | 6,6 % | 5,6 % |
| 1,3 veces mas rapido, 18 grabaciones | 6,4 % (11 de 54 ventanas cortadas) | 6,0 % (ninguna cortada) |
| 1,6 veces mas rapido, 18 grabaciones | 13,2 % (20 de 36 ventanas cortadas) | 6,9 % (ninguna cortada) |

## Requisitos de hardware

- Dispositivos Apple compatibles con Core ML: iPhone, iPad y Mac con iOS 17 o macOS 14 como minimo.
- Tamano del repositorio: 0,5 GB; el modelo completo cabe en memoria de cualquier iPhone moderno con Neural Engine.
- Inferencia ejecutable en Neural Engine o en CPU, sin GPU CUDA.
- No aplica despliegue en vLLM, llama.cpp, Ollama o TGI, al estar en formato Core ML; el despliegue se realiza integrando los `.mlmodelc` en una app Swift/Objective-C.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| KoASR Nano Engine CoreML | ~450 M | 35 s (recomendado 25 s), 251 tokens | Apache-2.0 | Hugging Face | Core ML |
| `minpeter/koasr-nano-450m` (V5.1.3) | ~450 M | Ventana equivalente, con cabezas de timestamps por palabra | Apache-2.0 | Hugging Face | No disponible en el repositorio mostrado |
| `CohereLabs/cohere-transcribe-2.0-nano` | ~450 M (familia nano) | No disponible | Apache-2.0 | Hugging Face | No disponible |

No hay datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se ofrece comparacion numerica de rendimiento.

## Limitaciones y advertencias

- Varios hablantes en una misma grabacion: el modelo puede omitir frases enteras de uno de ellos; con volumenes distintos, el error sube al 15,2 % en 16 grabaciones frente al 7,4 % con volumen igualado.
- Ruido de cafeteria y metro: puede generar texto que nadie dijo (14 de 40 clips); con silencio digital, ruido blanco y ruido de calle no produjo texto (0 de 36).
- Repeticion hasta el limite de tokens: sucede tambien con voz (5 de 1.623 clips); sobre ruido puede escribir `qwen3_asr` y texto sin sentido. Conviene recortar esas colas.
- Evaluado solo con habla leida; no se ha probado con dictado real y ningun hablante nativo de coreano lo ha evaluado subjetivamente.
- El modelo se entreno con otras particiones de FLEURS, Common Voice y Zeroth-Korean, por lo que otra voz o dominio puede aumentar los errores.
- Limite de 251 tokens por ventana: el audio mas alla de ese limite se pierde, lo que obliga a trocear en ventanas de 25 s cortadas en silencios.
- Escritura de palabras en ingles en caracteres latinos solo en aproximadamente la mitad de los casos; no se garantiza consistencia.
- Requiere iOS 17 o macOS 14 y no incluye cabezas de timestamps por palabra.
- Uso comercial permitido por la licencia Apache-2.0, pero deberia validarse en produccion por los fallos en ruido y multi-hablante; `check.wav` esta bajo CC BY 4.0 y requiere atribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DictionLabs/koasr-nano-engine-coreml
- Modelo base (Woonggi Min): https://huggingface.co/minpeter/koasr-nano-450m
- Datos de entrenamiento del modelo base: https://huggingface.co/minpeter/koasr-nano-450m/blob/main/DATA_ATTRIBUTION.md
- Modelo origen de Cohere Labs: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Zeroth-Korean: https://www.openslr.org/40/
- Conversion previa de DictionLabs: https://huggingface.co/DictionLabs/koasr-nano-450m-coreml
