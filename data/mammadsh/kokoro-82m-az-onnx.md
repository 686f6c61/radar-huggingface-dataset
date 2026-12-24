# mammadsh/kokoro-82m-az-ONNX

## Resumen

Kokoro-82M Azerbaijani ONNX es una exportación del modelo de síntesis de voz (text-to-speech) Kokoro-82M ajustado al azerbaiyano, publicada por el usuario mammadsh. Se trata de un modelo de 82 millones de parámetros con una arquitectura apta para ejecución en navegador, distribuido en formato ONNX y pensado para funcionar íntegramente de forma local, sin llamadas a servidores.

El paquete incluye varias cuantizaciones (FP32, FP16, Q4F16, INT8 y Q4) y siete voces azerbaiyanas (cuatro femeninas y tres masculinas) con ficheros de estilo propios. Además, incorpora el módulo `az_g2p.js`, una implementación en JavaScript de 20 KB para normalización y fonemización IPA del azerbaiyano que evita la dependencia de `espeak-ng` compilado a WASM.

Su relevancia actual reside en que permite TTS offline en el navegador tanto sobre WebGPU (hasta 18,6 veces tiempo real en la variante q4f16) como sobre WebAssembly en CPU, lo que facilita aplicaciones de accesibilidad, lectura de contenidos o asistentes sin backend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro v1.0 (grafo ONNX con entradas `input_ids`, `style`, `speed` y salida `waveform`) |
| Parametros totales | 82 millones (82M, segun el nombre del modelo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de TTS; el ejemplo de uso trocea el texto en fragmentos de 400 caracteres) |
| Tipos de cuantizacion | FP32, FP16, Q4F16, INT8 por canal (DequantizeLinear) y Q4 weight-only |
| Idiomas soportados | Azerbaiyano (`az`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX; ficheros de voz binarios `float32` con forma `[510, 1, 256]` (522.240 bytes cada uno) |

## Arquitectura y entrenamiento

El modelo es una exportación a ONNX del Kokoro-82M ajustado al azerbaiyano (`mammadsh/kokoro-82m-az`, licencia Apache-2.0) que mantiene el esquema de entradas y salidas estándar de Kokoro v1.0: `input_ids`, `style` y `speed` como entradas y `waveform` como salida. Genera audio a 24 kHz y dispone de siete voces azerbaiyanas (cuatro femeninas: `af_nigar`, `af_sara`, `af_leyla`, `af_aynur`; y tres masculinas: `am_elchin`, `am_tural`, `am_rashad`). Cada voz se representa mediante un tensor `[510, 1, 256]` en coma flotante de 32 bits little-endian.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable de esta exportación es doble: por un lado, el módulo `az_g2p.js`, un módulo ES de 20 KB sin dependencias para normalización de texto y fonemización IPA del azerbaiyano con paridad exacta (370/370) respecto a `az_g2p.py` y sin el coste de `espeak-ng` en WASM; por otro, la cuantización INT8 por canal con `DequantizeLinear`, que evita un error conocido de `onnxruntime-web` con `ConvInteger` en WASM que produce valores NaN.

## Capacidades

- Síntesis de voz (TTS) en azerbaiyano a 24 kHz con siete voces distintas.
- Ejecución 100 % offline en el navegador tanto con WebGPU como con WebAssembly (fallback en CPU).
- Control de velocidad mediante la entrada `speed` del grafo.
- Fonemización IPA determinista mediante `az_g2p.js`, con normalización de texto incluida.
- Compatibilidad con `onnxruntime-web` (versión igual o superior a 1.23; probado con 1.31.1) y con `kokoro-js`.
- Troceado de textos largos mediante `chunkAzText`, con fragmentos de referencia de 400 caracteres.
- No dispone de tool calling, capacidades de agente, razonamiento multietapa, visión ni audio de entrada.

## Casos de uso

- Lectura de contenidos en azarbei: integración en una web mediante el módulo JS del repositorio para convertir artículos o noticias en audio en el navegador del usuario, sin enviar texto a ningún servidor y con caché mediante Service Worker o Cache API.
- Accesibilidad: aplicación web para personas con discapacidad visual que lee el texto seleccionado o el contenido de la página usando las voces femeninas o masculinas disponibles a 24 kHz.
- Asistente offline en cliente: dado que el modelo funciona sin backend y el paquete compacto ocupa 83,1 MB (q8), encaja en aplicaciones instalables o PWA con soporte de audio sin conexión.
- Aprendizaje de idiomas: generación de audio de pronunciación para materiales de azerbaiyano con control de velocidad mediante el parámetro `speed`.
- Prototipado e investigación en TTS: la variante FP32 (`onnx/model.onnx`, 325,7 MB) sirve como referencia para comparar fidelidad frente a las cuantizadas, con correlación espectral de 0,9986 frente a PyTorch según la model card.
- Generación de audio en pipelines de datos: uso desde Python con ONNX Runtime CPU (6,2 a 6,4 veces tiempo real en los cinco formatos) para sintetizar grandes volúmenes de texto previamente fonemizado.
- Bases de conocimiento con audio: narración de fichas o entradas de documentación en azerbaiyano con las voces `af_nigar` (UTMOS 4,165) o `am_elchin` (UTMOS 4,109).

## Benchmarks y rendimiento

La model card incluye mediciones de velocidad, tamaño y calidad de audio. No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de TTS.

| Variante | Precisión | Tamaño | WebGPU (Chrome) | WASM (1 hilo) | CPU nativa ORT | UTMOS de muestra |
|---|---|---|---|---|---|---|
| `model_fp16.onnx` | FP16 (fase/ISTFT en FP32) | 163,4 MB | 17,84× tiempo real (RTF 0,056) | 0,72× tiempo real | 6,3× tiempo real | No disponible |
| `model_q4f16.onnx` | Q4 + FP16 | 154,8 MB | 18,57× tiempo real (RTF 0,054) | No disponible | 6,3× tiempo real | No disponible |
| `model_quantized.onnx` | INT8 por canal | 83,1 MB | 3,80× tiempo real (RTF 0,263) | 0,72× tiempo real | 6,2× tiempo real | No disponible |
| `model.onnx` | FP32 | 325,7 MB | 3,86× tiempo real (RTF 0,259) | 0,72× tiempo real | 6,3× tiempo real (correlación espectral 0,9986) | No disponible |
| `model_q4.onnx` | Q4 weight-only | 327,4 MB | No disponible | No disponible | 6,4× tiempo real | No disponible |

Calidad de voz por UTMOS (frase de prueba no vista):

| Voz | Género | UTMOS |
|---|---|---|
| `af_nigar` (femenina por defecto) | Femenina | 4,165 |
| `am_elchin` (masculina por defecto) | Masculina | 4,109 |
| `am_tural` | Masculina | 4,087 |
| `af_sara` | Femenina | 3,994 |

La verificación con ASR azerbaiyano (`mammadsh/cohere-transcribe-2.0-nano-az`) reporta WER del 0,00 % en las variantes probadas en navegador y cero valores no finitos (NaN o Inf) en todas las variantes, incluida una prueba de estrés con enunciados de más de 22 segundos.

## Requisitos de hardware

- El paquete completo del repositorio ocupa 1,1 GB, pero en tiempo de ejecución solo se carga una variante y una o varias voces (522.240 bytes cada una).
- En navegador con WebGPU: la variante q8 INT8 (83,1 MB) rinde 3,80× tiempo real y la FP16 (163,4 MB) 17,84×. No se publica VRAM mínima explícita, pero por tamaño de pesos cualquiera de estas variantes es inferior a 170 MB.
- En navegador con WebAssembly (CPU): todas las variantes probadas rinden 0,72× tiempo real con un hilo, es decir, por debajo del tiempo real.
- En CPU nativa con ONNX Runtime: 6,2 a 6,4× tiempo real en todas las variantes, lo que permite despliegue sin GPU.
- Modelos de GPU recomendados: no disponibles; la model card no especifica GPU concretas y las pruebas se hicieron en Chrome con WebGPU y en CPU.
- ¿Cabe en GPU de consumo? Por tamaño (83 a 328 MB) sí es compatible con GPU de consumo; no se aportan datos específicos de modelos como RTX 4090 o similares.
- Opciones de despliegue: `onnxruntime-web` (igual o superior a 1.23, probado en 1.31.1) con ejecución WebGPU o WASM; `kokoro-js`; ONNX Runtime para escritorio; la variante MLX para Apple Silicon (`mammadsh/kokoro-82m-az-mlx`) y la versión PyTorch (`mammadsh/kokoro-82m-az`).
- Latencia y rendimiento: 283 ms para 5,05 s de audio en WebGPU FP16 y 280 ms para 5,20 s en q4f16; en CPU nativa, aproximadamente 6 veces más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto o longitud | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M Azerbaijani ONNX (este) | 82M | Fragmentos de 400 caracteres en el ejemplo de uso | Hasta 18,57× tiempo real en WebGPU; 0,00 % WER en ASR azerbaiyano | Apache-2.0 | Hugging Face, ONNX, WebGPU/WASM |
| `mammadsh/kokoro-82m-az` (PyTorch) | 82M | No disponible | No disponible | Apache-2.0 | Hugging Face, Python/CPU/CUDA |
| `mammadsh/kokoro-82m-az-mlx` (Apple Silicon) | 82M | No disponible | No disponible | No disponible | Hugging Face, MLX |
| Kokoro-82M base (original) | 82M | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes ni frente a otros modelos TTS de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está ajustado al azerbaiyano; no se documenta soporte multilingüe.
- La calidad de la voz varía según la variante: las voces `af_nigar` y `am_elchin` presentan UTMOS por encima de 4,1, mientras que `af_sara` baja a 3,994.
- No se han publicado detalles sobre sesgos, datos de entrenamiento ni procedencia del corpus, por lo que no se puede evaluar su comportamiento en registros no azerbaiyanos o en dominios especializados.
- En WebAssembly con un solo hilo el rendimiento es de 0,72× tiempo real, insuficiente para reproducción en directo; requiere WebGPU o ejecución nativa para uso fluido.
- Se requiere `onnxruntime-web` 1.23 o superior para WebGPU: la versión 1.21.0 tenía un fallo en el shader WebGPU con modelos Kokoro.
- La cuantización INT8 por canal es la única recomendada para WASM, ya que `ConvInteger` en `onnxruntime-web` presenta un error que produce NaN.
- La licencia Apache-2.0 permite uso comercial; sin embargo, al ser un ajuste comunitario con procedencia de datos no documentada, conviene revisar la procedencia del corpus antes de un despliegue comercial.
- No se han publicado métricas objetivas de MOS percibido por humanos; las cifras de calidad son UTMOS y WER de ASR.
- El modelo no incorpora capacidades de razonamiento, tool calling ni procesamiento de texto adicional más allá de la fonemización incluida en `az_g2p.js`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mammadsh/kokoro-82m-az-ONNX
- Modelo base PyTorch: https://huggingface.co/mammadsh/kokoro-82m-az
- Variante MLX: https://huggingface.co/mammadsh/kokoro-82m-az-mlx
- Modelo ASR azerbaiyano usado para verificación: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az
- `onnxruntime-web` en CDN: https://cdn.jsdelivr.net/npm/onnxruntime-web@1.31.1/dist/ort.webgpu.min.mjs
- Módulo de fonemización en el repo: https://huggingface.co/mammadsh/kokoro-82m-az-ONNX/blob/main/az_g2p.js
- Muestras de audio: https://huggingface.co/mammadsh/kokoro-82m-az-ONNX/resolve/main/samples/af_nigar_sample.wav
