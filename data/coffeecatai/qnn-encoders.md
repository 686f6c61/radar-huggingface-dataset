# coffeecatai/qnn-encoders

## Resumen

`coffeecatai/qnn-encoders` es una coleccion de encoders de audio para modelos de reconocimiento automatico del habla (ASR), compilados como context binaries de Qualcomm AI Engine Direct 2.50 para el backend QNN HTP y ejecutables sobre la NPU Hexagon de distintos SoC Snapdragon. El repositorio no contiene un modelo unico: agrupa los encoders de Qwen3-ASR 0.6B y 1.7B, Whisper small, Whisper large-v3-turbo, Cohere Transcribe Arabic, Cohere Transcribe 2.0 nano y Cohere Transcribe 2.0, cada uno con variantes por arquitectura Hexagon (`qnn-v69`, `qnn-v73`, `qnn-v75`, `qnn-v79`, `qnn-v81`).

El problema que resuelve es la ejecucion en dispositivo (on-device) de la etapa de encoding de audio de pipelines ASR sobre aceleradores moviles, evitando depender de una GPU o de la nube. Cada binario expone una grafica con una ventana fija de 30 s (35 s en los modelos Cohere Transcribe 2.0), con entradas y salidas en float32 o cuantizadas segun declare el propio binario. El repo ocupa 53,7 GB y los ficheros de mas de 1 MB estan comprimidos con zstd (`.zst`).

Es relevante porque permite desplegar encoders de modelos ASR modernos en telefonos y dispositivos con Snapdragon 8 Gen 1 a 8 Elite Gen 5, con variantes `fp16` para HTP con computo fp16 y `w8a16` (pesos de 8 bits, activaciones de 16 bits, calibrado) para generaciones que no lo soportan. La licencia es "other" con nombre `per-model`: cada directorio de modelo lleva su propio `LICENSE` y `NOTICE` (Apache 2.0 para los Qwen3-ASR y Cohere, MIT para los Whisper).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders de audio de modelos ASR (transformer/encoder-decoder), compilados como context binaries QNN HTP para NPU Hexagon |
| Parametros totales | No disponible (depende del encoder: Qwen3-ASR 0.6B, Qwen3-ASR 1.7B, Whisper small, Whisper large-v3-turbo, Cohere Transcribe Arabic, Cohere Transcribe 2.0 nano, Cohere Transcribe 2.0) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio fija de 30 s (35 s en Cohere Transcribe 2.0 y 2.0 nano); no es contexto de texto |
| Tipos de cuantizacion | `fp16` (HTP con computo fp16, serie 8) y `w8a16` (pesos 8 bits, activaciones 16 bits, calibrado) segun variante y arquitectura |
| Idiomas soportados | No disponible de forma agregada; evaluado en FLEURS con en, de, ar, hi y 14 idiomas en Cohere Transcribe 2.0 nano |
| Licencia | `other` con nombre `per-model`; Apache 2.0 (Qwen3-ASR, Cohere), MIT (Whisper) |
| Formato de pesos | Context binaries QNN (`encoder.bin`, `chunk00.bin`...`chunk05.bin`), comprimidos en `.zst` |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: convierte y compila los encoders de audio de modelos ASR existentes a context binaries de Qualcomm AI Engine Direct 2.50 con backend QNN HTP. Cada binario contiene una grafica con ventana fija y tensores de entrada/salida con forma `[1, ...]`, en float32 o cuantizados segun declare el binario (los parametros de cuantizacion van embebidos). Las variantes se organizan por arquitectura Hexagon: `qnn-v69` (Snapdragon 8 Gen 1), `qnn-v73` (8 Gen 2, 7 Gen 4), `qnn-v75` (8 Gen 3), `qnn-v79` (8 Elite) y `qnn-v81` (8 Elite Gen 5).

Las interfaces de tensor son especificas por modelo. Qwen3-ASR 0.6B recibe `mel` [1, 128, 3000] y `length` [1] int32 y produce [1, 390, 1024]; Qwen3-ASR 1.7B produce [1, 390, 2048]. Whisper small recibe `mel` [1, 80, 3000] y produce [1, 1500, 768]; Whisper large-v3-turbo recibe `mel` [1, 128, 3000] y produce [1, 1500, 1280], y solo tiene variantes v75, v79 y v81 porque el binario necesita mas memoria NPU de la que ofrecen v69 y v73 para una grafica. Cohere Transcribe Arabic se divide en tres partes (`chunk00` a `chunk02`) con entradas `mel`, `length`, `hidden`, `key_mask` y `pad_mask`. Cohere Transcribe 2.0 nano usa ventana de 35 s (`mel` [1, 128, 3500], salida [1, 438, 1024], con las primeras ceil(`length`/8) filas validas) e incluye la proyeccion encoder-decoder. Cohere Transcribe 2.0 se reparte en seis partes de ocho bloques (`chunk00` a `chunk05`, unos 680 MB cada una).

## Capacidades

- Extraccion de caracteristicas de audio (log-mel) para pipelines ASR: convierte 30 s (o 35 s) de audio en representaciones que alimentan al decoder del modelo ASR correspondiente.
- Soporte de multiples familias ASR: Qwen3-ASR 0.6B y 1.7B, Whisper small y large-v3-turbo, Cohere Transcribe Arabic, Cohere Transcribe 2.0 nano y Cohere Transcribe 2.0.
- Ejecucion en NPU Hexagon via QNN HTP, con variantes por generacion de Snapdragon.
- Cuantizacion selectiva: `fp16` en HTP con computo fp16 y `w8a16` calibrado en generaciones sin soporte fp16.
- No incluye decoder, tokenizer ni logica de decodificacion: solo la etapa de encoder.
- No dispone de tool calling, function calling, modo thinking ni capacidades de agente; no es un modelo generativo de texto.
- Capacidades multilingues heredadas del modelo ASR de origen (evaluado en FLEURS con en, de, ar, hi y 14 idiomas en Cohere Transcribe 2.0 nano).

## Casos de uso

- Transcripcion on-device en telefonos Snapdragon: desplegar el encoder de Qwen3-ASR 0.6B o Whisper small en el HTP de un 8 Gen 1 o 8 Gen 2 para transcribir audio localmente sin enviar datos a la nube, usando la variante `qnn-v69-fp16` o `qnn-v73-fp16` segun el SoC.
- Asistentes de voz en dispositivos con Snapdragon 8 Gen 3 o superior: usar Whisper large-v3-turbo (`qnn-v75-fp16`) o Qwen3-ASR 1.7B para dictado y comandos de voz con mayor precision, aprovechando la ventana de 30 s por grafica.
- Transcripcion de arabe en movil: emplear Cohere Transcribe Arabic en variantes `w8a16` (v73 a v81) para pipelines ASR especificos de arabe, ejecutando los tres chunks en orden con las mascaras `key_mask` y `pad_mask`.
- Pipelines ASR multilingues con ventana de 35 s: integrar Cohere Transcribe 2.0 nano (`qnn-v69-fp16` a `qnn-v81-fp16`), que incluye la proyeccion encoder-decoder y cubre 14 idiomas en evaluacion, para transcripcion de audio de hasta 35 s por pasada.
- Procesamiento por lotes en el borde con Cohere Transcribe 2.0: ejecutar los seis chunks de ocho bloques secuencialmente para obtener representaciones [1, 438, 1280] en dispositivos de gama alta (v69 a v81), utiles en grabadoras o dispositivos IoT con Snapdragon.
- Evaluacion y prototipado de ASR en dispositivo: comparar el WER/CER del encoder convertido frente al encoder PyTorch original en el mismo pipeline, usando los datos de FLEURS reportados (por ejemplo, 4,20 % frente a 4,02 % en arabe para Cohere Transcribe Arabic).
- Integracion en aplicaciones Android con QNN: cargar los context binaries mediante Qualcomm AI Engine Direct y alimentar el decoder del modelo ASR correspondiente, gestionando la descompresion `.zst` previa de los ficheros mayores de 1 MB.

## Benchmarks y rendimiento

| Modelo / variante | Metrica | Resultado | Referencia |
|---|---|---|---|
| Qwen3-ASR 0.6B `fp16` | Similitud coseno vs. encoder fp32 PyTorch | 0,9994 media; 0,9885 minimo | — |
| Qwen3-ASR 0.6B `fp16` | WER/CER en FLEURS (en, de, ar, hi; 240 clips) | -0,37 a +0,39 puntos vs. encoder sin convertir | Mismo pipeline |
| Qwen3-ASR 0.6B `w8a16` | WER/CER en FLEURS (en, de, ar, hi; 240 clips) | -0,46 a +0,92 puntos vs. encoder sin convertir | Mismo pipeline |
| Qwen3-ASR 1.7B `fp16` | WER/CER en FLEURS (en, de, ar, hi; 240 clips) | -0,27 a +0,33 puntos vs. encoder sin convertir (58/60 clips en ingles identicos) | Mismo pipeline |
| Whisper small `fp16` | WER en FLEURS (en, de; 120 clips) | +0,07 a +0,38 puntos vs. encoder fp32 PyTorch | Mismo pipeline |
| Whisper small `w8a16` | WER en FLEURS (en, de; 120 clips) | +0,30 a +0,36 puntos vs. encoder fp32 PyTorch | Mismo pipeline |
| Whisper large-v3-turbo `fp16` | WER en FLEURS (en, de; 120 clips) | -0,14 a +0,00 puntos vs. encoder fp32 PyTorch (58/60 y 57/60 clips identicos) | Mismo pipeline |
| Cohere Transcribe Arabic `w8a16` | WER en FLEURS arabe (60 clips) | 4,20 % vs. 4,02 % del encoder sin convertir | Mismo pipeline |
| Cohere Transcribe 2.0 nano `fp16` | Similitud coseno vs. encoder fp32 PyTorch | 0,998 (v69, v73, v75) y 0,999 (v79, v81) media, 33 clips en 14 idiomas | — |
| Cohere Transcribe 2.0 nano `v75 fp16` | WER en FLEURS (150 en_us + 150 de_de) | 4,20 % / 3,75 %, igual que el encoder fp32 (296/300 transcripciones identicas) | Mismo pipeline |

No se han publicado resultados de benchmarks comparativos frente a otros modelos ASR en la informacion disponible; las cifras anteriores miden la fidelidad de la conversion respecto al encoder original.

## Requisitos de hardware

- NPU Hexagon obligatoria: el repo solo contiene context binaries QNN HTP; no hay pesos en safetensors ni GGUF para ejecucion en GPU o CPU.
- SoC compatibles: Snapdragon 8 Gen 1 (`qnn-v69`), 8 Gen 2 y 7 Gen 4 (`qnn-v73`), 8 Gen 3 (`qnn-v75`), 8 Elite (`qnn-v79`) y 8 Elite Gen 5 (`qnn-v81`).
- Variantes `fp16` solo en HTP con computo fp16 (serie 8); en el resto debe usarse `w8a16` cuando exista (Qwen3-ASR 0.6B, Whisper small y Cohere Transcribe Arabic en v73).
- Whisper large-v3-turbo no tiene variantes para v69 ni v73: el context binary requiere mas memoria NPU de la que esas generaciones asignan a una grafica.
- Cohere Transcribe 2.0 se divide en seis chunks de unos 680 MB cada uno para ajustarse a la memoria NPU; Cohere Transcribe Arabic en tres chunks.
- Almacenamiento: repo de 53,7 GB; los ficheros mayores de 1 MB estan en `.zst` y deben descomprimirse antes de usar.
- Despliegue: Qualcomm AI Engine Direct 2.50 con backend QNN HTP. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| `coffeecatai/qnn-encoders` (Qwen3-ASR 0.6B) | 0,6B (encoder) | 30 s | Apache 2.0 | QNN HTP, v69 a v81, fp16 y w8a16 en v73 |
| Qwen/Qwen3-ASR-0.6B | 0,6B | No disponible | Apache 2.0 | Pesos PyTorch en Hugging Face |
| `coffeecatai/qnn-encoders` (Whisper small) | 244M (Whisper small) | 30 s | MIT | QNN HTP, v69 a v81, fp16 y w8a16 en v73 |
| OpenAI Whisper small | 244M | 30 s | MIT | Pesos PyTorch en GitHub/Hugging Face |
| `coffeecatai/qnn-encoders` (Whisper large-v3-turbo) | 809M (Whisper large-v3-turbo) | 30 s | MIT | QNN HTP, solo v75, v79 y v81 |
| `coffeecatai/qnn-encoders` (Cohere Transcribe 2.0 nano) | No disponible | 35 s | Apache 2.0 | QNN HTP, v69 a v81, fp16 |

La diferencia principal frente a los modelos originales es el formato y el destino de ejecucion: los originales se distribuyen como pesos PyTorch para GPU/CPU, mientras que este repo ofrece context binaries para NPU Hexagon con cuantizacion `fp16` o `w8a16` y fidelidad medida frente al encoder sin convertir.

## Limitaciones y advertencias

- Solo contiene encoders: no incluye decoder, tokenizer, logica de decodificacion ni pipeline ASR completo; el usuario debe aportar el resto del pipeline.
- Dependencia total de hardware Qualcomm Hexagon y de Qualcomm AI Engine Direct 2.50; no es ejecutable en GPU NVIDIA, CPU ni otros aceleradores.
- Ventana fija de 30 s (35 s en Cohere Transcribe 2.0 y 2.0 nano): audios mas largos requieren segmentacion y gestion de solapamientos.
- Whisper large-v3-turbo no esta disponible para Snapdragon 8 Gen 1 ni 8 Gen 2/7 Gen 4 por limites de memoria NPU.
- La licencia es `other` con nombre `per-model`: cada subdirectorio tiene su propio `LICENSE` y `NOTICE`, por lo que hay que revisar la licencia de cada modelo antes de uso comercial (Apache 2.0 en Qwen3-ASR y Cohere, MIT en Whisper).
- Los ficheros mayores de 1 MB estan comprimidos en `.zst` y deben descomprimirse antes de cargarlos.
- La cuantizacion `w8a16` introduce una degradacion pequena pero medible: hasta +0,92 puntos de WER/CER en Qwen3-ASR 0.6B y +0,36 en Whisper small.
- No se dispone de datos de latencia, throughput ni consumo energetico en la informacion proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- No se especifican sesgos conocidos ni tasas de alucinacion; dependen del modelo ASR de origen y del decoder utilizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/coffeecatai/qnn-encoders
- Licencias por modelo: https://huggingface.co/coffeecatai/qnn-encoders/tree/main
- Qwen3-ASR 0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Qwen3-ASR 1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Whisper (OpenAI): https://github.com/openai/whisper
- Cohere Transcribe Arabic: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
- Cohere Transcribe 2.0 nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
