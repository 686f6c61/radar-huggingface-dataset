# drmhse/nano-edge-asr-10M

## Resumen

Nano-Edge-ASR-10M es un modelo de reconocimiento automático del habla (ASR) de aproximadamente 10 millones de parámetros desarrollado por el usuario drmhse. Su objetivo es ofrecer transcripción en tiempo real en dispositivos de borde (teléfonos, portátiles y sistemas embebidos) sin conexión, cubriendo inglés, suajili y situaciones de cambio de código (code-switching) típicas de Kenia, incluido el argot sheng.

El modelo combina un codificador FastConformer con profundidad recurrente (24 capas efectivas a partir de un bloque repetido cuatro veces mediante adaptadores de bucle inicializados a cero) y un decodificador híbrido CTC más AED con re-puntuación de N-best, junto con un modelo independiente de puntuación y capitalización de 0,20 M de parámetros. Se entrenó localmente con 2.747 horas de audio en inglés y suajili, y se distribuye en formatos PyTorch y ONNX (FP32 e INT8), con licencia Apache-2.0.

Su relevancia radica en la eficiencia: el codificador INT8 ONNX alcanza aproximadamente 177 veces el tiempo real en un solo hilo de CPU, con marcas de tiempo por palabra de 40 ms y una ventana de streaming de 480 ms, lo que lo hace apto para despliegues totalmente offline donde modelos como Whisper no caben o son demasiado lentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con profundidad recurrente (Pre-LN) + decodificador híbrido CTC/AED |
| Parametros totales | 10,39 M (10,19 M reconocedor + 0,20 M puntuación/capitalización) |
| Parametros activos | No aplica (no es MoE); 24 capas efectivas mediante `blocks[4:8]` repetido 4 veces con adaptadores de bucle de ~25 k parámetros |
| Longitud de contexto | No disponible (ventana de streaming de 480 ms; no se especifica longitud máxima de audio) |
| Tipos de cuantizacion | INT8 (ONNX) y FP32 (ONNX y PyTorch) |
| Idiomas soportados | Inglés (incluido inglés keniano), suajili y cambio de código inglés-suajili/sheng |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx); tokenizador SentencePiece BPE-1024; LM KenLM ARPA |

## Arquitectura y entrenamiento

El reconocedor es un FastConformer Pre-LN de 10,19 M de parámetros con profundidad recurrente: un bloque de 4 capas se ejecuta cuatro veces mediante adaptadores de bucle inicializados a cero (~25 k parámetros), lo que da 24 capas efectivas con un coste de parámetros mucho menor que un modelo de 24 capas independientes. La decodificación es híbrida: CTC con un modelo de lenguaje KenLM de 4-gramas bilingüe podado (438 MB) y re-puntuación de N-best mediante un AED de 2 capas con embeddings ligados (0,44 M de parámetros). El test-time compute scaling permite aumentar el número de bucles en decodificación greedy: en LibriSpeech test-clean el WER baja de 13,07 % (1 bucle) a 11,28 % (2 bucles) y 10,70 % (3 bucles).

El entrenamiento se realizó localmente con 2.747 horas de audio en inglés y suajili, incluyendo datos conversacionales kenianos y cambio de código. El tokenizador es un SentencePiece BPE de 1.024 tokens equilibrado entre inglés y suajili/sheng. Un modelo separado de 0,20 M de parámetros añade puntuación y capitalización bilingües conscientes de las pausas. No se detalla en la información disponible si hubo fases de RLHF o DPO.

## Capacidades

- Reconocimiento de voz en tiempo real con ventana de streaming de 480 ms y factor de tiempo real de 0,0040 en un hilo de CPU (INT8 ONNX).
- Transcripción bilingüe inglés-suajili con manejo de cambio de código y sheng.
- Puntuación y capitalización automáticas mediante el modelo auxiliar `punct_v2.pt`.
- Marcas de tiempo por palabra con resolución de 40 ms.
- Exportación de transcripciones en formatos `srt`, `vtt`, `json` y `txt`.
- Re-puntuación híbrida AED sobre hipótesis CTC y soporte de modelo de lenguaje KenLM de 4-gramas.
- Escalado de cómputo en inferencia (más bucles recurrentes a cambio de mayor precisión).
- Ejecución offline en dispositivos de borde sin GPU.
- No se mencionan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción offline en teléfonos de gama baja: el modelo INT8 ONNX de 24,5 MB cabe en memoria y se ejecuta a 177× tiempo real en un solo hilo de CPU, lo que permite dictado y notas de voz sin conexión.
- Subtitulado automático de vídeo y audio: la salida directa en `srt`/`vtt` con marcas de tiempo de 40 ms y puntuación automática lo hace adecuado para generar subtítulos en inglés y suajili.
- Atención al cliente en mercados de África Oriental: el soporte de cambio de código inglés-suajili y sheng permite transcribir conversaciones reales de usuarios kenianos donde modelos monolingües fallan (WER de 39,2 % en conversación keniana frente a más del 80 % en Whisper turbo).
- Sistemas embebidos y dispositivos IoT con micrófono: el consumo de 10 M de parámetros y la ejecución en un hilo de CPU permiten integrar ASR en Raspberry Pi, wearables o electrodomésticos sin acelerador.
- Procesamiento por lotes de archivos de reuniones en campo: el modelo AMI test alcanza un WER de 29,2 % en audio de reuniones lejanas, suficiente para indexación y búsqueda aproximada en grabaciones.
- Herramientas de accesibilidad para personas con discapacidad auditiva: transcripción en tiempo real en portátiles sin GPU con latencia de ventana de 480 ms.
- Investigación en ASR eficiente: el código y el paper incluidos permiten reproducir ablaciones de profundidad recurrente y escalado de cómputo en inferencia.

## Benchmarks y rendimiento

Evaluación con 400 enunciados normalizados por Whisper sobre el checkpoint EMA (10,19 M, 24 capas + AED + LM de 4-gramas):

| Modelo | Params | Inglés medio (6 sets, ↓) | Suajili/Keniano medio (4 sets, ↓) | Bilingüe medio (10 sets, ↓) | RTF CPU (↓) |
|---|---:|---:|---:|---:|---:|
| Whisper tiny | 39 M | 18,0 % | 101,3 % | 51,3 % | 0,030–0,410 (4 hilos) |
| Whisper small | 244 M | 10,3 % | >88,5 % | >41,6 % | 0,190–0,454 (4 hilos) |
| Whisper large-v3-turbo | 809 M | 7,5 % | 52,3 % | 25,4 % | 0,6–1,2 (4 hilos) |
| Nano-Edge-ASR-10M (stream 480 ms) | 10,2 M | 30,0 % | 39,6 % | 33,8 % | 0,0040 (1 hilo) |
| Nano-Edge-ASR-10M (24L + AED) | 10,19 M | 19,3 % | 26,7 % | 22,2 % | 0,0056 (1 hilo) |

Desglose por benchmark (WER):

| Benchmark | Whisper tiny | Whisper small | Whisper turbo | Stream 480 ms | Nano-Edge-ASR-10M |
|---|---:|---:|---:|---:|---:|
| LibriSpeech dev-clean | 0,075 | 0,039 | 0,020 | 0,161 | 0,087 (CER 0,033) |
| LibriSpeech test-clean | 0,082 | 0,037 | 0,020 | 0,160 | 0,087 (CER 0,032) |
| LibriSpeech dev-other | 0,177 | 0,079 | 0,038 | 0,299 | 0,183 (CER 0,087) |
| LibriSpeech test-other | 0,163 | 0,075 | 0,042 | 0,298 | 0,186 (CER 0,089) |
| AMI test (EN) | 0,296 | 0,218 | 0,194 | 0,427 | 0,292 (CER 0,191) |
| People's Speech test | 0,285 | 0,170 | 0,135 | 0,452 | 0,321 (CER 0,197) |
| FLEURS Swahili dev | 0,997 | 0,761 | 0,346 | 0,322 | 0,180 (CER 0,062) |
| Kenyan News Held-out | 1,033 | 0,893 | 0,461 | 0,325 | 0,213 (CER 0,091) |
| KenSpeech dev | 0,972 | 0,886 | 0,450 | 0,408 | 0,282 (CER 0,128) |
| Kenyan Conv. Held-out (Dev) | 1,051 | >1,00 | 0,834 | 0,527 | 0,392 (CER 0,218) |

## Requisitos de hardware

- Inferencia en CPU: el codificador INT8 ONNX (24,5 MB) más el AED INT8 (0,67 MB) se ejecutan en un solo hilo de CPU a 177× tiempo real (RTF 0,0056).
- VRAM/RAM estimada: los pesos INT8 ocupan unos 25 MB; con el LM KenLM de 4-gramas (438 MB) el consumo total ronda los 500 MB de RAM. El checkpoint PyTorch EMA ocupa 41 MB.
- GPU: no se especifican requisitos de GPU; el modelo está orientado a CPU y dispositivos de borde. No se han publicado cifras de rendimiento en A100, H100 o RTX 4090.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores de gama alta con suficiente RAM para el LM; sin LM el requisito de memoria es inferior a 50 MB.
- Opciones de despliegue: ONNX Runtime (recomendado para INT8), PyTorch con los scripts incluidos en `code/`, y cualquier runtime compatible con ONNX. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR).
- Latencia: ventana de streaming de 480 ms; marcas de tiempo de 40 ms. No se publican cifras de latencia extremo a extremo más allá del RTF.

## Comparativa con modelos similares

| Modelo | Params | Idiomas | WER bilingüe medio | Licencia | RTF CPU |
|---|---:|---|---:|---|---:|
| Nano-Edge-ASR-10M | 10,19 M | en, sw | 22,2 % | Apache-2.0 | 0,0056 (1 hilo) |
| Whisper tiny | 39 M | multilingüe | 51,3 % | MIT | 0,030–0,410 (4 hilos) |
| Whisper small | 244 M | multilingüe | >41,6 % | MIT | 0,190–0,454 (4 hilos) |
| Whisper large-v3-turbo | 809 M | multilingüe | 25,4 % | MIT | 0,6–1,2 (4 hilos) |

Frente a Whisper, Nano-Edge-ASR-10M es entre 4 y 80 veces menor en parámetros y entre 5 y 200 veces más rápido en CPU, con mejor WER en suajili y audio keniano que Whisper tiny y small, y cercano a Whisper large-v3-turbo en el promedio bilingüe (22,2 % frente a 25,4 %). En inglés puro, Whisper large-v3-turbo sigue siendo claramente superior (7,5 % frente a 19,3 %).

## Limitaciones y advertencias

- El WER en inglés estándar (19,3 % de media) es notablemente peor que el de modelos mucho mayores; no es adecuado para transcripción de alta precisión en inglés cuando hay recursos disponibles.
- El rendimiento en conversación keniana con cambio de código sigue siendo limitado (WER 39,2 %, CER 21,8 %).
- Solo cubre inglés y suajili; no soporta otros idiomas.
- El modelo de lenguaje KenLM de 4-gramas añade 438 MB al despliegue; sin él, la precisión cae (por ejemplo, LibriSpeech test-clean pasa de 8,7 % con LM a 10,7–13,1 % en decodificación greedy sin LM según el número de bucles).
- Riesgo de alucinación y bucles de repetición en audio ruidoso o fuera de dominio, aunque el autor señala que Whisper small es más propenso a bucles en cambio de código.
- No se han publicado evaluaciones de sesgos demográficos ni de robustez ante acentos distintos del keniano.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con solo 1 like y 0 descargas en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- El repositorio ocupa 2,1 GB, principalmente por el LM y los artefactos de paper; conviene descargar solo los archivos necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/drmhse/nano-edge-asr-10M
- Modelo TTS complementario: https://huggingface.co/drmhse/nano-edge-tts-standalone
- Paper técnico: `paper/paper.pdf` dentro del repositorio
- Código de inferencia: carpeta `code/` del repositorio
