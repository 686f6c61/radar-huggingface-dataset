# istupakov/tinyasr-onnx

## Resumen

TinyASR ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) TinyASR de Telegram, publicada por el desarrollador istupakov para su uso con la librería `onnx-asr`. El paquete incluye tres variantes multilingües que cubren ocho idiomas: `en-ru-uk` (inglés, ruso y ucraniano), `en-es-it-pt` (inglés, español, italiano y portugués) y `fr-de` (francés y alemán).

El modelo resuelve transcripción offline de audio con marcas de tiempo a nivel de token, sin necesidad de conexión a servicios en la nube ni de dependencias de frameworks pesados como PyTorch en tiempo de inferencia. Su relevancia actual radica en que ofrece un ASR multilingüe de huella reducida (desde 44,9 MiB en INT4) ejecutable en CPU, GPU o navegador mediante distintos execution providers de ONNX Runtime (CUDA, TensorRT, WebGPU, MLX).

La arquitectura sigue el esquema encoder-decoder-joiner propio de los modelos RNN-T/TDT: cada variante emplea un decoder distinto (TDT con LSTM para `en-ru-uk` y `fr-de`, y RNN-T stateless para `en-es-it-pt`). El repositorio completo ocupa 1,5 GB e incluye los grafos en FP32, FP16, INT8 e INT4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder-joiner tipo RNN-T/TDT (transducer); decoder TDT con LSTM en `en-ru-uk` y `fr-de`, decoder RNN-T stateless en `en-es-it-pt` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; cada segmento de audio puede durar hasta 40 segundos |
| Tipos de cuantizacion | FP32, FP16 (mixta: decoder y joiner en FP32), INT8, INT4 (encoder con pesos de 4 bits, decoder y joiner con cuantizacion dinamica INT8) |
| Idiomas soportados | en, ru, uk, es, it, pt, fr, de |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (grafos separados de encoder, decoder y joiner) |

## Arquitectura y entrenamiento

El modelo base es TelegramMessenger/TinyASR, un sistema ASR de tipo transducer (RNN-T/TDT) con tres componentes: un encoder que procesa las características acústicas, un decoder de predicción y un joiner que combina ambos para emitir tokens. En las variantes `en-ru-uk` y `fr-de` el decoder es de tipo TDT (Token-and-Duration Transducer) con LSTM; en `en-es-it-pt` se utiliza un decoder RNN-T stateless. Esta exportación no modifica la arquitectura del modelo original: únicamente convierte los pesos a grafos ONNX optimizados para `onnx-asr`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la documentación proporcionada. Un dato relevante y documentado por el autor es que el checkpoint `fr-de` fue reconstruido por Telegram a partir de pesos INT4, por lo que su exportación en FP32 conserva la pérdida de precisión derivada de esa cuantización previa.

Las exportaciones mantienen separados los grafos de encoder, decoder y joiner, lo que permite cuantizar cada módulo de forma independiente: en INT4 el encoder emplea pesos de 4 bits para las multiplicaciones matriciales mientras decoder y joiner usan cuantización dinámica INT8. En FP16 se aplica una exportación mixta que deja decoder y joiner en FP32.

## Capacidades

- Transcripción automática de voz offline en ocho idiomas: inglés, ruso, ucraniano, español, italiano, portugués, francés y alemán.
- Selección explícita del idioma mediante el parámetro `language` en `recognize()`; el modelo expone además `supported_languages`.
- Marcas de tiempo a nivel de token (inicio y fin en segundos) mediante `with_timestamps()`.
- Segmentación automática de audio largo mediante integración con VAD (por ejemplo, Silero VAD), que devuelve segmentos con inicio, fin y texto.
- Procesamiento de segmentos de audio de hasta 40 segundos por inferencia.
- Ejecución en múltiples backends a través de los execution providers de ONNX Runtime: CPU, CUDA, TensorRT, WebGPU y MLX, según disponibilidad por variante.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento extendido; es un modelo exclusivamente de reconocimiento de voz.

## Casos de uso

- Transcripción offline de reuniones y notas de voz: el modelo permite transcribir grabaciones sin enviar el audio a servicios externos, seleccionando la variante según el idioma, y con marcas de tiempo por token para generar subtítulos o actas sincronizadas.
- Subtitulado automático de vídeo en varios idiomas: combinando `with_timestamps()` con la segmentación VAD, se pueden generar ficheros SRT o VTT con tiempos precisos a partir de audios de más de 40 segundos.
- Asistentes de voz en aplicaciones de escritorio: con la variante INT4 (menos de 50 MiB) el modelo puede integrarse en aplicaciones locales con recursos limitados de CPU y latencia razonable para dictado.
- Transcripción en el navegador mediante WebGPU: al ser ONNX, es posible desplegar la inferencia cliente-side sin servidor, útil para aplicaciones web de notas de voz o accesibilidad.
- Procesamiento batch de archivos de audio en pipelines: con la variante INT8 (en torno a 70 MiB) y ejecución en CPU multihilo se pueden transcribir lotes de grabaciones en servidores sin GPU.
- Atención al cliente con análisis de llamadas: la variante `en-es-it-pt` cubre los idiomas más habituales en call centers europeos y permite transcribir y etiquetar llamadas para análisis posterior.
- Investigación en ASR multilingüe: al estar disponible en FP32 con grafos separados, sirve como baseline reproducible para experimentos de cuantización o para integrar VAD y módulos propios en una cadena de transcripción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de menos de 250 MiB en FP32 y entre 45 y 71 MiB en INT4/INT8, la memoria necesaria es muy reducida. No se ofrecen cifras oficiales de VRAM; el consumo real dependerá del execution provider y del tamaño del segmento de audio.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime CUDA o TensorRT (por ejemplo, A100, H100, RTX 4090) puede ejecutar la variante FP16; no hay requisitos mínimos publicados.
- Cabe en GPU consumer y también en CPU: con variantes INT4/INT8 el modelo cabe con holgura en cualquier GPU consumer, y está pensado explícitamente para ejecución en CPU (el autor recomienda INT4 para CPU).
- Opciones de despliegue: librería `onnx-asr` (`pip install "onnx-asr[cpu,hub]"`), con execution providers CUDA, TensorRT, WebGPU y MLX; también puede integrarse con ONNX Runtime fuera de `onnx-asr`. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos ASR.
- Latencia y throughput estimados: no disponible en la documentación.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR ONNX (`istupakov/tinyasr-onnx`) | RNN-T/TDT, ONNX | 8 idiomas en 3 variantes | 241,7-246,7 MiB (FP32); 44,9-46,2 MiB (INT4) | GPL-3.0 | Hugging Face, librería `onnx-asr` |
| TelegramMessenger/TinyASR | RNN-T/TDT (modelo base original) | Según checkpoint original | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face |
| Whisper (OpenAI) | Encoder-decoder transformer | Multilingüe amplio | Desde ~39 M en tiny a ~1,5 GB en large | MIT (versiones open source) | Hugging Face, faster-whisper, whisper.cpp, etc. |
| Silero VAD | Detección de actividad de voz (complementario) | No aplica | Pequeño | no disponible en la información proporcionada | Integrado en `onnx-asr` como VAD |

Nota: los datos de Whisper se ofrecen como referencia general de categoría; no proceden de la información proporcionada sobre este modelo. Para TinyASR original no hay datos de parámetros, licencia ni benchmarks disponibles.

## Limitaciones y advertencias

- Licencia GPL-3.0: cualquier uso que distribuya el modelo o software derivado debe cumplir las obligaciones copyleft de la GPL, lo que puede ser problemático en productos propietarios; conviene revisar la implicación antes de integrarlo comercialmente.
- El checkpoint `fr-de` fue reconstruido a partir de pesos INT4 por Telegram, por lo que su exportación FP32 conserva la pérdida de precisión de esa reconstrucción; la calidad puede ser inferior a la del modelo original.
- Cada segmento de audio está limitado a 40 segundos; para audios largos es obligatorio usar VAD o segmentar manualmente.
- No se han publicado benchmarks ni comparativas de calidad (WER) en la información disponible, por lo que no es posible evaluar su precisión frente a alternativas.
- El modelo requiere indicar el idioma en la llamada a `recognize()`; no se documenta detección automática de idioma.
- No se documentan datos sobre sesgos, robustez ante ruido, acentos o audio telefónico.
- El número de descargas y likes del repositorio es 0, lo que indica que la validación por parte de la comunidad es todavía muy limitada.
- El tamaño del repositorio (1,5 GB) incluye todas las variantes y precisiones; conviene descargar solo el subfolder necesario para evitar consumos de disco innecesarios.
- El código de ejemplo requiere `onnx-asr >= 0.14.0`; versiones anteriores no son compatibles.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/istupakov/tinyasr-onnx
- Modelo base TelegramMessenger/TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio de la librería onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de aceleración hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión a ONNX de TinyASR: https://istupakov.github.io/onnx-asr/conversion/#telegram-tinyasr
