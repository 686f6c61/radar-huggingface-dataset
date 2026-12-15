# ebinamson91/voiceguard-onnx

## Resumen

VoiceGuard ONNX es un paquete de artefactos ONNX cuantizados en INT8 para deteccion de fraude de voz, publicado por el usuario ebinamson91 bajo licencia Apache 2.0. No es un modelo unico, sino dos clasificadores de audio independientes: `pa_replay_int8.onnx`, orientado a deteccion de acceso fisico (distinguir voz directa de voz reproducida por altavoz, tarea conocida como physical access o replay detection), y `forensics_03b_int8.onnx`, orientado a autenticidad de voz (distinguir voz real de voz sintetica o deepfake).

El modelo de replay se construye sobre `microsoft/wavlm-base-plus` con un cabezal AASISTPool v4 (`gat_dims=(96,48) + MLP`), mientras que el de forenses parte de `eliya/forensics_0.3B_base_deepfake_classifier` (WavLM-Large + AASIST). Ambos se distribuyen en formato ONNX INT8 para inferencia en CPU, con ventanas de 5,0 s a 16 kHz mono float32 y calibracion Platt documentada.

Su relevancia actual radica en que cubre dos amenazas distintas que suelen confundirse: la reproduccion fisica de audio (replay con altavoz y microfono) y la sustitucion por voz generada con TTS. El paquete incluye umbrales calibrados, metadatos de procedencia y un resumen de benchmarks sobre conjuntos estrictamente no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM-Base+ con cabezal AASISTPool v4 (replay); WavLM-Large + AASIST cuantizado (forenses) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de inferencia de 5,0 s (80.000 muestras a 16 kHz) |
| Tipos de cuantizacion | INT8 (ONNX Runtime) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8) |
| Entrada | audio PCM mono float32 a 16 kHz, 80.000 muestras, DC-removed y peak-scaled a 0,95 |
| Salida | logit (`replay_logit`) con calibracion Platt (`a=0.94024567`, `b=1.00818410`) |
| Umbrales | `recommended_threshold` 0,4139; `low_fp_threshold` 0,7807 |
| Tamano de artefactos | `pa_replay_int8.onnx` 116,93 MB; `forensics_03b_int8.onnx` 341,1 MB; repo 0,7 GB |
| Pipeline | audio-classification |

## Arquitectura y entrenamiento

El clasificador de replay (`pa_replay_int8.onnx`) emplea un backbone WavLM-Base+ seguido de un pool AASISTPool v4 con dimensiones de atencion grafo `gat_dims=(96,48)` y un MLP final. El preprocesado elimina tramas silenciosas de 100 ms (RMS tras quitar DC inferior a 0,005) con 100 ms de lead y 200 ms de hangover, aplica eliminacion de DC y normaliza por pico a 0,95 antes de construir ventanas de 5,0 s. La salida se calibra con una sigmoide Platt cuyos parametros se publican en `pa_replay_meta.json`.

El entrenamiento se realizo con 5.000 clips balanceados (2.500 directos y 2.500 replay) y validacion sobre 2.195 clips de salas y hablantes no vistos, con muestreo estricto 50/50 por corpus. Los conjuntos empleados son `UncovAI/ASVSpoof21_PA` (salas disjuntas entre train y validacion), `mariozenmedina/playbackspoof` (8 shards `train-*` y 4 `validation-*`), `EchoFake/EchoFake` (incluyendo voces TTS de 2025 etiquetadas como DIRECT para no confundir voces sinteticas con replays) y `mueller91/ReplayDF`. Se aplicaron aumentos simetricos en ambas clases: ecualizacion de microfono cableado/TWS a 8 kHz (45%), RawBoost spectral tilt, ruido ambiental de ventilador y SpecAugment.

El clasificador de forenses (`forensics_03b_int8.onnx`) es una version cuantizada de `eliya/forensics_0.3B_base_deepfake_classifier`, basado en WavLM-Large con cabezal AASIST, orientado a separar REAL de SPOOF. No se detalla en la informacion disponible el esquema de entrenamiento especifico de este segundo artefacto.

## Capacidades

- Clasificacion binaria de audio para deteccion de replay fisico (DIRECT frente a REPLAY) con umbral calibrado y modo estricto de baja tasa de falsos positivos.
- Clasificacion binaria de autenticidad de voz (REAL frente a SPOOF) para deteccion de deepfakes y voz sintetica.
- Inferencia en CPU mediante ONNX Runtime con `CPUExecutionProvider`, sin necesidad de GPU.
- Empaquetado de audio con eliminacion de silencios y normalizacion de pico integrada en el contrato de preprocesado.
- Calibracion Platt publicada en metadatos, lo que permite convertir el logit en probabilidad de forma reproducible.
- Soporte declarado de ingles y multilingue, aunque los benchmarks publicados no desglosan rendimiento por idioma.
- No dispone de tool calling, capacidades de agente, generacion de texto ni multimodalidad; es exclusivamente un clasificador de audio.

## Casos de uso

- Control de acceso fisico con verificacion de replay: en un sistema de acceso por voz, el modelo permite rechazar intentos en los que un atacante reproduce una grabacion del usuario legitimo a traves de un altavoz. El umbral `low_fp_threshold` de 0,7807 permite operar en modo estricto para minimizar falsos positivos en entornos de alta seguridad.
- Deteccion de fraude en banca telefonica: analizando ventanas de 5,0 s del audio entrante, el clasificador de forenses puede marcar llamadas con voz sintetica generada por TTS, complementando la autenticacion por voz del cliente.
- Analisis forense de grabaciones: peritaje de audio para determinar si una muestra fue capturada directamente o reproducida desde un altavoz, usando la salida calibrada como evidencia cuantitativa.
- Moderacion de contenido en plataformas: filtrado de audios subidos por usuarios para detectar locuciones generadas artificialmente antes de su publicacion o distribucion.
- Verificacion en centros de atencion al cliente: combinacion de ambos artefactos para distinguir, en una misma llamada, si la voz es real o sintetica y si procede de un dispositivo fisico o de una reproduccion.
- Integracion en pipelines de autenticacion de voz en produccion: el formato ONNX INT8 y la inferencia en CPU (aproximadamente 316,5 ms por ventana de 5,0 s en un Intel i3 de 4 nucleos) permiten desplegar el modelo en servidores sin GPU o en dispositivos de borde.
- Evaluacion de calidad de datos de voz: uso del clasificador de replay para depurar corpus de entrenamiento y eliminar muestras que hayan sido capturadas por altavoz en lugar de microfono directo.

## Benchmarks y rendimiento

Resultados publicados sobre 3.000 clips estrictamente no vistos, con `pa_replay_int8.onnx` a umbral 0,4139:

| Benchmark (estrictamente no visto) | Clips | AUROC | EER | Precision | FPR directo | Recall replay |
|---|---:|---:|---:|---:|---:|---:|
| EchoFake (dev) | 1.200 | 0,9979 | 1,83% | 97,50% | 3,17% | 98,17% |
| PlaybackSpoof (test) | 1.000 | 0,8951 | 17,00% | 86,70% | 22,20% | 95,60% |
| ReplayDF (Interspeech 2025), solo recall | 800 | no disponible | no disponible | 60,00% | no disponible | 60,00% |
| ReplayDF replays + control directo no visto | 1.900 | 0,8485 | 20,11% | 76,32% | 11,82% | 60,00% |
| Combinado todos los no vistos | 3.000 | 0,9108 | 14,12% | 83,90% | 11,82% | 81,42% |

Desglose por subgrupo a umbral 0,4139:

| Dataset | Subgrupo | Esperado | Clips | Precision | Prob. media PA |
|---|---|---|---:|---:|---:|
| EchoFake_dev | bonafide (humano directo) | DIRECT | 300 | 97,33% | 0,1105 |
| EchoFake_dev | fake (TTS 2025 directo) | DIRECT | 300 | 96,33% | 0,1224 |
| EchoFake_dev | replay_bonafide (humano reproducido) | REPLAY | 300 | 98,00% | 0,9522 |
| EchoFake_dev | replay_fake (TTS reproducido) | REPLAY | 300 | 98,33% | 0,9488 |
| PlaybackSpoof_test | CH (humano limpio) | DIRECT | 250 | 92,40% | 0,1577 |
| PlaybackSpoof_test | CS (spoof comprimido/codec) | DIRECT | 250 | 63,20% | 0,4154 |
| PlaybackSpoof_test | PH (humano reproducido) | REPLAY | 250 | 91,60% | 0,8425 |
| PlaybackSpoof_test | PS (spoof reproducido) | REPLAY | 250 | 99,60% | 0,9433 |
| ReplayDF_zeroshot | replay_bonafide (20 pares estudio/Hi-Fi) | REPLAY | 400 | 55,75% | 0,5305 |
| ReplayDF_zeroshot | replay_tts (20 pares estudio/Hi-Fi) | REPLAY | 400 | 64,25% | 0,5879 |

No se han publicado resultados de benchmarks para `forensics_03b_int8.onnx` en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; los artefactos estan pensados para ejecucion en CPU con ONNX Runtime.
- GPU recomendadas: no aplica para el despliegue de referencia; podria ejecutarse en GPU con los providers de ONNX Runtime, pero no se documenta.
- Cabe en GPU de consumo: no es necesario; el artefacto de replay ocupa 116,93 MB y el de forenses 341,1 MB, por lo que ambos caben en memoria RAM de cualquier equipo.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador de audio.
- Latencia y throughput: aproximadamente 316,5 ms por ventana de 5,0 s en un Intel i3 de 4 nucleos; aproximadamente 423,9 ms con `batch=16` en una CPU de 2 vCPU en Colab.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoiceGuard ONNX (`pa_replay_int8.onnx`) | Deteccion de replay (WavLM-Base+ + AASISTPool v4) | no disponible | 5,0 s a 16 kHz | Apache 2.0 | ONNX INT8 en Hugging Face |
| VoiceGuard ONNX (`forensics_03b_int8.onnx`) | Deteccion de deepfake (WavLM-Large + AASIST) | no disponible | no disponible | Apache 2.0 | ONNX INT8 en Hugging Face |
| `eliya/forensics_0.3B_base_deepfake_classifier` | Deteccion de deepfake | aproximadamente 0,3B (segun nombre) | no disponible | no disponible | Hugging Face |
| `microsoft/wavlm-base-plus` | Backbone de representacion de voz | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos base y de referencia citados en la propia ficha; no se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion severa con telefonia y codecs: en el subgrupo CS de PlaybackSpoof (spoof comprimido) la precision cae al 63,20% y el FPR sube al 22,20%, por lo que el modelo no es fiable en audio muy comprimido.
- Rendimiento limitado en hardware de estudio o alta fidelidad: en ReplayDF zero-shot el recall de replay baja al 60,00%, con precision del 55,75% en replay_bonafide y del 64,25% en replay_tts.
- Riesgo de falsos positivos en audio directo: el FPR combinado es del 11,82%, relevante en aplicaciones donde un falso positivo tenga coste alto.
- El umbral recomendado (0,4139) prioriza deteccion equilibrada; para reducir falsos positivos debe usarse el umbral estricto (0,7807), a costa de menor recall.
- El contrato de preprocesado es estricto: 16 kHz mono float32, ventana de 5,0 s, eliminacion de DC y normalizacion de pico a 0,95; desviarse de este contrato invalida la calibracion.
- El clasificador de forenses no incluye benchmarks publicados en la informacion disponible, por lo que su rendimiento no puede verificarse.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los modelos base (`microsoft/wavlm-base-plus` y `eliya/forensics_0.3B_base_deepfake_classifier`) y de los datasets empleados.
- El soporte multilingue esta declarado pero no se aportan metricas por idioma; los benchmarks publicados son en ingles.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un nivel de validacion por la comunidad muy bajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ebinamson91/voiceguard-onnx
- Modelo base de forenses: https://huggingface.co/eliya/forensics_0.3B_base_deepfake_classifier
- Modelo base de representacion de voz: https://huggingface.co/microsoft/wavlm-base-plus
- Dataset ASVSpoof21 PA: https://huggingface.co/datasets/UncovAI/ASVSpoof21_PA
- Dataset PlaybackSpoof: https://huggingface.co/datasets/mariozenmedina/playbackspoof
- Dataset EchoFake: https://huggingface.co/datasets/EchoFake/EchoFake
- Dataset ReplayDF: https://huggingface.co/datasets/mueller91/ReplayDF
