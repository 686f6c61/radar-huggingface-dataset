# FastFlowLM/Confucius4-R2T2-NPU2

## Resumen

Confucius4-R2T2-NPU2 es una conversión del modelo de reconocimiento automático de voz Confucius4-R2T2 de NetEase Youdao, adaptada por FastFlowLM para ejecutarse sobre la NPU XDNA 2 de los procesadores AMD Ryzen AI. El modelo original es un ajuste fino de Qwen3-ASR-1.7B orientado a transcripción en tiempo real ("Real Real-Time Transcription"), con unos 2.000 millones de parámetros y soporte para 30 idiomas, con mejor rendimiento en chino y en inglés.

Esta variante no modifica los pesos en cuanto a comportamiento, sino que los convierte al formato propietario q4nx de FastFlowLM y los cuantiza en precisión mixta para que el codificador de audio, el prompt y la decodificación se ejecuten íntegramente en la NPU. El resultado es una transcripción de archivo completo o en streaming con una degradación mínima frente al modelo BF16 original (diferencias de WER/CER inferiores a 0,4 puntos porcentuales en los conjuntos evaluados) y un consumo de memoria residente de unos 3,6 GB.

Su relevancia actual radica en que permite inferencia de ASR local y de baja latencia en hardware de consumo con NPU integrada, sin GPU dedicada, manteniendo una calidad cercana al checkpoint original. La licencia, no obstante, es restrictiva y exige atención para uso comercial a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (derivado de Qwen3-ASR-1.7B); codificador de audio de 24 capas y decodificador de texto con forma Qwen3-1.7B |
| Parametros totales | ~2B (según model card: "2B parameters") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por fragmentos; streaming con chunk_size_ms de 80 a 2000) |
| Tipos de cuantizacion | Q8_0 (proyecciones y cabeza de salida), BF16 (embedding y codificador de audio), Q4_1 (q/k/o/gate/up y cabeza de salida para NPU), Q4_0/Q4_K solo como referencia (rompen el ajuste fino) |
| Idiomas soportados | 30 idiomas según la model card; mejor rendimiento en chino (zh) e inglés (en) |
| Licencia | netease-youdao-model-use-license-agreement (otra, no OSI) |
| Formato de pesos | q4nx (formato propietario de FastFlowLM), más config.json, tokenizer.json, tokenizer_config.json y chat_template.jinja |

## Arquitectura y entrenamiento

El modelo subyacente es un sistema ASR con codificador de audio de 24 capas y un decodificador de texto con la forma de Qwen3-1.7B. Confucius4-R2T2 parte de Qwen3-ASR-1.7B y fue ajustado por NetEase Youdao para transcripción en tiempo real; esta conversión de FastFlowLM mantiene la arquitectura y solo cambia el formato y la precisión de los pesos para el backend NPU.

La innovación técnica de este paquete es la estrategia de cuantización mixta: el decodificador se lee con Q4_1 en q/k/o/gate/up y en la cabeza de salida, mientras que v_proj y down_proj se mantienen en Q8_0 y el embedding en BF16. Según la model card, una cuantización uniforme de 4 bits (Q4_0, Q4_1 o Q4_K con redondeo al más cercano) degrada el ajuste fino hasta producir transcripciones vacías o respuestas en inglés ante audio en mandarín. El codificador de audio se ejecuta en la NPU en bfp16 con el layout de tiles de matmul de la NPU. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automático de voz (ASR) sobre archivos completos en formatos wav, flac, mp3 y ogg.
- Transcripción en streaming con texto de solo adición mientras se procesa el audio, con chunk_size_ms configurable entre 80 y 2000.
- Soporte de contexto textual adicional tras el nombre del archivo: frases calientes, nombres propios o temática para guiar la transcripción.
- Multilingüe con 30 idiomas, con calidad destacada en chino e inglés.
- Ejecución íntegra en NPU: codificador de audio, prompt y decodificación.
- Servicio HTTP compatible con el endpoint /v1/audio/transcriptions de la API de OpenAI mediante `flm serve`.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa grabaciones completas y admite contexto textual con nombres de participantes o terminología del sector, lo que reduce errores en nombres propios y jerga técnica.
- Subtitulado y streaming en directo: con chunks de 160 a 480 ms mantiene el ritmo del habla (0,88x y 0,37x de tiempo real respectivamente), adecuado para subtítulos en vivo sobre un portátil con Ryzen AI.
- Dictado local en herramientas de escritorio: al ejecutarse en la NPU sin GPU dedicada y con ~3,6 GB de memoria residente, encaja en asistentes de dictado que deben funcionar sin conexión.
- Atención al cliente y centros de contacto: la API HTTP compatible con /v1/audio/transcriptions permite integrarlo en pipelines existentes de transcripción de llamadas sin reescribir la capa de integración.
- Documentación clínica o legal dictada: el soporte de frases calientes y temática ayuda a transcribir terminología especializada; requiere revisión humana por el riesgo de error en cifras y nombres.
- Indexación y búsqueda de archivos de audio: la transcripción por lotes de wav, flac, mp3 y ogg facilita generar texto buscable para archivos de podcast, clases o entrevistas.
- Prototipado de ASR en hardware AMD: sirve como referencia de despliegue de modelos de voz en NPU XDNA 2 para equipos que evalúan Ryzen AI frente a soluciones en GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el original BF16 (PyTorch) con la conversión FLM en NPU, en minúsculas, sin puntuación y emparejados por enunciado (intervalo bootstrap del 95 %):

| Conjunto de prueba | Métrica | BF16 original | FLM (NPU) | Diferencia |
|---|---|---:|---:|---:|
| LibriSpeech test-clean, 2620 enunciados | WER | 2,22 % | 2,30 % | +0,08 (+0,02 … +0,15) |
| 120 enunciados en inglés (LibriSpeech test-clean) | WER | 2,89 % | 2,81 % | −0,09 (−0,41 … +0,21) |
| 60 enunciados en mandarín (FLEURS) | CER | 8,96 % | 9,30 % | +0,34 (−0,27 … +1,49) |

El CER en mandarín está dominado por el formato de los números (dígitos frente a numerales chinos) y por una grabación que ambos modelos responden en inglés; sin esa grabación el CER es de 5,98 % (BF16) y 6,32 % (FLM).

Rendimiento medido en un AMD Ryzen AI 9 HX 370 con FastFlowLM 1.0.14:

| Métrica | Valor |
|---|---|
| Codificador de audio + prompt, audio de 0-4 s | 0,13 s |
| Codificador de audio + prompt, audio de 12-20 s | 0,25 s (17-42 ms por segundo de audio) |
| Decodificación | ~38 tokens/s |
| Grabación de 68 s, extremo a extremo | ~8 s |
| Streaming con chunks de 160 ms | 0,88x tiempo real |
| Streaming con chunks de 480 ms | 0,37x tiempo real |
| Memoria residente tras la primera petición | ~3,6 GB |

## Requisitos de hardware

- NPU XDNA 2 de AMD Ryzen AI; requiere FastFlowLM 1.0.14 o superior.
- Memoria residente estimada: ~3,6 GB tras la primera petición, con un repositorio de 3,9 GB.
- GPU dedicada: no necesaria; el diseño está orientado a la NPU integrada. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en equipos de consumo con Ryzen AI (la medición de referencia usa un Ryzen AI 9 HX 370).
- Despliegue mediante la CLI de FastFlowLM (`flm run r2t2:1.7b`) o como servicio HTTP (`flm serve r2t2:1.7b`) con el endpoint /v1/audio/transcriptions.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Throughput y latencia: ~38 tokens/s de decodificación y 17-42 ms por segundo de audio en la fase de codificador y prompt, según las cifras anteriores.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato / despliegue | Rendimiento ASR |
|---|---|---|---|---|---|
| Confucius4-R2T2-NPU2 (esta ficha) | ~2B | 30 (mejor zh/en) | NetEase Youdao Model Use License | q4nx, NPU AMD Ryzen AI vía FastFlowLM | WER 2,30 % en LibriSpeech test-clean; CER 9,30 % en FLEURS mandarín |
| netease-youdao/Confucius4-R2T2 (original) | ~2B | 30 (mejor zh/en) | NetEase Youdao Model Use License | BF16, PyTorch | WER 2,22 % en LibriSpeech test-clean; CER 8,96 % en FLEURS mandarín |
| Qwen/Qwen3-ASR-1.7B (base) | ~1,7B | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible | no disponible |

No se dispone de datos de benchmarks de Qwen3-ASR-1.7B ni de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: el acuerdo de uso de NetEase Youdao exige licencia separada para organizaciones con más de 100 millones de usuarios activos mensuales o más de 1.000 millones de RMB de ingresos anuales (incluidas filiales).
- La licencia prohíbe usar el modelo o sus salidas para mejorar otros modelos de IA, salvo que sean no comerciales.
- El modelo convertido es un trabajo derivado no avalado por el titular original, que declina toda responsabilidad sobre él.
- La cuantización uniforme de 4 bits rompe el ajuste fino (transcripciones vacías o mandarín respondido en inglés); solo la combinación mixta Q4_1/Q8_0/BF16 conserva la calidad.
- El CER en mandarín se ve afectado por el formato de números y por al menos una grabación respondida en inglés; conviene normalizar la salida antes de comparar métricas.
- Riesgo de alucinación y de errores en nombres propios, cifras y terminología especializada; se recomienda revisión humana en dominios sensibles (clínico, legal, financiero).
- Idiomas: aunque se anuncian 30, solo se aportan métricas para chino e inglés; el rendimiento en el resto no está documentado.
- Dependencia de hardware y software: requiere NPU XDNA 2 y FastFlowLM 1.0.14 o superior, lo que limita su portabilidad frente a formatos estándar como GGUF o safetensors.
- No se documentan sesgos específicos del modelo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/Confucius4-R2T2-NPU2
- Modelo base: https://huggingface.co/netease-youdao/Confucius4-R2T2
- Modelo del que deriva el base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio de FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Página del modelo en FastFlowLM: https://fastflowlm.com/docs/models/r2t2/
- Benchmarks en FastFlowLM: https://fastflowlm.com/docs/benchmarks/r2t2_results/
- Licencia del modelo: https://raw.githubusercontent.com/netease-youdao/Confucius4-R2T2/refs/heads/master/MODEL_LICENSE
