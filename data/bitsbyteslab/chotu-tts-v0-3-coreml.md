# bitsbyteslab/Chotu-TTS-v0.3-CoreML

## Resumen

Chotu-TTS v0.3 CoreML es una conversión a CoreML y `Accelerate.BNNSGraph` del modelo de síntesis de voz KingNish/Chotu-TTS-v0.3, publicada por bitsbyteslab. Se trata de un modelo TTS en inglés con 806.000 parámetros, frecuencia de muestreo de 24 kHz, capacidad de streaming y 8 voces combinables, empaquetado como un único `MLProgram` FP32 multifunción (`ChotuTTS.mlmodelc`, 3,25 MB) pensado para ejecutarse en el runtime CPU `BNNSGraph` de Apple Silicon (iOS 18+ / macOS 15+).

El objetivo de esta conversión es la inferencia en dispositivo (edge AI) con latencia mínima: 1,015 ms por fragmento de audio de 400 ms (394× tiempo real) en un solo núcleo CPU de Apple Silicon, sin cuantización (pesos FP32 puros) y con paridad numérica frente a PyTorch FP32 de 125,7–200,0 dB de SNR. La arquitectura se divide en tres funciones (`encode`, `decode`, `vocode`) dentro de un solo artefacto, con el regulador de longitud, el recorte de frames, la FFT y el solapamiento añadido (OLA) ejecutados en el host mediante `Accelerate` (`vDSP`/`vForce`).

Es relevante ahora porque demuestra que un TTS completo puede caber íntegramente en la caché L2 de un núcleo P de Apple Silicon y ejecutarse sin asignaciones de heap, evitando los problemas de ANE/FP16 (pérdidas en LUT de activaciones, underflow de normalización) y manteniendo estabilidad de fase en streams largos (más de 5 minutos).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal en tres etapas (`encode`, `decode`, `vocode`) con atención de ventana deslizante y KV cache sin estado; conversión a CoreML `MLProgram` multifunción |
| Parámetros totales | 806.000 (806K) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante con KV cache de 624 KB; sin límite de duración documentado (verificado hasta `dec_pos = 25.000`, más de 5 minutos) |
| Tipos de cuantización | Sin cuantización: FP32 puro (100 % de los pesos) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML `MLProgram` (`ChotuTTS.mlmodelc` 3,25 MB y `ChotuTTS.mlpackage` 3,23 MB), tablas DSP en `.npz`, voces en `.bin` (float32 LE), vocabulario en JSON |

Datos adicionales del paquete: `chotu_dsp_tables.npz` (299 KB), `chotu_dsp_meta.json` (297 B), `vocab.json` (179 fonemas IPA, `<BOS>=0`, `<EOS>=0`, `pad=178`), 8 vectores de voz de 896 B cada uno (`af_heart`, `af_bella`, `af_nicole`, `am_adam`, `am_fenrir`, `am_michael`, `bf_emma`, `bm_lewis`). Frecuencia de muestreo 24.000 Hz, hop 300, `n_fft` 512, `ola_tail` 212.

## Arquitectura y entrenamiento

La conversión parte del modelo base KingNish/Chotu-TTS-v0.3 y reorganiza el grafo original (ONNX) para hacerlo compatible con ejecución estática en CoreML. El grafo fuente expandía duraciones de fonemas con `CumSum → Range(0, total_frames)` y recortaba `[:commit_frames]` a mitad del grafo, generando formas dependientes de datos incompatibles con CoreML. La solución consiste en dividir el modelo en tres funciones (`encode`, `decode`, `vocode`) dentro de un único `.mlmodelc`, dejando en el host el regulador de longitud, el recorte de `commit_frames`, la FFT y el OLA. Las formas son siempre estáticas.

Los tensores KV originales en 6D (`[4, 2, 1, 4, W, D]`) se aplanan a 4D puros (`[8, 4, 60, 24]` y `[8, 4, 122, 40]`) y los reshapes QKV 5D pasan a 4D mediante `chunk(3)`. La actualización de la ventana deslizante se hace en el host, lo que evita problemas de `slice_update` dinámico con `MLState` en `BNNSGraph` y gestiona los 2 attention sinks permanentes y el truncado de lookahead. El generador de armónicos glotales, la búsqueda en bancos de ruido/creak, la RFFT/IRFFT de 512 puntos (`vDSP.FFT`) y el OLA con ventana sqrt-Tukey COLA se ejecutan en CPU del host. La fase se acumula en FP64 para eliminar la deriva de `2π` en FP32, y el denominador armónico se reescribe como `(1 - r)² + 4r sin²(θ/2)` para evitar cancelación catastrófica en `r ≈ 0,983`. El RoPE `cos/sin` se precalcula en el host (FP64→FP32), de modo que `model.mil` no contiene `sin/cos`.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si hubo RLHF o DPO en el modelo base. Tampoco se documenta la arquitectura interna original (tipo de transformer, número de capas o dimensiones) más allá de los tamaños de KV cache y de las formas de los tensores.

## Capacidades

- Síntesis de voz en inglés a 24 kHz con streaming por fragmentos (chunks de 400 ms y 300 ms documentados).
- 8 voces oficiales combinables (blendables): `af_heart`, `af_bella`, `af_nicole`, `am_adam`, `am_fenrir`, `am_michael`, `bf_emma`, `bm_lewis`, con acentos y géneros masculino y femenino en inglés estadounidense y británico.
- Entrada por fonemas IPA mediante vocabulario de 179 entradas (`vocab.json`).
- Ejecución en dispositivo en Apple Silicon (iOS 18+, macOS 15+) mediante `Accelerate.BNNSGraph` en CPU, sin dependencia de ANE ni de GPU.
- Inferencia sin asignaciones de heap y sin deriva numérica en streams largos (verificado en 57 chunks en bucle cerrado, 28,8 s, y en pruebas de estrés de 5,2 minutos con `dec_pos = 25.000`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de entrada ni modo de razonamiento. Es un modelo exclusivamente TTS.

## Casos de uso

- Lectura de notificaciones y accesibilidad en iOS y macOS: el paquete de 3,25 MB se puede incluir en el bundle de una app y sintetizar voz en el dispositivo sin conexión, con 1,015 ms de cómputo por cada 400 ms de audio, lo que permite respuestas habladas casi instantáneas en VoiceOver o lectores de pantalla.
- Asistentes de voz locales en apps de Apple: el streaming por chunks de 400 ms y la latencia de 1 ms por chunk permiten iniciar la reproducción mientras se sigue generando audio, con una sola hebra de CPU y sin competir por la ANE con otras tareas del sistema.
- Audiolibros y contenido largo en dispositivo: la estabilidad de fase verificada hasta `dec_pos = 25.000` (más de 5 minutos) y la ausencia de deriva permiten narrar capítulos largos sin artefactos acumulados ni necesidad de reiniciar el estado.
- Sistemas de navegación y avisos en vehículo o dispositivos empotrados: al ejecutarse en CPU con 855,5 KB de workspace total y sin asignaciones de heap, encaja en entornos con memoria restringida y requisitos de tiempo real.
- Prototipado de interfaces conversacionales en macOS: los 8 vectores de voz de 896 B permiten cambiar de locutor o mezclarlos en tiempo de ejecución sin recargar el modelo, útil para pruebas A/B de voces en apps de escritorio.
- Generación de voz para contenido educativo o demos offline: al ser FP32 puro con paridad de 125,7–200,0 dB de SNR frente a PyTorch, el audio generado es fiel al modelo de referencia y sirve para validar pipelines antes de desplegar en servidor.
- Integración en pipelines de CI para verificación de audio: la compilación en frío de las tres funciones tarda 54,92 ms, lo que permite incluir pruebas de regresión de audio (SNR, `max_abs`, NaN/Inf) en integración continua sobre runners macOS con Apple Silicon.

## Benchmarks y rendimiento

Rendimiento nativo en Swift con `Accelerate.BNNSGraph` (una hebra, sin asignaciones, Apple Silicon):

| Función | Chunk típico (`C=16, T_dec=64, T_voc=32` = 400 ms) | Cambio dinámico (`C=12, T_dec=48, T_voc=24` = 300 ms) | Workspace |
|---|---:|---:|---:|
| `encode` | 0,156 ms | 0,136 ms | 97,5 KB |
| `decode` | 0,738 ms | 0,612 ms | 523,0 KB |
| `vocode` | 0,121 ms | 0,104 ms | 235,0 KB |
| Total neuronal | 1,015 ms (394× tiempo real) | 0,852 ms (352× tiempo real) | 855,5 KB |

Compilación en frío de las tres funciones desde `ChotuTTS.mlmodelc`: 54,92 ms (19,0 + 19,6 + 16,4 ms).

Paridad tensorial (`BNNSGraph` una hebra frente a PyTorch FP32, chunk 1 en caliente):

| Función | Tensor de salida | SNR | `max_abs` |
|---|---|---:|---:|
| `encode` | `enc_hidden` / `dur_raw` / `enc_k_new` / `enc_v_new` | 126,80 / 130,65 / 132,34 / 130,37 dB | no disponible en el extracto |

El resumen de la model card indica que las 11 salidas del modelo coinciden con PyTorch FP32 en un rango de 125,7–200,0 dB de SNR, con `max_abs ≤ 3,8e-5` y 0 NaN/Inf. No se han publicado resultados de benchmarks de calidad de voz (MOS, CMOS) ni comparativas con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM/espacio en disco: el artefacto completo ocupa 3,25 MB (`ChotuTTS.mlmodelc`) más 299 KB de tablas DSP y 896 B por voz; el workspace de inferencia es de 855,5 KB. No requiere GPU ni ANE: se ejecuta en CPU.
- Hardware recomendado: cualquier Apple Silicon (serie M) con iOS 18+ o macOS 15+; el modelo cabe íntegramente en la caché L2 de un núcleo P. No hay datos de rendimiento en Apple A-series (iPhone/iPad) en la información proporcionada.
- Cabe en hardware consumer: sí, en cualquier Mac con Apple Silicon y en dispositivos iOS 18+ compatibles. No aplica a GPU NVIDIA/AMD porque el formato es CoreML.
- Opciones de despliegue: CoreML con `Accelerate.BNNSGraph` (`.cpuOnly`) en Swift; el paquete `ChotuTTS.mlpackage` permite recompilación o inspección. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de texto generativo.
- Latencia y throughput: 1,015 ms por chunk de 400 ms (394× tiempo real) y 0,852 ms por chunk de 300 ms (352× tiempo real) en una sola hebra de CPU; compilación en frío de 54,92 ms. La model card indica que es aproximadamente 4× más rápido que ONNX Runtime FP32.

## Comparativa con modelos similares

No se dispone de datos de otros modelos TTS en la información proporcionada para construir una comparativa con cifras verificables. La única referencia explícita es el modelo base y el runtime alternativo:

| Modelo / runtime | Parámetros | Contexto / duración | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chotu-TTS v0.3 CoreML (este) | 806K | Streaming; verificado hasta `dec_pos = 25.000` (> 5 min) | 1,015 ms / 400 ms (394× RT), CPU una hebra | Apache 2.0 | Hugging Face, formato CoreML |
| KingNish/Chotu-TTS-v0.3 (base) | 806K | no disponible | no disponible | no disponible en la información | Hugging Face |
| ONNX Runtime FP32 (referencia citada) | 806K | no disponible | aproximadamente 4× más lento según la model card | no aplica | no disponible |

## Limitaciones y advertencias

- Solo inglés: el vocabulario es de fonemas IPA en inglés y las 8 voces son de inglés estadounidense y británico; no hay soporte multilingüe documentado.
- Dependencia de plataforma: requiere iOS 18+ o macOS 15+ y Apple Silicon; no es desplegable en Linux, Windows ni GPU NVIDIA sin reconversión.
- Entrada por fonemas: el modelo consume fonemas IPA (`vocab.json`), por lo que se necesita un frontend de normalización de texto a fonemas en el host que no forma parte del paquete.
- Sin cuantización: el uso de FP32 puro es una decisión deliberada para evitar pérdidas de ANE/FP16, pero implica que no hay variantes INT8/INT4 oficiales; el tamaño ya es reducido (3,25 MB).
- Riesgo de alucinación y calidad de voz: no se han publicado métricas subjetivas (MOS/CMOS) ni evaluaciones de naturalidad o prosodia; no hay datos sobre sesgos de voz por acento o género más allá de las 8 voces incluidas.
- Estabilidad numérica: la corrección de fase en FP64 y la reescritura del denominador armónico son necesarias para streams largos; implementaciones que no repliquen el host DSP tal como se describe pueden sufrir deriva.
- Repositorio con muy poca tracción: 10 descargas y 0 likes en el momento de la consulta; el tamaño del repo figura como 0.0 GB, lo que puede indicar que los artefactos no están completamente subidos o que la metadata no refleja el contenido real.
- Licencia Apache 2.0 en esta conversión; la licencia del modelo base KingNish/Chotu-TTS-v0.3 no se detalla en la información disponible y conviene verificarla antes de uso comercial.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/bitsbyteslab/Chotu-TTS-v0.3-CoreML
- Modelo base: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Muestras de audio: https://huggingface.co/BitesBytesLab/Chotu-TTS-v0.3-CoreML/resolve/main/samples/af_heart_coreml.wav y https://huggingface.co/BitesBytesLab/Chotu-TTS-v0.3-CoreML/resolve/main/samples/am_fenrir_coreml.wav
- Referencias de Apple citadas en la model card: WWDC24 Session 10211 y WWDC25 Session 276 (runtime `BNNSGraph`)
- No se han encontrado papers, blogs ni repositorios adicionales en la información proporcionada.
