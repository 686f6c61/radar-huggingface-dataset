# luoji12103/MOSS-Transcribe-Diarize-MLX-4bit

## Resumen

MOSS-Transcribe-Diarize-MLX-4bit es una conversión optimizada para Apple Silicon del modelo OpenMOSS-Team/MOSS-Transcribe-Diarize, un sistema de reconocimiento automático del habla (ASR) con diarización de hablantes. Lo publica el usuario luoji12103 en Hugging Face y su aportación principal es empaquetar el modelo original en formato MLX con cuantización selectiva de 4 bits y un encoder de Whisper preconvertido a Core ML para ejecutarse en el Neural Engine de los chips Apple. El resultado es un paquete autocontenido de aproximadamente 1,5 GB que funciona en un MacBook Air M4 sin ventilador.

El modelo base resuelve dos tareas combinadas: transcribir audio y atribuir cada fragmento a un hablante, con soporte de streaming en tiempo real con ventanas de 500 ms. La arquitectura combina un encoder de audio Whisper de 24 capas (mantenido en BF16) con un backbone de texto Qwen3 cuantizado a 4 bits (grupo de 64, affine), más un adaptador VQ. El total de parámetros en safetensors es de 908.513.280.

Su relevancia actual reside en que demuestra que un pipeline ASR con diarización y streaming de baja latencia puede ejecutarse íntegramente en hardware de consumo Apple, con métricas verificadas de precisión (CER 0/44 en chino, WER 0/11 en inglés) y velocidad (hasta 207 tok/s en decodificación offline). Es una release de nicho, orientada a desarrolladores que quieren inferencia local en macOS sin depender de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Whisper (24 capas, BF16) + backbone de texto Qwen3 cuantizado a 4 bits + adaptador VQ; pipeline ASR con diarización |
| Parametros totales | 908.513.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de streaming de 12.000 ms; bloque principal de 4.800 ms + 1.600 ms de contexto izquierdo + 320 ms de contexto derecho) |
| Tipos de cuantizacion | 4 bits (group_size=64, affine) en el backbone de texto; BF16 en encoder Whisper y adaptador VQ; FP16 en el encoder Core ML |
| Idiomas soportados | chino (zh), ingles (en); grabaciones code-switched zh/en verificadas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), mlpackage (Core ML) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR con diarización que combina un encoder acústico tipo Whisper con un decoder de lenguaje basado en Qwen3. La conversión de luoji12103 preserva el encoder de audio y el adaptador VQ en BF16 para mantener la fidelidad acústica, y cuantiza únicamente el backbone de texto del decoder a 4 bits con group_size=64 y esquema affine, reduciendo model.safetensors de 1,82 GB (BF16) a 0,96 GB (−47,1 %).

La innovación técnica de esta release es doble. Por un lado, incluye un encoder Whisper de 800 frames preconvertido a Core ML en FP16 (584 MB) que se ejecuta en el Neural Engine (CPU_AND_NE), con una similitud coseno de 0,99584 y MAE de 0,002435 frente a la referencia MLX BF16. Por otro, implementa un pipeline de streaming en tiempo real con codificación por bloques en rejilla (bloque principal de 4.800 ms, contexto izquierdo de 1.600 ms, contexto derecho de 320 ms), reutilización de KV del prefijo de audio y de frames STFT, verificación especulativa de 8 tokens con realineamiento, confirmación LocalAgreement-2, endpointing a −45 dBFS y poda en límites de pausa para evitar redecodificar habla ya confirmada. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transcripción automática del habla (ASR) en chino e inglés, incluido audio code-switched zh/en.
- Diarización de hablantes: atribuye fragmentos de audio a distintos hablantes con paridad del 99,63 % respecto a la referencia en rejilla de 100 ms.
- Streaming en tiempo real con ventanas de 500 ms y latencia de commit controlada.
- Transcripción offline de audio largo: verificado en una grabación de 9 min 38 s con salida de aproximadamente 2.300 tokens.
- Decodificación con KV cache reutilizada y verificación especulativa de borradores de 8 tokens.
- Ejecución híbrida MLX (Metal) + Core ML (Neural Engine) en Apple Silicon.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio generativo; el modelo es exclusivamente ASR con diarización.

## Casos de uso

- Transcripción de reuniones y entrevistas en local: el modelo procesa grabaciones largas (verificado con 9 min 38 s) con diarización de dos hablantes, adecuado para generar actas etiquetadas por interlocutor sin enviar audio a la nube.
- Subtitulado y transcripción en tiempo real en macOS: el pipeline de streaming de 500 ms con LocalAgreement-2 permite alimentar subtítulos en vivo desde el micrófono con latencia de commit inferior a medio segundo.
- Investigación en ASR sobre Apple Silicon: sirve como banco de pruebas reproducible para medir CER/WER, RTF y uso de memoria en chips M-series con MLX y Core ML.
- Prototipado de asistentes de voz locales: la baja huella de memoria (RSS por debajo de 1 GiB en streaming) permite integrarlo en aplicaciones de escritorio que corren junto a otros procesos.
- Análisis de llamadas o grabaciones bilingües zh/en: el soporte de code-switching verificado lo hace útil para entornos donde se alternan chino e inglés en la misma conversación.
- Despliegue en hardware de consumo sin GPU dedicada: un MacBook Air M4 sin ventilador ejecuta el modelo con RTF de 0,052–0,059 en decodificación offline, lo que habilita flujos de transcripción por lotes en portátiles.

## Benchmarks y rendimiento

Transcripción y diarización offline (MLX Metal, MacBook Air M4):

| Variante | Ruta de decoder | Muestra | Tokens | TTFT (ms) | Throughput (tok/s) | RTF | Precision |
|---|---|---|---|---|---|---|---|
| BF16 (ref) | mlx-lm | Ingles 3,315 s | 29 | 1.809 | 33,20 | 0,815 | WER 0/11 |
| BF16 (ref) | mlx-lm | Chino 18,380 s | 62 | 2.457 | 39,76 | 0,219 | CER 0/44 |
| 8 bits | mlx-lm | Ingles 3,315 s | 29 | 618 | 101,30 | 0,273 | WER 0/11 |
| 8 bits | mlx-lm | Chino 18,380 s | 62 | 647 | 104,03 | 0,068 | CER 0/44 |
| 4 bits (este repo) | mlx-lm | Ingles 3,315 s | 29 | 572 | 207,41 | 0,215 | WER 0/11 |
| 4 bits (este repo) | mlx-lm | Chino 18,380 s | 62 | 673 | 154,12 | 0,059 | CER 0/44 |
| 4 bits (este repo) | native-greedy | Chino 18,380 s | 62 | 570 | 159,62 | 0,052 | CER 0/44 |

Audio largo (578,52 s, dos hablantes, code-switched zh/en):

| Variante | Carga | TTFT | Tiempo total | RTF | Aceleracion vs BF16 | CER vs BF16 | Paridad diarizacion |
|---|---|---|---|---|---|---|---|
| MLX BF16 (ref) | 1,01 s | 22,29 s | 110,79 s | 0,1915 | 1,00x | 0,00 % | 100,0 % |
| MLX 8 bits | 0,96 s | 18,65 s | 76,68 s | 0,1325 | 1,44x | 0,00 % | no disponible |
| MLX 4 bits (este repo) | 1,02 s | 14,90 s | 54,47 s | 0,0942 | 2,03x | 0,29 % | 99,63 % |

Streaming en tiempo real (500 ms, 4 bits MLX + encoder Core ML ANE): P50/P95 por tick de 175/343 ms en todos los ticks y 196/354 ms en ticks activos, con máximo de 390 ms. La model card indica 0/37 deadlines perdidos y CER 0/44 en chino sobre M4; el texto proporcionado se interrumpe en la fila de overruns, por lo que no se dispone del resto de la tabla de streaming.

## Requisitos de hardware

- Inferencia offline: memoria MLX activa de aproximadamente 0,894 GiB y RSS final de aproximadamente 1,33 GiB con la variante de 4 bits.
- Streaming: pico de memoria Metal de aproximadamente 605–663 MiB y RSS por debajo de 1 GiB, gracias a la descarga del encoder al Neural Engine.
- Hardware verificado: MacBook Air M4 (GPU de 10 núcleos, 24 GiB de memoria unificada), macOS 26.7, Python 3.12, MLX 0.32.5, MLX-LM 0.32.2, coremltools 9.0.
- Cabe en GPU de consumo Apple (chips M-series); no se documenta soporte para NVIDIA, AMD ni otras GPU.
- Opciones de despliegue: runtime Python incluido (transcribe.py, moss_stream.py, moss_runtime.py, moss_mlx/) ejecutable con uv; MLX y MLX-LM; Core ML para el encoder. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 154–207 tok/s en decodificación offline; RTF de 0,052–0,059 en chino de 18,38 s y RTF de 0,0942 en audio largo (10,6x tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| MOSS-Transcribe-Diarize-MLX-4bit (este repo) | 908,5 M | no disponible | zh, en | apache-2.0 | Hugging Face, MLX/Core ML | Optimizado para Apple Silicon, streaming 500 ms, diarizacion |
| OpenMOSS-Team/MOSS-Transcribe-Diarize (base) | no disponible | no disponible | zh, en | no disponible | Hugging Face | Referencia original en PyTorch; sin cuantizar |
| Whisper large-v3 | 1.550 M | 30 s de audio | multilingue | MIT | Amplia | ASR sin diarizacion nativa; no optimizado para ANE |
| Whisper small | 244 M | 30 s de audio | multilingue | MIT | Amplia | Menor precision; sin diarizacion integrada |

La comparativa con Whisper es orientativa por categoria (ASR), ya que este repo anade diarizacion y streaming que Whisper no ofrece de forma nativa. No se dispone de datos de benchmarks cruzados entre este modelo y las alternativas citadas.

## Limitaciones y advertencias

- Solo se documentan chino e ingles; no hay evidencia de soporte para castellano ni otros idiomas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- La model card advierte que las filas de referencia BF16 de clips cortos se midieron en un lote posterior bajo distinta presion de memoria, por lo que las ratios de velocidad BF16 a 4 bits no deben interpretarse como multiplicadores A/B controlados.
- La cuantizacion a 4 bits introduce una degradacion minima pero medible: CER de 0,29 % en audio largo frente a 0,00 % en BF16.
- Riesgo de alucinacion inherente a los modelos de lenguaje en el decoder de texto; no se documentan mitigaciones especificas.
- Dependencia estricta de hardware Apple Silicon y de versiones concretas de MLX, MLX-LM y coremltools; no hay soporte documentado para otras plataformas.
- No se documentan sesgos demograficos ni de acento del modelo base.
- La licencia apache-2.0 permite uso comercial, pero el modelo base debe verificarse por separado; no se detallan restricciones adicionales.
- La informacion de la tabla de streaming esta incompleta en el material proporcionado, lo que impide confirmar todas las metricas de latencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luoji12103/MOSS-Transcribe-Diarize-MLX-4bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
