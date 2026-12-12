# BitesBytesLab/Kokoro-82M-v1.1-zh-CoreML

## Resumen

Kokoro-82M-v1.1-zh-CoreML es una conversión a CoreML del modelo de síntesis de voz hexgrad/Kokoro-82M-v1.1-zh, optimizada para ejecutarse de forma nativa en el Apple Neural Engine (ANE) de dispositivos con Apple Silicon. Lo publica BitesBytesLab y su objetivo es llevar un TTS de 81,81 millones de parámetros con soporte de mandarín y english a iOS 18+ y macOS 15+ sin depender de PyTorch en tiempo de inferencia.

El modelo base es un TTS de 24 kHz con 103 voces oficiales (100 en mandarín y 3 en inglés). La conversión divide el pipeline en cinco artefactos CoreML (encoder ALBERT, RNN de duración, módulo de prosodia, decoder acústico y vocoder ISTFTNet) con estrategias de precisión mixtas: FP16 en ANE y W8A32 (pesos INT8, cómputo FP32) en CPU para las BiLSTM.

Es relevante porque demuestra que un TTS completo puede ejecutarse íntegramente en el Neural Engine con residencia del 100% en decoder y vocoder, un peso de 142 MB y velocidades de 28 a 35 veces tiempo real en un iPhone 17 Pro, lo que habilita síntesis de voz offline en aplicaciones móviles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS no autorregresivo: encoder ALBERT + BiLSTM de duración/prosodia + decoder AdaIN ResBlk + vocoder ISTFTNet |
| Parámetros totales | 81,81 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (utterances de hasta ~18 s por chunk, bucket f720) |
| Tipos de cuantización | FP16 (ANE), W8A32 (INT8 pesos + FP32 cómputo en CPU), FP32 en host para iSTFT |
| Idiomas soportados | chino mandarín (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML `.mlmodelc` (MLProgram precompilado), `voices/*.bin` float32 LE, `config.json`, `source_module.json` |

## Arquitectura y entrenamiento

La conversión reproduce el pipeline del modelo base hexgrad/Kokoro-82M-v1.1-zh, un TTS no autorregresivo que combina un encoder de texto basado en ALBERT con un `TextEncoder` convolucional 4D, un `DurationEncoder` BiLSTM con predictor de duración, un módulo de prosodia compartido con predictores de F0 (pitch) y N (energía), un decoder acústico con bloques ResBlk AdaIN en cuatro etapas y un vocoder ISTFTNet plegado en 2D. El resultado se descompone en cinco artefactos CoreML con MultiFunction weight sharing y buckets de longitud (t128/t256/t512 para texto, f160/f240/f400/f720 para frames de audio).

Las innovaciones técnicas de la conversión incluyen el plegado 2D del eje temporal del vocoder para superar el límite de 16.384 elementos por eje del ANE, la reescritura de convoluciones con dilatación 5 en cinco fases, la sustitución de `sin` por una aproximación minimax de grado 7, la conversión de convoluciones transpuestas en Conv2d sub-pixel y una iSTFT Hann-COLA exacta en FP32 sobre CPU con Accelerate/vDSP. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se detallan en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) en chino mandarín e inglés a 24 kHz.
- Soporte de 103 voces oficiales: 100 en mandarín (prefijos `zf_*` y `zm_*`) y 3 en inglés (`af_maple`, `af_sol`, `bf_vale`).
- Síntesis de utterances de hasta aproximadamente 18 segundos por chunk en una sola pasada (bucket f720).
- Ejecución completamente offline en dispositivo, sin dependencia de PyTorch ni de servicios en la nube.
- Inferencia nativa en Apple Neural Engine con residencia del 100% en decoder y vocoder.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones iOS: el modelo puede integrarse como motor TTS local para leer noticias, correos o libros, con 142 MB de pesos y sin conexión de red, lo que reduce latencia y protege la privacidad del texto.
- Asistentes de voz para mandarín e inglés: las 103 voces permiten seleccionar timbres distintos según el contexto, y la velocidad de 28 a 35 veces tiempo real en un A19 Pro mantiene conversaciones fluidas.
- Accesibilidad: síntesis de voz para usuarios con discapacidad visual o dificultades de lectura, ejecutándose en el propio dispositivo sin enviar contenido a servidores externos.
- Aprendizaje de idiomas: generación de pronunciación en mandarín e inglés con voces nativas, útil en aplicaciones de repetición y práctica oral.
- Audiolibros y contenido largo: el procesamiento por chunks de hasta 18 segundos permite encadenar segmentos para narrar textos extensos con prosodia controlada (F0 y energía).
- Integración en macOS: el mismo paquete CoreML funciona en macOS 15+ para herramientas de escritorio que necesiten TTS local, como lectores de pantalla o generadores de pódcast.
- Prototipado de interfaces conversacionales: al ser un modelo pequeño y con licencia Apache 2.0, sirve para validar productos de voz antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

Evaluación end-to-end frente al checkpoint PyTorch FP32 oficial en iPhone 17 Pro (A19 Pro, iOS 26.2) sobre 6 utterances de mandarín, code-switching e inglés de hasta 17,70 s:

| Métrica | Resultado |
|---|---|
| Velocidad | 28–35× tiempo real |
| RAM | 121–182 MB |
| SNR de onda | 34,2–42,8 dB |
| NFΔ | ≤ 0,04 dB |
| RMS | 1,0007–1,0023 |
| NaN | 0 |
| Residencia ANE (decoder) | 100,0% (277/277) |
| Residencia ANE (vocoder) | 100,0% (2627–2688/2688) |
| Residencia ANE (ALBERT) | 98,4% (487/495) |
| Tiempo iSTFT host | 3,7–17,6 ms |
| Tiempo RNN duración (CPU) | 3,4–11,0 ms |
| Tiempo prosodia (CPU) | 4,8–15,0 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- Peso total de los pesos: 142 MB (194 MB incluyendo los 103 packs de voces).
- VRAM/RAM estimada en inferencia: 121–182 MB según la utterance.
- Hardware verificado: iPhone 17 Pro con A19 Pro e iOS 26.2; requisito declarado iOS 18+ / macOS 15+.
- Cabe en cualquier dispositivo Apple Silicon con Neural Engine; no se especifican requisitos mínimos para modelos anteriores.
- Despliegue mediante CoreML (`MLProgram`, `.mlmodelc` precompilado) con `computeUnits` configurados por artefacto: `.cpuAndNeuralEngine` para ALBERT, decoder y vocoder, y `.cpuOnly` para los módulos RNN.
- No se contemplan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia: inferencia de 28 a 35 veces tiempo real en A19 Pro; los módulos CPU añaden entre 8,2 y 26 ms por utterance.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Ejecución en dispositivo |
|---|---|---|---|---|---|
| Kokoro-82M-v1.1-zh-CoreML | 81,81 M | zh, en | CoreML | Apache 2.0 | Sí, ANE nativo |
| hexgrad/Kokoro-82M-v1.1-zh (base) | 81,81 M | zh, en | PyTorch | Apache 2.0 | No nativo, requiere PyTorch |
| Kokoro-82M original | 82 M | en (principalmente) | PyTorch | Apache 2.0 | No nativo |
| Otros TTS pequeños (p. ej. Piper) | no disponible | múltiples | ONNX | variable | Parcial, sin ANE |

La comparativa se limita a los datos disponibles; no se dispone de cifras de benchmarks comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta chino mandarín e inglés; no hay soporte de otras lenguas ni de code-switching más allá de los casos evaluados.
- La síntesis se limita a utterances de aproximadamente 18 segundos por chunk; textos más largos requieren segmentación y concatenación.
- Los módulos RNN se ejecutan en CPU con W8A32, lo que introduce latencia adicional (hasta 26 ms por utterance) y no aprovecha el ANE.
- El modelo está verificado únicamente en iPhone 17 Pro con A19 Pro e iOS 26.2; el rendimiento en dispositivos anteriores con Neural Engine no está documentado.
- Riesgo de artefactos en la voz sintetizada: aunque el SNR es alto (34,2–42,8 dB), no se han publicado evaluaciones subjetivas (MOS) en la información disponible.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento con texto fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base hexgrad/Kokoro-82M-v1.1-zh.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BitesBytesLab/Kokoro-82M-v1.1-zh-CoreML
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
