# mlboydaisuke/VoxCPM2-CoreAI

## Resumen

VoxCPM2-CoreAI es la conversión a Apple Core AI del modelo de síntesis de voz OpenBMB VoxCPM2 (2B), publicada por el desarrollador independiente mlboydaisuke. Se trata de un TTS de difusión sin tokenizador que combina un LM texto-semántico MiniCPM4 de 28 capas, un LM acústico residual de 8 capas y una cabeza de difusión flow-matching LocDiT de 12 capas, todo decodificado por un AudioVAE a 48 kHz. El resultado es un modelo que corre íntegramente en dispositivo (iPhone y Mac), sin conexión de red, empaquetado en cinco bundles `.aimodel` más proyecciones auxiliares en el host.

La relevancia actual del modelo reside en su formato: Core AI es el runtime ML en dispositivo de Apple en iOS 27 y macOS 27, sucesor de Core ML, que exporta modelos PyTorch a bundles `.aimodel` ejecutables sobre GPU o Neural Engine. Esta conversión demuestra que un TTS de 2B con difusión puede ejecutarse en hardware móvil de Apple con un factor de tiempo real (RTF) de 1,19 en un iPhone 17 Pro, lo que lo sitúa justo por encima del tiempo real.

El modelo está pensado para desarrolladores de aplicaciones iOS y macOS que necesiten síntesis de voz local con privacidad total, baja latencia de primera emisión (0,65 s) y calidad de 48 kHz. La licencia Apache 2.0 y el soporte de inglés y chino lo hacen apto para integración comercial, aunque su despliegue está atado al ecosistema Apple y a la versión 0.8.0 de CoreAIKit.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: LM texto-semántico MiniCPM4 (28 capas) + LM acústico residual (8 capas) + cabeza de difusión flow-matching LocDiT (12 capas) + AudioVAE 48 kHz |
| Parámetros totales | 2B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Backbone LM en int8 weight-only; difusión y VAE en fp16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundles `.aimodel` (JIT) y `.aimodelc` (AOT), más ficheros `.bin` de glue en el host; tokenizer Llama fast |

## Arquitectura y entrenamiento

La arquitectura es un TTS de difusión sin tokenizador. Un LM texto-semántico basado en MiniCPM4 de 28 capas procesa el texto de entrada; un LM acústico residual de 8 capas aporta la información prosódica y acústica de bajo nivel; y una cabeza de difusión flow-matching LocDiT de 12 capas genera las representaciones latentes continuas. Finalmente, un AudioVAE a 48 kHz decodifica esas representaciones a forma de onda PCM mono. El pipeline se reparte en cinco bundles `.aimodel` (base/res decode, prefill, feat_decoder, feat_encoder y vocoder), más proyecciones en el host: tabla de embeddings, proyecciones, FSQ-512, stop-head y fusión.

La cuantización sigue una estrategia mixta: los LMs del backbone se cuantizan a int8 weight-only (principal responsable de la reducción de tamaño), mientras que la ruta de difusión y el VAE se mantienen en fp16 porque la retroalimentación continua es sensible a la cuantización; el autor indica que es la misma separación que emplea mlx-community. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación técnica destacable es el propio empaquetado Core AI: los bundles de `ios/` son JIT y cada generación de iPhone los especializa en la primera carga, mientras que `ios-h18p/` contiene bundles AOT (`.aimodelc`) para GPU de iPhone 17 Pro, con soporte de decodificación en streaming por chunks de aproximadamente 0,5 s.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) con salida PCM mono a 48 kHz en el rango [-1, 1].
- Generación por streaming: `synthesizeStreaming(_:onChunk:)` entrega fragmentos de audio de aproximadamente 0,5 s conforme se decodifican, de modo que el audio empieza antes de completar el clip.
- Ejecución totalmente en dispositivo, sin red, sobre GPU o Neural Engine mediante el runtime Core AI.
- Soporte multilingüe limitado a inglés y chino.
- Integración mediante API de Swift: `CoreAI.speak(text, options: .model("voxcpm2-2b"))` o `KitSpeaker(catalog: "voxcpm2-2b")` con `synthesize(text)`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni agentes; es un modelo exclusivamente de síntesis de voz.
- No se documentan capacidades de visión ni de audio de entrada (no es un modelo multimodal de entrada).

## Casos de uso

- Lectura de contenido en aplicaciones iOS: integración de `KitSpeaker` para narrar artículos, libros o noticias sin conexión, aprovechando la privacidad del procesamiento local y la calidad de 48 kHz.
- Asistentes de voz conversacionales en dispositivo: el streaming con primera emisión a 0,65 s permite respuestas habladas ágiles en asistentes que no pueden depender de la nube por latencia o privacidad.
- Accesibilidad: síntesis de voz para usuarios con discapacidad visual o dificultades de lectura en iPhone y Mac, con funcionamiento offline garantizado.
- Aprendizaje de idiomas: generación de pronunciación en inglés y chino para aplicaciones educativas, con audio de alta fidelidad generado localmente.
- Automatización headless en macOS: el CLI `speak-cli --model voxcpm2-2b --text ... --output hello.wav` permite generar locuciones en pipelines de build o scripts de producción de contenido sin intervención manual.
- Audiolibros y pódcast generados: la salida WAV de 48 kHz y el streaming permiten producir clips largos por fragmentos, escribiendo el contenedor WAV en la propia aplicación.
- Prototipado de interfaces de voz: el runner Speak (GUI y CLI) y QuickStart.swift permiten evaluar la calidad del TTS antes de integrarlo en un producto, con un catálogo que unifica varios modelos TTS.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son medidas en dispositivo, no benchmarks académicos:

| Métrica | Valor | Condiciones |
|---|---|---|
| RTF (factor de tiempo real) | 1,19 | iPhone 17 Pro, bundles AOT h18p, int8 + prefill + streaming |
| Latencia de primer audio | 0,65 s | iPhone 17 Pro, mismas condiciones |
| Frecuencia de muestreo | 48 kHz | Salida mono PCM |
| Memoria residente | ~4,9 GB | iPhone 17 Pro con entitlement de memoria incrementada |
| Tamaño de descarga | ~4.721 MB (Mac) / ~4.727 MB (iPhone) | Primera ejecución, posteriormente caché local |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros no aplican a un modelo TTS y no se aportan métricas de calidad de voz como MOS).

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 4,9 GB residentes en iPhone 17 Pro con entitlement de memoria incrementada; el tamaño de descarga del modelo es de unos 4,7 GB.
- GPU recomendadas: GPU de Apple en iPhone 17 Pro (bundles AOT h18p) y Mac con Core AI sobre GPU o Neural Engine; el autor cita como referencia un Qwen3-8B 4-bit a 94 tok/s en GPU M4 Max, pero no aporta cifras de VoxCPM2 en Mac.
- Compatibilidad con hardware de consumo: sí, en iPhone 17 Pro; en iPhone 18 Pro con iOS 27.2 beta los bundles JIT de `ios/` provocaron dos cierres inesperados durante la carga (abort de `MTLReportFailure` en `MPSGraphExecutable serializeToMPSGraphPackageAtURL:descriptor:`), por lo que no se ha producido audio en ese dispositivo.
- Opciones de despliegue: runtime Core AI de Apple mediante CoreAIKit 0.8.0 (SPM, producto `CoreAIKit`), con runner Speak (GUI y CLI) y `speak-cli` para macOS headless; requiere Xcode 27 (build 27A266a según el pin de la release). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: RTF 1,19 y primer audio a 0,65 s en iPhone 17 Pro; el autor advierte que medir en Release es obligatorio porque Debug es aproximadamente 3 veces más lento en el trabajo de host por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxCPM2-CoreAI (este) | 2B | no disponible | RTF 1,19; primer audio 0,65 s en iPhone 17 Pro | Apache 2.0 | Hugging Face, formato Core AI |
| VoxCPM-0.5B-CoreAI | 0,5B | no disponible | no disponible; el autor indica que el 2B es ~4× el 0,5B | no disponible en la información | Hugging Face, formato Core AI |
| openbmb/VoxCPM2 (base) | 2B | no disponible | no disponible | no disponible en la información | Hugging Face, pesos originales |
| VibeVoice | no disponible | no disponible | no disponible | no disponible | citado en la model card como modelo cargado en las pruebas |

La comparativa cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; solo se confirma que el 2B cuadruplica el tamaño del VoxCPM-0.5B-CoreAI previo del mismo autor.

## Limitaciones y advertencias

- Cobertura lingüística reducida: solo inglés y chino; no se documenta soporte de castellano ni de otros idiomas.
- Estabilidad en hardware reciente: en iPhone 18 Pro con iOS 27.2 beta (build 24B5099f), dos ejecuciones de una app de prueba terminaron de forma abrupta al cargar los grafos JIT de `ios/`, con un abort de `MTLReportFailure` durante la compilación en dispositivo; el modelo no generó audio en ese teléfono.
- Dependencia de ecosistema: requiere iOS 27 / macOS 27, Xcode 27 y CoreAIKit 0.8.0 exacto; no es desplegable fuera del runtime Core AI de Apple.
- RTF ligeramente superior a 1 en iPhone 17 Pro (1,19), lo que implica que la síntesis no es más rápida que el tiempo real en ese dispositivo; el streaming mitiga la espera inicial pero no acelera la generación completa.
- Consumo de memoria elevado para móvil: ~4,9 GB residentes, con necesidad del entitlement de memoria incrementada.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un modelo TTS, el riesgo se traslada a pronunciación incorrecta, prosodia anómala o artefactos acústicos, no evaluados con métricas de calidad en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base openbmb/VoxCPM2, no detallada en la información disponible.
- La cuantización int8 del backbone puede degradar la calidad respecto a los pesos originales en fp16; el autor mantiene difusión y VAE en fp16 precisamente por su sensibilidad a la cuantización.
- No hay fila en el leaderboard DeviceMark para este modelo, según la propia model card.

## Enlaces

- [mlboydaisuke/VoxCPM2-CoreAI en Hugging Face](https://huggingface.co/mlboydaisuke/VoxCPM2-CoreAI)
- [openbmb/VoxCPM2 (modelo base)](https://huggingface.co/openbmb/VoxCPM2)
- [mlboydaisuke/VoxCPM-0.5B-CoreAI (predecesor)](https://huggingface.co/mlboydaisuke/VoxCPM-0.5B-CoreAI)
- [CoreAIKit 0.8.0 (repositorio)](https://github.com/john-rocky/coreai-kit#readme)
- [CoreAIKit Cookbook](https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md)
- [Ejemplo ChatDemo](https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo)
- [Runner Speak (GUI + CLI)](https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/Speak)
- [QuickStart.swift](https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/Speak/Sources/QuickStart.swift)
- [apple-silicon-llm-bench](https://github.com/john-rocky/apple-silicon-llm-bench)
- [DeviceMark (leaderboard on-device)](https://devicemark.github.io/)
