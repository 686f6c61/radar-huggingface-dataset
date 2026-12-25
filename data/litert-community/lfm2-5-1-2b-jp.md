# litert-community/LFM2.5-1.2B-JP

## Resumen

LFM2.5-1.2B-JP es un modelo de generación de texto de 1.200 millones de parámetros desarrollado por Liquid AI y optimizado específicamente para japonés. Se trata de la variante conversacional en japonés de la familia LFM2, construida sobre una arquitectura híbrida de convoluciones y atención (conv-attention) diseñada para ejecutarse íntegramente en dispositivos locales. Esta ficha corresponde a la conversión publicada por la comunidad `litert-community` al formato LiteRT-LM (`.litertlm`), el runtime on-device de Google —sucesor de TensorFlow Lite— pensado para móviles, ordenadores de placa reducida y portátiles sin GPU dedicada.

El modelo base es `LiquidAI/LFM2.5-1.2B-JP`, entrenado para conversación natural en japonés con ventana de contexto de 4.096 tokens. La conversión a LiteRT-LM lo hace relevante porque permite desplegar un modelo conversacional en japonés sobre el CPU de un teléfono o una Raspberry Pi 5 sin conexión a red, con velocidades medidas de entre 7 y 41 tokens por segundo en función del hardware y de la cuantización elegida.

El repositorio distribuye varias recetas de cuantización (int8 dinámica e int4 blockwise) con tamaños que van de 736 MB a 1,25 GB, además de ficheros reexportados para ejecución en GPU con LiteRT-LM 0.20.0 y paquetes AOT precompilados para NPU de Snapdragon SM8850 y Google Tensor G6. La licencia es LFM Open License v1.0, no estándar y con condiciones propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido convolución-atención (familia LiquidAI LFM2.5), etiquetado como "hybrid" y "liquid" en la model card |
| Parámetros totales | 1.200 millones (según el nombre del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens máximo (caché KV) |
| Tipos de cuantización | int8 dinámica (lineales y embedding; convoluciones en float) e int4 blockwise-32 con lineales OCTAV y embedding int8 |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | lfm-open-license-v1.0 (licencia "other" en metadatos) |
| Formato de pesos | `.litertlm` (LiteRT-LM); tamaño del repo: 26,2 GB con todas las variantes |

Variantes distribuidas en el repositorio:

| Fichero | Receta | Tamaño | GSM8K (n=100) |
|---|---|---|---|
| `LFM2.5-1.2B-JP_int8.litertlm` | int8 dinámica, convoluciones en float | 1,24 GB | 65% (referencia bf16: 63%) |
| `LFM2.5-1.2B-JP_int4.litertlm` | int4 blockwise-32 + OCTAV, embedding int8 | 736 MB | 55% |
| `LFM2.5-1.2B-JP_int4_gpu.litertlm` | misma receta int4 reexportada para GPU | 736 MB | igual a int4 |
| `LFM2.5-1.2B-JP_int8_gpu.litertlm` | misma receta int8 reexportada para GPU | 1,24 GB | 65% (medido frente a int8) |
| `LFM2.5-1.2B-JP_int8_v0200.litertlm` | int8 para LiteRT-LM 0.20.0 con composites de GPU (ShortConv channels-last) | 1,25 GB | no medido |
| `LFM2.5-1.2B-JP_int4_v0200.litertlm` | receta int4 para LiteRT-LM 0.20.0 | 737 MB | no medido |

## Arquitectura y entrenamiento

LFM2.5-1.2B-JP emplea una arquitectura híbrida conv-attention: combina capas convolucionales (ShortConv) con capas de atención estándar, un diseño propio de Liquid AI que reduce el coste de la caché KV y mejora la eficiencia en inferencia secuencial respecto a un transformer puramente atencional. El modelo se describe como "flagship" de la familia híbrida de Liquid AI y está afinado para conversación natural en japonés.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación; estos datos figuran como no disponibles. La conversión a LiteRT-LM se realizó con `litert-torch` (antiguo `ai-edge-torch`), el convertidor de PyTorch de Google para LiteRT: la model card indica que una conversión sin modificaciones del modelo comparó con el original con un error de 4e-7 en un Galaxy S26, medido con LiteRT 2.2.0, Android 16 y fecha 2026-09-05.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con plantilla de chat que acepta tanto la forma de cadena como la forma "content parts" de la versión 0.18.
- Razonamiento aritmético básico (GSM8K: 65% en int8, 55% en int4).
- Extracción de información de texto (por ejemplo, extracción de fechas de una frase; verificado con el comando de ejemplo sobre Mac M4 Max).
- Ejecución completamente on-device sin conexión a red, con modelos de 736 MB a 1,25 GB.
- Soporte de backend CPU en todas las variantes y soporte de backend GPU (WebGPU en macOS, GPU de teléfono) con LiteRT-LM 0.20.0 en los ficheros `_v0200`, `_int4_gpu` e `_int8_gpu`.
- Paquetes AOT precompilados para NPU de Snapdragon SM8850 y Google Tensor G6, con caché dividida.
- Integración con AI Edge Gallery: el modelo se importa y se prueba directamente en la app.

## Casos de uso

- Asistente de chat en japonés offline en móvil: con 4.096 tokens de contexto y 1,2 GB de pesos en int8, el modelo gestiona conversaciones multi-turno sin conexión en un teléfono Android, lo que resulta adecuado para viajes o entornos sin cobertura.
- Atención al cliente en japonés sobre Raspberry Pi 5: la medición de 7,0 tok/s en decodificación y 3,56 s de TTFT con int8 en CPU a 4 hilos permite desplegar un punto de atención local en kioscos o comercios pequenos sin GPU.
- Extracción de entidades y fechas de documentos en japonés: el ejemplo de la model card (extracción de fechas de una frase) demuestra que el modelo puede utilizarse como extractor ligero en pipelines locales de digitalización documental.
- Clasificación y enrutado de consultas de usuario en japonés: su tamano reducido y su baja latencia de prefill (485 tok/s en Galaxy S26 CPU con int8) permiten utilizarlo como primera etapa de un sistema de agentes que filtra y clasifica peticiones antes de llamar a modelos mayores en la nube.
- Procesamiento de voz a texto post-procesado en dispositivos de placa reducida: transcripciones generadas localmente pueden pasarse al modelo para corregir puntuación y reformular en japonés natural sin salir del dispositivo.
- Desarrollo de aplicaciones Android con LiteRT: el repositorio incluye paquetes AOT para NPU de Snapdragon SM8850 y Google Tensor G6, lo que facilita integrar el modelo en apps móviles con aceleración por NPU.
- Pruebas de regresión y evaluación de runtimes on-device: los ficheros int4 e int8 con sus mediciones de GSM8K sirven como referencia para validar conversiones de LiteRT-LM en nuevas versiones del runtime.

## Benchmarks y rendimiento

| Prueba | int8 | int4 | Referencia bf16 |
|---|---|---|---|
| GSM8K (n=100) | 65% | 55% | 63% |

El único benchmark publicado en la información disponible es GSM8K sobre 100 ejemplos. No hay datos de MMLU, HumanEval ni otros benchmarks en la model card.

Rendimiento medido en dispositivo (registros `edge-compat`):

| Hardware | Fichero | Runtime | Backend | Decode | Prefill | TTFT |
|---|---|---|---|---|---|---|
| Galaxy S26 | int8 | LiteRT-LM 0.16.0 | CPU | 41,3 tok/s | 485 tok/s | 450 ms |
| Galaxy S26 | int4 | LiteRT-LM 0.16.0 | CPU | no disponible | no disponible | no disponible |
| Raspberry Pi 5 (4 hilos) | int8 | LiteRT-LM 0.16.1 | CPU | 7,0 tok/s | 75 tok/s | 3,56 s |
| Raspberry Pi 5 (4 hilos) | int4 | LiteRT-LM 0.16.1 | CPU | 9,2 tok/s | 54 tok/s | 4,83 s |

En los dos casos con Galaxy S26 y backend GPU (LiteRT-LM 0.16.0) la ejecución falló con `engine_create_failed` (2026-08-24). La model card no publica latencias para los ficheros `_v0200`.

## Requisitos de hardware

- Memoria: los ficheros int4 ocupan 736-737 MB y los int8 entre 1,21 y 1,25 GB, por lo que el modelo cabe en cualquier dispositivo con 1,5-2 GB de RAM disponible.
- CPU: ejecución verificada en CPU de Galaxy S26 (41,3 tok/s en decodificación) y en Raspberry Pi 5 con 4 hilos (7,0-9,2 tok/s). Es apto para ordenadores de placa reducida, móviles y portátiles.
- GPU: los ficheros `_v0200` (int8 e int4), `_int4_gpu` e `_int8_gpu` funcionan en GPU con LiteRT-LM 0.20.0; en Mac se ejecuta mediante WebGPU. La model card no publica cifras de rendimiento en GPU.
- NPU: existen paquetes AOT precompilados con caché dividida para Snapdragon SM8850 y Google Tensor G6.
- Requisitos de software: LiteRT-LM 0.20.0 o posterior para los ficheros `_v0200` (en GPU); la versión de PyPI requiere Python 3.10 o superior. En iOS, `maxNumTokens` debe fijarse en 1024.
- Despliegue: runtime LiteRT-LM (incluido en AI Edge Gallery y en la CLI `litert-lm`) y conversión con `litert-torch`. No se mencionan GGUF, vLLM ni TGI para este repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| litert-community/LFM2.5-1.2B-JP (este) | 1,2B | 4.096 | `.litertlm` / LiteRT-LM | lfm-open-license-v1.0 | Conversación en japonés e inglés, on-device |
| LiquidAI/LFM2.5-1.2B-JP | 1,2B | 4.096 | Pesos originales de Liquid AI | lfm-open-license-v1.0 | Modelo base de esta conversión |
| litert-community/LFM2.5-1.2B-Instruct | 1,2B | no disponible | `.litertlm` / LiteRT-LM | no disponible | Misma familia, variante Instruct en inglés |

No se han encontrado en la información proporcionada otros modelos on-device en japonés de tamano comparable con datos de benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La licencia LFM Open License v1.0 no es una licencia de código abierto estándar; revisar sus términos antes de usar el modelo en productos comerciales.
- La model card no documenta sesgos, composición del dataset de entrenamiento ni técnicas de alineación; el riesgo de alucinación no está cuantificado.
- El contexto máximo es de 4.096 tokens; en iOS la aplicación debe fijar `maxNumTokens` en 1024, y un valor distinto rompe la ejecución según la model card.
- Los idiomas soportados son japonés e inglés; el rendimiento en castellano u otras lenguas no está evaluado y no se declara soporte.
- Con LiteRT-LM 0.19.2 en la GPU de un Mac M4 Max, los ficheros `_v0200` generaron texto corrupto sin error y con código de salida 0; en GPU deben usarse los `_v0200` con LiteRT-LM 0.20.0.
- Los ficheros `_v0200` no se han probado en teléfono con LiteRT-LM 0.20.0 ni en iOS.
- La CLI de `litert-lm` puede conservar descargas incompletas en `~/.litert-lm/cache/huggingface/` y reutilizarlas sin verificar el tamano, lo que provoca errores (bus error, código 138 en Mac, o `too large for file size`); hay que borrar el fichero y repetir la descarga.
- El backend GPU falló en Galaxy S26 con LiteRT-LM 0.16.0 (2026-08-24); en ese dispositivo la ejecución validada es por CPU.
- La cuantización int4 reduce el resultado en GSM8K de 65% a 55%, diez puntos porcentuales por debajo de int8.
- El rendimiento en CPU de placa reducida (7-9 tok/s en Raspberry Pi 5) limita su uso a tareas de baja interactividad.
- La model card no documenta soporte de tool calling ni de uso como agente; solo se menciona generación de texto y plantilla de chat.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-1.2B-JP
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-JP
- Variante de la misma familia: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Benchmark de runtimes en Apple Silicon: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Ficha edge-compat int4: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-jp-int4/CARD.md
- Ficha edge-compat int8: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-jp-int8/CARD.md
- Fichero int8 v0200: https://huggingface.co/litert-community/LFM2.5-1.2B-JP/blob/main/LFM2.5-1.2B-JP_int8_v0200.litertlm
- Fichero int8 ekv2048: https://huggingface.co/litert-community/LFM2.5-1.2B-JP/blob/main/LFM2.5-1.2B-JP_int8_ekv2048.litertlm
