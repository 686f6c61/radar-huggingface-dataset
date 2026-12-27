# BuboAI/supertonic-3-int8-coreml

## Resumen

BuboAI/supertonic-3-int8-coreml (nombre interno `bubo_supertonic3_v1`) es un paquete de síntesis de voz (TTS) multilingüe convertible a CoreML y cuantizado a INT8, derivado del modelo base Supertone/supertonic-3 y de la conversión FluidInference/supertonic-3-coreml. Lo publica BuboAI con el objetivo de ofrecer TTS en el dispositivo (on-device) para iOS y macOS (a partir de iPhone 11), con un tamaño total de unos 138,9 MB (0,1 GB en el repositorio).

El modelo resuelve la generación de voz neuronal en dispositivos Apple sin depender de la nube: incluye predictor de duración, codificador de texto multilingüe, denoiser de flow-matching (INT8) y vocoder ConvNeXt a 44,1 kHz, junto con embeddings de estilo zero-shot. Soporta 32 idiomas, entre ellos castellano, inglés, alemán, francés, italiano, portugués, japonés, coreano, árabe y varios idiomas eslavos y escandinavos.

Es relevante porque demuestra que una pila completa de TTS (texto a mel-espectrograma y vocoder) puede empaquetarse en CoreML cuantizado a INT8 en menos de 150 MB, un tamaño viable para aplicaciones móviles con privacidad local. No se dispone de datos públicos de benchmarks ni de arquitectura detallada del modelo base en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en cuatro módulos CoreML: `DurationPredictor_v2`, `TextEncoder_v2`, `VectorEstimator_v2_int8` (denoiser de flow-matching) y `Vocoder` ConvNeXt a 44,1 kHz |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (ventana de texto `T=128` en NFKD escalar para el codificador de texto) |
| Tipos de cuantización | INT8 (en el denoiser `VectorEstimator_v2_int8`) |
| Idiomas soportados | 32 idiomas: en, sk, cs, de, fr, es, it, pl, ko, ja, ar, bg, da, el, et, fi, hi, hr, hu, id, lt, lv, nl, pt, ro, ru, sl, sv, tr, uk, vi |
| Licencia | BigScience OpenRAIL-M |
| Formato de pesos | CoreML (`mlmodelc`) |

## Arquitectura y entrenamiento

El paquete CoreML expone un pipeline de TTS modular con cuatro componentes: `DurationPredictor_v2.mlmodelc` estima duraciones de fonemas/estilos; `TextEncoder_v2.mlmodelc` convierte el texto normalizado (NFKD, ventana de 128 unidades) en representaciones; `VectorEstimator_v2_int8.mlmodelc` actúa como denoiser de un proceso de generación por flow-matching cuantizado a INT8; y `Vocoder.mlmodelc` sintetiza a 44,1 kHz con arquitectura ConvNeXt. El paquete incluye además `tts.json`, `unicode_indexer.json`, un manifiesto de verificación (`bubo_tts_manifest.json`) y estilos de voz zero-shot (`BuboBlend`, F1–F5, M1–M5).

No se proporcionan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla la arquitectura subyacente del modelo base Supertone/supertonic-3 más allá de lo que reflejan los componentes CoreML. La adaptación se caracteriza como conversión y cuantización de FluidInference/supertonic-3-coreml, no como un reentrenamiento del modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en 32 idiomas.
- Salida de audio a 44,1 kHz mediante vocoder ConvNeXt.
- Clonación/estilización de voz zero-shot mediante embeddings en `voice_styles/` (11 estilos y voces predefinidos: BuboBlend, F1–F5, M1–M5).
- Ejecución on-device en iOS y macOS (iPhone 11 o posterior) mediante CoreML.
- Paquete compacto con verificación de integridad vía manifiesto JSON.
- No se declara soporte de tool calling, agentes, visión ni audio de entrada (ASR); es un modelo de texto a voz.

## Casos de uso

- Lectores de pantalla y accesibilidad en iOS/macOS: integrar el paquete CoreML en una app para leer en voz alta textos en castellano u otros 31 idiomas sin conexión a la nube, manteniendo la privacidad del contenido del usuario.
- Asistentes de voz offline: usar los estilos zero-shot para personalizar la voz del asistente en dispositivos Apple, con latencia local.
- Guías y audioguías turísticas multilingües: generar narraciones en varios idiomas de la lista (castellano, inglés, francés, alemán, japonés, etc.) en una app de museo o turismo.
- Audiolibros y pódcast automatizados: convertir artículos o guiones en audio de calidad mediante el vocoder de 44,1 kHz, con control de estilo de voz.
- Notificaciones y avisos hablados en apps de productividad o finanzas: generar mensajes cortos en el dispositivo, sin enviar texto a servidores.
- Aprendizaje de idiomas: producir frases de ejemplo en cualquiera de los 32 idiomas soportados para ejercicios de escucha y pronunciación.
- Prototipado de interfaces conversacionales en apps iOS: probar flujos de voz locales antes de comprometerse con un servicio TTS en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay valores de MOS, WER, latencia ni comparativas numéricas en la model card suministrada.

## Requisitos de hardware

- VRAM equivalente: el paquete pesa unos 138,9 MB; no se reportan requisitos de memoria adicionales.
- Dispositivos objetivo: iOS y macOS, con soporte explícito desde iPhone 11 en adelante.
- Ejecución en consumer hardware Apple: sí, en dispositivos con Neural Engine/apoyo CoreML, según indica el autor para iPhone 11 y posteriores.
- Opciones de despliegue: CoreML (framework nativo de Apple). No se declara soporte de vLLM, llama.cpp, Ollama o TGI (no aplicables a un paquete TTS CoreML).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/supertonic-3-int8-coreml | TTS CoreML INT8 | ~138,9 MB | 32 | BigScience OpenRAIL-M | Hugging Face |
| FluidInference/supertonic-3-coreml | TTS CoreML (base de la conversión) | No disponible | No disponible | BigScience OpenRAIL-M (heredada) | Hugging Face |
| Supertone/supertonic-3 | TTS base | No disponible | No disponible | BigScience OpenRAIL-M (heredada) | Hugging Face |

Los datos de benchmarks comparativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación y artefactos de pronunciación en textos largos o fuera de la ventana `T=128` del codificador de texto.
- Licencia BigScience OpenRAIL-M: permite uso comercial y redistribución, pero con restricciones de uso y requisitos de atribución; es necesario revisar el archivo `LICENSE` del repositorio antes de producción.
- Dependencia de CoreML: no es portable a entornos Linux/GPU sin reconversión; el despliegue queda limitado al ecosistema Apple.
- Requiere iPhone 11 o posterior en iOS; en dispositivos más antiguos el rendimiento o la compatibilidad no están garantizados.
- No se dispone de datos sobre calidad de voz (MOS), sesgos lingüísticos ni evaluación objetiva.
- El repositorio muestra 0 descargas y 0 likes: no hay evidencia comunitaria de uso en producción.
- La cuantización INT8 puede degradar la fidelidad de la voz frente al modelo base, aunque no se aportan mediciones.
- No soporta tool calling, agentes ni modalidades distintas a texto a voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuboAI/supertonic-3-int8-coreml
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Conversión CoreML v2 INT8: https://huggingface.co/FluidInference/supertonic-3-coreml
