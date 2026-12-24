# jonnygravity/qwen3-tts-12hz-1.7b-base-mlx-4bit-voice

## Resumen

`jonnygravity/qwen3-tts-12hz-1.7b-base-mlx-4bit-voice` es una copia reducida del modelo de sín tesis de voz Qwen3-TTS 12Hz 1.7B Base de Alibaba Cloud, convertido a formato MLX y cuantizado a 4 bits por la comunidad `mlx-community` y posteriormente recortado por `jonnygravity` para eliminar los codificadores de voz (speaker encoder y speech encoder). El resultado es un checkpoint de 2,09 GB de descarga (frente a 2,34 GB del original) que conserva los 1.175 tensores restantes byte a byte respecto al modelo MLX 4-bit de referencia. El repo no está afiliado ni respaldado por Qwen.

El modelo está pensado para inferencia en Apple Silicon mediante MLX: sintetiza voz en 10 idiomas (inglés, chino, japonés, coreano, alemán, francés, ruso, portugués, español e italiano) a partir de códigos de voz previamente codificados, es decir, de un vector de speaker y de códigos acústicos ya generados con el modelo completo. La limitación clave es que no puede crear una voz nueva a partir de una grabación, porque los dos codificadores que transforman audio en representación interna han sido eliminados.

Es relevante para desarrolladores que despliegan TTS en Mac (M1/M2/M3/M4) y que solo necesitan clonación o reutilización de voces ya precalculadas, ahorrando ~250 MB de pesos y evitando cargar los encoders en memoria. La licencia Apache 2.0 se mantiene igual que en el modelo original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en tokenizador de voz 12 Hz sobre modelo Qwen3 (transformer), según el modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base; detalles de arquitectura interna no disponibles |
| Parametros totales | 1.7B nominales según el nombre del modelo base; recuento real de pesos no disponible en la información proporcionada |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); no se indica el grupo de cuantización ni si existe variante 8-bit en este repo |
| Idiomas soportados | en, zh, ja, ko, de, fr, ru, pt, es, it (10 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 4-bit), dos ficheros: `model.safetensors` y `speech_tokenizer/model.safetensors` |
| Tamano del repo | 2.1 GB (2,09 GB de descarga) |
| Tensores | 1.175 en total (76 del speaker encoder y 225 del speech encoder eliminados) |
| Libreria | mlx |
| Pipeline | text-to-speech |
| Revision base | `mlx-community/Qwen3-TTS-12Hz-1.7B-Base-4bit` en `37e955a1deb861c088ae5f3a67043185f3d1a60c` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-TTS 12Hz 1.7B Base: un modelo transformer de Qwen3 adaptado a sín tesis de voz mediante un tokenizador de voz de 12 Hz. La variante subida por `jonnygravity` no entrena nada nuevo; solo elimina dos componentes del checkpoint 4-bit de MLX y conserva el resto sin modificaciones. Concretamente, se han borrado 76 tensores del `speaker_encoder.*` dentro de `model.safetensors` y 225 tensores del `encoder.*` dentro de `speech_tokenizer/model.safetensors`. Los 1.175 tensores restantes conservan tipo, forma y bytes respecto al modelo de referencia, según el autor.

Los ficheros `config.json` y `speech_tokenizer/config.json` no se han actualizado, por lo que siguen describiendo los codificadores eliminados; el `tokenizer.json` se generó a partir del `vocab.json` y `merges.txt` originales. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset, ajuste con RLHF o DPO, ni innovaciones de decodificación. El único proceso conocido es la cuantización a 4 bits en formato MLX realizada por `mlx-community` sobre el modelo original de Qwen.

## Capacidades

- Sín tesis de voz (text-to-speech) en 10 idiomas: inglés, chino, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Reutilización de voces previamente codificadas: genera audio a partir de códigos acústicos y un vector de speaker producidos con el modelo completo.
- Salida con tokenizador de voz a 12 Hz (códecs acústicos), reconstruida a audio por el speech tokenizer restante.
- No permite clonar ni registrar voces nuevas a partir de una grabación, porque los codificadores de voz y de audio han sido eliminados.
- No dispone de tool calling, agentes, modo thinking ni capacidades multimodales, según la información disponible.
- Soporte de `tokenizer.json` generado para cargar el tokenizador textual de forma estándar.
- Licencia Apache 2.0 compatible con uso comercial, con la advertencia de Qwen sobre no usar el audio para suplantación.

## Casos de uso

- Pipelines de locución en Mac: integrar el modelo en una herramienta de escritorio en Apple Silicon que lea texto y utilice voces ya preparadas en un banco de referencias, evitando el coste de reencodificar el audio en cada ejecución.
- Generación de audiolibros con voces fijas: utilizar un catálogo de voces previamente codificadas con el modelo completo y sintetizar capítulos largos en local con MLX, reduciendo el consumo de memoria frente al modelo 4-bit completo.
- Asistentes de voz en aplicaciones de accesibilidad: convertir texto a voz en un entorno macOS o iOS sin conexión para usuarios con discapacidad visual, seleccionando una voz almacenada en el dispositivo.
- Prototipado de agentes conversacionales: generar mensajes de voz en 10 idiomas dentro de un bucle de diálogo controlado por texto, siempre que las voces estén precalculadas y el agente solo necesite emitir audio.
- Evaluación comparativa de voces: comparar la salida de varias voces precalculadas con el mismo texto en los 10 idiomas soportados, como paso previo a la selección de voces para producción.
- Generación de contenido con voz consistente en aplicaciones internas: usar una única voz codificada para avisos, notificaciones y audios de documentación en corpus multilingües pequeños, sin necesidad de entrenar modelos nuevos.
- Despliegue ligero en servidores con memoria limitada: reducir la huella en ~250 MB al no cargar los codificadores, útil cuando ya se dispone de un servicio externo que produce los códigos de voz.
- Integración con flujos MLX existentes: reutilizar el stack de `mlx-community` en scripts de inferencia que no necesitan la fase de registro de voces y optimizar tiempos de arranque del proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo indica que se ha verificado la generación de voz en inglés y que los demás idiomas no se probaron; no hay métricas objetivas (MOS, RTF, WER) ni comparaciones con otros TTS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el repo ocupa 2,1 GB y el autor no reporta cuantificación ni consumo en ejecución. En Apple Silicon con MLX, se espera que los pesos 4-bit ocupen aproximadamente el tamaño del fichero más el estado de inferencia, pero no hay datos oficiales.
- GPU recomendadas: Apple Silicon con soporte MLX (series M1, M2, M3, M4). En GPUs NVIDIA o AMD no es directamente ejecutable sin conversión, porque la librería `mlx` no las soporta.
- ¿Cabe en GPU consumer?: sí en Apple Silicon de gama media y alta, ya que el modelo 4-bit cabe cómodamente en memoria unificada de 16 GB o más. En RTX 4090 o A100 no aplica directamente por la ruta MLX; requeriría reconversión a otro formato.
- Opciones de despliegue: librería `mlx` y ecosistema `mlx-community` para Apple Silicon; no se documentan instrucciones para vLLM, llama.cpp, Ollama o TGI, ya que el autor indica que los loaders estándar del modelo completo pueden rechazar estos ficheros al faltar los encoders.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jonnygravity/qwen3-tts-12hz-1.7b-base-mlx-4bit-voice | 1.7B nominales (recuento real no disponible) | no disponible | Solo generación de voz; codificadores eliminados | Apache 2.0 | HF; 0 descargas y 0 likes |
| mlx-community/Qwen3-TTS-12Hz-1.7B-Base-4bit | 1.7B nominales | no disponible | TTS completo con encoders de voz | Apache 2.0 | HF; mayor tamaño (~2,34 GB) |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1.7B nominales | no disponible | Modelo original de Qwen para TTS en 10 idiomas | Apache 2.0 | HF; modelo base oficial |
| Otros TTS comparables (Coqui XTTS, VITS, Bark) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No puede crear una voz a partir de una grabación: los encoders `speaker_encoder.*` (76 tensores) y `encoder.*` (225 tensores) han sido eliminados. El modelo solo habla con voces codificadas previamente con el modelo completo.
- Los `config.json` y `speech_tokenizer/config.json` no se han actualizado y siguen referenciando los encoders inexistentes, lo que puede romper loaders que esperan el modelo completo.
- Solo se ha verificado la sín tesis de voz en inglés; los otros nueve idiomas no se han probado en esta versión, por lo que su calidad y pronunciación son inciertas.
- El repo no está respaldado por Qwen y no es una release oficial; cualquier cambio o bug debe atribuirse a la conversión comunitaria.
- Riesgo de alucinación y errores de pronunciación en idiomas poco probados y en textos largos, aunque no hay datos objetivos al respecto.
- Licencia Apache 2.0, compatible con uso comercial. Qwen solicita no usar el audio generado para suplantar a personas ni para engañar, y etiquetar los resultados como generados por IA.
- El recuento de parámetros indicado por la plataforma no está verificado; no debe usarse para estimar tamaño de pesos ni VRAM reales.
- No existe soporte documentado para vLLM, TGI, llama.cpp u Ollama en este formato, y los loaders estándar pueden requerir modificaciones para cargar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jonnygravity/qwen3-tts-12hz-1.7b-base-mlx-4bit-voice
- Modelo base en MLX 4-bit: https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-1.7B-Base-4bit
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Revisión base usada para la conversión: https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-1.7B-Base-4bit/tree/37e955a1deb861c088ae5f3a67043185f3d1a60c
- Fichero de licencia: https://huggingface.co/jonnygravity/qwen3-tts-12hz-1.7b-base-mlx-4bit-voice/blob/main/LICENSE
- Fichero NOTICE con los cambios: https://huggingface.co/jonnygravity/qwen3-tts-12hz-1.7b-base-mlx-4bit-voice/blob/main/NOTICE
