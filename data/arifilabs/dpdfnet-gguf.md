# ArifiLabs/DPDFNet-GGUF

## Resumen

DPDFNet-GGUF es un conjunto de cinco checkpoints cuantizados en formato GGUF de DPDFNet, un denoiser de voz causal y ultraligero desarrollado originalmente por Ceva-IP. El modelo base emplea un esquema de filtrado profundo sobre bandas ERB (equivalent rectangular bandwidth) para eliminar ruido estacionario de grabaciones de voz, y ArifiLabs lo ha reempaquetado para su uso sin Python mediante un motor C++20 con aceleración AVX-512 VNNI, AVX2 y NEON integrado en `llama-voice.cpp`.

El interés de esta ficha radica en su huella mínima: los checkpoints Q8_0 ocupan entre 2,4 MiB y 4,2 MiB, requieren 0 MiB de VRAM y procesan audio a velocidades de hasta 83x tiempo real en CPU. Con 2.150.319 parámetros totales, está pensado para limpieza de micrófono siempre activa, preprocesado para ASR y estudios de grabación de 48 kHz.

La versión de ArifiLabs añade un post-filtro propietario denominado Natural Mode v3, que combina regularización de ganancia por encima de 4,2 kHz, EQ de inclinación adaptativa y SNR invariante de fase para evitar la atenuación excesiva de consonantes lejanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERB + deep filtering (denoiser causal de voz) |
| Parametros totales | 2.150.319 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por tramas de 10 ms) |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | en (etiqueta del Hub; el modelo es independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (5 ficheros) |

## Arquitectura y entrenamiento

DPDFNet es un denoiser de voz causal basado en una representación en bandas ERB seguida de una etapa de filtrado profundo (deep filtering) que estima máscaras de atenuación por banda. El modelo original de Ceva-IP se distribuye como pesos ONNX y requiere Python y ONNX Runtime para su ejecución. ArifiLabs ha compilado los cinco checkpoints Q8_0 (16 kHz y 48 kHz) en un único motor C++20 que soporta AVX-512 VNNI, AVX2 y NEON.

Sobre el modelo base, ArifiLabs añade una atenuación STFT adaptativa causal por trama de 10 ms con niveles de 0, 3,5 y 6,0 dB para ASR, además de Natural Mode v3, un post-filtro físico que aplica SNR invariante de fase, regularización de ganancia por encima de 4,2 kHz, EQ de inclinación adaptativa y un suelo de ruido de sala de -58 dB. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o si hubo etapas de RLHF/DPO.

## Capacidades

- Eliminación de ruido estacionario (ventiladores, campanas de cocina, HVAC, tráfico, ruido de ducha).
- Procesamiento de audio a 16 kHz y 48 kHz según el checkpoint.
- Atenuación STFT adaptativa causal con tramas de 10 ms.
- Modo Natural Mode v3 para preservar calidad subjetiva y evitar sobre-supresión de consonantes.
- Filtro adaptativo opcional (`--audio-filter-adaptive`) que mantiene salas limpias en 0 dB.
- Ejecución sin Python y sin VRAM (0 MiB) en CPU.
- Integración con `llama-voice.cpp` y la colección de voice GGUFs de ArifiLabs.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües específicas (el modelo opera sobre señal de audio, no sobre texto).

## Casos de uso

- Limpieza de micrófono en tiempo real: el checkpoint `dpdfnet8-q8_0.gguf` procesa audio a 83x tiempo real en CPU sin consumir VRAM, lo que permite integrarlo en aplicaciones de voz siempre activas en equipos de bajo consumo.
- Preprocesado para ASR: aplicar `--audio-filter-adaptive` antes de un sistema de reconocimiento de voz reduce el ruido de fondo sin sobre-suprimir consonantes lejanas, mejorando la tasa de acierto en entornos ruidosos.
- Grabación de estudio a 48 kHz: `dpdfnet8-48khz-hr-q8_0.gguf` con Natural Mode v3 está orientado a limpiar tomas de voz con ruido de ventilador o HVAC manteniendo una respuesta plana de ±0,3 dB.
- Atención al cliente y call centers: el modelo puede limpiar audio de agentes y clientes antes de pasarlo a un sistema de transcripción o a un modelo de lenguaje, reduciendo errores de ASR en entornos con ruido ambiental.
- Dispositivos edge y embebidos: los checkpoints de 2,4-3,9 MiB caben en microcontroladores o CPUs ARM con NEON, permitiendo limpieza de voz en dispositivos IoT sin GPU.
- Pipelines de podcasting y grabación doméstica: eliminar ruido de fondo en grabaciones caseras antes de la mezcla final, usando el checkpoint de 48 kHz HR con Natural Mode v3.
- Preprocesado previo a modelos de voz conversacionales: integrar el denoiser en el pipeline de `llama-voice.cpp` para alimentar modelos TTS/ASR con audio limpio.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| DNSMOS OVRL (entrada ruidosa, +5 dB fan) | 1,19 | Audio de entrada |
| DNSMOS OVRL (DPDFNet-8 48k estándar) | 3,13 | Salida estándar |
| DNSMOS OVRL (Natural Mode v3, 5 dB) | 3,17 | Salida con post-filtro |
| DNSMOS SIG (Natural Mode v3, 5 dB) | 3,35 | Salida con post-filtro |
| DNSMOS BAK (Natural Mode v3, 5 dB) | 4,21 | Salida con post-filtro |
| DNSMOS OVRL (Natural Mode v3, 10 dB) | 3,41 | Salida con post-filtro |
| Bark-LSD (Natural Mode v3) | 11,78 vs 12,00 | Comparativa frente a estándar |
| Throughput (dpdfnet8 16 kHz, CPU) | 83x tiempo real | 0 MiB VRAM |
| Throughput (dpdfnet8 48 kHz HR, CPU) | 19x tiempo real | 0 MiB VRAM |

No se han publicado resultados de benchmarks comparativos frente a otros denoisers (por ejemplo, RNNoise o DeepFilterNet) en la información disponible.

## Requisitos de hardware

- VRAM: 0 MiB (ejecución íntegra en CPU).
- GPU: no requiere GPU; puede ejecutarse en cualquier CPU con AVX-512 VNNI, AVX2 o NEON.
- Consumer GPU: no aplica; el modelo no está pensado para GPU.
- Despliegue: `llama-voice.cpp` (runtime C++20 nativo). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que el modelo no es un LLM.
- Latencia y throughput: 83x tiempo real (checkpoint 16 kHz, `dpdfnet8-q8_0.gguf`) y 19x tiempo real (checkpoint 48 kHz HR, `dpdfnet8-48khz-hr-q8_0.gguf`) en CPU.
- Tamaño en disco: entre 2,4 MiB y 4,2 MiB por checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / trama | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DPDFNet-GGUF (este) | 2.150.319 | Trama 10 ms | Apache-2.0 | GGUF | 0 MiB VRAM, C++20, AVX-512/AVX2/NEON |
| Ceva-IP/DPDFNet (base) | 2.150.319 | Trama 10 ms | Apache-2.0 | ONNX | Requiere Python y ONNX Runtime |
| RNNoise | no disponible | no disponible | no disponible | no disponible | Denoiser clásico basado en red recurrente; no se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks comparativos frente a RNNoise, DeepFilterNet u otros denoisers en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para ruido estacionario (ventiladores, HVAC, tráfico, ducha). No elimina voces humanas concurrentes ni audio de televisión; para esos casos el autor recomienda combinarlo con `VoxLock-GGUF`.
- La etiqueta de idioma del Hub es `en`, aunque al operar sobre señal de audio el modelo no depende del idioma; aun así, no se han publicado evaluaciones en otros idiomas.
- Riesgo de sobre-supresión de consonantes lejanas si no se activa `--audio-filter-adaptive`; el modo estándar puede atenuar bandas altas (-1,1 dB de rolloff en el ejemplo de la model card).
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de Ceva-IP y el runtime `llama-voice.cpp` es de ArifiLabs; conviene revisar las condiciones de ambos proyectos antes de producción.
- Natural Mode v3 es un post-filtro propietario de ArifiLabs; su comportamiento no está documentado con detalle más allá de los parámetros citados en la model card.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni razonamiento. Cualquier expectativa en ese sentido es incorrecta.
- El repositorio tiene 0,0 GB de tamaño reportado en el Hub, aunque los ficheros individuales suman aproximadamente 16 MiB; posible inconsistencia en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/DPDFNet-GGUF
- Modelo base: https://huggingface.co/Ceva-IP/DPDFNet
- Runtime C++20: https://github.com/ArifiLabs/llama-voice.cpp
- Colección de voice GGUFs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
