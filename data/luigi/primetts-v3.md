# Luigi/PrimeTTS-v3

## Resumen

PrimeTTS v3 (nombre interno `PrimeCALM-16k`) es un sistema de síntesis de voz (TTS) y clonación de voz zero-shot, bilingüe (mandarín de Taiwán `zh-TW` e inglés), desarrollado por el usuario Luigi y publicado bajo licencia POSL v1.0. Su rasgo diferencial es que está diseñado para ejecutarse en tiempo real en CPUs de borde y directamente en el navegador mediante WebAssembly con `onnxruntime-web`, sin dependencias de PyTorch.

El sistema emplea un modelo autorregresivo continuo de latentes (`Continuous Autoregressive Latent Model`) que opera a 12,5 Hz (80 ms por trama a 16 kHz), combinando un frontend G2P específico para mandarín de Taiwán, un encoder de fonemas bidireccional de tipo Conformer, un backbone Transformer con Multi-Query Attention y un decodificador acústico en streaming basado en ConvNeXt y MB-iSTFT. La huella total de inferencia en INT8 es de aproximadamente 52 MB en ONNX, a la que se suman 39,4 MB opcionales para el encoder de voz que habilita la clonación sin PyTorch.

Es relevante ahora porque demuestra que es posible ofrecer TTS bilingüe con clonación zero-shot en dispositivos de borde: en un Amlogic S905X5 (ARMv9 Cortex-A510) alcanza un TTFA de 33,9 ms y un RTF de 0,1544 con 4 hilos, lo que equivale a 6,5 veces tiempo real, con un pico de memoria de 108,9 MB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo autorregresivo continuo de latentes (PrimeCALM-16k) a 12,5 Hz: encoder de fonemas Conformer bidireccional, backbone Transformer de 8 capas con MQA y RoPE, cabeza de difusión shortcut (LSD) de 1 o 2 pasos y decodificador en streaming ConvNeXt + MB-iSTFT + PQMF |
| Parámetros totales | No disponible (el repositorio ocupa 0,3 GB; huella de inferencia INT8 de ~52 MB más 39,4 MB opcionales del encoder de voz) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; el prefijo de voz `.pvoice` admite hasta 62 tramas (~4,96 s) de referencia. El modelo procesa secuencias de fonemas con un puntero de alineamiento monótono (`max_stay=8`) |
| Tipos de cuantización | INT8 y FP32 (se distribuyen variantes `int8` y `fp32`/`onnx` de los distintos módulos) |
| Idiomas soportados | Mandarín de Taiwán (`zh-TW`), inglés (`en`) |
| Licencia | POSL v1.0 (el encoder de voz `voice_enc` se distribuye bajo CC-BY-4.0, por derivar de `kyutai/mimi`) |
| Formato de pesos | ONNX (`int8` y `fp32`), más lexicones G2P en TSV y prompts de voz `.pvoice` en binario |

## Arquitectura y entrenamiento

El pipeline se compone de seis módulos encadenados. El frontend `prime-g2p-tw` (con `poly_int8.onnx` de 1,66 MB y `oov_int8.onnx` de 0,56 MB) realiza normalización de entidades, conversión S2TW, sandhi tonal taiwanés de `一`/`不`, desambiguación neuronal de polifonía y G2P de OOV en inglés con CMUdict, generando un conjunto unificado de 88 símbolos Bopomofo/ARPABET. El encoder de fonemas (`phone_enc.onnx`, 5,07 MB) proyecta `(phone_ids, tone_ids, lang_ids)` a embeddings contextuales de dimensión `d_model = 448`.

El backbone (`backbone.int8.onnx`, 23,15 MB; versión FP32 de 88,2 MB) es un Transformer de 8 capas con 7 cabezas de consulta y 1 cabeza KV (`head_dim=64`, RoPE), dotado de un puntero de alineamiento monótono aprendido de tres vías (`delta ∈ {0, 1, 2}`). La identidad del hablante se codifica como un prefijo de caché KV en un fichero `.pvoice` de la forma `[8, 2, PV, 64]` en FP16, con `PV ≤ 62` tramas y un tamaño de 58 a 127 KB.

La cabeza LSD (`lsd.onnx`, 7,65 MB) predice latentes acústicos continuos de 32 dimensiones en 1 o 2 pasos mediante rectified flow/shortcut diffusion. El decodificador `PrimeDec-16k` (`primedec_16k.onnx`, 13,92 MB) es un ConvNeXt causal con estado (12 estados de streaming), banco de filtros MB-iSTFT de 4 bandas y síntesis PQMF que emite 80 ms de PCM a 16 kHz por trama. El encoder de voz (`voice_enc.int8.onnx`, 39,42 MB) combina el encoder congelado de `kyutai/mimi` a 12,5 Hz con un cuello de botella VAE lineal `512 -> 32`.

La model card no detalla el conjunto de datos de entrenamiento, el número de tokens, ni si se emplearon técnicas de RLHF o DPO; estos datos no están disponibles.

## Capacidades

- Generación de voz en streaming a 16 kHz con tramas de 80 ms.
- Clonación de voz zero-shot a partir de una referencia de 3 a 5 segundos.
- Síntesis bilingüe `zh-TW` (mandarín de Taiwán) e inglés dentro de un mismo conjunto de fonemas.
- Desambiguación de polifonía en mandarín y G2P neuronal para palabras inglesas fuera de diccionario.
- Conversión de texto simplificado a tradicional (S2TW) y sandhi tonal taiwanés.
- Ejecución sin PyTorch mediante ONNX Runtime, con variantes INT8 y FP32.
- Ejecución en navegador con `onnxruntime-web` y WebAssembly, 100 % en cliente.
- Servidor HTTP en streaming compatible con la API de OpenAI.
- Enrolamiento de nuevas voces desde línea de comandos generando ficheros `.pvoice`.

## Casos de uso

- Asistentes de voz en navegador: el modelo se ejecuta íntegramente en WASM y `onnxruntime-web`, por lo que una aplicación web puede sintetizar y clonar voces sin enviar datos a servidores, con la latencia de un TTFA de 3,4 ms en ARMv9 Grace de 4 hilos.
- Atención al cliente automatizada bilingüe: gestiona texto en mandarín de Taiwán e inglés en una misma sesión, con streaming de 80 ms por trama que permite iniciar la reproducción antes de completar la frase.
- Dispositivos domésticos de borde: en un Amlogic S905X5 con 4 hilos alcanza RTF 0,1544 y 0,0 ms de underrun, y en 4 flujos concurrentes mantiene RTF de 0,27 a 0,34 por flujo con unos 103 MB por flujo, viable para altavoces inteligentes y televisiones.
- Lectura de contenido en voz personalizada: a partir de una referencia de 3 a 5 segundos se genera un `.pvoice` de 58 a 127 KB, útil para audiolibros o locuciones consistentes entre sesiones.
- Integración en pipelines de aplicaciones existentes: el servidor HTTP compatible con OpenAI permite sustituir un proveedor de TTS por este sistema local, con inferencia sin PyTorch (solo `numpy`, `onnxruntime`, `soundfile` y `scipy`).
- Kioscos y terminales interactivas: el reducido pico de RSS (102,9 a 108,9 MB) y la ausencia de dependencias de GPU lo hacen adecuado para hardware embebido con restricciones de memoria.

## Benchmarks y rendimiento

### Calidad bilingüe (`eval_v3_60`, voz no vista `zhtw_default.pvoice`)

| Entorno y configuración | CER ↓ (Breeze-ASR-25) | WavLM Spk Cos ↑ | UTMOS ↑ | Tasa EOS ↑ |
|---|---:|---:|---:|---:|
| C11 `int8` (LSD a 1 paso) | 0,0859 | 0,840 | 3,011 | 100,0 % |
| C11 `int8` (LSD a 2 pasos) | 0,1097 | 0,845 | 3,009 | 100,0 % |
| Python `int8` (LSD a 1 paso) | 0,1049 | 0,839 | 3,022 | 100,0 % |
| Python / C11 `fp32` (LSD a 2 pasos) | 0,1038 | 0,834 | 3,007 | 100,0 % |

### Velocidad en streaming sobre CPU de borde (runtime C11 de producción, INT8, LSD a 1 paso)

| Plataforma | Hilos | TTFA | RTF | Underrun | RSS pico |
|---|---:|---:|---:|---:|---:|
| Amlogic S905X5 (ARMv9 Cortex-A510) | 4T | 33,9 ms | 0,1544 (6,5× RT) | 0,0 ms | 108,9 MB |
| Amlogic S905X5 (4 flujos concurrentes) | 4×1T | 83,6–115,8 ms | 0,27–0,34 por flujo | 0,0 ms | ~103 MB por flujo |
| ARMv9 Grace CPU | 4T | 3,4 ms | 0,0162 (61,7× RT) | 0,0 ms | 102,9 MB |

No se han publicado comparativas con otros modelos TTS en la información disponible.

## Requisitos de hardware

- Huella de inferencia INT8 de aproximadamente 52 MB en ONNX más tablas G2P; con el encoder de voz INT8 se añaden 39,42 MB (versión FP32: 155,8 MB).
- Memoria residente pico medida: 102,9 MB en ARMv9 Grace y 108,9 MB en Amlogic S905X5, con unos 103 MB por flujo en 4 flujos concurrentes.
- No requiere GPU: el diseño está orientado a CPU de borde y WebAssembly.
- Compatible con ARMv9 Cortex-A510 (4 hilos, RTF 0,1544) y ARMv9 Grace (4 hilos, RTF 0,0162).
- Opciones de despliegue: runtime C11, CLI y servidor HTTP en Python (solo `numpy`, `onnxruntime`, `soundfile` y `scipy`) y demo en navegador con `onnxruntime-web`.
- No se dispone de datos de latencia ni throughput para GPU en la información proporcionada.

## Comparativa con modelos similares

No hay datos de comparación con modelos alternativos en la información proporcionada. Los atributos documentados para situar el modelo son: TTS bilingüe `zh-TW`/`en` con clonación zero-shot, ejecución sin PyTorch vía ONNX, 52 MB en INT8 y licencia POSL v1.0 (con `voice_enc` bajo CC-BY-4.0).

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; no hay información disponible al respecto.
- No se aportan métricas sobre alucinación o artefactos de síntesis; la evaluación se limita a CER, similitud de hablante, UTMOS y tasa EOS sobre `eval_v3_60`.
- El soporte lingüístico se limita a mandarín de Taiwán e inglés; no se declara cobertura de otras lenguas.
- La longitud máxima de la referencia de voz para clonación es de 62 tramas (~4,96 s).
- La licencia POSL v1.0 es una licencia propia del autor; el encoder de voz deriva de `kyutai/mimi` bajo CC-BY-4.0, por lo que su uso exige cumplir las condiciones de atribución de ambas. No se detallan en la información disponible las restricciones comerciales concretas de POSL v1.0.
- El CER varía con el paso de LSD: la configuración a 1 paso obtiene 0,0859 frente a 0,1097 a 2 pasos en C11 INT8.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación externa de la comunidad.
- La model card se trunca en la sección de Quickstart; las instrucciones completas de producto no están disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Luigi/PrimeTTS-v3
- Demo en navegador (streaming y clonación en WASM): https://huggingface.co/spaces/Luigi/PrimeTTS-v3-Streaming
- Código fuente y runtime (Python, C11, Web): https://github.com/vieenrose/prime-tts/tree/v3
