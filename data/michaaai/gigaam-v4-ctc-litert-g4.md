# MichaaAI/gigaam-v4-ctc-litert-g4

## Resumen

GigaAM-v4 CTC E2E para Tensor G4 es una exportación LiteRT (anteriormente TensorFlow Lite) del modelo de reconocimiento automático del habla GigaAM-v4 CTC E2E, publicada por el usuario MichaaAI. El modelo original lo desarrolla el equipo de GigaAM de Sber (salute-developers), y esta variante concreta está compilada de forma anticipada (AOT, ahead-of-time) para ejecutarse en la NPU/TPU de los dispositivos Pixel equipados con el SoC Google Tensor G4, como el Pixel 9 Pro.

El problema que resuelve es el de llevar un ASR de calidad a la inferencia en dispositivo (on-device) sobre hardware móvil de Google, evitando la dependencia de la nube y aprovechando la partición TPU del Tensor G4. Según la model card, el grafo incluye el front-end log-mel, no presenta operaciones con fallback a CPU y reporta una latencia media de 156,72 ms en seis invocaciones medidas.

La arquitectura subyacente es un modelo CTC de extremo a extremo (E2E) sobre GigaAM-v4; no se especifican en la información disponible el número de parámetros ni la longitud de contexto. El repositorio ocupa 0,5 GB y la licencia es MIT, heredada del proyecto GigaAM original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CTC E2E (reconocimiento del habla extremo a extremo) exportado a LiteRT; detalles internos del backbone no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio mono 16 kHz rellenada a 352.000 muestras (22 s) |
| Tipos de cuantización | no disponible (pesos empaquetados en el grafo `.tflite`; no se detalla el esquema) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | `.tflite` (LiteRT, grafo AOT con front-end log-mel incluido) |

Datos adicionales del grafo: salida de 550 frames CTC con 146 clases; el último token de `tokens.txt` es el blank de CTC. SHA-256 de `gigaam-v4-g4.tflite`: `1c38b8d7d5aaa31a7fbbb5720cfda0096fe529048cd570ceeb7e35a0e96c6837`.

## Arquitectura y entrenamiento

El modelo es un ASR CTC de extremo a extremo derivado de GigaAM-v4, el checkpoint original publicado por salute-developers. La exportación a LiteRT integra el front-end de log-mel dentro del propio grafo, de modo que la entrada es PCM mono a 16 kHz rellenado a 352.000 muestras junto con un contador INT32 de frames mel válidos, y la salida son 550 frames CTC con 146 clases. Los frames posteriores a la longitud válida deben descartarse.

La model card no aporta información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino con RLHF/DPO. Se indica que la compilación está pensada para la partición TPU del Tensor G4 y que el benchmark estricto en dispositivo reportó una única partición TPU y cero operaciones con fallback a CPU, lo que sugiere una conversión completa de los operadores del grafo al acelerador.

## Capacidades

- Reconocimiento automático del habla (transcripción) en ruso e inglés.
- Salida CTC con 146 clases y blank final, con longitud de salida válida variable.
- Procesamiento de audio de hasta 22 segundos por invocación (352.000 muestras a 16 kHz).
- Front-end log-mel integrado en el grafo (no requiere preprocesado externo de mel).
- Ejecución acelerada en la TPU del Tensor G4 sin fallback a CPU.
- No se documentan capacidades de tool calling, agentes, visión, audio-vision ni modo de razonamiento.

## Casos de uso

- Transcripción on-device en Pixel 9 Pro y dispositivos con Tensor G4: el grafo se ejecuta íntegramente en la TPU con latencia media de ~157 ms, adecuado para dictado y subtitulado en tiempo real sin enviar audio a la nube.
- Aplicaciones de notas de voz con privacidad estricta: al no requerir conexión ni servidor, el audio permanece en el dispositivo, útil en entornos sanitarios o corporativos con requisitos de confidencialidad.
- Subtitulado de reuniones y llamadas en ruso e inglés: la ventana de 22 s por invocación permite procesar segmentos de habla consecutivos con un pipeline de troceado.
- Asistentes por voz embebidos: la baja latencia y la ausencia de fallback a CPU reducen el consumo y permiten integrar el ASR en asistentes locales con respuesta casi inmediata.
- Transcripción de contenido multimedia offline: procesamiento por lotes de audios cortos en aplicaciones móviles sin conectividad.
- Investigación en ASR eficiente: sirve como referencia de exportación LiteRT AOT de un modelo CTC a la NPU de Tensor G4 para comparar latencias y particionado de operadores.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Latencia media (6 invocaciones, dispositivo) | 156,72 ms |
| Particiones TPU | 1 |
| Operaciones con fallback a CPU | 0 |
| Dispositivo de prueba | Pixel 9 Pro, LiteRT 2.4.1 |

No se han publicado resultados de benchmarks de calidad (WER, CER) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: dispositivos con Google Tensor G4 (Pixel 9 y familia); probado en Pixel 9 Pro.
- Runtime: LiteRT 2.4.1.
- VRAM/RAM estimada: no disponible; el repositorio ocupa 0,5 GB, lo que da una cota superior del tamaño de los artefactos.
- GPU de escritorio: no aplica; el grafo está compilado para la TPU del Tensor G4 y no se documenta su ejecución en A100, H100 ni RTX 4090.
- Cabe en dispositivo móvil (no requiere GPU de consumo para su uso previsto).
- Opciones de despliegue: LiteRT en Android; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Throughput: no disponible más allá de la latencia media reportada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-v4 CTC E2E (LiteRT, Tensor G4) | ASR CTC E2E, LiteRT AOT | ru, en | 22 s de audio | MIT | Hugging Face (este repo) |
| GigaAM-v4 original (salute-developers) | ASR CTC E2E | ru (principalmente) | no disponible | MIT | GitHub de GigaAM |
| Whisper (variantes pequeñas) | ASR encoder-decoder | multilingüe | 30 s de audio | MIT | OpenAI / Hugging Face |

No se dispone de datos de rendimiento comparativo (WER) en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo cubre ruso e inglés; no se documenta soporte de otros idiomas.
- Ventana de audio fija de 22 s (352.000 muestras); audios más largos requieren troceado externo.
- Es necesario descartar los frames CTC posteriores a la longitud de salida válida; ignorarlo produce transcripciones incorrectas.
- El último token de `tokens.txt` es el blank de CTC; un manejo erróneo del vocabulario invalida la decodificación.
- El grafo está compilado específicamente para la TPU del Tensor G4; no se garantiza su funcionamiento en otros SoC ni en GPU de escritorio.
- No se documentan sesgos, tasas de alucinación ni métricas de calidad; conviene evaluar el WER en el dominio objetivo antes de producción.
- Licencia MIT: permite uso comercial, pero se recomienda conservar la atribución al proyecto GigaAM original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MichaaAI/gigaam-v4-ctc-litert-g4
- Proyecto GigaAM (código y pesos originales): https://github.com/salute-developers/GigaAM/tree/e9bbf2e773eedd217c6f0d3b89b9728c41332b7d
