# aungzaythant/Raj-0.6B

## Resumen

Raj 0.6B es un modelo de reconocimiento automático del habla (ASR) especializado en birmano con soporte de alternancia de código (code-switching) birmano-inglés. Lo desarrolla el autor independiente aungzaythant como segunda generación de la familia Raj, y está afinado a partir de Qwen/Qwen3-ASR-0.6B, sustituyendo al modelo base anterior basado en NVIDIA Nemotron ASR. El modelo convierte audio en habla birmana en texto, incluyendo palabras, nombres y frases en inglés que se mezclan de forma habitual en la conversación cotidiana.

Con 0,6 mil millones de parámetros, el modelo está pensado para dictado y entrada de voz ligera en dispositivos cotidianos (teléfonos, portátiles), ofreciendo formatos cuantizados GGUF y MLX además de los pesos completos en BF16. Su relevancia actual radica en cubrir un nicho poco atendido —el birmano hablado con inserción de inglés— con una licencia Apache 2.0 que permite uso comercial, y en publicar variantes cuantizadas listas para inferencia local.

El repositorio acumula 92.883 descargas y 8 likes, con un tamaño de 3,8 GB que incluye los pesos completos más las variantes cuantizadas. El autor también mantiene una versión mayor, Raj 1.7B, y una demo en Hugging Face Spaces para probar el modelo desde el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR derivado de Qwen3-ASR-0.6B) |
| Parametros totales | 0,6B (según denominación del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (completo), GGUF Q8_0 y Q4_K_M, MLX 8-bit |
| Idiomas soportados | birmano (my), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

No se dispone de detalles técnicos sobre la arquitectura interna del modelo en la información proporcionada. Se sabe que es un fine-tuning de Qwen/Qwen3-ASR-0.6B (relación `finetune` declarada en los metadatos), un modelo de reconocimiento automático del habla de 0,6B parámetros. La generación anterior, Raj-0, partía de NVIDIA Nemotron ASR; en esta versión el autor cambió de base a Qwen3-ASR-0.6B con el objetivo de mejorar el tratamiento de la alternancia birmano-inglés.

La model card indica mejoras respecto a Raj-0 en cuatro áreas: alternancia de código birmano-inglés, precisión en transcripción de birmano hablado cotidiano, consistencia ortográfica y reconocimiento de nombres y préstamos, y espaciado más limpio en las transcripciones. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor advierte de que estos modelos pueden ser algo más lentos que Raj-0, especialmente Raj 1.7B, a cambio de mejor transcripción y code-switching.

## Capacidades

- Reconocimiento automático del habla (ASR) para birmano hablado.
- Transcripción con alternancia de código birmano-inglés: reconoce palabras, nombres y frases en inglés insertadas en discurso birmano.
- Mejora en ortografía y reconocimiento de nombres propios y palabras prestadas.
- Espaciado y formato de transcripción más legibles.
- Procesamiento de audio grabado o subido como archivo (según la demo en Spaces).
- Soporte multilingüe limitado a birmano e inglés.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Dictado en birmano para dispositivos personales: el modelo convierte voz en texto en teléfonos y portátiles gracias a sus variantes cuantizadas GGUF y MLX de 0,6B, adecuadas para inferencia local con memoria reducida.
- Transcripción de conversaciones cotidianas con préstamos en inglés: en contextos donde los hablantes mezclan términos técnicos o nombres en inglés dentro de frases birmanas, el fine-tuning específico de code-switching ofrece transcripciones más fieles que un ASR genérico.
- Subtitulado y actas de reuniones en birmano: permite generar texto a partir de grabaciones de reuniones o entrevistas, con la ventaja de reconocer nombres propios y términos en inglés habituales en entornos profesionales.
- Entrada de voz para aplicaciones de mensajería: integrable como componente ASR en apps de chat o asistentes para usuarios birmanos, con despliegue en local mediante llama.cpp u Ollama usando los GGUF Q8_0 o Q4_K_M.
- Investigación lingüística sobre birmano hablado: útil para corpus de transcripción, análisis de alternancia de código y estudios de variación dialectal, con licencia Apache 2.0 que facilita la redistribución de resultados.
- Atención al cliente en birmano: transcripción de llamadas o mensajes de voz para su posterior procesamiento con un LLM, aprovechando el reconocimiento de términos en inglés frecuentes en soporte técnico.
- Demo interactiva en navegador: el Space asociado permite grabar voz o subir audio para probar el modelo sin infraestructura propia, útil para evaluación rápida antes de integrarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,6B parámetros, las variantes cuantizadas GGUF Q4_K_M y MLX 8-bit están diseñadas para uso en dispositivos con memoria limitada (teléfonos y portátiles), según indica el autor.
- GPU recomendadas: no disponible. El tamaño del modelo sugiere que puede ejecutarse en GPUs de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 0,6B y la existencia de formatos cuantizados, aunque no se detallan GPUs concretas.
- Opciones de despliegue: formatos GGUF (compatible con llama.cpp y Ollama), MLX (Apple Silicon), safetensors BF16 para frameworks estándar; el repositorio está marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles. El autor advierte de que estos modelos pueden ser algo más lentos que Raj-0, con dependencia del dispositivo y del formato utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Raj 0.6B | 0,6B | no disponible | my, en | Apache 2.0 | Fine-tune de Qwen3-ASR-0.6B, foco en code-switching birmano-inglés |
| Qwen3-ASR-0.6B | 0,6B | no disponible | no disponible | no disponible | Modelo base del que deriva Raj 0.6B |
| Raj 1.7B | 1,7B | no disponible | my, en | no disponible | Versión mayor de la misma familia, más lenta según el autor |
| Raj-0 | no disponible | no disponible | my, en | no disponible | Generación anterior basada en NVIDIA Nemotron ASR |

## Limitaciones y advertencias

- El modelo está especializado en birmano e inglés; no se documenta soporte para otros idiomas.
- Puede ser más lento que la generación anterior (Raj-0), especialmente en la variante 1.7B, según advierte el autor.
- No se han publicado benchmarks que permitan verificar objetivamente las mejoras declaradas en transcripción y code-switching.
- No se dispone de información sobre sesgos, tasa de alucinación ni comportamiento en audio ruidoso o con acentos no estándar.
- La longitud de contexto y las condiciones de audio soportadas no están documentadas.
- La licencia Apache 2.0 permite uso comercial, pero los materiales originales de Qwen conservan su licencia upstream, que debe respetarse.
- El recuento de parámetros está sin verificar según los metadatos de Hugging Face; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aungzaythant/Raj-0.6B
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/aungzaythant/Raj-0.6B
- Modelo base Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Generación anterior Raj-0: https://huggingface.co/aungzaythant/Raj-0
- Versión mayor Raj 1.7B: https://huggingface.co/aungzaythant/Raj-1.7B
- Archivos GGUF: https://huggingface.co/aungzaythant/Raj-0.6B/tree/main/gguf
- Archivos MLX: https://huggingface.co/aungzaythant/Raj-0.6B/tree/main/mlx
