# arvedo/Voxtral-4B-TTS-2603-NVFP4-FP8Acoustic

## Resumen

Voxtral-4B-TTS-2603-NVFP4-FP8Acoustic es una cuantización de precisión mixta del modelo de síntesis de voz Voxtral-4B-TTS-2603 de Mistral AI, publicada por el usuario arvedo. El objetivo es reducir el peso del modelo original (7,55 GB en BF16) hasta 3,31 GB mediante cuantización NVFP4 (W4A4) del transformer lingüístico autorregresivo de 26 capas y FP8 del transformer acústico de 3 capas con flow-matching, manteniendo las 20 voces predefinidas y los 9 idiomas oficiales del modelo base.

La relevancia de esta ficha radica en que es una de las primeras cuantizaciones NVFP4 documentadas para TTS en GPUs NVIDIA Blackwell (sm_120 y sm_121a, es decir, RTX 5090 y DGX Spark GB10), con métricas de calidad acústica medidas (SNR del ODE latente de 14,91 dB) y de rendimiento (RTF de 0,3221, es decir, 3,10x tiempo real en generación secuencial y 9,96x con concurrencia 4). El modelo base es un TTS de 4B parámetros con arquitectura híbrida LM + transformer acústico, licencia Apache 2.0.

No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue optimizado para vLLM con kernels específicos de ModelOpt, orientado a servir TTS de baja latencia en hardware consumer Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (LM, 26 capas) + transformer acústico flow-matching (3 capas, ODE Euler de 7 pasos) |
| Parametros totales | 4B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) para el LM; FP8 para el transformer acústico; BF16 para el resto |
| Idiomas soportados | de, en, fr, es, it, nl, pt, ar, hi (9 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con vLLM, librería vllm) |
| Tamano en disco | 3,31 GB (frente a 7,55 GB del BF16) |
| RAM de contenedor | 10,00 GiB |
| Hardware objetivo | NVIDIA Blackwell sm_120 / sm_121a (RTX 5090, DGX Spark GB10) |
| Voces predefinidas | 20 |
| RTF secuencial | 0,3221 (3,10x tiempo real) |
| Throughput a concurrencia 4 | 9,96x tiempo real |
| CER | 7,30% |

## Arquitectura y entrenamiento

El modelo base Voxtral-4B-TTS-2603 combina un transformer lingüístico autorregresivo de 26 capas y 4B parámetros con un transformer acústico de 3 capas que genera el audio mediante flow-matching con integración ODE de Euler en 7 pasos. Esta ficha no reentrena el modelo: aplica cuantización post-entrenamiento con NVIDIA ModelOpt sobre ambos componentes. El LM se cuantiza a NVFP4 (pesos y activaciones de 4 bits) y el transformer acústico a FP8, dejando el resto de operaciones en BF16. La calibración se realizó de forma específica para el par LM + acústico, ya que la cuantización estándar de LLMs no traslada directamente a este pipeline iterativo.

La innovación técnica principal es la preservación de la calidad acústica con cuantización agresiva: el SNR del ODE latente se mantiene en 14,91 dB (frente a 14,90 dB de la edición con acústico en BF16), lo que sugiere degradación despreciable. El autor publica tres ediciones (acústico BF16, acústico FP8 y acústico NVFP4) con muestras de audio comparativas. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens ni si hubo RLHF/DPO; esa información correspondería a la model card de Mistral AI, no incluida aquí.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en 9 idiomas: alemán, inglés, francés, español, italiano, neerlandés, portugués, árabe e hindi.
- 20 voces predefinidas preservadas íntegramente respecto al modelo base.
- Generación de audio en tiempo real con RTF inferior a 1 en hardware Blackwell consumer.
- Integración con vLLM para servir TTS como servicio HTTP con concurrencia.
- Compatibilidad con kernels NVIDIA ModelOpt y el stack vLLM-Omni para audio.
- No se documentan en la información disponible capacidades de clonación de voz, control de emoción, tool calling, agentes ni razonamiento multi-paso; el modelo es exclusivamente TTS.

## Casos de uso

- Locución automatizada de artículos y boletines: el modelo genera audio en 9 idiomas con 20 voces, adecuado para pipelines editoriales que convierten texto a podcast sin intervención humana.
- Asistentes de voz embebidos en aplicaciones de escritorio con RTX 5090: el peso de 3,31 GB y el consumo de 10 GiB de RAM permiten ejecutar el TTS en la misma GPU que el LLM del asistente, evitando llamadas a servicios externos.
- Servicio de accesibilidad web: conversión de contenido textual a voz bajo demanda con baja latencia (RTF 0,32) para lectores de pantalla en aplicaciones que requieran respuesta inmediata.
- Generación de audiolibros multilingües: las 20 voces y 9 idiomas permiten producir versiones localizadas de un mismo texto manteniendo consistencia de voz por personaje o sección.
- Doblaje y preproducción de vídeo: generación rápida de pistas de voz provisionales en varios idiomas para revisión editorial antes de la locución definitiva.
- Atención al cliente telefónica automatizada: integración en centralitas IP mediante vLLM como backend HTTP, con throughput de 9,96x tiempo real a concurrencia 4 para absorber picos de llamadas.
- Pruebas de integración continua de pipelines de audio: el modelo cabe en 10 GiB y arranca rápido en vLLM, lo que permite usarlo como fixture en tests de sistemas que consumen TTS.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan las tres ediciones de cuantización con la referencia BF16. No se aportan resultados de benchmarks estándar de TTS (MOS, WER sobre librerías como LibriSpeech) en la información disponible.

| Metrica | BF16 referencia | Acustico BF16 | Este modelo (acustico FP8) | Full NVFP4 |
|---|---|---|---|---|
| Tamano en disco | 7,55 GB | 3,66 GB | 3,31 GB | 3,15 GB |
| RAM de contenedor | no disponible | 10,48 GiB | 10,00 GiB | 9,84 GiB |
| Velocidad secuencial | 1,42x | 2,42x | 3,10x | 4,14x |
| Throughput a c=4 | no disponible | 7,02x | 9,96x | 12,20x |
| SNR del ODE latente | referencia | 14,90 dB | 14,91 dB | 14,67 dB |
| CER | no disponible | no disponible | 7,30% | no disponible |
| Caracteres por segundo | no disponible | no disponible | no disponible | 152,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GiB de RAM de contenedor según el autor; en la práctica requiere una GPU Blackwell con al menos 10-12 GB de VRAM libre.
- GPU compatibles: exclusivamente NVIDIA Blackwell sm_120 (RTX 5090) y sm_121a (DGX Spark GB10). No funciona en Ada Lovelace (RTX 4090, L40S) ni en Hopper (H100) sin recompilar kernels, ya que NVFP4 requiere soporte nativo de la arquitectura.
- Cabe en GPU consumer: sí, en RTX 5090 (32 GB). En DGX Spark GB10 (128 GB unificados) también.
- Opciones de despliegue: vLLM con soporte vLLM-Omni y kernels ModelOpt; no se menciona compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,3221 en generación secuencial (3,10x tiempo real) y 9,96x a concurrencia 4, con 152,3 caracteres por segundo en la edición full NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Hardware | Notas |
|---|---|---|---|---|---|---|
| Voxtral-4B-TTS-2603-NVFP4-FP8Acoustic (este) | 4B | no disponible | 9 | Apache 2.0 | Blackwell sm_120/sm_121a | 3,31 GB, 3,10x RT, 20 voces |
| mistralai/Voxtral-4B-TTS-2603 (base BF16) | 4B | no disponible | 9 | Apache 2.0 | Ampere/Ada/Hopper/Blackwell | 7,55 GB, 1,42x RT, 20 voces |
| arvedo/Voxtral-4B-TTS-2603-NVFP4-BF16Acoustic | 4B | no disponible | 9 | Apache 2.0 | Blackwell sm_120/sm_121a | 3,66 GB, 2,42x RT, acústico lossless |
| arvedo/Voxtral-4B-TTS-2603-NVFP4-NVFP4Acoustic | 4B | no disponible | 9 | Apache 2.0 | Blackwell sm_120/sm_121a | 3,15 GB, 4,14x RT, 152,3 chars/s |

No se dispone de información sobre otros modelos TTS comparables (p. ej. Kokoro, XTTS, Parler-TTS) en la documentación proporcionada; la comparativa se limita a las variantes del propio Voxtral.

## Limitaciones y advertencias

- Hardware restringido: solo funciona en GPUs NVIDIA Blackwell (sm_120, sm_121a). No es desplegable en RTX 4090, A100, H100 ni en CPU sin recompilar kernels, lo que limita su portabilidad.
- Dependencia de vLLM y ModelOpt: el formato de pesos está pensado para el stack vLLM con kernels específicos; no se garantiza compatibilidad con otros runtimes.
- Idiomas limitados a 9: no cubre lenguas como catalán, gallego, euskera, chino, japonés o coreano, lo que restringe su uso en mercados hispanohablantes con requisitos de lenguas cooficiales.
- CER del 7,30%: aceptable para locución pero puede ser insuficiente en aplicaciones que requieran transcripción exacta o nombres propios.
- Riesgo de alucinación acústica: como todo TTS autorregresivo, puede producir artefactos, prosodia incorrecta o pronunciaciones erróneas en textos con siglas, cifras o nombres extranjeros.
- Sesgos de voz: las 20 voces predefinidas provienen del modelo base; no se documenta su distribución demográfica ni posibles sesgos de género o acento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad acústica en dominios específicos; se recomienda validación con muestras propias.
- Modelo con muy pocas descargas (3) y sin likes en el momento de la ficha: no hay evidencia de uso en producción ni validación independiente de las métricas reportadas.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4-FP8Acoustic
- Modelo base: https://huggingface.co/mistralai/Voxtral-4B-TTS-2603
- Edición acústico BF16: https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4-BF16Acoustic
- Edición full NVFP4: https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4-NVFP4Acoustic
- Patrocinador del trabajo: https://cdemy.de/
- Muestras de audio comparativas: https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4-FP8Acoustic/resolve/main/audio_samples/sample_1_en_female/02_balanced_performance_fp8.wav
