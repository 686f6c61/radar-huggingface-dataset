# mawy-labs/smart-turn-v3.2-turkmen

## Resumen

Smart Turn v3.2 Turkmen (`mawy-labs/smart-turn-v3.2-turkmen`) es un ajuste fino sobre `pipecat-ai/smart-turn-v3` especializado en deteccion semantica de fin de turno (endpointing) para audio en turcomano. El modelo distingue, directamente desde la forma de onda y sin transcripcion, si un interlocutor ha terminado su turno o si la pausa es solo una vacilacion a mitad de frase, un problema critico en sistemas de voz conversacionales con deteccion de actividad vocal (VAD) clasica.

Lo desarrolla `mawy-labs` y parte de un codificador Whisper-tiny de 8 millones de parametros con pooling por atencion y cabeza clasificadora. Se distribuye en dos formatos ONNX cuantizados: una version estatica QDQ INT8 de 8,28 MB calibrada con `Percentile_64` sobre audio de entrenamiento en turcomano y una version FP32 de 30,91 MB, ambas pensadas para inferencia en CPU sin dependencias de `torch` ni `transformers`.

Su relevancia radica en que el modelo original rinde mal en turcomano: el ajuste fino eleva la exactitud de 59,38 % a 71,18 % y reduce la tasa de corte falso (`FP/(FP+TN)`) de 64,58 % a 31,25 % sobre un conjunto de test reservado de 288 muestras con 73 grupos de hablantes no vistos, a un umbral de 0,50.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Whisper-tiny (8M) + attention pooling + cabeza clasificadora |
| Parametros totales | Aproximadamente 8 millones (heredados de smart-turn-v3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8 s de audio (128.000 muestras a 16 kHz; 80 x 800 caracteristicas mel) |
| Tipos de cuantizacion | INT8 estatica QDQ (calibracion `Percentile_64`) y FP32 |
| Idiomas soportados | Turcomano (tk), ingles (en), turco (tr), ruso (ru) |
| Licencia | BSD-2-Clause |
| Formato de pesos | ONNX (INT8: 8,28 MB; FP32: 30,91 MB) |

## Arquitectura y entrenamiento

El modelo es un clasificador binario de fin de turno construido sobre el codificador de Whisper-tiny (unos 8 millones de parametros), con pooling por atencion y una cabeza de clasificacion. La entrada es un buffer de 8 segundos de audio mono a 16 kHz, normalizado a media cero y varianza unitaria, proyectado sobre el espectrograma log-mel Slaney de 80 bandas de Whisper (`[batch, 80, 800]`). No requiere transcripcion: opera como un VAD semantico que evalua si la prosodia y el contenido acustico sugieren una frase completa.

El ajuste fino se realizo sobre el modelo base `pipecat-ai/smart-turn-v3` con datos de audio en turcomano de varias fuentes (conversaciones de YouTube, peliculas y TikTok conversacionales, reels de Instagram, Common Voice 27 y TTS en turcomano). El autor no publica el dataset de entrenamiento ni sus detalles, incluido el numero exacto de tokens o muestra, por restricciones de redistribucion de las fuentes de audio. La cuantizacion INT8 emplea QDQ estatica con calibracion por percentil (`Percentile_64`) sobre audio de entrenamiento en turcomano.

## Capacidades

- Deteccion de fin de turno (endpointing) directamente sobre la forma de onda, sin transcripcion.
- VAD semantico: discrimina pausas a mitad de pensamiento de turnos completados.
- Inferencia en streaming sobre fragmentos PCM `s16le` de 16 kHz mono (`predict_pcm16`) o arrays float32 (`predict_array`), tras la deteccion de silencio por VAD clasico.
- Clasificacion binaria con puntuacion de probabilidad calibrada y umbral configurable (por defecto 0,50).
- Soporte multi-idioma declarado para tk, en, tr y ru, aunque el ajuste se centra en turcomano.
- Envoltorio Python autonomo sin `torch` ni `transformers` (`smart_turn_turkmen.py`) con extraccion mel en NumPy puro.
- Integracion declarada con Pipecat en pipelines de voz.

## Casos de uso

- Agentes de voz en turcomano: usar el modelo como etapa de endpointing entre el VAD y el ASR para decidir cuando el usuario ha terminado de hablar y activar la respuesta, reduciendo cortes prematuros en pausas naturales.
- Atencion al cliente telefonica automatizada: en conversaciones multi-turno con ruido de fondo variable, el modelo evita que el bot interrumpa al usuario durante vacilaciones, dado que la tasa de corte falso cae al 31,25 % en INT8.
- Transcripcion y subtitulado en tiempo real: segmentar audio de YouTube o grabaciones de peliculas en turcomano en turnos de hablante coherentes antes de pasar a un ASR por lotes.
- Pipelines de Pipecat para asistentes conversacionales: integracion como detector de end-of-turn en el framework Pipecat, sustituyendo el modelo base generico por uno afinado al turcomano.
- Analisis de contenido en redes sociales: procesar reels de Instagram y clips de TikTok en turcomano para segmentar intervenciones y medir tiempos de respuesta, donde el ajuste mejora la precision del 50,00 % al 77,78 % en `reels`.
- Sistemas embebidos y de bajo coste: el ONNX INT8 de 8,28 MB se ejecuta en CPU sin GPU, con latencia de 71,6–102,3 ms p50 en un Intel Core i7-11370H a un hilo, adecuado para dispositivos de borde con presupuesto de computo limitado.
- Filtrado y anotacion de corpus de habla turcomana: etiquetar automaticamente muestras de Common Voice 27 o grabaciones propias como turnos completos o incompletos para construir datasets de ASR.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado en turcomano (N = 288, 73 grupos de hablantes no vistos, balance 50/50), umbral 0,50:

| Modelo | Tamano (MB) | Exactitud (%) | F1 | Precision | Recuerdo | Corte falso `FP/(FP+TN)` | FPR Pipecat | FNR | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Original `smart-turn-v3.2-cpu.onnx` (INT8) | 8,28 | 59,38 | 0,672 | 0,563 | 0,833 | 64,58 % | 32,29 % | 16,67 % | 0,6637 |
| Original `smart-turn-v3.2-gpu.onnx` (FP32) | 30,91 | 58,68 | 0,594 | 0,584 | 0,604 | 43,06 % | 21,53 % | 39,58 % | 0,6470 |
| Ajustado `smart-turn-v3.2-tk-fp32.onnx` | 30,91 | 69,79 | 0,707 | 0,686 | 0,729 | 33,33 % | 16,67 % | 27,08 % | 0,7805 |
| Ajustado `smart-turn-v3.2-tk-cpu-int8.onnx` | 8,28 | 71,18 | 0,719 | 0,702 | 0,736 | 31,25 % | 15,62 % | 26,39 % | 0,7832 |

Desglose por fuente con `smart-turn-v3.2-tk-cpu-int8.onnx` a umbral 0,50:

| Fuente | N | Exactitud original INT8 | Exactitud ajustada INT8 | Corte falso original | Corte falso ajustado | AUC original | AUC ajustado |
|---|---:|---:|---:|---:|---:|---:|---:|
| `taze_youtube` | 122 | 60,66 % | 76,23 % | 57,38 % | 19,67 % | 0,692 | 0,836 |
| `factory_conv` | 70 | 60,00 % | 65,71 % | 62,86 % | 42,86 % | 0,616 | 0,748 |
| `reels` | 18 | 50,00 % | 77,78 % | 88,89 % | 22,22 % | 0,617 | 0,802 |
| `common_voice` | 72 | 58,33 % | 68,06 % | 72,22 % | 38,89 % | 0,690 | 0,765 |
| `turkmen_tts` | 6 | 66,67 % | 50,00 % | 66,67 % | 66,67 % | 0,889 | 0,556 |

Compromiso de umbral en `smart-turn-v3.2-tk-cpu-int8.onnx`:

| Umbral | Exactitud (%) | F1 | Cortes falsos `FP/(FP+TN)` | FNR | Precision |
|---:|---:|---:|---:|---:|---:|
| 0,50 | 71,18 | 0,719 | 31,25 % | 26,39 % | 0,702 |
| 0,75 | 69,79 | 0,677 | 23,61 % | 36,81 % | 0,728 |
| 0,85 | 69,79 | 0,659 | 18,75 % | 41,67 % | 0,757 |
| 0,90 | 69,79 | 0,639 | 13,89 % | 46,53 % | 0,794 |

Mejoras frente al original INT8 a umbral 0,50: exactitud +11,80 puntos porcentuales, corte falso -33,33 puntos porcentuales, ROC-AUC +0,1195, F1 +0,047.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para CPU (`CPUExecutionProvider` de ONNX Runtime).
- Tamanos en disco: 8,28 MB (INT8) y 30,91 MB (FP32).
- GPU recomendadas: no disponibles, no estan orientadas a GPU. El modelo original de referencia tiene variante `gpu.onnx` FP32 pero el ajuste se entrega para CPU.
- CPU y latencia medida: Intel Core i7-11370H, un hilo, p50 ORT de 71,6–102,3 ms y p50 extremo a extremo de 82,7–123,7 ms (incluyendo ~11–18 ms de extraccion mel en NumPy puro).
- Despliegue: ONNX Runtime con `onnxruntime`; envoltorio Python provisto; integracion en Pipecat. No se mencionan soportes para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| `mawy-labs/smart-turn-v3.2-turkmen` | ~8M | 8 s de audio | BSD-2-Clause | Hugging Face, ONNX (INT8 y FP32) | Afinado al turcomano, 71,18 % exactitud en test reservado |
| `pipecat-ai/smart-turn-v3` (original) | ~8M | 8 s de audio | No disponible en la informacion | Hugging Face, ONNX | Modelo base, 59,38 % exactitud en turcomano |
| Modelos VAD clasicos (WebRTC VAD, Silero VAD) | No disponible | Por fragmento | No disponible en la informacion | Multiples | VAD por energia/silencio, no semanticos; no distinguen fin de turno de pausa |

No se dispone de datos de comparacion con otros modelos de endpointing afinados al turcomano.

## Limitaciones y advertencias

- Rendimiento bajo en TTS turcomano: exactitud del 50,00 % y AUC de 0,556, por debajo del modelo original en esa fuente. El ajuste no mejora el habla sintetica.
- La tasa de corte falso sigue siendo del 31,25 % en INT8 a umbral 0,50; para aplicaciones sensibles a interrupciones puede requerirse subir el umbral (a 0,90 baja al 13,89 % pero el FNR sube al 46,53 %).
- El conjunto de test reservado es pequeno (N = 288) y algunas fuentes tienen muy pocas muestras (`turkmen_tts` con 6, `reels` con 18), por lo que las metricas por fuente tienen alta varianza.
- El dataset de entrenamiento y evaluacion no se publica por incluir fuentes de audio gated o no redistribuibles, lo que dificulta la reproducibilidad exacta.
- La ventana fija es de 8 segundos; turnos mas largos requieren gestionar el buffer por parte del sistema.
- Sesgos por dominio y hablante no documentados; el modelo puede degradarse en variedades dialectales o ruido no representado en las fuentes.
- Licencia BSD-2-Clause permite uso comercial con atribucion y clausula de no endorsamiento; no se incluida informacion de las licencias de las fuentes de audio subyacentes.
- El idioma prioritario es el turcomano; el soporte declarado para en, tr y ru no esta respaldado por el benchmark publicado y debe verificarse antes de usarlo en produccion.
- Al ser un clasificador binario sobre audio, su probabilidad no equivale a certeza: requiere umbral y politicas de fallback en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mawy-labs/smart-turn-v3.2-turkmen
- Modelo base: https://huggingface.co/pipecat-ai/smart-turn-v3
- Informe de validacion: https://huggingface.co/mawy-labs/smart-turn-v3.2-turkmen/blob/main/reports/final_validation_report.md
- JSON de validacion: https://huggingface.co/mawy-labs/smart-turn-v3.2-turkmen/blob/main/reports/final_validation_report.json
- Comparativa de cuantizacion: https://huggingface.co/mawy-labs/smart-turn-v3.2-turkmen/blob/main/reports/quantization_comparison.json
- Wrapper Python: https://huggingface.co/mawy-labs/smart-turn-v3.2-turkmen/blob/main/smart_turn_turkmen.py
