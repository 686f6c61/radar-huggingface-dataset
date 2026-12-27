# extraplus/Chotu-TTS-v0.3

## Resumen

Chotu-TTS v0.3 es un modelo de síntesis de voz (text-to-speech) de tipo extremadamente compacto desarrollado por el usuario extraplus y publicado en Hugging Face bajo el identificador `extraplus/Chotu-TTS-v0.3`. Su propuesta principal es ofrecer TTS en inglés con calidad de voz aceptable (UTMOS medio de 4,348) en un paquete de menos de 1 MB: el checkpoint INT8 completo ocupa 0,973 MB y el modelo tiene 792.489 parámetros. Está exportado a ONNX (opset 17) y pensado para ejecutarse en una sola CPU o incluso en navegador vía WASM.

Su rasgo técnico más distintivo es la inferencia en streaming duplex: acepta tokens de un LLM de entrada y emite audio a 24 kHz de salida de forma continua, con un TTFA (tiempo hasta el primer audio) de unos 5 ms en CPU, lo que elimina la espera típica de los sistemas TTS que almacenan frases enteras antes de sintetizar. En velocidad de ejecución alcanza hasta 125x tiempo real en CPU con el build INT8 de MatMul (`chotu_tts_v0_3_int8_mm.onnx`, RTF 0,0080).

Es relevante ahora porque compite en una franja de mercado muy concreta —TTS de borde (edge), asistentes de voz en local, agentes conversacionales de baja latencia y aplicaciones embebidas— donde los modelos de 82M como Kokoro o los Piper de 15-30M ocupan 24-92 MB. Chotu-TTS v0.3 reduce el tamaño desplegable en uno o dos órdenes de magnitud manteniendo una calidad UTMOS comparable a modelos mucho mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal específica de TTS con decoder de streaming expandido (`dec_dim=160`, `dec_heads=4`, `head_dim=40`, `dec_loops=4`, `dec_lookahead=2`), bucles Decoder XSA (`K=4`) con condicionamiento FiLM por bloque, vocoder y streaming duplex; exportado a ONNX Opset 17 a 24 kHz |
| Parametros totales | 792.489 (792K según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo opera sobre tokens de texto de entrada en streaming; no se especifica ventana de contexto) |
| Tipos de cuantizacion | INT8 all-quantized (`chotu_tts_v0_3_int8_all.onnx`), INT8 MatMul (`chotu_tts_v0_3_int8_mm.onnx`) y FP32 de referencia (`chotu_tts_v0_3_fp32.onnx`) |
| Idiomas soportados | Inglés (`en`), con acentos US y UK en las voces integradas |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17); ficheros `.onnx` y voces en `.bin` (224 x float32, 896 B por voz) |

## Arquitectura y entrenamiento

La model card describe un decoder de streaming expandido con `dec_dim=160`, 4 cabezas de atención de dimensión 40, `dec_loops=4` y `dec_lookahead=2`, con condicionamiento de hablante FiLM inyectado en cada bloque y en cada bucle Decoder XSA (`K=4`) y en el vocoder. El modelo genera audio a 24 kHz y se exporta a ONNX Opset 17, con varios builds cuantizados a INT8 junto a un build FP32 de referencia de 3,223 MB. El diseño está optimizado para streaming duplex: recibe tokens del LLM y produce chunks de audio simultáneamente, con 5 ms de TTFA en CPU.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO o ajuste por preferencias. Tampoco se especifica la arquitectura exacta (transformer, híbrida o específicamente diseñada para TTS); los indicios de la model card apuntan a un modelo propio de tamaño muy reducido con decoder autorregresivo/streaming y vocoder, pero los detalles completos están en el repositorio de GitHub `KingNish24/chotu-tts`, fuera de la información proporcionada. Incluye 8 voces integradas mezclables, cada una de 896 B (224 x float32).

## Capacidades

- Síntesis de voz en inglés a 24 kHz con streaming duplex (tokens de LLM de entrada, audio de salida simultáneo).
- TTFA de aproximadamente 5 ms en CPU, lo que permite alimentar agentes de voz en tiempo real sin búfer de frase.
- Velocidad de CPU de hasta 125x tiempo real (build INT8 MatMul) y ~96x RT (build INT8 all-quantized).
- 8 voces integradas y combinables: `af_heart`, `af_bella`, `af_nicole` (US femenino), `am_fenrir`, `am_michael`, `am_adam` (US masculino), `bf_emma` (UK femenino) y `bm_lewis` (UK masculino).
- Ejecución en CPU sin GPU y en navegador vía WebAssembly.
- Ejecución sobre ONNX Runtime (modelo exportado a ONNX Opset 17).
- No es un modelo de generación de texto: no cubre razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente. Su función es convertir texto (o tokens de texto) en audio.

## Casos de uso

- Asistentes de voz locales en agentes conversacionales: el modelo consume tokens del LLM en streaming y devuelve audio de forma simultánea con 5 ms de TTFA, eliminando el silencio entre frase y frase en un agente de voz en tiempo real.
- Aplicaciones web en el navegador: al soportar ejecución WASM y ONNX, se puede integrar un TTS en una aplicación front-end sin servidor ni conexión a API, útil para lectores de pantalla, tutoriales interactivos o interfaces de accesibilidad.
- Dispositivos embebidos de borde (Raspberry Pi, microcontroladores con CPU): el paquete inferior a 1 MB cabe en memoria de dispositivos con recursos muy limitados donde un modelo de 24-92 MB no es viable.
- Kioscos y cajas interactivas de atención al público: la latencia de 5 ms y la ejecución en un solo núcleo de CPU permiten respuestas habladas instantáneas en hardware modesto y sin GPU.
- Generación de audio de notificaciones y avisos en local: con 8 voces integradas y mezcla posible, se pueden generar locuciones de avisos, promociones o instrucciones sin depender de servicios TTS en la nube.
- Pruebas y prototipado de pipelines de voz: por su tamaño (0,97 MB) y su API de streaming, resulta adecuado para integrar en prototipos de agentes de voz con `pip install chotu-tts` antes de pasar a modelos mayores si hace falta más calidad.
- Lectura de contenido dinámico en aplicaciones offline: transcripción de texto generado por LLM o por reglas en entornos sin red, con consumo de CPU mínimo por sesión.

## Benchmarks y rendimiento

La model card publica una comparativa interna y métricas de calidad y velocidad, no benchmarks estándar tipo MMLU o HumanEval (que no aplican a un modelo TTS).

Rendimiento por archivo ONNX:

| Archivo | Tamano | RTF (CPU) | Velocidad tiempo real |
|---|---:|---:|---:|
| `chotu_tts_v0_3_int8_all.onnx` | 0,973 MB | 0,0104 | ~96x RT |
| `chotu_tts_v0_3_int8_mm.onnx` | 1,282 MB | 0,0080 | 125x RT |
| `chotu_tts_v0_3_fp32.onnx` | 3,223 MB | 0,0111 | ~90x RT |

Métricas de calidad:

| Mean UTMOS | MCD | Mel80 L1 | F0 RMSE | F0 Corr | Dynamic Range |
|---:|---:|---:|---:|---:|---:|
| 4,348 (rango 4,000-4,469) | 3,28 dB | 0,444 | 19,24 Hz | 0,938 | 74,31 dB |

UTMOS por voz:

| Voz | Acento / género | UTMOS |
|---|---|---:|
| `af_heart` | US femenino | 4,469 |
| `am_fenrir` | US masculino | 4,469 |
| `am_michael` | US masculino | 4,438 |
| `af_bella` | US femenino | 4,406 |
| `am_adam` | US masculino | 4,375 |
| `bf_emma` | UK femenino | 4,312 |
| `bm_lewis` | UK masculino | 4,312 |
| `af_nicole` | US femenino | 4,000 |

## Requisitos de hardware

- VRAM: no requiere GPU. El modelo corre en CPU; el fichero INT8 completo ocupa 0,973 MB en disco y en memoria, y el FP32 de referencia, 3,223 MB.
- GPU: no es necesaria. La model card reporta entre 90x y 125x tiempo real únicamente sobre CPU, por lo que cualquier GPU sobra para esta carga.
- Consumer GPU: irrelevante; el caso de uso es CPU y WASM. Cabe en cualquier dispositivo con CPU (incluidos Raspberry Pi o navegador).
- Despliegue: ONNX Runtime (formato de exportación ONNX Opset 17), entornos WASM para navegador, paquete Python `chotu-tts` instalable vía `pip install chotu-tts`.
- Latencia y throughput: TTFA de aproximadamente 5 ms en CPU; RTF de 0,0080 (125x RT) con INT8 MatMul, 0,0104 (96x RT) con INT8 all-quantized y 0,0111 (~90x RT) con FP32.

## Comparativa con modelos similares

La model card incluye una comparativa con otros TTS open source:

| Modelo | Parametros | Tamano desplegable | Streaming | Hardware | Licencia |
|---|---:|---:|---|---|---|
| Chotu-TTS v0.3 | 792K | 0,95 MB (INT8 ONNX) | Duplex (token-in / audio-out, 5 ms TTFA) | Un núcleo de CPU (hasta 125x RT) / WASM | Apache 2.0 |
| KittenTTS-nano (v0.8) | ~15M | ~24 MB (ONNX cuantizado) | Por trozos / frase | CPU / WASM | Apache 2.0 |
| Piper VITS (medium) | ~15M-30M | ~63 MB (ONNX por voz) | A nivel de frase | CPU | GPL-3.0 / MIT + por voz |
| Kokoro-82M (ONNX) | 82M | ~92 MB (INT8 ONNX) | A nivel de frase | CPU / WASM / GPU | Apache 2.0 |
| F5-TTS (v1 Base) | ~335M | ~1,35 GB (safetensors) | Flow-matching por trozos | GPU recomendada | CC-BY-NC-4.0 |

Frente a KittenTTS-nano y Kokoro-82M, Chotu-TTS v0.3 es entre 25 y 95 veces más pequeño y ofrece streaming duplex con TTFA de 5 ms frente a streaming por frase o por trozos. Piper usa licencias GPL-3.0 o MIT por voz, mientras que Chotu-TTS v0.3 es Apache 2.0. F5-TTS es de dos a tres órdenes de magnitud mayor y con licencia no comercial (CC-BY-NC-4.0).

## Limitaciones y advertencias

- Solo soporta inglés. No se declaran otros idiomas, por lo que no es apto para castellano u otras lenguas sin un modelo distinto.
- Calidad de voz en el rango UTMOS 4,000-4,469: la voz `af_nicole` baja a 4,000 y puede ser audiblemente inferior al resto. No es un TTS de calidad de estudio.
- Riesgo de alucinación de audio y errores de pronunciación: no se documentan mecanismos de control por fonema ni soporte de SSML en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar atribución y avisos de licencia del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-27: no hay evidencia pública de uso ni de estabilidad en producción.
- El repositorio de Hugging Face aparece con tamaño de 0,0 GB, aunque la model card menciona ficheros ONNX de 0,973-3,223 MB: conviene verificar que los pesos están realmente disponibles antes de integrarlo.
- La model card enlaza ficheros y demos bajo el usuario `KingNish`, mientras que el ID del repositorio es `extraplus/Chotu-TTS-v0.3`. Hay que verificar qué rutas están accesibles en la práctica.
- No se documentan los datos de entrenamiento ni el tamaño del dataset, por lo que no se puede evaluar el riesgo de sesgos de voces o de contenido.
- Sin soporte de clonación de voz personalizada ni de voces fuera de las 8 integradas, salvo que se combinen las voces existentes.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/extraplus/Chotu-TTS-v0.3
- Ficha referenciada en la model card: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Demo en Space: https://huggingface.co/spaces/KingNish/Chotu-TTS
- Código en GitHub: https://github.com/KingNish24/chotu-tts
- Paquete en PyPI: https://pypi.org/project/chotu-tts/
- Checkpoint INT8 all-quantized: https://huggingface.co/KingNish/Chotu-TTS-v0.3/blob/main/chotu_tts_v0_3_int8_all.onnx
