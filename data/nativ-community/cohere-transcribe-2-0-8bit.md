# nativ-community/cohere-transcribe-2.0-8bit

## Resumen

Cohere Transcribe 2.0 en versión 8-bit para MLX es una conversión del modelo de reconocimiento automático de voz CohereLabs/cohere-transcribe-2.0, publicada por la comunidad nativ-community y mantenida por Neywa Labs dentro del proyecto MLX Audio. El modelo original lo desarrolla Cohere Labs y está pensado para transcripción de audio en local sobre Apple silicon, con soporte de texto literal o limpio, selección automática de idioma y marcas de tiempo a nivel de palabra.

La relevancia de esta variante radica en su formato: una cuantización afín de 8 bits con tamaño de grupo 64 aplicada a los pesos lineales y de embedding elegibles, mientras el resto de pesos principales se mantienen en BF16 y las cabezas de alineación en FP32. El resultado es un checkpoint de 2,15 mil millones de parámetros que ocupa 2,568 GB en disco, lo que lo hace viable en equipos Mac con memoria unificada limitada.

El modelo cubre 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y se distribuye bajo licencia Apache 2.0. Es una pieza orientada a transcripción local, no a inferencia en servidor con GPUs convencionales, ya que depende del framework MLX de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (transformer encoder-decoder para reconocimiento de voz) |
| Parametros totales | 2.147.268.983 (2,15 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de 35 segundos para audio largo) |
| Tipos de cuantizacion | 8-bit afín con group size 64; pesos principales en BF16; cabezas de alineación en FP32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo Cohere ASR v2, una implementación de referencia disponible en Transformers, orientada a transcripción de voz con decodificación autoregresiva y cabezas de alineación para la producción de marcas de tiempo a nivel de palabra. El checkpoint es una conversión del modelo original CohereLabs/cohere-transcribe-2.0, no un reentrenamiento: la información disponible no detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

La innovación técnica de esta variante es la cuantización afín de 8 bits con tamaño de grupo 64 aplicada selectivamente a pesos lineales y de embedding, manteniendo el resto de pesos principales en BF16 y las dos cabezas de alineación en FP32, excluidas de la cuantización. El autor verificó la integridad de shards e índices y la preservación exacta de los tensores FP32 de alineación, aunque advierte que estas son comprobaciones funcionales de humo, no un benchmark completo de precisión.

## Capacidades

- Transcripción de voz a texto en 14 idiomas con selección automática de idioma.
- Dos modos de transcripción: literal (verbatim) y limpio (clean), este último elimina muletillas y repeticiones.
- Marcas de tiempo a nivel de palabra en segundos, relativas a la grabación original.
- Procesamiento de audio largo mediante división en ventanas de 35 segundos cerca de puntos de silencio.
- Remuestreo automático de la entrada a 16 kHz.
- Inferencia local en Apple silicon mediante MLX y MLX Audio.
- Interfaz de línea de comandos y API Python para integración en pipelines.
- Sin soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y entrevistas en local: el modelo procesa audio largo dividiéndolo en ventanas de 35 segundos y devuelve marcas de tiempo por palabra, útil para generar subtítulos o actas con referencias temporales sin enviar datos a la nube.
- Generación de subtítulos para vídeo: las marcas de tiempo a nivel de palabra permiten construir ficheros SRT o VTT alineados con el audio original, con la ventaja de que todo el proceso ocurre en el Mac del usuario.
- Dictado y notas de voz: el modo limpio elimina muletillas y repeticiones, lo que produce texto más legible para notas rápidas o documentación personal.
- Investigación cualitativa con datos sensibles: al ejecutarse en local sobre Apple silicon, permite transcribir entrevistas con información personal sin salir del equipo, cumpliendo requisitos de privacidad.
- Atención al cliente y call centers con requisitos de soberanía de datos: el modelo puede transcribir conversaciones grabadas en 14 idiomas con selección automática de idioma, útil cuando no se permite usar servicios en la nube.
- Accesibilidad: transcripción de contenido audiovisual para personas con discapacidad auditiva, con marcas de tiempo que facilitan la sincronización en reproductores.
- Archivado y búsqueda de audio: transcribir grandes volúmenes de grabaciones en local para indexarlas y hacerlas buscables, aprovechando el tamaño reducido del checkpoint (2,568 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que las pruebas realizadas son comprobaciones funcionales de humo (transcripción literal y limpia en inglés, una muestra larga en inglés y selección automática de español, todas con marcas de tiempo) y no un benchmark de precisión ni una garantía de que las salidas cuantizadas coincidan siempre con las del modelo original.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el fichero de pesos ocupa 2,568 GB, pero el autor advierte que el tamaño del fichero no es una estimación de memoria pico; se debe prever margen adicional para activaciones y cabezas de alineación en FP32.
- Plataforma: exclusivamente Apple silicon (MLX); no está pensado para GPUs NVIDIA, AMD ni CPU convencional.
- GPUs recomendadas: no aplica en el sentido habitual; requiere un Mac con chip de la serie M. Equipos con 16 GB de memoria unificada o más deberían ser suficientes para inferencia con este checkpoint de 8 bits.
- ¿Cabe en GPU de consumo? No en el sentido de GPUs dedicadas; sí en Macs de consumo con memoria unificada suficiente.
- Opciones de despliegue: MLX y MLX Audio (versión validada en el PR #1281 del repositorio Neywa-Labs/mlx-audio), con `mlx==0.32.4`. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia es greedy y secuencial; no hay decodificación por lotes ni beam search implementados en este port.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Plataforma |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-8bit (este) | 2,15 B | ventanas de 35 s | 14 | Apache 2.0 | MLX (Apple silicon) |
| CohereLabs/cohere-transcribe-2.0 (original) | 2,15 B | ventanas de 35 s | 14 | Apache 2.0 | Transformers (multiplataforma) |
| Whisper large-v3 | no disponible en la informacion | no disponible | no disponible | no disponible | multiplataforma |

La comparación con Whisper large-v3 u otros sistemas ASR no puede completarse con datos verificados en la información proporcionada; se indica como referencia de categoría pero sin cifras de rendimiento comparables.

## Limitaciones y advertencias

- Las pruebas de validación son comprobaciones funcionales de humo, no un benchmark de precisión; no hay garantía de que las salidas cuantizadas coincidan con las del modelo original.
- La inferencia es greedy y secuencial: no hay decodificación por lotes ni beam search en este port.
- No hay API independiente de alineación forzada.
- La selección automática de idioma no devuelve una etiqueta del idioma detectado.
- El audio largo se procesa en ventanas de 35 segundos, lo que puede introducir cortes en puntos no óptimos si el audio no tiene silencios claros.
- El tamaño del fichero de pesos no equivale a la memoria pico necesaria; hay que prever margen adicional.
- Depende de una revisión concreta de MLX Audio y de `mlx==0.32.4`; otras versiones pueden no ser compatibles.
- Solo funciona en Apple silicon; no es desplegable en GPUs NVIDIA ni en infraestructura de servidor convencional.
- No se detallan sesgos conocidos ni tasas de alucinación en la información disponible; se remite a la model card original para usos previstos y limitaciones del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar la atribución correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/cohere-transcribe-2.0-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Colección de variantes: https://huggingface.co/collections/nativ-community/cohere-transcribe-2-6b16d7aef6acfa8e2e3e6e85
- Nativ: https://runnativ.ai
- MLX Audio: https://github.com/Neywa-Labs/mlx-audio
- PR de soporte Cohere ASR v2: https://github.com/Neywa-Labs/mlx-audio/pull/1281
- Implementación de referencia en Transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/cohere_asr_v2
