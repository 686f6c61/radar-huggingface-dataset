# mlpupil/Qwen3-TTS-12Hz-1.7B-CustomVoice-Slim

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-Slim es un reempaquetado optimizado para dispositivos de la familia Qwen3-TTS de Alibaba Qwen, un modelo de síntesis de voz (text-to-speech) de 1.770.851.584 parámetros. Lo publica el usuario mlpupil en Hugging Face y deriva de la versión cuantizada a 4 bits de mlx-community, pensada para Apple Silicon, que a su vez parte del modelo original Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice. El objetivo concreto es reducir el espacio en disco de 2,31 GB a 1,34 GB (-42%) sin perder la ventana de vocabulario completa de 151.936 tokens ni el control de estilo nativo mediante instrucciones.

La relevancia de esta variante es de despliegue: mantiene intactos los pesos del Talker de 28 capas cuantizado a 4 bits y del CodePredictor de 5 capas, pero poda el codificador del tokenizador de voz (225 MB no utilizados en inferencia) y convierte los pesos del decodificador de F32 a BF16. Además, recompone el embedding de texto con cuantización afín de grupo 64 sobre el vocabulario completo y comprime las 16 tablas de codec_embedding a int8 simétrico por fila. El resultado es un paquete que cabe en un móvil o en un equipo con memoria unificada limitada, con licencia Apache-2.0.

El modelo habla chino, japonés e inglés y está etiquetado para Apple Silicon y Metal. No es un modelo de propósito general: es un TTS con control de voz por instrucciones, orientado a integración en aplicaciones locales y pipelines de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (Talker de 28 capas + CodePredictor de 5 capas + tokenizador de voz con codificador y decodificador) |
| Parametros totales | 1.770.851.584 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (Talker y CodePredictor), Q4 afín grupo 64 (embedding de texto), int8 simétrico por fila (codec_embedding), BF16 (decodificador del tokenizador), F32 (normas, biases y SnakeBeta) |
| Idiomas soportados | chino (zh), japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-TTS, un sistema de síntesis de voz con un componente generativo principal (Talker, 28 capas) y un predictor de códigos (CodePredictor, 5 capas), acompañados de un tokenizador de voz con codificador y decodificador. La variante "12Hz" hace referencia a la frecuencia de tokens de audio del tokenizador. El modelo base incorpora control de estilo mediante instrucciones nativas (estilo `instruct`), lo que permite condicionar la voz generada sin reentrenamiento.

Esta ficha no dispone de información sobre el número de horas de audio de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o preferencias. El reempaquetado de mlpupil no modifica el entrenamiento: solo altera el almacenamiento de los pesos. Las técnicas aplicadas son poda del codificador del tokenizador (225 MB), conversión de pesos 2D del decodificador de F32 a BF16 manteniendo en F32 las normas y los parámetros SnakeBeta, cuantización afín de grupo 64 del embedding de texto sobre las 151.936 entradas del vocabulario (sin tokens fuera de vocabulario) y cuantización int8 simétrica por fila de las 16 tablas de codec_embedding. La carga del embedding de texto se hace por streaming con `pread` para no requerir el tensor completo en memoria.

## Capacidades

- Síntesis de voz a partir de texto en chino, japonés e inglés.
- Control de estilo y características de la voz mediante instrucciones en lenguaje natural (estilo `instruct` nativo).
- Voces personalizadas: el nombre del modelo (CustomVoice) indica soporte de voces definidas por el usuario.
- Generación de audio a 12 Hz de tokens mediante tokenizador de voz propio.
- Ejecución local en Apple Silicon con aceleración Metal.
- Despliegue en dispositivos móviles y equipos con memoria unificada reducida gracias al tamaño de 1,34 GB.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones móviles: el paquete de 1,34 GB cabe en el almacenamiento de un teléfono moderno y permite narrar texto sin conexión, algo adecuado para lectores de noticias o accesibilidad.
- Asistentes de voz locales en Apple Silicon: con Metal y pesos 4-bit, se puede integrar en una app de escritorio para macOS que responda con voz sintetizada sin enviar texto a la nube.
- Doblaje y locución de contenido multilingüe: al cubrir chino, japonés e inglés, sirve para generar pistas de voz en los tres idiomas desde un mismo pipeline, con control de estilo por instrucciones.
- Prototipado de interfaces conversacionales: investigadores pueden generar respuestas habladas con voces personalizadas para probar UX de voz antes de invertir en un servicio de TTS en la nube.
- Generación de audiolibros y pódcast: la ventana de vocabulario completa y el control de estilo permiten mantener una voz consistente en textos largos, troceando la entrada por párrafos.
- Sistemas de anuncios y avisos en dispositivos embebidos: el tamaño reducido y la licencia Apache-2.0 facilitan su inclusión en firmware de altavoces o quioscos con recursos limitados.
- Investigación en TTS: al ser un reempaquetado reproducible del modelo de Qwen, sirve como base para estudiar el impacto de la cuantización agresiva en la calidad de la voz sintetizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: alrededor de 1,5-2 GB para inferencia con los pesos de 1,34 GB, más overhead de activaciones y buffers de audio.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y superiores) con Metal, que es el objetivo declarado del reempaquetado; no se documenta soporte para CUDA.
- Cabe en GPU de consumo con memoria unificada de 8 GB o más; en GPUs discretas no se especifica compatibilidad.
- Opciones de despliegue: el ecosistema MLX (mlx-community) es la vía natural; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tamano en disco | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice-Slim (este) | 1.770.851.584 | no disponible | zh, ja, en | Apache-2.0 | 1,34 GB | Hugging Face |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (original) | 1.770.851.584 | no disponible | zh, ja, en | Apache-2.0 | no disponible | Hugging Face |
| mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-4bit | 1.770.851.584 | no disponible | zh, ja, en | Apache-2.0 | 2,31 GB | Hugging Face |

La comparativa se limita a la cadena de derivación del propio modelo; no se dispone de datos de benchmarks ni de otros TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre chino, japonés e inglés; no hay soporte declarado de castellano ni de otras lenguas.
- Al ser una cuantización agresiva (4-bit, int8 por fila, Q4 grupo 64), puede haber pérdida de calidad en la voz frente al modelo original en F32/BF16; no se han publicado métricas de calidad (MOS, WER) que lo cuantifiquen.
- El reempaquetado lo publica un usuario individual (mlpupil), no el equipo de Qwen; conviene validar la integridad de los pesos antes de usarlo en producción.
- No se documentan sesgos de voz, acentos ni cobertura de hablantes; la evaluación de sesgos queda pendiente.
- Riesgo de artefactos o alucinaciones acústicas en entradas largas o con caracteres poco frecuentes, típico de los TTS; no hay datos específicos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base conserva su propia licencia y condiciones; conviene revisar la model card de Qwen.
- Sin soporte documentado para CUDA, vLLM, llama.cpp u Ollama; el despliegue está orientado a MLX y Metal.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlpupil/Qwen3-TTS-12Hz-1.7B-CustomVoice-Slim
- Modelo base original: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Versión MLX 4-bit: https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-4bit
