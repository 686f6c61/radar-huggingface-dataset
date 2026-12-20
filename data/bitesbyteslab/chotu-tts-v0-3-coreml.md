# BitesBytesLab/Chotu-TTS-v0.3-CoreML

## Resumen

Chotu-TTS v0.3 CoreML es una conversión on-device del modelo de síntesis de voz KingNish/Chotu-TTS-v0.3, publicada por BitesBytesLab. Se trata de un TTS en inglés de 806K parámetros que genera audio a 24 kHz en modo streaming y ofrece 8 voces combinables. El artefacto principal es un único `MLProgram` multifunción en FP32 (`encode`, `decode`, `vocode`) empaquetado como `ChotuTTS.mlmodelc` de 3,25 MB, diseñado para el runtime `Accelerate.BNNSGraph` de Apple en iOS 18+ y macOS 15+.

Su relevancia radica en la eficiencia extrema: ejecuta las tres etapas neuronales en 1,015 ms por fragmento de 400 ms de audio (394× tiempo real) en un solo núcleo de CPU Apple Silicon, sin cuantización (FP32 puro) y con paridad numérica frente a PyTorch FP32 de 125,7–200,0 dB SNR. Esto lo hace adecuado para TTS embebido en dispositivos Apple sin GPU dedicada ni acceso a red.

No es un modelo nuevo entrenado desde cero, sino un port optimizado del modelo base de KingNish, con decisiones arquitectónicas orientadas a eliminar formas dinámicas, reducir latencia y evitar deriva numérica en streams largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal en tres etapas (encode, decode, vocode) con KV cache deslizante; empaquetado como CoreML `MLProgram` multifunción |
| Parametros totales | 806K |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante con KV cache de 624 KB; verificado hasta `dec_pos = 25.000` (>5 minutos de audio) |
| Tipos de cuantizacion | FP32 puro (sin cuantización) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML (`ChotuTTS.mlmodelc`, `ChotuTTS.mlpackage`), tablas DSP en `.npz`, voces en `.bin` float32 LE, vocabulario en JSON |

## Arquitectura y entrenamiento

El modelo base es un TTS en inglés de 806K parámetros con salida a 24 kHz y 8 voces combinables. La conversión CoreML reorganiza el grafo original en tres funciones estáticas (`encode`, `decode`, `vocode`) dentro de un único `.mlmodelc`, eliminando las formas dependientes de datos que el grafo ONNX original generaba mediante `CumSum → Range` y slicing intermedio. El regulador de longitud, el recorte `commit_frames` y el postprocesado DSP se ejecutan en el host.

Decisiones técnicas destacables: KV cache estrictamente en 4D (624 KB totales), con actualización de ventana deslizante en host para evitar problemas de `MLState` en `BNNSGraph`; generador de armónicos glotales, bancos de ruido/creak, RFFT/IRFFT de 512 puntos (`vDSP.FFT`) y OLA sqrt-Tukey (`hop=300`, `tail=212`) movidos al host; acumulación de fase en FP64 para eliminar deriva de `2π` en streams largos; y precomputación de RoPE `cos/sin` en FP64→FP32 fuera del modelo. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Síntesis de voz en inglés a 24 kHz en modo streaming.
- 8 voces oficiales combinables (`af_heart`, `af_bella`, `af_nicole`, `am_adam`, `am_fenrir`, `am_michael`, `bf_emma`, `bm_lewis`), con vectores de voz de 224 dimensiones en float32.
- Vocabulario IPA de 179 fonemas (`<BOS>=0`, `<EOS>=0`, `pad=178`).
- Ejecución on-device en Apple Silicon (iOS 18+, macOS 15+) mediante `Accelerate.BNNSGraph` en CPU, sin ANE ni GPU.
- Streaming de baja latencia: 1,015 ms por fragmento de 400 ms de audio.
- Sin soporte de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (no es un LLM).
- Sin capacidades multilingües: solo inglés.

## Casos de uso

- Lectura de notificaciones y accesibilidad en iOS/macOS: el modelo cabe en 3,25 MB y se ejecuta en CPU sin red, por lo que puede integrarse en apps de lectura de pantalla o VoiceOver con latencia de milisegundos por fragmento.
- Asistentes de voz embebidos sin conexión: al generar 400 ms de audio en 1,015 ms en un solo núcleo, es viable en dispositivos con recursos limitados y sin acceso a servidores.
- Audiolibros y podcasts generados localmente: la verificación de deriva hasta `dec_pos = 25.000` (>5 minutos) permite streams continuos sin degradación numérica apreciable.
- Sistemas de navegación y avisos en vehículo o wearables Apple: el bajo consumo y la ausencia de dependencia de red encajan con entornos de conectividad intermitente.
- Prototipado de interfaces conversacionales en macOS: la API `BNNSGraph` con cero asignaciones de heap simplifica la integración en apps Swift nativas.
- Generación de voces personalizadas combinando los 8 vectores oficiales: útil para demos, pruebas A/B de locuciones o contenido educativo con múltiples personajes.
- Evaluación de pipelines TTS en edge AI: sirve como referencia de portabilidad CoreML de modelos pequeños con paridad numérica verificada frente a PyTorch.

## Benchmarks y rendimiento

| Funcion | Fragmento tipico (C=16, T_dec=64, T_voc=32 = 400 ms) | Cambio dinamico (C=12, T_dec=48, T_voc=24 = 300 ms) | Workspace |
|---|---:|---:|---:|
| `encode` | 0,156 ms | 0,136 ms | 97,5 KB |
| `decode` | 0,738 ms | 0,612 ms | 523,0 KB |
| `vocode` | 0,121 ms | 0,104 ms | 235,0 KB |
| Total neuronal | 1,015 ms (394× RT) | 0,852 ms (352× RT) | 855,5 KB |

Compilación en frío de las tres funciones: 54,92 ms (19,0 + 19,6 + 16,4 ms).

Paridad tensorial frente a PyTorch FP32 (chunk 1 en caliente):

| Funcion | Tensor de salida | SNR | max_abs |
|---|---|---:|---:|
| `encode` | `enc_hidden` / `dur_raw` / `enc_k_new` / `enc_v_new` | 126,80 / 130,65 / 132,34 / 130,37 dB | ≤ 3,8e-5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU mediante `BNNSGraph` con 855,5 KB de workspace total y 624 KB de KV cache.
- GPU recomendadas: no requiere GPU; está diseñado para CPU de Apple Silicon (P-core).
- Cabe en cualquier dispositivo Apple Silicon con iOS 18+ o macOS 15+; el artefacto pesa 3,25 MB.
- Opciones de despliegue: `Accelerate.BNNSGraph` (runtime nativo), CoreML (`MLProgram`), integración en apps Swift; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 1,015 ms por 400 ms de audio (394× tiempo real) en un solo núcleo; 0,852 ms en el caso dinámico de 300 ms (352× RT).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chotu-TTS v0.3 CoreML (este) | 806K | Streaming, verificado hasta `dec_pos = 25.000` | 1,015 ms / 400 ms audio (394× RT) en CPU Apple Silicon | Apache 2.0 | Hugging Face, CoreML |
| KingNish/Chotu-TTS-v0.3 (base) | 806K | Streaming, 24 kHz, 8 voces | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Alternativas TTS edge (p. ej. Piper, Kokoro) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia directo es el modelo base KingNish/Chotu-TTS-v0.3, del que este port hereda arquitectura, voces y licencia.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Es un modelo TTS, no un LLM: no ofrece razonamiento, tool calling, agentes ni visión.
- El repositorio tiene 0,0 GB de tamaño reportado y 1 descarga, lo que sugiere un artefacto recién publicado y sin validación comunitaria amplia.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base KingNish/Chotu-TTS-v0.3.
- El modelo está acoplado a iOS 18+ y macOS 15+; no es portable a otras plataformas sin reconversión.
- No se dispone de información sobre sesgos, calidad subjetiva de las voces ni evaluación MOS en la documentación proporcionada.
- El rendimiento reportado corresponde a pruebas del autor; no hay benchmarks independientes publicados.
- Riesgo de alucinación no aplica en el sentido de LLM, pero la calidad de la síntesis depende de la corrección del vocabulario IPA y de las tablas DSP del host.

## Enlaces

- Hugging Face: https://huggingface.co/BitesBytesLab/Chotu-TTS-v0.3-CoreML
- Modelo base: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Muestras de audio: https://huggingface.co/BitesBytesLab/Chotu-TTS-v0.3-CoreML/resolve/main/samples/af_heart_coreml.wav y https://huggingface.co/BitesBytesLab/Chotu-TTS-v0.3-CoreML/resolve/main/samples/am_fenrir_coreml.wav
- Referencias citadas en la model card: WWDC24 Session 10211 y WWDC25 Session 276 (runtime `BNNSGraph` de Apple)
