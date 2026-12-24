# derkar00/smart-turn-v3.2-turkmen

## Resumen

Smart Turn v3.2 — Turkmen (`derkar00/smart-turn-v3.2-turkmen`) es un ajuste fino en turcomano de Pipecat Smart Turn v3.2, un modelo de deteccion de fin de turno (end-of-turn detection) sobre audio nativo para pipelines de voz. Lo publica el usuario `derkar00` y se apoya en el clasificador base `pipecat-ai/smart-turn-v3`, formado por un encoder Whisper-tiny de unos 8 millones de parametros, pooling por atencion y una cabeza de clasificacion. El problema que resuelve es el endpointing semantico: decidir si una pausa tras un VAD indica que el hablante ha terminado su turno o si se trata de una vacilacion interna, sin depender de la transcripcion.

La diferencia respecto al modelo base es el dominio linguistico: se ha ajustado con audio en turcomano para reducir cortes prematuros, un problema grave en idiomas con poca representacion en los corpus de entrenamiento. Se distribuye en formato ONNX, tanto en FP32 (30,91 MB) como en INT8 estatico QDQ calibrado con `Percentile_64` (8,28 MB), mas un wrapper de inferencia en Python que solo requiere `numpy` y `onnxruntime`, sin `torch` ni `transformers`. La licencia BSD-2-Clause permite uso comercial con atribucion.

Es relevante ahora porque el endpointing semantico se ha convertido en un componente critico de los agentes de voz con barge-in y latencia baja, y porque muestra un patron reproducible para adaptar modelos de turn detection a idiomas de bajos recursos con un coste computacional de CPU ridiculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder estilo Whisper-tiny (8M) + attention pooling + cabeza clasificadora binaria |
| Parametros totales | ~8 millones (según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 8 s (buffer de 128 000 muestras a 16 kHz) |
| Tipos de cuantizacion | FP32 y INT8 estatico QDQ (calibracion `Percentile_64`) |
| Idiomas soportados | Turcomano (tk), ingles (en), turco (tr), ruso (ru) |
| Licencia | BSD-2-Clause |
| Formato de pesos | ONNX (`smart-turn-v3.2-tk-cpu-int8.onnx` 8,28 MB; `smart-turn-v3.2-tk-fp32.onnx` 30,91 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Smart Turn v3.2: un encoder Whisper-tiny que procesa una ventana de 8 segundos de audio a 16 kHz, proyectada sobre el espectrograma log10 de 80 bandas mel de Whisper (800 frames tras descartar el ultimo), con normalizacion media cero y varianza unitaria sobre el buffer de 128 000 muestras. La salida del encoder se agrega mediante pooling por atencion y se pasa a una cabeza clasificadora que produce un logit binario de "turno completado" frente a "pausa intermedia". El extractor de features esta implementado en NumPy puro y se alinea con `WhisperFeatureExtractor(chunk_length=8)` con una diferencia maxima absoluta de 2,2e-5.

El ajuste en turcomano se realizo sobre audio del idioma procedente de conversaciones de YouTube, films y YouTube, reels de Instagram, Common Voice 27 turcomano y TTS en turcomano; el conjunto de audio no se publica porque incluye fuentes no redistribuibles y de acceso restringido. La evaluacion se hizo sobre un conjunto de test equilibrado 50/50, con separacion estricta de hablantes (288 muestras, 73 grupos ineditos de hablantes). No consta la composicion exacta de tokens, el numero de pasos ni si se emplearon tecnicas de RLHF o DPO; en este tipo de clasificadores la head se entrena en general con perdida supervisada binaria, pero ese dato no aparece en la informacion disponible.

## Capacidades

- Deteccion de fin de turno semantica sobre audio nativo, sin transcripcion previa.
- Distincion entre pausas internas y turnos completados en turcomano, con transferencia parcial a ingles, turco y ruso.
- Integracion con VAD clasico: se usa como segunda etapa tras una deteccion de silencio para decidir si se cierra el turno.
- Soporte de entrada en ficheros WAV y en chunks PCM `s16le` mono a 16 kHz para streaming.
- Inferencia en CPU via `onnxruntime` con `CPUExecutionProvider`, sin dependencias de `torch` ni `transformers`.
- Modelo binario con probabilidad calibrable; el umbral puede ajustarse para priorizar precision (menos cortes prematuros) o recall (menos cierres perdidos).
- No dispone de tool calling, razonamiento multi-paso, generacion de texto, vision, audio generativo ni modo de pensamiento; es exclusivamente un clasificador binario.

## Casos de uso

- Agentes de voz en atencion al cliente en turcomano: el detector cierra el turno del usuario solo cuando la semantica de la frase indica finalizacion, reduciendo en ~33 puntos porcentuales los cortes prematuros frente al modelo base INT8.
- Pipelines de ASR conversacional en tiempo real: al reintroducir cada pausa detectada por VAD en el clasificador (funcion `predict_pcm16`), se decide si transcribir o esperar, evitando fragmentar una frase en varias hipotesis ASR.
- Barge-in en asistentes de voz: con umbral 0.75-0.85 se reduce la tasa de falsos cortes al 18,75-23,61% a cambio de un mayor indice de finales perdidos, lo que encaja en escenarios donde interrumpir al usuario es costoso.
- Telefonia IP y centralitas virtuales en turcomano: inferencia en 8,28 MB INT8 con 71,6-102,3 ms p50 por llamada en un solo hilo de CPU, factible en servidores multitenant sin GPU.
- Subtitulado y transcripcion offline: deteccion de turnos para segmentar grabaciones en YouTube, films o reels, donde el modelo acierta el 76,23% en `taze_youtube` y el 77,78% en `reels`.
- Evaluacion de idiomas de bajos recursos: como plantilla para reproducir el ajuste en otro idioma con los mismos scripts ONNX y el mismo contrato de entrada/salida.
- Edge computing en dispositivos sin GPU: el grafo INT8 de 8,28 MB cabe en memoria de raspberry o telefonos y el wrapper de NumPy no añade dependencias pesadas.

## Benchmarks y rendimiento

Resultados sobre el test retenido de turcomano (N = 288, 73 grupos de hablantes ineditos, umbral 0,50):

| Modelo | Tamano (MB) | Precision | Recall | F1 | ROC-AUC | Falsos cortes | Tasa de fallos (FNR) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original `smart-turn-v3.2-cpu.onnx` (INT8) | 8,28 | 0,563 | 0,833 | 0,672 | 0,6637 | 64,58% | 16,67% |
| Original `smart-turn-v3.2-gpu.onnx` (FP32) | 30,91 | 0,584 | 0,604 | 0,594 | 0,6470 | 43,06% | 39,58% |
| Fine-tuned FP32 | 30,91 | 0,686 | 0,729 | 0,707 | 0,7805 | 33,33% | 27,08% |
| Fine-tuned INT8 | 8,28 | 0,702 | 0,736 | 0,719 | 0,7832 | 31,25% | 26,39% |

Ganancias del ajuste INT8 frente al original INT8: +11,80 pp de exactitud (59,38% a 71,18%), -33,33 pp en falsos cortes (52% de reduccion relativa), +0,1195 de ROC-AUC y +0,047 de F1.

Desglose por fuente (INT8 ajustado, umbral 0,50):

| Fuente | N | Exactitud orig. | Exactitud ajustada | Falsos cortes orig. | Falsos cortes ajustados | AUC orig. | AUC ajustado |
|---|---:|---:|---:|---:|---:|---:|---:|
| `taze_youtube` | 122 | 60,66% | 76,23% | 57,38% | 19,67% | 0,692 | 0,836 |
| `factory_conv` | 70 | 60,00% | 65,71% | 62,86% | 42,86% | 0,616 | 0,748 |
| `reels` | 18 | 50,00% | 77,78% | 88,89% | 22,22% | 0,617 | 0,802 |
| `common_voice` | 72 | 58,33% | 68,06% | 72,22% | 38,89% | 0,690 | 0,765 |
| `turkmen_tts` | 6 | 66,67% | 50,00% | 66,67% | 66,67% | 0,889 | 0,556 |

Compromiso de umbral en el modelo INT8 ajustado:

| Umbral | Exactitud | F1 | Falsos cortes | Finales perdidos (FNR) | Precision |
|---:|---:|---:|---:|---:|---:|
| 0,50 | 71,18% | 0,719 | 31,25% | 26,39% | 0,702 |
| 0,75 | 69,79% | 0,677 | 23,61% | 36,81% | 0,728 |
| 0,85 | 69,79% | 0,659 | 18,75% | 41,67% | 0,757 |
| 0,90 | 69,79% | 0,639 | 13,89% | 46,53% | 0,794 |

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU con `onnxruntime`. El grafo INT8 ocupa 8,28 MB y el FP32 30,91 MB.
- GPU recomendadas: ninguna requerida. En GPU, el ONNX FP32 podria ejecutarse con `CUDAExecutionProvider`, pero no hay datos de rendimiento publicados.
- Cabe en cualquier hardware: incluso en Raspberry Pi o moviles; con 8 MB no hay restriccion de memoria relevante.
- Despliegue: `onnxruntime` (Python, C++, etc.), integrable con Pipecat; el wrapper `smart_turn_turkmen.py` funciona sin `torch` ni `transformers`, solo con `numpy`, `onnxruntime`, `soundfile`, `scipy` y `huggingface_hub`.
- Latencia medida: 71,6-102,3 ms p50 en `CPUExecutionProvider` con un hilo (Intel Core i7-11370H), con variacion segun carga de fondo; 82,7-123,7 ms end-to-end incluyendo 11-18 ms de extraccion de mel en NumPy.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud (test tk) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| `derkar00/smart-turn-v3.2-turkmen` (INT8) | ~8M | 8 s de audio | 71,18% | BSD-2-Clause | ONNX en HF |
| `pipecat-ai/smart-turn-v3` (original INT8) | ~8M | 8 s de audio | 59,38% | BSD-2-Clause | ONNX en HF |
| `pipecat-ai/smart-turn-v3` (FP32) | ~8M | 8 s de audio | 58,68% | BSD-2-Clause | ONNX en HF |

No hay comparativa disponible frente a otros modelos de endpointing semantico como Silero VAD o clasificadores de turno propietarios en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta sesgado a las fuentes de entrenamiento: `taze_youtube` y `reels` mejoran mucho, pero `turkmen_tts` retrocede de 66,67% a 50,00% con AUC de 0,889 a 0,556; el modelo es debil con audio sintetico.
- Exactitud global del 71,18% a umbral 0,50: aproximadamente 3 de cada 10 decisiones son incorrectas, por lo que no debe usarse como unica senal en sistemas de cierre de turno.
- La tasa de falsos cortes del 31,25% a umbral 0,50 es todavia alta para conversaciones con usuarios que dudan o se expresan despacio; conviene subir el umbral a 0,75-0,90 en produccion.
- El dataset de entrenamiento no se publica por motivos de licencia; no se puede reproducir el ajuste ni auditar la composicion demografica de los hablantes.
- La ventana de 8 s implica que pausas muy largas o turnos con contexto previo mas alla de esa ventana no se modelan.
- Mejor precisión en turcomano que en en, tr y ru: el ajuste puede degradar el rendimiento en esos idiomas si se usa fuera del turcomano.
- Riesgo de alucinacion no aplica (clasificador binario), pero si de clasificacion erratica en audio con ruido, musica de fondo o solapamiento de hablantes.
- El modelo solo devuelve un logit; el umbral de decision debe calibrarse con datos propios del dominio.
- Uso comercial permitido por BSD-2-Clause, pero requiere conservar el aviso de copyright y la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/derkar00/smart-turn-v3.2-turkmen
- Modelo base: https://huggingface.co/pipecat-ai/smart-turn-v3
- Informe de validacion: https://huggingface.co/derkar00/smart-turn-v3.2-turkmen/blob/main/reports/final_validation_report.md
- Informe JSON: https://huggingface.co/derkar00/smart-turn-v3.2-turkmen/blob/main/reports/final_validation_report.json
- Comparativa de cuantizacion: https://huggingface.co/derkar00/smart-turn-v3.2-turkmen/blob/main/reports/quantization_comparison.json
- Curvas de entrenamiento: https://huggingface.co/derkar00/smart-turn-v3.2-turkmen/blob/main/training_curves.png
- Codigo de inferencia: https://huggingface.co/derkar00/smart-turn-v3.2-turkmen/blob/main/smart_turn_turkmen.py
- Pesos INT8: https://huggingface.co/derkar00/smart-turn-v3.2-turkmen/blob/main/smart-turn-v3.2-tk-cpu-int8.onnx
- Pesos FP32: https://huggingface.co/derkar00/smart-turn-v3.2-turkmen/blob/main/smart-turn-v3.2-tk-fp32.onnx
