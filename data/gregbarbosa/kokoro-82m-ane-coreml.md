# gregbarbosa/kokoro-82m-ane-coreml

## Resumen

Kokoro 82M — Apple Neural Engine Core ML chain es una conversión del modelo de síntesis de voz hexgrad/Kokoro-82M a Core ML, empaquetada en siete etapas compiladas para ejecutarse íntegramente en el Neural Engine de Apple. El modelo original lo desarrolla hexgrad bajo licencia Apache-2.0; esta conversión la publica gregbarbosa y está adaptada del trabajo de laishere/kokoro-coreml. El problema que resuelve es la inferencia TTS en dispositivo sin GPU dedicada ni servicios en la nube: todo el pipeline de texto a audio corre en hardware Apple.

La relevancia actual está en el rendimiento medido: en un M1 Pro alcanza entre 19 y 22,6 veces tiempo real en régimen plano y un tiempo hasta el primer fragmento de audio de entre 75 y 850 ms, lo que lo hace apto para interfaces conversacionales con baja latencia. El repositorio ocupa 0,1 GB y contiene las siete etapas Core ML, el vocabulario de fonemas y las voces en formato binario fp32.

El modelo base tiene 82 millones de parámetros y una arquitectura de dos fases: un codificador de texto tipo ALBERT que procesa fonemas y un decodificador acústico con etapas de alineación, prosodia, generación de fuente armónica con ruido, vocoder y cola de síntesis. Esta ficha describe la conversión Core ML, no el modelo original, por lo que muchos metadatos (idiomas, licencia declarada en el Hub, pipeline) no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en dos fases: codificador de texto tipo ALBERT + decodificador acústico (alineación, prosodia, fuente armónica con ruido, vocoder, cola); convertida a 7 etapas Core ML |
| Parametros totales | 82 M (modelo base Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; límite estático de 510 fonemas en la etapa ALBERT y 2000 frames en el vocoder |
| Tipos de cuantizacion | fp32 (fuente armónica, STFT y voces), fp16 (rama de ruido en la etapa Noise v2); pesos no paletizados |
| Idiomas soportados | inglés (conjunto de lanzamiento: 20 voces americanas y 8 británicas) |
| Licencia | pesos y voces Apache-2.0 (hexgrad/Kokoro-82M); conversión Core ML Apache-2.0 (laishere/kokoro-coreml) |
| Formato de pesos | Core ML compilado (.mlmodelc), vocab.json, voces .bin fp32 [510, 256] |

## Arquitectura y entrenamiento

El pipeline se descompone en siete etapas Core ML: KokoroAlbert, KokoroPostAlbert, KokoroAlignment, KokoroProsody, KokoroNoise, KokoroVocoder y KokoroTail. Todas deben cargarse con la ubicación `.cpuAndNeuralEngine` en modo estricto; una ubicación mixta multiplica el coste por 2–4, y ejecutar Prosody en `.all` provoca un fallo de segmentación en macOS 27 por un error de `mps.expand_dims`. Las formas son estáticas: ALBERT admite hasta 510 fonemas y el vocoder hasta 2000 frames.

La información proporcionada no detalla el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base; esos datos corresponden a la model card de hexgrad/Kokoro-82M, no incluida aquí. La innovación técnica destacable de esta conversión es la corrección de la etapa de ruido: la conversión original expresaba atan2 como `atan(im/re)` con términos de cuadrante sin caso para `im == 0, re < 0`, de modo que los bins DC y Nyquist de la STFT recibían fase 0 donde `torch.angle` da +π, y además sustituía el ruido gaussiano (`noise_amp × N(0, 1)`) por una constante. El parche hace que la rama +π tome `im >= 0` y restaura la extracción con `random_normal` con semilla −1, de forma que la salida es determinista en cada carga.

La revisión v2 de la etapa de ruido se reconstruye desde `kokoro-v1_0.safetensors` con el arreglo de fase y la extracción de ruido integrados: la fuente armónica y la STFT quedan en fp32, la rama de ruido (convoluciones, Snake, AdaIN) en fp16 y los pesos sin paletizar. Esta etapa corre en CPU en unos 33 ms para una entrada de 370 frames, frente a 72–76 ms de la versión parcheada, y en un A/B emparejado redujo un 35 % el tiempo hasta el primer audio en la mediana. Las voces son embeddings fp32 de forma [510, 256], donde la fila es el número de tokens menos uno, las primeras 128 dimensiones codifican timbre y las últimas 128 estilo; la conversión es byte a byte idéntica a la referencia `af_heart.bin` del iOSDemo.

## Capacidades

- Síntesis de voz a partir de texto en inglés, con conversión previa a fonemas mediante `vocab.json`.
- 28 voces de lanzamiento: 20 americanas (af_alloy, af_aoede, af_bella, af_heart, af_jessica, af_kore, af_nicole, af_nova, af_river, af_sarah, af_sky, am_adam, am_echo, am_eric, am_fenrir, am_liam, am_michael, am_onyx, am_puck, am_santa) y 8 británicas (bf_alice, bf_emma, bf_isabella, bf_lily, bm_daniel, bm_fable, bm_george, bm_lewis).
- Control de timbre y estilo mediante embeddings de voz separados en dos mitades de 128 dimensiones.
- Inferencia completamente en dispositivo sobre el Neural Engine, sin llamadas a red.
- Salida determinista en cada carga gracias a la semilla fija de la extracción de ruido.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un motor TTS.
- Capacidad multilingüe limitada al inglés en este conjunto de voces.

## Casos de uso

- Lectura por voz en aplicaciones macOS e iOS: el pipeline corre entero en el Neural Engine, de modo que una app puede narrar texto sin conexión y sin coste por petición, con latencia de primer fragmento de 75–850 ms en M1 Pro.
- Asistentes conversacionales locales: la velocidad de 19–22,6 veces tiempo real permite generar audio más rápido de lo que se reproduce, lo que deja margen para encadenar turnos de diálogo sin acumular retraso.
- Accesibilidad: lectura de pantalla para usuarios con discapacidad visual en equipos Apple, con 28 voces para elegir timbre y acento y funcionamiento offline.
- Generación de audiolibros y pódcasts: el vocoder admite hasta 2000 frames por pasada, suficiente para sintetizar fragmentos largos por bloques y concatenarlos, con la etapa de ruido v2 reduciendo el coste de la fase más lenta.
- Pruebas automatizadas de calidad de voz: VoiceBench de Vox usa 16 celdas por 3 tomas para comparar el espectro a largo plazo contra la implementación MLX, con desviación de 0,1 dB entre 160 Hz y 10 kHz y centroide a +2 Hz; sirve como banco de regresión para cambios en el pipeline.
- Integración en apps de terceros vía Vox: el repositorio se consume como motor `kokoro-82m-ane` dentro del proyecto Vox, de modo que una aplicación Swift puede adoptarlo sin reimplementar la cadena Core ML.
- Prototipado de interfaces de voz en Mac: al no requerir GPU dedicada, un portátil con Apple Silicon basta para desarrollar y medir latencias reales antes de desplegar.

## Benchmarks y rendimiento

| Metrica | Valor | Entorno |
|---|---|---|
| Velocidad en régimen plano | 19–22,6× tiempo real | M1 Pro |
| Tiempo hasta el primer fragmento | 75–850 ms | M1 Pro |
| Etapa Noise v2 (370 frames) | 33 ms (CPU) | M1 Pro |
| Etapa Noise parcheada (370 frames) | 72–76 ms | M1 Pro |
| Desviación espectral vs MLX Kokoro (160 Hz–10 kHz) | 0,1 dB (antes 2,8 dB) | VoiceBench, 16 celdas × 3 tomas |
| Centroide espectral vs MLX Kokoro | +2 Hz (antes +195 Hz) | VoiceBench |
| Mejora de tiempo hasta primer audio p50 | −35 % | A/B emparejado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Neural Engine; las mediciones de referencia son de un M1 Pro.
- Memoria: el repositorio ocupa 0,1 GB, por lo que el conjunto de pesos cabe holgadamente en la memoria unificada de cualquier equipo Apple Silicon; no se dispone de cifra exacta de VRAM o memoria residente en inferencia.
- GPU dedicadas (A100, H100, RTX 4090): no aplican, el artefacto es Core ML y depende del Neural Engine; no hay ruta de despliegue documentada para CUDA.
- Cabe en GPU de consumo en el sentido de que corre en chips Apple de consumo (familias M1, M2, M3, M4), no en tarjetas gráficas discretas.
- Despliegue: Core ML con ubicación `.cpuAndNeuralEngine` obligatoria en las siete etapas; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Advertencia de compatibilidad: Prosody en `.all` provoca fallo de segmentación en macOS 27 (`mps.expand_dims invalid axis`); una ubicación mixta multiplica el coste por 2–4.
- Latencia y throughput: los indicados en la tabla de benchmarks; no hay datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M ANE Core ML (esta ficha) | 82 M | 510 fonemas, 2000 frames | 19–22,6× tiempo real en M1 Pro | Apache-2.0 | Hugging Face, consumo vía Vox |
| hexgrad/Kokoro-82M (original) | 82 M | no disponible | no disponible en esta información | Apache-2.0 | Hugging Face |
| laishere/kokoro-coreml | 82 M | no disponible | no disponible en esta información | Apache-2.0 | GitHub |
| Implementación MLX de Kokoro | 82 M | no disponible | referencia de calidad espectral en VoiceBench | no disponible | no disponible |

La comparación se limita a las variantes del mismo modelo base citadas en la información proporcionada; no se dispone de datos de otros motores TTS (Piper, VITS, XTTS) para contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo inglés: el conjunto de voces de lanzamiento es americano y británico; no hay soporte documentado de otros idiomas.
- Límites estáticos estrictos: ALBERT admite como máximo 510 fonemas y el vocoder 2000 frames por pasada; textos más largos requieren troceado y concatenación.
- Dependencia de ubicación: las siete etapas deben cargarse con `.cpuAndNeuralEngine`; una configuración distinta degrada el rendimiento entre 2 y 4 veces o provoca fallos.
- Fallo conocido en macOS 27 con Prosody en `.all` (segmentación por `mps.expand_dims invalid axis`).
- Riesgo de alucinación acústica: como todo TTS, puede producir pronunciaciones incorrectas en palabras ambiguas, siglas o nombres propios; la información no documenta evaluación de naturalidad subjetiva (MOS).
- Sesgos: no se documentan sesgos de género, acento o demografía en las voces; la información disponible no permite evaluarlos.
- Licencia: los pesos y voces son Apache-2.0 y la conversión Core ML también, lo que permite uso comercial, pero conviene verificar los términos del modelo base y de las voces por separado; el campo de licencia del repositorio en el Hub aparece como no disponible.
- Repositorio sin descargas ni likes y sin pipeline declarado: madurez y soporte de la comunidad no verificables.
- El determinismo depende de la semilla fija (−1) de la extracción de ruido; cambiarla altera la salida.
- No hay datos publicados de consumo de memoria, latencia en chips distintos del M1 Pro ni calidad medida con métricas estándar de TTS.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gregbarbosa/kokoro-82m-ane-coreml
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Conversión Core ML de referencia: https://github.com/laishere/kokoro-coreml
- Proyecto Vox: https://github.com/gregbarbosa/Vox
