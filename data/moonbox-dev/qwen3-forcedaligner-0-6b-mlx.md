# moonbox-dev/Qwen3-ForcedAligner-0.6B-MLX

## Resumen

Qwen3-ForcedAligner-0.6B-MLX es una conversión a formato MLX del modelo Qwen3-ForcedAligner-0.6B de Alibaba Qwen, publicada por el usuario moonbox-dev. Se trata de un modelo especializado en alineación forzada (forced alignment) de audio y texto: dado un fragmento de audio y su transcripción, devuelve las marcas temporales (timestamps) de inicio y fin de cada unidad (palabra o token) en el audio. No es un modelo generativo de propósito general, sino una herramienta de ASR auxiliar para sincronización precisa.

El binario base tiene 0,6 mil millones de parámetros y está pensado para ejecutarse en Apple Silicon mediante la librería mlx-audio. La conversión ofrece tres precisiones (bf16, fp16 y 8bit) y verifica numéricamente cada build frente al modelo original en PyTorch: según la model card, el 99,5-99,6 % de los límites temporales son idénticos al original y el 100 % quedan dentro de una tolerancia de 80 ms, con un error medio de 0,33-0,44 ms.

La relevancia de esta ficha es doble: por un lado, permite ejecutar alineación forzada local en Macs sin GPU dedicada; por otro, sirve como ejemplo de conversión MLX con validación numérica explícita, algo poco habitual en repos derivados. El repo ocupa 7,0 GB porque incluye las tres precisiones empaquetadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, tarea de alineación forzada); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, fp16, 8bit (carpetas separadas en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con config.json, tokenizer_config.json, vocab.json, merges.txt y preprocessor_config.json |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3-ForcedAligner-0.6B. Por el nombre y la tarea (pipeline `automatic-speech-recognition`, etiqueta `forced-alignment`), se infiere un encoder de audio acoplado a un decoder de texto que, dado un par (audio, transcripción), predice los límites temporales de cada unidad textual. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO.

Lo que sí documenta la model card es el proceso de conversión: cada precisión se valida contra el modelo PyTorch original con las mismas entradas. Para bf16 se reporta 99,5 % de límites idénticos y 100 % dentro de 80 ms (media 0,44 ms); para fp16, 99,6 % idénticos y 100 % dentro de 80 ms (media 0,33 ms); para 8bit, 99,5 % idénticos y 100 % dentro de 80 ms (media 0,39 ms). Esta validación numérica es la innovación técnica destacable del repo: cuantifica la degradación de cada build en lugar de asumirla.

## Capacidades

- Alineación forzada audio-texto: devuelve timestamps de inicio y fin por unidad (palabra o token) dada una transcripción.
- Generación de marcas temporales a nivel de palabra y de token, según se desprende de la comparación "same units" de la model card.
- Integración con mlx-audio para ejecución en Apple Silicon.
- Pipeline declarado: `automatic-speech-recognition`.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo conversacional).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible en la informacion proporcionada.
- Capacidades especiales: tres builds de precisión con validación numérica frente al original.

## Casos de uso

- Subtitulado automático con sincronización precisa: dado un audio y su transcripción (por ejemplo, generada por un ASR previo), el modelo devuelve los tiempos de cada palabra para generar ficheros SRT/VTT con marcas ajustadas al audio real, corrigiendo los desfases típicos de ASR sin timestamps.
- Karaoke y resaltado de texto sincronizado: en aplicaciones de reproducción de audio con letra, los timestamps por palabra permiten resaltar la sílaba o palabra activa en tiempo real; el tamaño 0,6B y la ejecución local en MLX lo hacen viable en un Mac de sobremesa.
- Anotación de corpus lingüísticos: investigadores que necesitan alinear transcripciones ortográficas con audio para estudios fonéticos o de corpus pueden usar el modelo para producir alineaciones a nivel de palabra de forma masiva y local, sin depender de servicios en la nube.
- Control de calidad de transcripciones ASR: comparar los límites predichos por el alineador con los del ASR permite detectar segmentos donde la transcripción y el audio no concuerdan (posibles errores de reconocimiento o audio corrupto).
- Edición de vídeo asistida por texto: en herramientas de edición que permiten cortar por palabra (text-based editing), los timestamps por palabra posibilitan seleccionar y recortar fragmentos de audio/vídeo directamente desde la transcripción.
- Doblaje y localización: para sincronizar doblajes o generar pistas de subtítulos en distintos idiomas, la alineación forzada del texto traducido contra el audio original (o viceversa) aporta los puntos de anclaje temporales necesarios.
- Pipelines de accesibilidad: generación de subtítulos sincronizados para vídeos corporativos o educativos ejecutados íntegramente en local en hardware Apple, sin enviar audio a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye métricas de fidelidad de la conversión frente al modelo PyTorch original:

| Precision | Limites identicos | Dentro de 80 ms | Error medio |
|---|---|---|---|
| bf16 | 99,5 % | 100 % | 0,44 ms |
| fp16 | 99,6 % | 100 % | 0,33 ms |
| 8bit | 99,5 % | 100 % | 0,39 ms |

## Requisitos de hardware

- VRAM/unified memory estimada: el peso del modelo en bf16/fp16 es de 1,84 GB y en 8bit de 1,27 GB (tamaños de `model.safetensors` reportados en la model card); el consumo real de memoria añade overhead del runtime MLX y del encoder de audio.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no está pensado para CUDA.
- Cabe en consumer GPU: sí, en cualquier Mac con Apple Silicon; el repo completo ocupa 7,0 GB por incluir las tres precisiones, pero solo hay que descargar la carpeta de la precisión deseada.
- Opciones de despliegue: librería mlx-audio (declarada en la model card); vLLM, llama.cpp, Ollama y TGI no están soportados para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3-ForcedAligner-0.6B-MLX (este) | 0,6B | no disponible | MLX safetensors | apache-2.0 | Apple Silicon |
| Qwen/Qwen3-ForcedAligner-0.6B (original) | 0,6B | no disponible | PyTorch safetensors | apache-2.0 | GPU/CPU genérica |
| WhisperX (alineador) | no disponible | no disponible | PyTorch | no disponible | GPU/CPU |
| Montreal Forced Aligner (MFA) | no aplica (GMM/HMM) | no aplica | no aplica | no disponible | CPU |

La comparación con WhisperX y MFA es orientativa por categoría de tarea (alineación forzada); no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de alineación forzada, no un generador de texto ni un asistente conversacional; no debe usarse para tareas generativas.
- Requiere una transcripción de entrada; no transcribe audio por sí mismo.
- Solo funciona en Apple Silicon vía MLX; no hay build para CUDA, ROCm ni CPU genérica en este repo.
- El repo incluye tres precisiones (7,0 GB en total); descargar solo la carpeta necesaria para ahorrar espacio.
- La model card no documenta sesgos, idiomas soportados ni comportamiento ante audio ruidoso o transcripciones incorrectas; el riesgo de alucinación de timestamps en segmentos ambiguos no está cuantificado.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar la licencia del modelo base original (Qwen/Qwen3-ForcedAligner-0.6B) por si impone condiciones adicionales.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación de la comunidad; tratar como build experimental pese a la validación numérica reportada por el autor.
- La fecha de creación (2026-12-03) es posterior a la fecha de referencia habitual; verificar la vigencia del repo antes de integrarlo en producción.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/moonbox-dev/Qwen3-ForcedAligner-0.6B-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Paper referenciado (arXiv:2601.21337): https://arxiv.org/abs/2601.21337
- Librería mlx-audio: no disponible en la informacion proporcionada
- Repositorio MLX de Apple: no disponible en la informacion proporcionada
