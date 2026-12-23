# edwixx/halo-1.1b-mlx-8bit

## Resumen

Halo Voice 1.1B MLX 8-bit es una cuantización de 8 bits en formato MLX del modelo base `edwixx/halo-1.1b`, desarrollado por Anurag Kanade y publicado por el usuario `edwixx`. Se trata de un modelo de audio-lenguaje (entrada de voz, salida de texto) orientado a asistentes de voz en tiempo real, con detección de fin de turno integrada (8-way turn detection) y soporte para barge-in (interrupción del usuario mientras el asistente habla). El modelo está pensado para ejecutarse en local sobre Apple Silicon (Mac, iPad, iPhone) mediante la librería MLX.

El modelo combina un backbone de lenguaje derivado de la familia Qwen 3.5 (según las etiquetas del repositorio) con un encoder de audio FastConformer y un proyector multimodal, más un pequeño detector de turno de 0,82 M de parámetros. La cuantización 8-bit reduce el peso total a 1,14 GB (762,9 MB el backbone de lenguaje y 406,7 MB el encoder de audio, proyector y detector), lo que permite su despliegue en dispositivos con recursos limitados.

Su relevancia actual radica en la creciente demanda de asistentes de voz completamente locales que no dependan de la nube, con latencias bajas y gestión conversacional robusta (detección de turno, barge-in). Este release ofrece una alternativa cuantizada y lista para producción en el ecosistema Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de audio-lenguaje: encoder de audio FastConformer + proyector + backbone de lenguaje (familia Qwen 3.5) + detector de turno de 8 vías (0,82 M parámetros) |
| Parametros totales | 1,1 B (según nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 8-bit affine, group size 64 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); 1,14 GB totales (1.169,6 MB) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de audio-lenguaje que procesa audio de entrada y genera texto. El componente de audio es un encoder FastConformer cuantizado a 8 bits en MLX, seguido de un proyector que adapta las representaciones de audio al espacio del backbone de lenguaje. El backbone de lenguaje, de aproximadamente 1,1 B de parámetros, está etiquetado como perteneciente a la familia Qwen 3.5 y se distribuye cuantizado a 8 bits (8,51 bits por peso, 762,9 MB). Adicionalmente, el modelo incorpora un detector de turno de 8 vías con 0,82 M de parámetros, que permite identificar el final del turno del usuario (end-of-turn detection) y gestionar interrupciones (barge-in) en conversaciones en tiempo real.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de la cuantización MLX 8-bit affine con group size 64 y la integración del detector de turno. El modelo base es `edwixx/halo-1.1b` en precisión BF16.

## Capacidades

- Reconocimiento de voz (speech-to-text): transcripción de audio de entrada a texto.
- Modelo de audio-lenguaje conversacional: genera respuestas de texto a partir de entrada de voz.
- Detección de fin de turno (end-of-turn detection) de 8 vías integrada en el modelo.
- Soporte de barge-in: permite que el usuario interrumpa al asistente durante la conversación.
- Asistente de voz en tiempo real: diseñado para flujos conversacionales de baja latencia.
- Ejecución local en Apple Silicon (Mac, iPad, iPhone) mediante MLX.
- Capacidades multilingües: únicamente inglés.
- No se documentan capacidades de tool calling, function calling, agentes o razonamiento multi-paso en la información disponible.

## Casos de uso

- Asistente de voz local en macOS: el modelo puede integrarse en aplicaciones de escritorio para Mac que necesiten reconocimiento de voz y respuestas conversacionales sin conexión a la nube, aprovechando su footprint de 1,14 GB y su ejecución vía MLX.
- Aplicaciones de voz en iOS/iPad: al ejecutarse en Apple Silicon y ocupar poco más de 1 GB, es adecuado para apps móviles que requieran un asistente de voz on-device con detección de turno integrada.
- Atención al cliente con conversaciones multi-turno: el detector de turno de 8 vías y el soporte de barge-in permiten gestionar diálogos naturales donde el usuario puede interrumpir, mejorando la experiencia frente a sistemas de voz por turnos rígidos.
- Transcripción y dictado en tiempo real: el encoder FastConformer permite convertir voz en texto para aplicaciones de dictado, notas de voz o subtitulado en directo en entornos locales.
- Sistemas de voz para accesibilidad: personas con movilidad reducida pueden controlar aplicaciones mediante voz en dispositivos Apple, con procesamiento local que preserva la privacidad.
- Prototipado de asistentes conversacionales en investigación: investigadores que necesiten un modelo de audio-lenguaje pequeño y cuantizado para experimentar con pipelines de voz en tiempo real pueden usar este release como punto de partida sin requerir GPUs dedicadas.
- Integración en pipelines de automatización de voz: el modelo puede combinarse con el motor de inferencia `halo-voice` (CLI y UI de voz en vivo) para construir flujos de automatización que respondan a comandos de voz localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de rendimiento en Apple M2 (8 GB):

| Metrica | Valor |
|---|---|
| Throughput de decodificación (GPU Apple M2) | 66,2 tok/s |
| Tiempo de carga en frío | 1,74 s |
| Backbone de lenguaje (`model.safetensors`) | 762,9 MB (8,51 bits/peso) |
| Encoder de audio + proyector + detector ATD 8-way | 406,7 MB |
| Huella total de safetensors | 1,14 GB (1.169,6 MB) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,14 GB para los pesos en 8-bit, más overhead de inferencia (no cuantificado en la información disponible).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). Las métricas publicadas corresponden a un Apple M2 con 8 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en cualquier Mac o dispositivo Apple Silicon con al menos 8 GB de memoria unificada (según la medición en M2 de 8 GB).
- Opciones de despliegue: MLX y `mlx-lm` (librería oficial usada en el quickstart); también existe un motor de inferencia y CLI/UI de voz en el repositorio `github.com/anurag12-webster/halo-voice`.
- Latencia y throughput: 66,2 tok/s de decodificación en Apple M2 GPU; carga en frío de 1,74 s. No se reportan métricas de latencia de extremo a extremo para el pipeline de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Voice 1.1B MLX 8-bit | ~1,1 B | No disponible | 66,2 tok/s en M2 | Apache 2.0 | Hugging Face (MLX) |
| Halo Voice 1.1B (BF16) | ~1,1 B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Halo Voice 1.1B MLX 4-bit | ~1,1 B | No disponible | No disponible (descrito como el más pequeño y rápido) | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de audio-lenguaje de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se documentan capacidades en otros idiomas.
- No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.), por lo que no es posible evaluar su calidad frente a alternativas.
- El recuento de parámetros (1,1 B) proviene del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La longitud de contexto no está documentada, lo que limita la planificación de conversaciones largas.
- Al ser un modelo de audio-lenguaje pequeño (1,1 B), es esperable un riesgo de alucinación y una precisión inferior a modelos de mayor tamaño, aunque no se han publicado evaluaciones al respecto.
- La cuantización 8-bit introduce una pérdida de precisión respecto al modelo BF16, descrita como "near-lossless" por el autor pero no verificada con benchmarks.
- No se documentan sesgos conocidos ni restricciones específicas de uso comercial; la licencia Apache 2.0 permite uso comercial.
- El despliegue está orientado a Apple Silicon vía MLX; no se documenta soporte para GPUs NVIDIA u otras plataformas.
- El modelo está diseñado para entrada de audio y salida de texto; no se documentan capacidades de generación de audio (text-to-speech).

## Enlaces

- Hugging Face (este release): https://huggingface.co/edwixx/halo-1.1b-mlx-8bit
- Modelo base BF16: https://huggingface.co/edwixx/halo-1.1b
- Cuantización MLX 4-bit: https://huggingface.co/edwixx/halo-1.1b-mlx-4bit
- Repositorio GitHub (motor de inferencia, CLI y UI de voz): https://github.com/anurag12-webster/halo-voice
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Banner del modelo: https://huggingface.co/edwixx/halo-1.1b-mlx-4bit/resolve/main/assets/banner.png
