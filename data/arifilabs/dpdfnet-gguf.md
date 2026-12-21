# ArifiLabs/DPDFNet-GGUF

## Resumen

DPDFNet-GGUF es la cuantización en formato GGUF del modelo Ceva-IP/DPDFNet, un denoiser de voz (speech enhancement) de tipo causal basado en bandas ERB y deep filtering, desarrollado originalmente por Ceva IP y empaquetado por ArifiLabs para su uso con el runtime en C++ `llama-voice.cpp`. El modelo original se distribuía como pesos ONNX que requerían Python y ONNX Runtime; esta versión compila los cinco checkpoints Q8_0 (16 kHz y 48 kHz) en un único motor C++20 con soporte AVX-512 VNNI, AVX2 y NEON.

Con 2.150.319 parámetros totales, es un modelo extremadamente compacto (entre 2,4 y 4,2 MiB por checkpoint) orientado a la eliminación de ruido estacionario —ventiladores, campanas de cocina, HVAC, ruido de carretera o ducha— en tiempo real. Su relevancia actual radica en que permite limpieza de audio 24/7 en CPU pura con 0 MiB de VRAM, algo crítico para pipelines de ASR, micrófonos siempre activos y despliegues en dispositivos de borde.

Incluye además un post-filtro propietario denominado "Natural Mode v3" (regularización de ganancia por encima de 4,2 kHz, EQ de inclinación adaptativa y suelo de aire ambiental a -58 dB) y atenuación STFT adaptativa causal por trama de 10 ms con niveles de 0, 3,5 y 6,0 dB para ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal ERB + deep filtering (speech denoiser, no es un LLM) |
| Parametros totales | 2.150.319 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por trama de 10 ms) |
| Tipos de cuantizacion | Q8_0 (único formato publicado) |
| Idiomas soportados | en (el modelo es agnóstico al idioma; el tag declara inglés) |
| Licencia | Apache-2.0 (pesos); runtime y conversores bajo MITNC-1.0 |
| Formato de pesos | GGUF (5 checkpoints: baseline, dpdfnet2, dpdfnet2-48khz-hr, dpdfnet8, dpdfnet8-48khz-hr) |

## Arquitectura y entrenamiento

DPDFNet es un denoiser de voz causal que combina un banco de filtros ERB (Equivalent Rectangular Bandwidth) con una etapa de deep filtering. Procesa el audio en tramas de 10 ms con atenuación STFT adaptativa causal, lo que permite inferencia en streaming con latencia mínima. Existen dos variantes de capacidad (dpdfnet2 y dpdfnet8) y dos frecuencias de muestreo (16 kHz para ASR/voz y 48 kHz para estudio), más un checkpoint baseline ultraligero para CPU de bajo consumo.

No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento ni si se aplicó RLHF/DPO (no aplica a un modelo de audio). La innovación técnica destacable de este empaquetado es la conversión a GGUF con un motor C++20 que integra los cinco checkpoints, el post-filtro Natural Mode v3 y la atenuación adaptativa por trama, eliminando la dependencia de Python y ONNX Runtime. El rendimiento declarado es de 19x tiempo real en CPU pura para el checkpoint de 48 kHz y 83x tiempo real para el de 16 kHz.

## Capacidades

- Eliminación de ruido estacionario en audio de voz (ventiladores, HVAC, campanas extractoras, ruido de carretera, ducha).
- Procesamiento causal en streaming con tramas de 10 ms, apto para micrófonos siempre activos.
- Dos frecuencias de muestreo: 16 kHz (ASR y voz en vivo) y 48 kHz (estudio de banda completa).
- Post-filtro Natural Mode v3 con regularización de ganancia en altas frecuencias y EQ de inclinación adaptativa.
- Atenuación STFT adaptativa configurable (0, 3,5 y 6,0 dB) para pipelines de ASR.
- Modo `--audio-filter-adaptive` para salas limpias (paso seco a 0 dB) y consonantes en campo lejano.
- Inferencia en CPU pura sin VRAM (0 MiB), con kernels AVX-512 VNNI, AVX2 y NEON.
- No soporta tool calling, agentes, visión ni generación de texto: es un modelo audio-a-audio.

## Casos de uso

- Limpieza de audio para ASR en producción: el modelo elimina ruido estacionario antes de alimentar un motor de reconocimiento de voz, con atenuación adaptativa de 0 a 6 dB y 83x tiempo real en CPU, lo que permite procesar llamadas o transcripciones en lote sin GPU.
- Micrófonos siempre activos en dispositivos de borde: con 0 MiB de VRAM y checkpoints de 2,4 a 3,9 MiB, se puede ejecutar de forma continua en Raspberry Pi, mini-PC o portátiles sin afectar al resto de cargas.
- Limpieza de grabaciones de estudio a 48 kHz: el checkpoint `dpdfnet8-48khz-hr-q8_0.gguf` con Natural Mode v3 corrige el rolloff de altas frecuencias (-1,1 dB en modo estándar) y mantiene una inclinación plana de +/- 0,3 dB, adecuado para podcasting y locución.
- Atención al cliente y call centers: preprocesado de audio de llamadas con ruido de fondo (oficina, tráfico, aire acondicionado) antes de la transcripción o del análisis de sentimiento, reduciendo errores de ASR sin coste de GPU.
- Videollamadas y conferencias: limpieza en tiempo real del micrófono del usuario en aplicaciones de escritorio o web, integrando el runtime C++ en el cliente sin dependencias de Python.
- Pipelines de voz en borde para IoT industrial: limpieza de audio en entornos con maquinaria ruidosa (HVAC, motores) donde no hay GPU disponible y la latencia debe ser inferior a una trama de 10 ms.
- Preprocesado de datasets de audio: normalización y denoising masivo de corpus de voz antes de entrenar modelos de ASR o TTS, aprovechando el throughput de 19x a 83x tiempo real en CPU.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y comparan el modo estándar frente a Natural Mode v3 sobre una grabación de estudio a 48 kHz con ruido de ventilador de cocina a +5 dB:

| Metrica | Raw noisy | DPDFNet-8 48k estandar | DPDFNet-8 48k Natural Mode v3 |
|---|---|---|---|
| DNSMOS OVRL | 1,19 | 3,13 | 3,17 (5 dB) / 3,41 (10 dB) |
| DNSMOS SIG | no disponible | no disponible | 3,35 |
| DNSMOS BAK | no disponible | no disponible | 4,21 |
| Bark-LSD | no disponible | 12,00 | 11,78 |
| Rolloff altas | no disponible | -1,1 dB | +/- 0,3 dB (plano) |

No se han publicado resultados de benchmarks adicionales (PESQ, eSTOI) en la información disponible, aunque la model card menciona que se verificaron con DNSMOS P.835, PESQ, eSTOI y Bark-LSD sin detallar los valores completos.

## Requisitos de hardware

- VRAM estimada: 0 MiB (inferencia en CPU pura).
- GPU recomendadas: no aplica; el modelo está diseñado para CPU.
- Cabe en cualquier CPU consumer con AVX2 o NEON; AVX-512 VNNI ofrece el mejor rendimiento.
- Tamaño en disco: entre 2,4 y 4,2 MiB por checkpoint.
- Opciones de despliegue: `llama-voice.cpp` (runtime nativo C++20), con CLI `llama-voice-cli`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 19x tiempo real en CPU para el checkpoint de 48 kHz y 83x tiempo real para el de 16 kHz. La latencia por trama es de 10 ms (causal).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna del propio repositorio, los cinco checkpoints se diferencian así:

| Checkpoint | Tamano | Frecuencia | Uso recomendado |
|---|---|---|---|
| dpdfnet-baseline-q8_0.gguf | 2,4 MiB | 16 kHz | CPU de bajo consumo en borde |
| dpdfnet2-q8_0.gguf | 2,8 MiB | 16 kHz | Denoiser en tiempo real compacto |
| dpdfnet2-48khz-hr-q8_0.gguf | 3,1 MiB | 48 kHz | Estudio de banda completa compacto |
| dpdfnet8-q8_0.gguf | 3,9 MiB | 16 kHz | Por defecto para ASR y voz en vivo (83x RT) |
| dpdfnet8-48khz-hr-q8_0.gguf | 4,2 MiB | 48 kHz | Estudio recomendado con Natural Mode v3 (19x RT) |

## Limitaciones y advertencias

- Solo elimina ruido estacionario: por diseño conserva todas las voces humanas, por lo que no separa hablantes ni elimina voces de fondo (la model card recomienda combinarlo con VoxLock-GGUF para ese caso).
- El tag de idioma es `en`, aunque al ser un denoiser el procesamiento es independiente del idioma; no hay validación publicada en otros idiomas.
- Riesgo de sobre-supresión de consonantes en campo lejano si no se activa `--audio-filter-adaptive`.
- El modo estándar introduce un rolloff de -1,1 dB en altas frecuencias; para uso de estudio conviene Natural Mode v3.
- Licencia de pesos Apache-2.0, pero el runtime, los conversores y la documentación de ArifiLabs usan MITNC-1.0 (MIT con exclusión de Anthropic/Claude). Equipos con escáneres de cumplimiento que marquen `LicenseRef-MITNC-1.0` deben solicitar confirmación por escrito.
- Solo se publica cuantización Q8_0; no hay versiones Q4, Q5 ni FP16.
- No es un modelo de propósito general: no genera texto, no hace tool calling ni razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/DPDFNet-GGUF
- Modelo base: https://huggingface.co/Ceva-IP/DPDFNet
- Runtime C++: https://github.com/ArifiLabs/llama-voice.cpp
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
- Colección completa de voz GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
