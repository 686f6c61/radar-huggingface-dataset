# mweinbach1/cohere-transcribe-2.0-nano-coreai-lut-mixed

## Resumen

Cohere Transcribe 2.0 Nano — Apple Core AI (Mixed 4/6-bit LUT) es una conversion del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano (450M parametros) al formato nativo `.aimodel` de Apple Core AI, realizada por el usuario mweinbach1. El objetivo es ejecutar ASR de forma nativa en GPU de Apple Silicon mediante un runtime en Swift 6 + Core AI + Metal, sin dependencias de Python ni PyTorch en tiempo de ejecucion.

El bundle pesa 291 MB (3,23 veces mas pequeno que FP16) gracias a una cuantizacion mixta 4/6-bit con LUT k-means por canal agrupado, y se divide en tres grafos: encoder (196,34 MB), decoder (78,06 MB) y cabecera de alineamiento (16,47 MB). Soporta 14 idiomas, deteccion automatica de idioma, marcas de tiempo a nivel de palabra cada 10 ms y streaming de tokens en tiempo real.

Su relevancia radica en que demuestra que un modelo ASR de 450M puede correr a 191,7x tiempo real en un M3 Ultra (52,3 ms para 10,02 s de audio) con un throughput de decodificacion de 1.041 tok/s y un tiempo de carga en cache de 0,25 s. Es una pieza orientada a aplicaciones macOS/iOS que necesiten transcripcion local, privada y de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer + decoder autoregresivo con KV-cache (GQA, atencion cruzada), cabecera CTC de alineamiento |
| Parametros totales | 450M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 4/6-bit, LUT k-means por canal agrupado (`coreai-opt`) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14) + deteccion automatica |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aimodel` (Apple Core AI); encoder 196,34 MB, decoder 78,06 MB, alignment 16,47 MB; total 291 MB |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR con encoder FastConformer y decoder autoregresivo. La conversion a Core AI aplica varias optimizaciones de grafo: proyecciones QKV fusionadas, SwiGLU `gate_up_proj` fusionado, `BatchNorm1d` plegado en `Conv1d` depthwise, `Conv1d(k=1)` convertido a `nn.Linear`, `cross_kv_proj` en un unico GEMM para todas las capas, y externalizacion de `coreai.rms_norm` y `coreai.rope`. El decoder usa KV-cache en sitio mediante `coreai.slice_update` sobre estados `key_cache`/`value_cache`, con FlashAttention compuesto (`scaled_dot_product_attention`) para self-attention causal GQA y atencion cruzada, y LM head que solo procesa el ultimo token (`[1, 1, 16384]`).

La cabecera de alineamiento (`alignment.aimodel`) combina una cabeza CTC de marcas de tiempo a 80 ms con una CNN de fronteras de palabra a 10 ms en float32, lo que permite alineamiento forzado independiente. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Transcripcion automatica del habla en 14 idiomas con deteccion automatica de idioma.
- Marcas de tiempo a nivel de palabra cada 10 ms.
- Modos de salida `verbatim` y `clean` (transcripcion literal frente a normalizada).
- Alineamiento forzado independiente mediante el grafo `alignment.aimodel`.
- Streaming de tokens en tiempo real.
- Ejecucion nativa en GPU de Apple Silicon (Metal) sin Python ni PyTorch en runtime.
- API Swift Package Manager (`CohereTranscriber`) y CLI (`cohere-transcribe`).

## Casos de uso

- Transcripcion local en macOS/iOS: integrar el bundle en una app nativa mediante el paquete Swift para transcribir audio sin enviar datos a la nube, aprovechando los 291 MB y la carga en cache de 0,25 s.
- Subtitulado con marcas de tiempo: usar la cabecera de alineamiento a 10 ms para generar subtitulos SRT/VTT sincronizados a nivel de palabra en 14 idiomas.
- Dictado por voz en tiempo real: el streaming de tokens y los 1.041 tok/s de throughput permiten retroalimentacion casi instantanea en editores de texto o asistentes.
- Analisis de reuniones y llamadas: transcribir grabaciones con el modo `clean` para actas legibles y el modo `verbatim` para auditoria fiel.
- Procesamiento por lotes en servidores Apple: desplegar en Mac Studio/Mac Pro con M3 Ultra para transcribir grandes volumenes a 191,7x tiempo real.
- Indexacion y busqueda de audio: generar transcripciones con marcas de tiempo para alimentar motores de busqueda o sistemas RAG sobre contenido hablado.
- Accesibilidad: subtitulado en vivo en apps de videoconferencia o contenido multimedia en dispositivos Apple.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocidad M3 Ultra (Swift + Metal) | 191,7x tiempo real (52,3 ms en 10,02 s de audio) |
| Velocidad con marcas de tiempo 10 ms | 178,5x tiempo real (56,1 ms) |
| Throughput de decodificacion | 1.041 tok/s |
| Tiempo de carga (cache) | 0,25 s |
| Tamano total | 291 MB (3,23x menor que FP16) |

No se han publicado resultados de benchmarks de calidad (WER, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio: 291 MB en disco; el modelo cabe holgadamente en memoria unificada de cualquier Apple Silicon.
- GPU: optimizado para Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra); los datos de rendimiento corresponden a M3 Ultra.
- Requiere macOS 27+ o iOS 27+ con Apple Core AI.
- No esta pensado para GPU NVIDIA/AMD ni para CUDA.
- Despliegue: Swift Package Manager o CLI `cohere-transcribe` del repositorio `cohere-whisper-coreai`; no usa vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 52,3 ms para 10,02 s de audio sin marcas de tiempo; 56,1 ms con marcas de tiempo de 10 ms (M3 Ultra).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Core AI LUT) | 450M | 14 | `.aimodel` | Apache-2.0 | Optimizado para Apple Silicon, 191,7x RT en M3 Ultra |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 450M | 14 | safetensors (PyTorch) | Apache-2.0 | Modelo base sin cuantizar; requiere PyTorch |
| Whisper large-v3 | 1.550M | ~99 | safetensors, GGUF, etc. | MIT | Mayor cobertura de idiomas, mayor tamano |

No se dispone de datos de calidad (WER) para comparar el rendimiento de transcripcion entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con macOS 27+/iOS 27+ y Apple Core AI; no es portable a otras plataformas.
- La cuantizacion mixta 4/6-bit puede degradar la precision de transcripcion frente al modelo FP16 original; no se aportan datos de WER comparativos.
- Conversion de terceros (mweinbach1), no oficial de CohereLabs; el soporte y mantenimiento dependen del autor.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su comportamiento en audio ruidoso, acentos o dominios especializados.
- Riesgo de alucinacion inherente a modelos ASR autoregresivos en segmentos de silencio o audio de baja calidad.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base upstream.

## Enlaces

- Hugging Face: https://huggingface.co/mweinbach1/cohere-transcribe-2.0-nano-coreai-lut-mixed
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio del runtime: https://github.com/mweinbach/cohere-whisper-coreai
