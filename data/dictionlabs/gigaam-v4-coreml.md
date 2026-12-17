# DictionLabs/GigaAM-v4-coreml

## Resumen

GigaAM-v4-coreml es la conversión a Core ML de GigaAM v4, un modelo de reconocimiento automático del habla (ASR) en ruso desarrollado originalmente por Giga / SaluteDevices y distribuido por DictionLabs. El paquete contiene únicamente la cabeza RNN-T `e2e` (que añade puntuación, mayúsculas y dígitos) junto con el preprocesador y el encoder, pensada para dictado en ruso directamente en dispositivo (on-device) en el ecosistema Apple.

La conversión mantiene los pesos originales sin modificar y se realizó con coremltools 8.3 y torch 2.5.1, con un objetivo mínimo de iOS 17 / macOS 14. El encoder se exporta en fp16 con arquitectura Zapformer, submuestreo 4x (40 ms por frame) y atención de contexto completo (offline), mientras que la cabeza RNN-T se distribuye como pesos fp32 fuera de Core ML porque una cabeza en fp16 provoca errores en la decodificación de tokens.

Es relevante porque permite ejecutar un ASR ruso de alta calidad (WER del 3,5 % en FLEURS) en Mac, iPhone y iPad sin conexión, con paridad prácticamente exacta respecto al modelo PyTorch original, bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Zapformer + cabeza RNN-T (prediction network con embedding + LSTM y joint network) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 30 s de audio (480.000 muestras a 16 kHz); el encoder produce hasta 750 frames con submuestreo 4x (40 ms/frame) |
| Tipos de cuantizacion | Encoder en fp16; preprocesador y cabeza RNN-T en fp32 |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlmodelc` para preprocesador y encoder) + `head.bin` (fp32 little-endian con tabla de tensores en `gigaam.json`) |

## Arquitectura y entrenamiento

El modelo es un sistema ASR end-to-end de tipo RNN-T. El preprocesador convierte la forma de onda (f32, 480.000 muestras) en características log-mel de 64 bandas (hasta 2999 frames) en fp32 sobre CPU. El encoder Zapformer procesa esas características con submuestreo 4x (40 ms por frame) y atención de contexto completo (offline), generando una salida de `[1, 750, 768]` en fp16 junto con la longitud válida de frames. La cabeza RNN-T combina una red de predicción (embedding + LSTM) con una red conjunta (joint) que produce logits sobre un vocabulario de 1024 piezas SentencePiece, con id de blank = 1024.

La decodificación es greedy: se parte de un embedding nulo y estado LSTM cero; por cada frame se toma el argmax del joint; el blank avanza el frame; cuando se emite un token se actualiza el estado LSTM, con un máximo de 10 símbolos por frame. Cada clip se rellena con ceros hasta 30 s antes del preprocesador y el encoder enmascara los frames más allá de la longitud válida. La conversión se realizó con coremltools 8.3, torch 2.5.1 y `xcrun coremlcompiler compile`, a partir de la revisión `4e63622` del espejo `DictionLabs/GigaAM-v4` (equivalente a `ai-sage/GigaAM-v4@180301a`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automático del habla en ruso con puntuación, mayúsculas y dígitos integrados en la cabeza `e2e`.
- Decodificación offline (contexto completo) sobre clips de hasta 30 s.
- Ejecución on-device en Apple Silicon mediante Core ML, con reparto entre CPU y Neural Engine.
- Salida determinista con decodificación greedy RNN-T, sin necesidad de modelo de lenguaje externo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente ASR.
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento (thinking).

## Casos de uso

- Dictado en aplicaciones iOS y macOS: el paquete está diseñado para dictado en ruso en Diction, ejecutándose íntegramente en el dispositivo con Core ML y sin enviar audio a servidores, lo que reduce latencia y cumple requisitos de privacidad.
- Transcripción offline de notas de voz: clips de hasta 30 s se transcriben localmente en un Mac o iPhone, útil en entornos sin conectividad o con datos sensibles.
- Subtitulado y actas de reuniones en ruso: dividiendo el audio en ventanas de 30 s se pueden generar transcripciones con puntuación y mayúsculas para documentación interna.
- Procesamiento por lotes en servidores macOS: al ejecutarse sobre Core ML en Apple Silicon, permite transcribir archivos de audio en pipelines internos sin GPU dedicada.
- Aplicaciones de accesibilidad: entrada de texto por voz para usuarios con movilidad reducida en ruso, con funcionamiento local y baja latencia.
- Análisis de llamadas y atención al cliente en ruso: transcripción previa a etapas de clasificación o búsqueda, aprovechando la salida con dígitos y puntuación para extraer entidades como números de teléfono o importes.
- Evaluación comparativa de ASR en ruso: el paquete incluye métricas de paridad frente a PyTorch en FLEURS y GOLOS, útil como referencia para validar conversiones propias a Core ML.

## Benchmarks y rendimiento

Paridad frente a PyTorch en WER (%) sobre ruso, con normalización NFKC en minúsculas, puntuación eliminada y plegado de `ё` a `е`. Evaluado en Mac M4 sobre los clips que ambos lados decodificaron (FLEURS: 99 de 100; el clip de 33,8 s excede una ventana de 30 s).

| Conjunto | Vista | PyTorch | CPU + Neural Engine | CPU solo |
|---|---|---|---|---|
| fleurs_ru | all | 3,51 | 3,62 | 3,51 |
| fleurs_ru | nodigit | 2,78 | 2,78 | 2,78 |
| golos_farfield | all | 4,68 | 4,57 | 4,45 |
| golos_farfield | nodigit | 3,23 | 3,11 | 2,99 |
| golos_crowd | all | 10,42 | 10,52 | 10,42 |
| golos_crowd | nodigit | 5,38 | 5,50 | 5,38 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,7 GB, que incluye preprocesador, encoder fp16 y cabeza RNN-T en fp32.
- VRAM/unified memory estimada: no disponible de forma explícita; el encoder en fp16 y la cabeza en fp32 caben holgadamente en la memoria unificada de cualquier Apple Silicon.
- GPU recomendadas: Apple Silicon (M1 o superior) con Neural Engine; el modelo está pensado para CPU + Neural Engine en Mac M4 y dispositivos iOS 17 / macOS 14 o superiores.
- No está diseñado para GPU NVIDIA (A100, H100, RTX 4090); para ese entorno debe usarse el modelo original `DictionLabs/GigaAM-v4` en PyTorch.
- Opciones de despliegue: Core ML (`coremltools`, `xcrun coremlcompiler`), con el runtime propio que carga `gigaam.json`, `head.bin` y `vocab.json`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponible; las métricas publicadas son de calidad (WER), no de velocidad.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-v4-coreml (este) | ASR RNN-T en Core ML | Ruso | 30 s por clip | MIT | Hugging Face (DictionLabs) |
| GigaAM-v4 (original) | ASR RNN-T en PyTorch | Ruso | 30 s por clip | MIT | Hugging Face (DictionLabs / ai-sage) |
| Whisper (large-v3) | ASR seq2seq | Multilingüe | 30 s por clip | MIT | OpenAI / Hugging Face |

Frente a GigaAM-v4 original, este paquete ofrece la misma calidad (WER prácticamente idéntico en FLEURS y GOLOS) con despliegue nativo en Apple. Frente a Whisper, GigaAM-v4 está especializado en ruso y suele obtener mejor WER en ruso, pero no cubre otros idiomas. No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso; no es multilingüe.
- Ventana máxima de 30 s por clip: audios más largos (como el clip de 33,8 s de FLEURS) deben trocearse, lo que puede degradar la puntuación en las fronteras.
- La cabeza RNN-T debe ejecutarse en fp32 fuera de Core ML: una versión fp16 provoca errores en la decodificación de tokens, por lo que no puede integrarse íntegramente en el grafo Core ML.
- El WER en habla de multitud (golos_crowd) es notablemente peor (10,42 % con dígitos) que en condiciones de campo lejano o FLEURS, lo que limita su uso en entornos muy ruidosos.
- Riesgo de alucinación y errores en nombres propios, siglas y términos técnicos, habitual en modelos ASR sin modelo de lenguaje externo.
- La decodificación greedy sin LM externo puede producir transcripciones menos fluidas que sistemas con rescoring.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright de Giga / SaluteDevices incluido en `LICENSE`.
- Requiere iOS 17 / macOS 14 como mínimo; no funciona en versiones anteriores del sistema.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/DictionLabs/GigaAM-v4-coreml
- Modelo base: https://huggingface.co/DictionLabs/GigaAM-v4
- Espejo upstream: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio de conversión: https://github.com/DictionLabs/Diction (ruta `tools/gigaam-coreml/convert.py`)
- Licencia MIT incluida en el repositorio (`LICENSE`).
