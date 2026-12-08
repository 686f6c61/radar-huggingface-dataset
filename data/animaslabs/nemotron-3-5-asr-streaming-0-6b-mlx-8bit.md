# animaslabs/nemotron-3.5-asr-streaming-0.6b-mlx-8bit

## Resumen

Nemotron 3.5 ASR streaming 0.6b es un modelo de reconocimiento automático del habla (ASR) desarrollado por NVIDIA, publicado originalmente como `nvidia/nemotron-3.5-asr-streaming-0.6b`. La ficha que nos ocupa es la conversión a 8 bits en formato MLX realizada por animaslabs, pensada para ejecutar el modelo de forma eficiente en hardware Apple Silicon mediante el framework MLX. Se trata de un modelo de 637.991.968 parámetros (aproximadamente 0,6 mil millones) con arquitectura FastConformer combinada con un decodificador RNNT (Recurrent Neural Network Transducer), diseñado específicamente para transcripción en streaming con latencia baja.

El modelo resuelve el problema de la transcripción de voz en tiempo real multilingüe: soporta 32 idiomas, incluyendo español, inglés, alemán, francés, italiano, árabe, japonés, coreano, portugués, ruso, hindi, chino, vietnamita, hebreo, neerlandés y un largo etcétera de lenguas europeas. Su carácter "cache-aware" para streaming significa que mantiene estado entre fragmentos de audio, lo que permite transcribir audio continuo sin necesidad de segmentar manualmente la señal. Es relevante ahora porque ofrece una alternativa ligera y cuantizada para despliegue local en Mac, frente a modelos ASR más pesados que requieren GPU dedicadas.

La conversión MLX aquí descrita cuantiza a 8 bits las capas lineales y de embedding (con tamaño de grupo 64), manteniendo el resto en coma flotante, lo que reduce el tamaño del repositorio a 0,9 GB. Existe también una variante de 4 bits publicada por el mismo autor. El modelo base fue entrenado por NVIDIA y su licencia es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + decodificador RNNT (transducer), cache-aware para streaming |
| Parametros totales | 637.991.968 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de streaming configurable por modos) |
| Tipos de cuantizacion | 8 bits affine con group size 64 en capas lineales y embeddings; resto en coma flotante; matrices LSTM en float32 |
| Idiomas soportados | 32: en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (layout MLX), config.json, model_config.yaml (NeMo original), tokenizer.model (SentencePiece), vocab.txt |

## Arquitectura y entrenamiento

La arquitectura del modelo base es FastConformer, una variante de Conformer optimizada para ASR que reduce el coste computacional mediante downsampling de la secuencia de entrada, combinada con un decodificador RNNT. El rasgo distintivo es su naturaleza cache-aware para streaming: el modelo mantiene cachés de atención y de estado recurrente entre fragmentos de audio, lo que permite procesar audio de forma incremental con distintos modos de streaming que equilibran latencia y precisión (el modo 3, con tuplas como [56, 13], ofrece el mayor lookahead y por tanto la mayor precisión a costa de mayor latencia). El modelo se condiciona a un idioma objetivo; con `auto` detecta el idioma y emite etiquetas como `<de-DE>` tras cada frase, que las librerías cliente eliminan por defecto.

Los datos de entrenamiento del modelo original, según los metadatos, incluyen NVIDIA Granary, Multilingual LibriSpeech, FLEURS, Mozilla Common Voice 8.0, VoxPopuli y Europarl. No se dispone en la información proporcionada del número exacto de tokens de audio ni de detalles sobre el pipeline de RLHF o ajuste fino; la model card remite a la ficha del modelo original de NVIDIA para esos detalles. La conversión MLX no reentrena: solo cuantiza y reempaqueta los pesos del checkpoint original (revisión `ea30d66deb` del `.nemo`).

## Capacidades

- Reconocimiento automático del habla (ASR) en streaming con estado persistente entre fragmentos.
- Transcripción multilingüe en 32 idiomas, con detección automática de idioma (`auto`) o condicionamiento a un idioma concreto (por ejemplo `de-DE`).
- Emisión de etiquetas de idioma por frase cuando se usa detección automática.
- Modos de streaming configurables que permiten ajustar el compromiso entre latencia y precisión.
- Compatible con los runtimes mlx-voice-rs (0.3.0) y mlx-audio (0.5.9); no compatible con parakeet-mlx (0.5.3) por no soportar modelos cache-aware.
- No dispone de tool calling, capacidades de agente, visión ni audio generativo; es un modelo exclusivamente de transcripción.

## Casos de uso

- Transcripción de reuniones en tiempo real en Mac: el modelo procesa audio continuo en streaming con estado cache-aware, lo que permite generar subtítulos o actas mientras se desarrolla la reunión, sin segmentar manualmente el audio.
- Subtitulado en directo multilingüe: con detección automática de idioma y soporte de 32 lenguas, puede alimentar un pipeline de subtítulos para eventos o vídeos con hablantes de distintos idiomas.
- Dictado por voz en aplicaciones de escritorio para Apple Silicon: al estar en formato MLX y pesar 0,9 GB, puede integrarse en apps nativas de macOS que requieran transcripción local sin enviar audio a la nube.
- Análisis de llamadas de atención al cliente: transcripción de grabaciones o flujos de voz para su posterior procesamiento (búsqueda, resumen, clasificación), con la ventaja de ejecutarse localmente y preservar la privacidad.
- Accesibilidad: generación de subtítulos automáticos para personas con discapacidad auditiva en contenido audiovisual, aprovechando el modo de baja latencia para emisión en directo.
- Investigación en ASR multilingüe: al ser una conversión cuantizada de un modelo abierto con licencia OpenMDW, sirve como base para experimentos de evaluación y comparación de técnicas de cuantización en hardware Apple.
- Prototipado rápido en local: desarrolladores que quieran validar un pipeline de voz sin infraestructura GPU pueden usar mlx-audio o mlx-voice-rs para probar el modelo en un portátil Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la conversión MLX no incluye métricas de WER ni comparativas numéricas; remite a la ficha del modelo original de NVIDIA para evaluación. Tampoco se proporcionan datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 0,9 GB; en inferencia en Apple Silicon se necesita memoria unificada suficiente para cargar los pesos (aproximadamente 1 GB o algo más con overhead de runtime). La variante de 4 bits reduce aún más el requisito.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (series M1, M2, M3, M4). No está diseñado para GPU NVIDIA; para esas plataformas debería usarse el modelo original en NeMo/PyTorch.
- Cabe en hardware de consumo: sí, en cualquier Mac con chip Apple Silicon y memoria unificada suficiente (8 GB en adelante es holgado para este tamaño).
- Opciones de despliegue: mlx-audio (Python) y mlx-voice-rs (Rust). parakeet-mlx no es compatible con modelos cache-aware.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del modo de streaming elegido (el modo 3 prioriza precisión con mayor lookahead).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/streaming | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| nemotron-3.5-asr-streaming-0.6b-mlx-8bit (esta ficha) | 637.991.968 | Streaming cache-aware, modos configurables | 32 | OpenMDW 1.1 | safetensors MLX 8-bit |
| nemotron-3.5-asr-streaming-0.6b-mlx-4bit | mismo modelo base | Streaming cache-aware | 32 | OpenMDW 1.1 | safetensors MLX 4-bit |
| nvidia/nemotron-3.5-asr-streaming-0.6b (original) | 637.991.968 | Streaming cache-aware | 32 | OpenMDW 1.1 | NeMo (.nemo), PyTorch |

No se dispone en la información proporcionada de datos de rendimiento comparativo (WER, latencia) frente a otros modelos ASR como Whisper o Parakeet, por lo que la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Modelo exclusivamente de ASR: no genera texto libre, no razona, no hace tool calling ni soporta agentes.
- Riesgo de errores de transcripción (sustituciones, omisiones) inherente a todo sistema ASR; no se han publicado métricas de WER en la información disponible para cuantificarlo.
- La detección automática de idioma puede confundirse en audio con cambios de lengua frecuentes o ruido; conviene fijar el idioma cuando se conozca.
- La compatibilidad de runtimes es limitada: parakeet-mlx no funciona con modelos cache-aware, lo que restringe las opciones de despliegue.
- El formato MLX está atado a hardware Apple Silicon; no es portable a GPU NVIDIA sin reconvertir al modelo original.
- Licencia OpenMDW 1.1: es una licencia de pesos abiertos con condiciones específicas; conviene revisar sus términos antes de uso comercial.
- La cuantización a 8 bits puede introducir una ligera degradación de precisión frente al modelo original en coma flotante; no se han publicado comparativas numéricas.
- El modelo base es de NVIDIA; esta conversión es de un tercero (animaslabs) y no está avalada oficialmente por NVIDIA.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/animaslabs/nemotron-3.5-asr-streaming-0.6b-mlx-8bit
- Variante 4 bits: https://huggingface.co/animaslabs/nemotron-3.5-asr-streaming-0.6b-mlx-4bit
- Modelo base original: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Repositorio de conversión: https://github.com/animaslabs/mlx-models
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
