# KingNish/Chotu-TTS-v0.3

## Resumen

Chotu-TTS v0.3 es un modelo de síntesis de voz (text-to-speech) ultraligero desarrollado por KingNish, con 792.489 parámetros y un peso cuantizado en INT8 de menos de 1 MB (0,973 MB en el archivo `chotu_tts_v0_3_int8_all.onnx`). Su propuesta principal es ofrecer TTS en streaming de baja latencia (5 ms de TTFA, tiempo hasta el primer audio) ejecutable en un único núcleo de CPU o en WebAssembly, lo que lo sitúa en el segmento de edge AI y aplicaciones de voz en navegador.

El modelo se distribuye en formato ONNX (opset 17) con tres variantes: INT8 completamente cuantizado, INT8 solo en MatMul y FP32 de referencia. Genera audio a 24 kHz e incluye 8 voces integradas y combinables (896 bytes cada una, vector de 224 valores float32), con acentos de inglés estadounidense y británico, tanto masculinas como femeninas.

Su relevancia actual radica en la combinación de tamaño sub-megabyte, licencia Apache 2.0 y capacidad de streaming dúplex (acepta tokens de un LLM y emite audio simultáneamente), lo que elimina el silencio de espera típico de los sistemas TTS basados en acumulación de frases completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de streaming con decodificador XSA (4 bucles, `dec_dim=160`, 4 cabezas) y vocoder ConvNeXt con FFT integrada (n_fft=512, 257 bins) |
| Parametros totales | 792.489 (792K) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; procesa tokens de texto en streaming) |
| Tipos de cuantizacion | INT8 (todo el grafo), INT8 en MatMul, FP32 |
| Idiomas soportados | Inglés (variantes US y UK) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

La arquitectura de v0.3 se describe en la model card como un decodificador de streaming expandido con `dec_dim=160`, 4 cabezas de atención de dimensión 40, 4 bucles de decodificación y un lookahead de 2. La condición de hablante se inyecta mediante FiLM por bloque, tanto en cada bucle XSA del decodificador (K=4) como en los 4 bloques ConvNeXt del vocoder (`film_hidden=16`). El vocoder incorpora una FFT de streaming compacta con ventana sqrt-Tukey COLA exacta y una RFFT/IRFFT radix-16x32 Cooley-Tukey de 14 KB sin dependencias DSP externas. La cuantización INT8 es segura para FFT, preservando la precisión de fase del vocoder dentro de un único archivo ONNX.

No se han publicado en la información disponible detalles sobre el conjunto de datos de entrenamiento, el número de tokens o muestras de audio utilizadas, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se especifica el proceso de destilación o compresión que permitió reducir el modelo a 792K parámetros.

## Capacidades

- Síntesis de voz en inglés (US y UK) a 24 kHz con 8 voces integradas y combinables.
- Streaming dúplex: acepta tokens de texto (por ejemplo, de un LLM) y emite fragmentos de audio de forma continua con 5 ms de TTFA.
- Ejecución en CPU de un solo núcleo con velocidades de hasta 125x tiempo real (variante INT8 MatMul).
- Despliegue en WebAssembly para aplicaciones de navegador.
- Control de hablante mediante vectores de 224 float32 (896 bytes por voz) e inyección FiLM por bloque.
- No soporta tool calling, agentes, visión ni otras modalidades fuera del audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Agentes de voz en tiempo real: el modelo puede conectarse a la salida de tokens de un LLM y emitir audio con 5 ms de TTFA, eliminando la espera de acumulación de frases en asistentes conversacionales.
- Aplicaciones web de accesibilidad: al compilarse a WASM con un peso de 0,95 MB, puede integrarse en el navegador para leer contenido en voz alta sin servidor ni conexión.
- Dispositivos embebidos y edge: con 792K parámetros y ejecución en un solo núcleo de CPU a ~96x RT, es viable en microcontroladores con recursos limitados o Raspberry Pi para avisos y notificaciones habladas.
- Sistemas de atención al cliente telefónica: la latencia de 5 ms y el streaming continuo permiten respuestas naturales en IVR y menús interactivos donde la espera degrada la experiencia.
- Generación de audio para prototipos y pruebas: la licencia Apache 2.0 y el tamaño reducido facilitan la integración en pipelines de CI para generar locuciones de prueba sin coste de GPU.
- Lectura de notificaciones en aplicaciones móviles o de escritorio: el modelo puede ejecutarse localmente en CPU para anunciar alertas y mensajes sin enviar texto a servicios externos.
- Sistemas de navegación y avisos en vehículo: la baja latencia y el consumo mínimo de recursos permiten integrarlo en unidades con CPU limitada para instrucciones habladas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mean UTMOS | 4,348 (rango 4,000-4,469) |
| MCD | 3,28 dB |
| Mel80 L1 | 0,444 |
| F0 RMSE | 19,24 Hz |
| F0 Corr | 0,938 |
| Dynamic Range | 74,31 dB |

| Archivo | Tamano | RTF (CPU) | Velocidad tiempo real |
|---|---|---|---|
| `chotu_tts_v0_3_int8_all.onnx` | 0,973 MB | 0,0104 | ~96x RT |
| `chotu_tts_v0_3_int8_mm.onnx` | 1,282 MB | 0,0080 | 125x RT |
| `chotu_tts_v0_3_fp32.onnx` | 3,223 MB | 0,0111 | ~90x RT |

UTMOS por voz: `af_heart` 4,469; `am_fenrir` 4,469; `am_michael` 4,438; `af_bella` 4,406; `am_adam` 4,375; `bf_emma` 4,312; `bm_lewis` 4,312; `af_nicole` 4,000.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para CPU y WASM, con un peso de 0,95 MB en INT8.
- GPU recomendadas: no aplica; el despliegue objetivo es CPU de un solo núcleo o navegador.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU; el consumo de memoria es inferior a 1 MB para los pesos INT8.
- Opciones de despliegue: ONNX Runtime (CPU y WASM), con optimización de grafo ORT incluida en la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS ONNX).
- Latencia y throughput: 5 ms de TTFA en streaming dúplex; RTF de 0,0080-0,0111 según variante, equivalente a 90x-125x tiempo real en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano desplegable | Streaming | Hardware | Licencia |
|---|---|---|---|---|---|
| Chotu-TTS v0.3 | 792K | 0,95 MB (INT8 ONNX) | Duplex (5 ms TTFA) | CPU un nucleo / WASM | Apache 2.0 |
| KittenTTS-nano (v0.8) | ~15M | ~24 MB (ONNX cuantizado) | Chunk / frase | CPU / WASM | Apache 2.0 |
| Piper VITS (medium) | ~15M-30M | ~63 MB (ONNX por voz) | Nivel de frase | CPU | GPL-3.0 / MIT + por voz |
| Kokoro-82M (ONNX) | 82M | ~92 MB (INT8 ONNX) | Nivel de frase | CPU / WASM / GPU | Apache 2.0 |
| F5-TTS (v1 Base) | ~335M | ~1,35 GB (safetensors) | Flow-matching por chunks | GPU recomendada | CC-BY-NC-4.0 |

Chotu-TTS v0.3 es entre 19 y 100 veces más pequeño que las alternativas de la tabla, a costa de un alcance lingüístico limitado al inglés y de un conjunto de voces fijo.

## Limitaciones y advertencias

- Solo soporta inglés (variantes US y UK); no hay soporte multilingüe ni de castellano.
- Las 8 voces integradas son fijas, aunque combinables; no se documenta clonación de voz ni adaptación a nuevos hablantes.
- Al ser un modelo de 792K parámetros, la naturalidad y prosodia estarán por debajo de modelos de mayor tamaño como Kokoro-82M o F5-TTS en textos complejos.
- No se han publicado detalles sobre sesgos del dataset de entrenamiento ni sobre el proceso de evaluación subjetiva (MOS humano).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que las voces integradas no arrastren restricciones adicionales no documentadas.
- La información de benchmarks se limita a métricas automáticas (UTMOS, MCD, F0); no hay comparativas ciegas con modelos de referencia.
- El repositorio figura con tamaño 0,0 GB en los metadatos de Hugging Face, lo que puede indicar que los pesos se alojan en archivos LFS o en un espacio separado; verificar la disponibilidad real de los archivos antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Demo en Space: https://huggingface.co/spaces/KingNish/Chotu-TTS
- Archivo INT8 completo: https://huggingface.co/KingNish/Chotu-TTS-v0.3/blob/main/chotu_tts_v0_3_int8_all.onnx
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
