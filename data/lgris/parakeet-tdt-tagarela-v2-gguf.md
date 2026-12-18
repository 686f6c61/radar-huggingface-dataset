# lgris/parakeet-tdt-tagarela-v2-gguf

## Resumen

`lgris/parakeet-tdt-tagarela-v2-gguf` es una conversión a formato GGUF (cuantización q8_0) del modelo de reconocimiento automático de voz `alexandreacff/parakeet-tdt-tagarela-v2`, un fine-tune en portugués de Brasil del `nvidia/parakeet-tdt-0.6b-v3`. No se ha reentrenado: los pesos se han convertido con `parakeet.cpp` (basado en ggml) para permitir la inferencia en CPU sin GPU.

El modelo resuelve transcripción de voz a texto en portugués brasileño, con salida que incluye puntuación y mayúsculas. Su relevancia radica en que ofrece una alternativa de despliegue en CPU (x86 y ARM) con una huella de memoria de aproximadamente 1 GB, manteniendo una precisión equivalente a la del modelo original en GPU (diferencias de WER de hasta 0,3 puntos en los conjuntos de prueba evaluados).

La conversión está pensada para entornos con recursos limitados: máquinas ARM, servidores sin GPU o sistemas con poca RAM. El archivo GGUF se sirve mediante `parakeet-server` con una ruta compatible con la API de transcripciones de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), arquitectura original de NVIDIA Parakeet |
| Parametros totales | 617.908.374 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (pesos lineales grandes en q8_0; convoluciones, LSTM y resto en f32) |
| Idiomas soportados | portugués de Brasil (pt-BR) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (`parakeet-tdt-tagarela-v2-q8_0.gguf`, 903.836.128 bytes) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/parakeet-tdt-0.6b-v3`, un modelo de reconocimiento automático de voz basado en la arquitectura TDT (Token-and-Duration Transducer) de NVIDIA. Sobre él, `alexandreacff` realizó un fine-tune para portugués de Brasil, dando lugar a `parakeet-tdt-tagarela-v2`. Esta versión GGUF es una conversión directa de los pesos del `.nemo` original mediante `scripts/convert_parakeet_to_gguf.py --model parakeet-tdt-tagarelav2.nemo --dtype q8_0`, sin reentrenamiento.

La cuantización aplica q8_0 a los pesos lineales grandes y mantiene en f32 las convoluciones, las capas LSTM y el resto de componentes. La conversión preserva la precisión del original: la diferencia de WER (en minúsculas, sin acentos ni puntuación) frente al `.nemo` en GPU es de hasta 0,3 puntos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (ASR) en portugués de Brasil.
- Transcripción con puntuación y mayúsculas en la salida.
- Inferencia en CPU mediante `parakeet.cpp` (ggml), sin necesidad de GPU.
- Servicio HTTP compatible con la API de transcripciones de OpenAI (`/v1/audio/transcriptions`) a través de `parakeet-server`.
- Ejecución en arquitecturas x86 y ARM.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de mensajes de voz de WhatsApp: el modelo está evaluado específicamente en un conjunto de prueba de WhatsApp (WER de 11,7), por lo que es adecuado para convertir audios de mensajería en texto con puntuación y mayúsculas.
- Transcripción de llamadas telefónicas: el conjunto de prueba de llamadas (WER de 22,1) indica que el modelo está orientado a audio telefónico, útil en centros de atención al cliente o sistemas de registro de llamadas.
- Procesamiento de corpus de habla brasileña: el modelo se ha evaluado en CORAA (WER de 15,2), un corpus de habla de Brasil, lo que lo hace apto para investigación y análisis de audio en portugués.
- Despliegue en servidores sin GPU: con ~1 GB de memoria y ejecución en CPU a ~7x el tiempo real en un Xeon Gold 6230R con 4 hilos, es adecuado para entornos con recursos limitados.
- Integración en dispositivos ARM: la conversión GGUF está pensada explícitamente para máquinas ARM, lo que permite transcripción local en dispositivos de borde o Raspberry Pi.
- Servicio de transcripción compatible con OpenAI: mediante `parakeet-server` se puede exponer un endpoint `/v1/audio/transcriptions` que sustituya a la API de OpenAI en pipelines existentes.
- Procesamiento por lotes de audio en CPU: para volúmenes moderados donde no se dispone de GPU, el modelo ofrece una alternativa con menor consumo de memoria que la versión ONNX fp32.

## Benchmarks y rendimiento

Resultados de WER (minúsculas, sin acentos ni puntuación) en conjuntos de prueba pt-BR, comparando la versión GGUF q8_0 en CPU con el `.nemo` original en GPU:

| Conjunto de prueba | GGUF q8_0 (CPU) | `.nemo` original (GPU) |
|---|---|---|
| WhatsApp | 11,7 | 11,6 |
| Llamadas | 22,1 | 22,2 |
| CORAA | 15,2 | 15,4 |

Rendimiento en CPU x86 (Xeon Gold 6230R, 4 hilos): ~7x el tiempo real. En la misma CPU, la versión ONNX fp32 del mismo modelo fue ~40% más rápida; el GGUF ocupa menos memoria (~1 GB) y es la opción para ARM o máquinas con poca RAM.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU.
- Memoria RAM: aproximadamente 1 GB para el archivo GGUF q8_0.
- GPU recomendadas: no aplica (modelo orientado a CPU).
- Cabe en consumer GPU: no aplica; el modelo está diseñado para CPU.
- Opciones de despliegue: `parakeet-server --model parakeet-tdt-tagarela-v2-q8_0.gguf --threads 4` (parakeet.cpp, ggml), con ruta `/v1/audio/transcriptions` compatible con la API de OpenAI.
- Latencia y throughput: ~7x el tiempo real en Xeon Gold 6230R con 4 hilos.
- Arquitecturas soportadas: x86 y ARM.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| lgris/parakeet-tdt-tagarela-v2-gguf | 617.908.374 | GGUF q8_0 | pt-BR | CC-BY-4.0 | ~1 GB, CPU, ~7x tiempo real |
| alefiury/parakeet-tdt-tagarela-v2-onnx | no disponible | ONNX fp32 | pt-BR | no disponible | ~40% más rápido en CPU x86 que el GGUF; mayor consumo de memoria |
| alexandreacff/parakeet-tdt-tagarela-v2 | no disponible | .nemo | pt-BR | no disponible | Modelo original en GPU; referencia de precisión |
| nvidia/parakeet-tdt-0.6b-v3 | no disponible | no disponible | no disponible | no disponible | Modelo base de NVIDIA |

## Limitaciones y advertencias

- Solo soporta portugués de Brasil (pt-BR); no está entrenado para otros idiomas.
- El WER en llamadas telefónicas es elevado (22,1), lo que indica menor precisión en audio telefónico de baja calidad.
- Es una conversión cuantizada a q8_0: aunque la diferencia de WER es de hasta 0,3 puntos, puede haber degradaciones menores frente al original en dominios no evaluados.
- La versión ONNX fp32 del mismo modelo es ~40% más rápida en CPU x86; el GGUF es preferible solo cuando importa el consumo de memoria o se usa ARM.
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria a NVIDIA (Parakeet TDT 0.6B v3) y a alexandreacff (fine-tune TAGARELA v2).
- No se han documentado sesgos específicos ni tasas de alucinación en la información disponible.
- El modelo no ha sido reentrenado en esta conversión; cualquier limitación del fine-tune original se mantiene.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/lgris/parakeet-tdt-tagarela-v2-gguf
- Modelo base (fine-tune): https://huggingface.co/alexandreacff/parakeet-tdt-tagarela-v2
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Versión ONNX: https://huggingface.co/alefiury/parakeet-tdt-tagarela-v2-onnx
- parakeet.cpp: https://github.com/mudler/parakeet.cpp
