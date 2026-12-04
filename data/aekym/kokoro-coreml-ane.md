# aekym/kokoro-coreml-ane

## Resumen

Kokoro-82M folded generator, 7 s bucket, 200-frame rows es un paquete Core ML derivado de Kokoro-82M, el modelo de síntesis de voz (TTS) de 82 millones de parámetros de hexgrad. Lo publica el usuario aekym y no es un modelo completo, sino una reingeniería del generador del decodificador de audio, optimizada para ejecutarse en el Neural Engine (ANE) de los chips Apple Silicon. Concretamente, sustituye al paquete `coreml/kokoro_generator_fold_poly_7s.mlpackage` del proyecto mattmireles/kokoro-coreml (revisión 034f7741), cuyas filas de plegado son de 187 frames.

El problema que aborda es la degradación de calidad del audio que introduce el plegado (fold) en el Neural Engine. Con el paquete original de 187 frames, el audio se desvía del generador sin plegar a lo largo de toda la frase (distancia log-mel de 0,28 a 0,43 por frame de 50 ms) y, sobre todo, justo antes de la segunda costura de fila (hasta 2,3), lo que se percibe como un glitch breve hacia los 4,3 s en frases de 4,6 a 6,1 s. Este paquete reorganiza el plegado en 3 filas de 200 frames con un halo de 8 frames y polinomios Snake en fp16, y mantiene la desviación por debajo de 0,13 en todo momento y por debajo de 0,07 en las costuras, sobre 18 frases de prueba.

Es relevante para quien despliegue TTS de Kokoro en macOS o iOS y necesite inferencia en el Neural Engine sin artefactos audibles, y sirve como pieza intercambiable dentro del pipeline de kokoro-coreml. El modelo base, Kokoro-82M, es un TTS ligero con licencia Apache-2.0; este paquete hereda esa licencia y se distribuye como artefacto Core ML compilable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Generador de Kokoro-82M (decodificador TTS) plegado en 3 filas de 200 frames con halo de 8 frames, polinomios Snake, fp16, para Neural Engine |
| Parámetros totales | 82 M (modelo base Kokoro-82M); parámetros del paquete Core ML no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio de 7 s (bucket de 560 frames) |
| Tipos de cuantización | fp16 (precisión del paquete Core ML); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible (el paquete no declara idiomas; depende de la voz y del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlpackage); `weight.bin` idéntico byte a byte al del paquete de 7 s de kokoro-coreml |

## Arquitectura y entrenamiento

El paquete no entrena nada: es una conversión y reestructuración del generador de Kokoro-82M (commit f3ff3571) mediante kokoro-coreml en el commit 4b9aee6, con torch 2.6.0 y coremltools 8.3.0. El script `scripts/probe_generator_ane_fold.py` genera el paquete con `--core 200 --halo 8 --bucket-frames 560 --mode poly --precision fp16`. La innovación es puramente de geometría de plegado: en lugar de filas de 187 frames, se usan 3 filas de 200 frames de entrada `x_pre`, cada una con 8 frames de halo, y se aplica una aproximación polinómica de la activación Snake. El autor documenta que ampliar el halo en filas de 187 frames (a 16, 24 o 32) no resuelve el problema: la costura se difumina pero el resto del audio sigue igual de desviado.

La interfaz del paquete está fijada: entradas `x_pre` (3, 512, 1, 216), `har` (3, 22, 1, 12965), `ref_s` (1, 256) y las máscaras `sm1`, `zm1` (3, 1, 1, 2160) y `sm2`, `zm2` (3, 1, 1, 12965); salida `logits` (3, 22, 1, 12965). La clase `FoldGeometry` de kokoro-coreml lee filas, core y halo de estas formas y del metadato `kokoro.fold.halo`. No hay datos sobre el corpus de entrenamiento de Kokoro-82M en la información disponible.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de las representaciones internas que produce el resto del pipeline de Kokoro; este paquete cubre solo la etapa de generador.
- Ejecución en el Neural Engine de Apple Silicon con fp16.
- Plegado por filas con halo para procesar frases de hasta 7 s por bucket (560 frames).
- Compatibilidad con la geometría de kokoro-coreml: se puede sustituir el paquete de 7 s original manteniendo las mismas formas de entrada y salida.
- Calidad medida: distancia log-mel ≤ 0,13 frente al generador PyTorch sin plegar, y ≤ 0,07 en las costuras, sobre 18 frases.
- No soporta tool calling, agentes, visión, audio de entrada ni modo de razonamiento: es un componente de inferencia puro.
- Capacidades multilingües: dependen de la voz y del modelo base; no declaradas en este paquete.

## Casos de uso

- TTS local en apps de macOS e iOS: integrar el paquete en un pipeline kokoro-coreml para sintetizar frases de hasta 7 s en el Neural Engine, con menor consumo energético que en GPU o CPU.
- Lectura por voz de notificaciones y correos: frases cortas encajan en el bucket de 7 s y el paquete evita el glitch audible del paquete de 187 frames hacia los 4,3 s.
- Audiolibros y podcasts generados: al reducir la desviación log-mel a ≤ 0,13, el audio es más fiel al generador PyTorch de referencia, lo que importa en contenido largo donde los artefactos se acumulan.
- Sustitución directa en despliegues existentes de kokoro-coreml: al conservar formas de entrada/salida y el mismo `weight.bin`, se puede cambiar el paquete sin tocar el código que consume `FoldGeometry`.
- Evaluación de calidad de conversiones Core ML: sirve como referencia de cómo la geometría de plegado afecta a la fidelidad, útil para quien convierta otros modelos TTS a ANE.
- Asistentes de voz embebidos en dispositivos Apple: inferencia en el Neural Engine con latencia baja y sin depender de servicios en la nube, para respuestas habladas de una o dos frases.
- Pruebas A/B de artefactos de audio: comparar este paquete con el de 187 frames para validar la corrección de costuras antes de publicar una app.

## Benchmarks y rendimiento

El autor reporta métricas de fidelidad frente al generador PyTorch sin plegar, no benchmarks estándar de TTS:

| Métrica | Paquete de 187 frames | Este paquete (200 frames, halo 8) |
|---|---|---|
| Distancia log-mel por frame de 50 ms (media) | 0,28 a 0,43 | ≤ 0,13 |
| Distancia log-mel en costuras | Hasta 2,3 | ≤ 0,07 |
| Artefacto audible | Glitch hacia 4,3 s en frases de 4,6 a 6,1 s | No reportado |
| Frases evaluadas | 18 | 18 |

No se han publicado resultados de benchmarks estándar (MOS, WER, RTF) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Neural Engine de Apple Silicon (Mac con chip M-series); no está pensado para GPU NVIDIA ni CPU genérica.
- VRAM: no aplica; el modelo corre en el ANE con pesos fp16. El tamaño del repo figura como 0,0 GB, por lo que el paquete es pequeño, aunque el tamaño exacto no está disponible.
- GPU recomendadas: no aplica; para Apple Silicon se usa el ANE. En otras plataformas habría que recurrir al modelo base Kokoro-82M en PyTorch.
- Cabe en hardware de consumo: sí, en cualquier Mac o dispositivo Apple con Neural Engine, dado el tamaño de 82 M parámetros del modelo base.
- Opciones de despliegue: Core ML (librería `coreml`), dentro del pipeline de kokoro-coreml; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (aekym/kokoro-coreml-ane) | 82 M (base) | 7 s por bucket | Core ML fp16 | Apache-2.0 | Plegado de 200 frames, halo 8; desviación ≤ 0,13 |
| kokoro-coreml 7 s (mattmireles) | 82 M (base) | 7 s por bucket | Core ML | Apache-2.0 | Plegado de 187 frames; desviación 0,28-0,43 y glitch en costuras |
| hexgrad/Kokoro-82M | 82 M | No disponible | PyTorch (safetensors) | Apache-2.0 | Modelo base sin plegar; referencia de calidad |
| Otros TTS ligeros (p. ej. Piper) | No disponible | No disponible | ONNX | No disponible | No hay datos comparativos en la información disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: solo contiene el generador; necesita el resto del pipeline de kokoro-coreml (tokenizador, predictor de duración, voz `ref_s`) para producir audio.
- Ventana fija de 7 s por bucket: frases más largas requieren segmentación y pueden introducir discontinuidades entre segmentos.
- Solo funciona en el Neural Engine de Apple Silicon; no hay ruta de despliegue documentada para GPU NVIDIA, CPU x86 u otros aceleradores.
- La validación se hizo sobre 18 frases y una voz (`af_heart.pt`); el comportamiento con otras voces o idiomas no está documentado.
- Riesgo de artefactos residuales en costuras con entradas fuera de la distribución de prueba; la desviación medida es una cota empírica, no una garantía.
- Idiomas soportados no declarados; la cobertura lingüística depende del modelo base y de la voz elegida.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Kokoro-82M y de las voces utilizadas.
- El repo figura con 10 descargas y 0 likes, y tamaño 0,0 GB: la comunidad de validación es prácticamente nula, así que conviene probarlo en el caso de uso concreto antes de producción.
- No hay datos publicados de MOS, WER ni latencia; las afirmaciones de calidad son del autor y no han sido replicadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/aekym/kokoro-coreml-ane
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Proyecto kokoro-coreml: https://huggingface.co/mattmireles/kokoro-coreml
- Repositorio kokoro-coreml (script `probe_generator_ane_fold.py`, commit 4b9aee6): no disponible como URL directa en la información proporcionada
- Paper o blog de Kokoro-82M: no disponible en la información proporcionada
