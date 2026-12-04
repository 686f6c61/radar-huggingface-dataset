# moonbox-dev/Haru-4B-MLX

## Resumen

Haru-4B-MLX es la conversión al formato MLX del modelo Haru-4B, un modelo de voz a voz (speech-to-speech) full-duplex y continuo de 4.000 millones de parámetros desarrollado originalmente por Higurashi AI. El modelo resuelve el problema de la conversación hablada en tiempo real: recibe audio de entrada y genera audio de salida de forma continua, sin necesidad de segmentar la conversación en turnos rígidos, lo que lo hace adecuado para doblaje, interpretación simultánea y agentes conversacionales por voz.

Esta variante concreta no ha sido reentrenada ni ajustada: es una conversión de pesos del modelo original a cuantización afín de MLX (grupo de tamaño 64), publicada por Moonbox (moonbox-dev) para su ejecución eficiente en hardware Apple Silicon. Se ofrecen tres builds (8 bits, 6 bits y 4 bits) con tamaños de 7,93 GB, 7,22 GB y 6,52 GB respectivamente, lo que permite desplegarlo en equipos con memoria unificada modesta.

La relevancia actual del modelo radica en su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, y en su naturaleza full-duplex, poco habitual en modelos de voz de este tamaño. Al estar empaquetado para MLX, se orienta a desarrolladores que trabajan en macOS con chips M-series y quieren integrar conversación por voz sin depender de GPUs dedicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de voz a voz full-duplex; detalles internos no especificados en la información proporcionada) |
| Parámetros totales | 4B (4.000 millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX affine, group size 64: 8-bit (7,93 GB), 6-bit (7,22 GB), 4-bit (6,52 GB) |
| Idiomas soportados | multilingüe (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con embeddings, norms, códecs, vocoders y cabezas en precisión completa |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de su naturaleza: un modelo de voz a voz full-duplex y continuo de 4B parámetros, multilingüe, orientado a conversación hablada en tiempo real. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones concretas como decodificación especulativa o atención lineal.

La conversión a MLX aplica cuantización afín sobre las capas lineales 2D con grupo de tamaño 64, manteniendo en precisión completa los embeddings, las capas de normalización, los códecs de audio, los vocoders y las cabezas de salida. Esta decisión de diseño preserva la calidad de la síntesis y el procesamiento de audio, que son especialmente sensibles a la cuantización, mientras reduce el peso de las capas densas. No hubo reentrenamiento ni ajuste fino durante la conversión, según declara el autor.

## Capacidades

- Conversión de voz a voz (audio-to-audio) en modo full-duplex y continuo, sin segmentación rígida por turnos.
- Conversación hablada multilingüe (idiomas concretos no disponibles).
- Aplicaciones de doblaje y sustitución de voz, según las etiquetas del modelo (dubbing, speech-to-speech).
- Ejecución optimizada en hardware Apple Silicon mediante MLX.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio de entrada con texto de salida, ni modos de pensamiento.

## Casos de uso

- Doblaje automático de vídeo: el modelo recibe la pista de voz original y genera voz sintética en el idioma destino de forma continua, lo que permite procesar fragmentos largos sin cortes artificiales por turno.
- Interpretación simultánea en reuniones: su naturaleza full-duplex permite traducir voz a voz mientras el hablante sigue hablando, adecuado para escenarios de conferencia o atención remota.
- Agentes conversacionales por voz: se puede integrar en asistentes telefónicos o de escritorio que mantienen diálogo hablado continuo, con baja latencia esperada al ejecutarse en MLX sobre chips M-series.
- Sustitución de voz en postproducción: útil para regenerar diálogos manteniendo el flujo conversacional, especialmente en contenido multilingüe donde se requiere doblaje rápido.
- Prototipado en local para investigación en voz: al ser Apache 2.0 y ejecutable en memoria unificada de un Mac, sirve para experimentar con pipelines de voz a voz sin infraestructura de GPU.
- Accesibilidad: conversión de voz a voz para personas con dificultades del habla, transformando audio de entrada en una voz sintética clara y natural en tiempo real.
- Pruebas de concepto de atención al cliente por voz: el modelo puede gestionar interacciones habladas multi-turno, aunque su naturaleza audio-audio exige un componente externo de lógica de negocio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8-bit ~7,93 GB, 6-bit ~7,22 GB, 4-bit ~6,52 GB solo para pesos; hay que añadir memoria para activaciones, códecs y buffers de audio.
- Hardware recomendado: equipos Apple Silicon con memoria unificada suficiente (se recomienda 16 GB o más para el build de 8 bits con margen para el runtime).
- No está pensado para GPUs NVIDIA/AMD: la librería es MLX, específica de Apple Silicon.
- Opciones de despliegue: runtime MLX (mlx-lm / mlx-audio según corresponda); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Haru-4B-MLX (este) | 4B | no disponible | Apache 2.0 | safetensors MLX | Voz a voz full-duplex, builds 4/6/8 bits |
| Haru-4B (original) | 4B | no disponible | Apache 2.0 | safetensors | Modelo upstream, sin cuantizar para MLX |
| Alternativas de voz a voz de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al ser multilingüe y de voz, es esperable variabilidad de calidad entre idiomas y acentos, pero no hay datos concretos.
- Riesgo de alucinación y de artefactos en la síntesis de voz no cuantificado en la información disponible.
- La lista de idiomas soportados no está publicada; no se puede garantizar cobertura de una lengua concreta sin probarla.
- La cuantización a 4 y 6 bits puede degradar la calidad de audio frente al build de 8 bits; el autor no publica métricas comparativas.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar la licencia del modelo upstream y de los códecs/vocoders incluidos, que se mantienen en precisión completa y podrían tener términos propios.
- Dependencia exclusiva de MLX limita el despliegue a hardware Apple Silicon; no hay builds para CUDA ni GGUF.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad ni informes de fallos.
- No se especifican requisitos de contexto ni límites de duración de audio, lo que obliga a validar empíricamente el comportamiento en conversaciones largas.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/moonbox-dev/Haru-4B-MLX
- Modelo base upstream: https://huggingface.co/higurashi-ai/Haru-4B
- Revisión upstream referenciada: `8d6e83bcd3701a76fc27a764965665da1df7da78`
- No se han encontrado en la búsqueda papers, blogs, repositorios ni demos adicionales.
