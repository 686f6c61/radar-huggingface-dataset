# KingNish/Chotu-TTS-v0.3

## Resumen

Chotu-TTS v0.3 es un modelo de síntesis de voz (text-to-speech) de código abierto desarrollado por KingNish, diseñado específicamente para despliegue en el borde (edge) y en navegador. Con 792.489 parámetros y un peso INT8 de apenas 0,95 MB, el modelo prioriza la eficiencia extrema sobre la calidad de estudios: se ejecuta en un único núcleo de CPU a velocidades de hasta 125x tiempo real y puede compilarse a WebAssembly. La salida es audio PCM de 24 kHz.

La propuesta diferencial es el streaming dúplex: el modelo acepta tokens de un LLM en streaming y emite fragmentos continuos de audio con un time-to-first-audio (TTFA) de 5 ms, eliminando el silencio de espera típico de los sistemas TTS que bufferizan por frases. Esto lo hace relevante para agentes de voz en tiempo real, asistentes embebidos y aplicaciones web sin GPU.

El modelo se distribuye en formato ONNX (opset 17) con cuantización INT8 y FP32, bajo licencia Apache 2.0, e incluye 8 voces integradas mezclables (inglés estadounidense y británico, masculinas y femeninas) de 896 bytes cada una.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder con streaming XSA + vocoder, condicionamiento FiLM por bloque; ONNX opset 17 |
| Parámetros totales | 792.489 (792K) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantización | INT8 (all-quantized y MatMul-only) y FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8 y FP32) |
| Frecuencia de muestreo | 24 kHz |
| Voces integradas | 8 (af_heart, am_fenrir, am_michael, af_bella, am_adam, bf_emma, bm_lewis, af_nicole) |
| Streaming | Dúplex, TTFA de 5 ms en CPU |

## Arquitectura y entrenamiento

La arquitectura de v0.3 se detalla parcialmente en la model card: un decoder de streaming con `dec_dim=160`, `dec_heads=4`, `head_dim=40`, `dec_loops=4` y `dec_lookahead=2`, seguido de un vocoder. El condicionamiento de hablante se inyecta mediante FiLM (Feature-wise Linear Modulation) por bloque en cada bucle XSA del decoder (`K=4`) y en el vocoder. El modelo opera a 24 kHz y se exporta a ONNX opset 17.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de alineación (RLHF/DPO) ni detalles del vocoder más allá de su existencia y del condicionamiento FiLM. La innovación técnica destacable es el streaming dúplex con TTFA de 5 ms, que permite alimentar tokens de un LLM y producir audio simultáneamente sin bufferizar por frases.

## Capacidades

- Síntesis de voz en inglés a 24 kHz con 8 voces integradas mezclables (896 bytes por voz, 224 valores float32).
- Streaming dúplex: entrada de tokens de LLM y salida continua de audio con TTFA de 5 ms en CPU.
- Ejecución en un único núcleo de CPU con velocidades de hasta 125x tiempo real (build INT8 MatMul).
- Despliegue en navegador mediante WebAssembly.
- Cuantización INT8 con impacto mínimo en calidad (RTF 0.0080-0.0104 en CPU).
- No soporta tool calling, agentes, visión ni audio de entrada: es exclusivamente un modelo TTS.
- Capacidad multilingüe limitada al inglés (variantes US y UK).

## Casos de uso

- Agentes de voz en tiempo real: el modelo acepta tokens de un LLM en streaming y emite audio con 5 ms de TTFA, lo que permite conversaciones naturales sin el silencio de espera de los TTS que bufferizan por frases. Adecuado para asistentes conversacionales en CPU.
- Aplicaciones web sin servidor: al compilarse a WebAssembly y ocupar menos de 1 MB en INT8, puede embeberse en una página web para leer contenido dinámico o accesibilidad sin depender de APIs externas de TTS.
- Dispositivos embebidos y edge: con 792K parámetros y 0,95 MB, cabe en microcontroladores con recursos limitados y se ejecuta a 96-125x tiempo real en un solo núcleo de CPU, lo que permite síntesis local en dispositivos IoT.
- Lectura de notificaciones y alertas en sistemas embebidos: la baja latencia y el tamaño reducido lo hacen viable para anuncios de voz en paneles industriales, electrodomésticos o vehículos sin GPU.
- Prototipado y demos interactivas: el Space de Hugging Face y el paquete `chotu-tts` en PyPI permiten integrar TTS en demos de LLM en minutos, con 8 voces listas para usar y mezcla de voces para ajustar el timbre.
- Sistemas de accesibilidad en kioscos o terminales: síntesis local de texto a voz en inglés para interfaces de punto de venta o terminales de información, sin conexión a internet y con licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Mean UTMOS | 4.348 (rango 4.000-4.469) |
| MCD | 3.28 dB |
| Mel80 L1 | 0.444 |
| F0 RMSE | 19.24 Hz |
| F0 Corr | 0.938 |
| Dynamic Range | 74.31 dB |

| Fichero | Tamaño | RTF (CPU) | Velocidad tiempo real |
|---|---:|---:|---:|
| `chotu_tts_v0_3_int8_all.onnx` | 0.973 MB | 0.0104 | ~96x RT |
| `chotu_tts_v0_3_int8_mm.onnx` | 1.282 MB | 0.0080 | 125x RT |
| `chotu_tts_v0_3_fp32.onnx` | 3.223 MB | 0.0111 | ~90x RT |

| Voz | Acento / Género | UTMOS |
|---|---|---:|
| `af_heart` | US English Female | 4.469 |
| `am_fenrir` | US English Male | 4.469 |
| `am_michael` | US English Male | 4.438 |
| `af_bella` | US English Female | 4.406 |
| `am_adam` | US English Male | 4.375 |
| `bf_emma` | UK English Female | 4.312 |
| `bm_lewis` | UK English Male | 4.312 |
| `af_nicole` | US English Female | 4.000 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está diseñado para CPU. El build INT8 all-quantized ocupa 0,973 MB y el FP32 3,223 MB en disco.
- GPU recomendadas: no aplica; el modelo no está pensado para GPU. Cualquier CPU moderna es suficiente.
- Cabe en cualquier CPU de consumo, microcontrolador con al menos unos pocos MB de RAM y en navegador vía WASM.
- Opciones de despliegue: ONNX Runtime (CPU), WebAssembly en navegador, paquete `chotu-tts` en PyPI, y el Space de Hugging Face para demo.
- Latencia y throughput: TTFA de 5 ms en CPU en modo dúplex; RTF de 0.0080 a 0.0111 según build, equivalente a 90-125x tiempo real en un único núcleo de CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño desplegable | Streaming | Hardware | Licencia |
|---|---:|---:|---|---|---|
| **Chotu-TTS v0.3** | **792K** | **0.95 MB (INT8 ONNX)** | **Dúplex, TTFA 5 ms** | **CPU / WASM** | **Apache 2.0** |
| KittenTTS-nano (v0.8) | ~15M | ~24 MB (ONNX cuantizado) | Chunk / frase | CPU / WASM | Apache 2.0 |
| Piper VITS (medium) | ~15M-30M | ~63 MB (ONNX por voz) | Nivel de frase | CPU | GPL-3.0 / MIT + por voz |
| Kokoro-82M (ONNX) | 82M | ~92 MB (INT8 ONNX) | Nivel de frase | CPU / WASM / GPU | Apache 2.0 |
| F5-TTS (v1 Base) | ~335M | ~1.35 GB (safetensors) | Flow-matching por chunks | GPU recomendada | CC-BY-NC-4.0 |

Chotu-TTS v0.3 es entre 19 y 100 veces más pequeño que sus alternativas y el único con streaming dúplex a nivel de token con TTFA de 5 ms. La contrapartida es un idioma único (inglés) y un conjunto limitado de 8 voces fijas, frente a modelos como Kokoro o F5-TTS que ofrecen mayor expresividad y clonación de voz.

## Limitaciones y advertencias

- Solo soporta inglés (variantes US y UK); no hay soporte multilingüe documentado.
- Conjunto de voces cerrado: 8 voces integradas; no se documenta clonación de voz ni zero-shot voice cloning.
- No se han publicado datos sobre sesgos del dataset de entrenamiento ni sobre el proceso de entrenamiento (tokens, composición, alineación).
- Riesgo de artefactos y menor naturalidad frente a modelos de mayor tamaño (UTMOS medio 4.348, con la voz `af_nicole` en 4.000, el mínimo del rango).
- Licencia Apache 2.0: permite uso comercial sin restricciones, a diferencia de F5-TTS (CC-BY-NC-4.0) o Piper (GPL-3.0 en algunos componentes).
- El tamaño del repositorio en Hugging Face figura como 0.0 GB, lo que puede indicar que los ficheros ONNX se distribuyen por otras vías o que el dato está incompleto; conviene verificar los ficheros reales antes de desplegar.
- Para producción en idiomas distintos del inglés o con requisitos de calidad de estudio, será necesario recurrir a modelos de mayor tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/KingNish/Chotu-TTS
- Repositorio GitHub: https://github.com/KingNish24/chotu-tts
- Paquete PyPI: https://pypi.org/project/chotu-tts/
- Fichero INT8 all-quantized: https://huggingface.co/KingNish/Chotu-TTS-v0.3/blob/main/chotu_tts_v0_3_int8_all.onnx
