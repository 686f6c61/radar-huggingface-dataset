# enrey/gigaam-v4-rk3588

## Resumen

GigaAM-v4-rk3588 es una compilación del modelo de reconocimiento automático del habla (ASR) en ruso GigaAM-v4 de ai-sage, convertida al formato RKNN para ejecutarse sobre la NPU del SoC Rockchip RK3588/RK3588S (Orange Pi 5/5 Pro, Rock 5 y similares). El autor, enrey, publica dos variantes funcionales: un modo offline con ventanas de 5,01 s (500 tramas mel) para transcripción petición/respuesta, y un modo streaming con chunks de 320 ms y estado persistente para transcripción parcial y final en tiempo real.

El modelo conserva las dos cabezas CTC del original: `e2e`, que genera puntuación, mayúsculas y dígitos, y `raw`, que produce palabras en minúscula sin normalizar. Las cabezas no están dentro del grafo: la NPU emite características del encoder de forma [T, 768] y la proyección final es un matmul trivial desde `head.npz`, de modo que un único modelo sirve para ambas cabezas. La compilación se hizo con rknn-toolkit2/librknnrt 2.5.0 en fp16 sin cuantización, y el repositorio ocupa 1,0 GB.

La relevancia de esta ficha radica en que demuestra que un ASR de calidad puede ejecutarse íntegramente en la NPU de un SBC de bajo coste con un consumo de CPU mínimo, lo que abre la puerta a despliegues de voz en edge computing sin GPU ni servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo Zapformer (transformer con módulos convolucionales) con cabezas CTC; compilado a RKNN para NPU RK3588 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 5,01 s (500 tramas mel) en modo offline; chunks de 320 ms con estado en modo streaming |
| Tipos de cuantizacion | fp16 sin cuantizar (compilación RKNN) |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | RKNN (grafo compilado para NPU) + `head.npz` para las cabezas CTC + vocabularios `vocab_e2e.txt` y `vocab_raw.txt` |
| Entrada | Log-mel [1, 64, 500] f32 + `length` [1] int64 (offline); features [1, 64, 32] y [1, 8, 768] con cachés (streaming) |
| Salida | Características del encoder [T, 768], decodificación CTC greedy |
| Runtime | rknn-toolkit-lite2 2.5.0, librknnrt 2.5.0, driver RKNPU |
| Tamaño del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El modelo base es GigaAM-v4 de ai-sage, un ASR en ruso cuya arquitectura interna se denomina Zapformer: un encoder transformer con módulos convolucionales (`_zapformer_conv2d`) y atención con RoPE intercalado, sobre el que se aplican cabezas CTC. En esta compilación no se ha reentrenado nada: se ha exportado el modelo original a ONNX y convertido a RKNN mediante rknn-toolkit2 2.5.0, manteniendo precisión fp16 sin cuantización.

El proceso de conversión requirió varias correcciones técnicas documentadas por el autor: desactivar seis reglas de fusión (`fuse_mul_into_matmul`, `fuse_mul_into_gemm`, `fuse_sigmoid_mul_to_exswish`, `replace_exswish`, `replace_exswish2`, `replace_exswish3`) porque exSwish de la toolkit 2.5.0 calcula SiLU incorrectamente para entradas negativas y degrada la concordancia de etiquetas al 70 %; exportar las convoluciones del frontend en modo nativo (`native=True`) para evitar fallbacks a CPU (de 41 ms a 0,5 ms por ventana); mantener la entrada `length` en el grafo estático para que el modelo no "oiga" el padding; reescribir el RoPE intercalado a 4-D y eliminar el `Where(IsNaN(softmax))` porque librknnrt no tiene operador IsNaN; y, para streaming, usar la exportación oficial `to_onnx(streaming=True, future_context_ms=320)` con estado residente en memoria de la NPU mediante 54 tensores de caché en buffers ping-pong. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla en ruso, en modo offline (petición/respuesta) y en modo streaming con texto parcial y final.
- Dos cabezas CTC seleccionables: `e2e` con puntuación, mayúsculas y dígitos; `raw` con palabras en minúscula.
- Segmentación automática de audio largo en ventanas de hasta 5 s cortando en pausas.
- Streaming incremental con chunks de 320 ms, primer parcial a los ~0,45 s y final 150 ms tras un `end` explícito.
- Servidor WebSocket incluido (`server_stream.py`) con protocolo sobre `ws://HOST:8002/v1/audio/stream` y cliente de benchmark (`ws_stream_client.py`).
- Ejecución íntegra en NPU con consumo de CPU bajo (0,08–0,25 núcleos según governor).
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de voz en dispositivos edge: el modelo se ejecuta en la NPU de un Orange Pi 5 Pro con RTF 0,05–0,07 en offline, lo que permite transcribir audio en tiempo real sin GPU ni nube en asistentes de voz locales.
- Subtitulado en directo de audio ruso: el modo streaming con chunks de 320 ms y parciales a los 0,45 s permite generar subtítulos incrementales en aplicaciones de videoconferencia o retransmisión.
- Dictado por voz en aplicaciones de escritorio o kioscos: la cabeza `e2e` produce texto con puntuación y dígitos directamente utilizable, evitando postprocesado para entradas de formularios o notas.
- Atención al cliente en ruso con despliegue on-premise: el servidor WebSocket incluido permite integrar la transcripción en un pipeline de IVR o centro de contacto sin enviar audio a terceros.
- Procesado por lotes de grabaciones en entornos sin conectividad: el modo offline con segmentación por pausas y ~1 GB de RAM por contexto NPU permite transcribir horas de audio en un SBC con consumo mínimo de CPU.
- Investigación en ASR de bajo consumo: el repositorio incluye el pipeline de conversión completo (`build/`) y scripts de cero copia (`rknn_zc.py`), útil para estudiar optimizaciones de modelos transformer sobre NPU.
- Integración en dispositivos IoT con RK3588: el consumo de ~0,5 GB de RAM en streaming y 0,08 núcleos de CPU en governor `performance` lo hace viable en dispositivos con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre Orange Pi 5 Pro (RK3588S), con un conjunto de 18 grabaciones reales y 48 frases sintéticas con números (~158 s), usando normalización simétrica del ruso (numerales y dígitos comparados como números, unidades unificadas):

| Modo | e2e WER / CER | raw WER / CER | Números e2e / raw |
|---|---|---|---|
| Referencia CPU (PyTorch/ONNX, longitud dinámica) | 0,81 / 0,37 % | 0,54 / 0,10 % | 77/78 / 78/78 |
| `rest/` NPU con máscara `length` | 1,88 / 0,57 % | 0,54 / 0,10 % | 77/78 / 78/78 |
| `streaming/` NPU, 320 ms | 1,08 / 0,26 % | 0,54 / 0,63 % | 75/78 / 78/78 |

Métricas de velocidad y coste por núcleo NPU:

| Métrica | Valor |
|---|---|
| RTF offline | 0,05–0,07 |
| Coste CPU offline (con HTTP) | 0,012–0,015 CPU-s por segundo de audio |
| RAM por contexto NPU (offline) | ~1 GB |
| Tiempo por paso streaming (320 ms) | 67 ms de NPU más overhead; RTF por paso ~0,29 |
| Primer parcial en streaming | ~0,45 s tras iniciar el stream |
| Final tras `end` explícito | 150 ms |
| CPU en streaming (governor `ondemand`) | ~0,25 núcleos |
| CPU en streaming (governor `performance`) | ~0,08 núcleos |
| RAM en streaming | ~0,5 GB |

## Requisitos de hardware

- Hardware obligatorio: SoC Rockchip RK3588 o RK3588S con driver RKNPU y `/usr/lib/librknnrt.so` versión 2.5.0 (Orange Pi 5/5 Pro, Rock 5 y similares). No funciona en GPU convencional ni en CPU x86 sin recompilación.
- VRAM/RAM: ~1 GB de RAM por contexto NPU en modo offline; ~0,5 GB en modo streaming.
- GPU recomendadas: no aplica; el modelo está compilado para NPU. No cabe en GPUs consumer porque el formato RKNN es específico del SoC.
- Despliegue: rknn-toolkit-lite2 2.5.0 con Python, numpy y librknnrt 2.5.0. En Docker se requiere `--device /dev/dri` y `--security-opt systempaths=unconfined`. Se recomienda `OPENBLAS_NUM_THREADS=1` porque los matmuls son pequeños y los hilos extra de OpenBLAS solo hacen spin-wait.
- Backends incluidos: `stt_rknn.py` (offline con rknnlite), `stt_stream.py` (streaming incremental), `rknn_zc.py` (runner de cero copia vía ctypes con estado en memoria NPU) y `server_stream.py` (servidor WebSocket solo con stdlib).
- Latencia y throughput: RTF 0,05–0,07 en offline; 67 ms de NPU por paso de 320 ms en streaming; primer parcial a ~0,45 s.
- Advertencia técnica: `rknn_dup_context` no hereda la máscara de núcleo, relevante al usar los buffers ping-pong del modo streaming.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| enrey/gigaam-v4-rk3588 | ASR CTC compilado a RKNN | no disponible | 5,01 s offline; 320 ms streaming | Ruso | MIT | Hugging Face, repo 1,0 GB |
| ai-sage/GigaAM-v4 | ASR CTC original (PyTorch/ONNX) | no disponible | Dinámica (ventana completa) | Ruso | no disponible en la información | Hugging Face |
| Whisper (large-v3) | ASR encoder-decoder | ~1,55 B | 30 s | Multilingüe | MIT | Hugging Face, ampliamente soportado |
| Vosk (modelos rusos) | ASR Kaldi | no disponible | Streaming | Ruso y otros | Apache 2.0 | Repositorios Vosk |

La ventaja diferencial de esta compilación frente a Whisper o Vosk es la ejecución en NPU de bajo consumo con RTF inferior a 0,1 y uso de CPU mínimo. Frente al GigaAM-v4 original, pierde la flexibilidad de longitud dinámica en offline (ventana fija de 500 tramas) y queda atado al hardware RK3588, pero gana un despliegue embebido sin dependencias pesadas.

## Limitaciones y advertencias

- Solo soporta ruso; no hay capacidades multilingües.
- La ventana offline está fija en 5,01 s (500 tramas mel); audios más largos se segmentan por pausas, lo que puede cortar frases sin pausa clara.
- El modo offline con máscara `length` muestra un WER e2e de 1,88 %, superior al 0,81 % de la referencia CPU; la cabeza `raw` mantiene paridad (0,54 %).
- En streaming, la CER de la cabeza `raw` sube a 0,63 % frente al 0,10 % offline.
- Riesgo de alucinación y errores en números: la tasa de acierto en números es 75–78 sobre 78 según modo y cabeza.
- Requiere hardware RK3588/RK3588S con driver RKNPU y librknnrt 2.5.0; no es portable a otras plataformas sin recompilación.
- La licencia MIT del repositorio de compilación no necesariamente cubre los pesos del modelo base ai-sage/GigaAM-v4; conviene verificar la licencia del modelo original antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es una publicación reciente sin validación comunitaria extensa.
- El proceso de conversión depende de reglas de fusión desactivadas y correcciones específicas de la toolkit 2.5.0; versiones distintas de rknn-toolkit2 pueden requerir ajustes.
- `rknn_dup_context` no hereda la máscara de núcleo, lo que puede afectar al rendimiento si no se configura manualmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/enrey/gigaam-v4-rk3588
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
