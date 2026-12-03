# 8q0sb/kokoro-multilingual-one-voice

## Resumen

Kokoro-multilingual-one-voice es un checkpoint de síntesis de voz (TTS) derivado por fine-tuning de `hexgrad/Kokoro-82M`, publicado por el usuario 8q0sb. Su objetivo es que un único timbre (el voice pack `af_heart`) hable inglés, mandarín, japonés y coreano manteniendo las invariantes arquitectónicas del modelo original: G2P determinista, alineamiento monotónico no autorregresivo y compilación nativa a TensorRT 11 en FP16. Frente al Kokoro original, que solo cubría inglés, este checkpoint extiende el vocabulario de tokens fonéticos de 114 a 126 tokens activos sobre la misma tabla de 178 IDs, sin añadir capas adaptadoras ni wrappers.

La relevancia técnica está en el enfoque de "code-switching" real: en lugar de entrenar cuatro modelos o cambiar de voz por idioma, se asignan doce IDs libres del vocabulario stock a etiquetas de span de idioma (`Ⓐ`, `Ⓩ`, `Ⓙ`, `Ⓚ`) y a fonemas CJK que Kokoro no representaba (downstep japonés `ꜜ`, consonantes fortis coreanas `ㅃ ㄸ ㄲ ㅆ ㅉ`, coda no liberada `̚` y tono neutro mandarín `˧`). El resultado es un checkpoint "drop-in" que `KokoroModelLoader` carga con `strict=True`.

El modelo es pequeño (82M parámetros) y se distribuye bajo licencia Apache 2.0, lo que lo hace apto para despliegue en producción con latencia baja. El repo ocupa 53,3 GB, lo que sugiere que incluye artefactos compilados de TensorRT además de los pesos, y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 + ISTFTNet (no autorregresiva, alineamiento monotónico por duración) |
| Parametros totales | 82M (heredados de Kokoro-82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por fragmentos; el pipeline divide fonemas en chunks de contexto) |
| Tipos de cuantizacion | FP16 (compilación TensorRT 11); otras cuantizaciones no disponibles |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint nativo Kokoro (`.pt`), artefactos TensorRT; safetensors/GGUF no disponibles |
| Frecuencia de muestreo | 24 kHz |
| Vocabulario de tokens | 178 IDs totales, 126 activos (114 stock + 12 nuevos) |
| Voice pack | `af_heart.pt` (stock, voz única) |
| Modelo base | hexgrad/Kokoro-82M |
| Libreria | tensorrt |
| Tamano del repo | 53,3 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Kokoro-82M: un modelo acústico StyleTTS2 con decoder ISTFTNet, no autorregresivo, que predice duraciones monotónicas a partir de una secuencia de fonemas y sintetiza la onda a 24 kHz. La entrada pasa por un frontend G2P explícito (`NativeMultilingualG2P` en `kokoro/g2p.py`) que se activa automáticamente cuando `is_multilingual_vocab(vocab)` es cierto, preservando el `misaki.MultilingualG2P` stock para artefactos de 114 tokens. El checkpoint conserva exactamente los cinco submódulos nativos (`bert`, `bert_encoder`, `text_encoder`, `predictor`, `decoder`) sin capas adaptadoras.

El entrenamiento se realizó sobre el dataset `8q0sb/kokoro-multilingual-one-voice` y aplica inicialización en caliente de los doce tokens nuevos a partir de medias de filas existentes (por ejemplo, `ꜜ` se inicializa desde el token `↓` y las fortis coreanas desde sus consonantes lenis correspondientes). Se aplica un 50% de dropout de la etiqueta `Ⓐ` en enunciados ingleses para que el modelo funcione tanto con inglés sin etiquetar como con inglés etiquetado en texto mixto. El pipeline (`TextFrontend.split_phonemes_to_context`) evita dejar una etiqueta de idioma huérfana al final de un chunk y la reemite al inicio del siguiente. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz multilingüe en inglés, mandarín, japonés y coreano con un único timbre (`af_heart`).
- Code-switching intra-frase: cambios de script entre EN y CJK gestionados mediante etiquetas de span (`Ⓐ Ⓩ Ⓙ Ⓚ`) emitidas en las transiciones de escritura.
- Representación fonológica CJK nativa: tonos léxicos mandarín T1–T5 (`→ ↗ ↓ ↘ ˧`), pitch accent japonés con downstep `ꜜ` y geminadas moraicas (`ʔ`), y contraste triple de oclusivas coreanas (lenis / aspirada / fortis) más coda no liberada `̚`.
- Normalización de texto técnico en inglés: identificadores alfanuméricos (`FP16`, `RTX 3080`, `PyTorch 2.6`, `Python 3.12`), URLs y puertos (`localhost:8080`), símbolos (`C++`, `C#`, `F#`, `.NET`, `Node.js`), acrónimos (`HTTP 404` → "four oh four", `CUDA`, `JSON`, `TensorRT`, `YAML`, `TOML`, `ONNX`), unidades (`48kHz`, `100GB/s`, `28ms`, `10GB`), versiones (`v1.2.3`), IPv4 y moneda/porcentaje (`$49.99`, `99.9%`).
- Expansión numérica y de moneda en mandarín (`cn2an` más fallback en Python puro) y en japonés (numerales árabes, decimales, porcentajes y moneda vía `pyopenjtalk` o `fugashi` + UniDic).
- Composición de Jamo coreano en NFC y resolución de cláusulas Han+Kana para aislar gramática mandarina dentro de texto mixto ZH↔JA.
- Compilación nativa a TensorRT 11 FP16 con CUDA graphs mediante `kokoro.compile.compile_artifact`.
- No se documenta soporte de tool calling, agentes ni otras modalidades (visión, audio de entrada).

## Casos de uso

- Asistentes de voz multilingües: un único timbre puede atender a usuarios en inglés, mandarín, japonés y coreano sin cambiar de voz al cambiar de idioma, lo que simplifica la identidad de marca en productos internacionales.
- Lectura de documentación técnica: la normalización específica de identificadores, versiones, URLs y unidades permite leer en voz alta manuales de ingeniería (`RTX 3080`, `v1.2.3`, `100GB/s`) sin deletrear mal los tokens.
- Audiolibros y contenido educativo con code-switching: textos que mezclan inglés con citas en CJK se sintetizan con etiquetas de span que preservan la pronunciación nativa de cada segmento.
- Localización de vídeo y pódcast: al mantener una sola voz entre idiomas, se pueden generar pistas dobladas en EN/ZH/JA/KO coherentes con el locutor original.
- Sistemas de navegación y avisos en dispositivos embebidos: con 82M parámetros y compilación TensorRT FP16, el modelo es candidato para inferencia de baja latencia en hardware con GPU modesta.
- Atención al cliente automatizada por voz: conversaciones multi-turno en las que el usuario alterna idiomas dentro de la misma frase se gestionan con el mismo checkpoint y voice pack.
- Accesibilidad: lectura de pantalla para usuarios que mezclan terminología inglesa dentro de frases en japonés o coreano, con resolución de cláusulas Han+Kana para no romper palabras japonesas puras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 82M parámetros en FP16 el peso de los pesos ronda los 164 MB, pero el repo de 53,3 GB incluye artefactos TensorRT cuyo consumo no se detalla.
- GPU recomendadas: no disponible; la compilación está orientada a TensorRT 11 FP16, lo que implica GPU NVIDIA compatible con dicha versión.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de parámetros, pero no se confirma en la información disponible.
- Opciones de despliegue: runtime TensorRT 11 FP16 con CUDA graphs vía `kokoro.compile.compile_artifact`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto/entrada | Licencia | Notas |
|---|---|---|---|---|---|
| kokoro-multilingual-one-voice | 82M | en, zh, ja, ko | fonemas por chunks | Apache 2.0 | Voz única, code-switching, TensorRT FP16 |
| hexgrad/Kokoro-82M (base) | 82M | en | fonemas por chunks | Apache 2.0 | Solo inglés, vocabulario de 114 tokens activos |
| Otros TTS multilingües | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El modelo degrada de forma determinista en la frontera G2P/vocabulario ante texto arbitrario, URLs, identificadores o cadenas de símbolos: no "alucina" habla, pero puede producir silencio o saltos.
- Solo cubre cuatro idiomas (en, zh, ja, ko); cualquier otro idioma no está soportado.
- Una única voz (`af_heart`): no hay variedad de hablantes ni control de estilo más allá de lo que permita el voice pack stock.
- El repo es muy grande (53,3 GB) por los artefactos TensorRT; el despliegue requiere toolchain TensorRT 11 y GPU NVIDIA compatible.
- No se documentan sesgos concretos ni tasas de alucinación; al ser TTS determinista, el riesgo principal es de pronunciación incorrecta en casos límite, no de contenido inventado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia del dataset de fine-tuning `8q0sb/kokoro-multilingual-one-voice` antes de un despliegue en producción.
- Sin descargas registradas y con solo 2 likes en el momento de la consulta: madurez y validación comunitaria limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/8q0sb/kokoro-multilingual-one-voice
- Dataset de fine-tuning: https://huggingface.co/datasets/8q0sb/kokoro-multilingual-one-voice
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
