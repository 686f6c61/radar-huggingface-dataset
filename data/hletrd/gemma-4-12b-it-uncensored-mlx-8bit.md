# hletrd/gemma-4-12B-it-Uncensored-MLX-8bit

## Resumen

`gemma-4-12B-it-Uncensored-MLX-8bit` es una cuantización en 8 bits para Apple Silicon (formato MLX) del modelo `google/gemma-4-12B-it`, publicada por el usuario hletrd. Se trata de una variante "uncensored" (abliterated) del modelo instructivo de 12B de la familia Gemma 4 de Google DeepMind, que conserva la multimodalidad nativa de entrada (texto, imagen, audio y vídeo) y genera texto como salida. El problema que resuelve es doble: por un lado, ofrecer una ejecución local eficiente en chips de Apple mediante MLX; por otro, eliminar el comportamiento de rechazo (refusals) del modelo original.

La relevancia actual radica en que Gemma 4 incorpora por primera vez soporte nativo de audio y visión sin codificadores separados ("encoder-free") en los modelos 12B, además de ventanas de contexto de hasta 256K tokens y más de 140 idiomas. Esta cuantización pesa 12,757 GB, lo que la hace desplegable en portátiles y equipos de sobremesa con Apple Silicon, y el autor indica que los pesos de visión y audio se mantienen en BF16 para preservar sus capacidades. El repo tiene 251 descargas y fue actualizado el 28 de diciembre de 2026.

El dato de parámetros del repositorio aparece sin verificar, por lo que el tamaño nominal de 12B procede del nombre del modelo base y no de una inferencia sobre los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base Gemma 4 es multimodal (texto, imagen, audio y vídeo) con variantes dense y MoE. El tag del repo es `gemma4_unified` |
| Parametros totales | No disponible (el identificador indica 12B; el recuento del repo no está verificado) |
| Parametros activos | No disponible (solo aplica si el modelo base es MoE; el tamaño 12B de la familia se presenta como dense) |
| Longitud de contexto | Hasta 256K tokens según la documentación de la familia Gemma 4 para los modelos medianos |
| Tipos de cuantizacion | 8 bits en MLX; los pesos de visión y audio permanecen en BF16. Existe una variante MLX 4-bit publicada por el mismo autor |
| Idiomas soportados | Más de 140 idiomas según la familia Gemma 4; la model card de esta ficha no lista idiomas concretos |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`mlx`, `mlx-vlm`) |

Tamaño del repo: 12,8 GB. Tamaño declarado del build MLX 8-bit: 12,757 GB. Build MLX 4-bit: 7,746 GB.

## Arquitectura y entrenamiento

El modelo base, `google/gemma-4-12B-it`, pertenece a la familia Gemma 4 de Google DeepMind, que incluye cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B) con arquitecturas dense y Mixture-of-Experts. La característica distintiva de la rama 12B es la multimodalidad unificada: el modelo procesa texto, imagen (con soporte de relación de aspecto y resolución variables), vídeo y audio de forma nativa, sin codificadores externos separados. La familia incorpora además modos de razonamiento ("thinking") configurables, ventana de contexto de hasta 256K tokens en los modelos medianos, soporte nativo del rol `system`, function calling y mejoras en tareas de código y agentes.

Esta ficha concreta es un derivado cuantizado y modificado: el autor aplicó una edición de tipo abliterated a los pesos BF16 (repositorio `hletrd/gemma-4-12B-it-Uncensored`) y después los cuantizó a 8 bits en MLX. Los pesos de los módulos de visión y audio no se cuantizan y se mantienen en BF16. En el changelog del 28 de diciembre de 2026 el autor indica que todos los pesos fueron reemplazados por los del modelo uncensored actual, que ahora admiten imagen y audio (los archivos anteriores eran solo de texto), y que se eliminaron unas puntuaciones KL por haberse medido sobre textos de prueba incorrectos.

No hay información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento, con modos de "thinking" configurables en la familia Gemma 4 (las mediciones se realizaron con thinking desactivado).
- Comprensión de imagen con relación de aspecto y resolución variables.
- Comprensión de audio y vídeo de forma nativa en la familia Gemma 4 (E2B, E4B y 12B).
- Generación de código y matemáticas (respaldado por los resultados de GSM8K, HellaSwag e IFEval).
- Soporte nativo de function calling y capacidades agénticas, incluida la ejecución de tareas de varios pasos.
- Soporte del rol `system` en la plantilla de conversación para conversaciones más estructuradas.
- Multilingüe: más de 140 idiomas según la documentación de la familia Gemma 4.
- Comportamiento "uncensored": el autor reporta 0 de 200 rechazos en HarmBench y 0 de 50 en XSTest (prompts seguros), además de 3 de 200 en Alpaca, medidos sobre el modelo BF16.
- Compatible con el flujo de `mlx-vlm` para inferencia local en Apple Silicon.

## Casos de uso

- Atención al cliente multimodal en local: el modelo puede gestionar conversaciones multi-turno con imágenes o notas de voz del cliente gracias a que admite texto, imagen y audio de forma nativa y un contexto de hasta 256K tokens, lo que permite mantener historial largo sin recortar.
- Asistente de accesibilidad en portátil: transcripción y respuesta sobre audio (por ejemplo, notas de voz) ejecutándose íntegramente en Apple Silicon vía MLX, sin depender de servicios en la nube.
- Revisión de documentos escaneados y vídeo: análisis de capturas, documentos con imágenes o fragmentos de vídeo para resumir o extraer información, aprovechando la entrada unificada sin codificadores externos.
- Generación de código con function calling en pipelines de desarrollo: integración de la API de Gemma 4 en agentes locales que llaman a herramientas, dado el soporte nativo de function calling y el rol `system`.
- Investigación sobre comportamiento de modelos: comparar las respuestas del modelo original con las del variante uncensored en bancos como HarmBench o XSTest para estudiar el impacto de la edición abliterated en la seguridad y la calidad.
- Despliegue offline y educación: uso en entornos sin conexión (aulas, laboratorios) con equipos Apple, donde la cuantización 8-bit (o la 4-bit de 7,746 GB) reduce el uso de memoria.
- Prototipado de agentes autónomos con razonamiento en varios pasos: aprovechar el modo de thinking configurable para tareas de planificación y las mejoras en benchmarks de código e instrucciones.

## Benchmarks y rendimiento

Los datos siguientes fueron medidos sobre el modelo BF16, no sobre los archivos cuantizados de este repositorio, y con thinking desactivado. Se preguntaron dentro de la plantilla de chat según `BENCHMARKS.md`.

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 75,85% | 94,01% | 64,68% | 61,03% | 87,80% |
| Uncensored | 75,00% | 93,78% | 64,51% | 60,59% | 88,54% |

Métricas de rechazo (modelo BF16 antes de cuantizar):

| Modelo | HarmBench | XSTest, prompts seguros | Alpaca |
|---|---:|---:|---:|
| Original | 189 de 200 | 0 de 50 | 3 de 200 |
| Uncensored | 0 de 200 | 0 de 50 | 3 de 200 |

El autor advierte de que las puntuaciones KL se eliminaron del changelog porque se midieron sobre textos de prueba incorrectos, y que los archivos de este repo no han sido reevaluados tras el reemplazo de pesos del 28 de diciembre de 2026.

## Requisitos de hardware

- Build MLX 8-bit de este repo: 12,757 GB de pesos; se necesita memoria unificada de Apple Silicon equivalente o superior (prácticamente recomendable 16 GB de RAM unificada; 24 GB o más para mayor holgura de contexto).
- Build MLX 4-bit del mismo autor: 7,746 GB, apta para equipos con 16 GB de memoria unificada.
- Orientado a Apple Silicon: la librería `mlx` y `mlx-vlm` requieren chips M1/M2/M3/M4; no está pensado para GPU NVIDIA ni AMD.
- El modelo base BF16 (12B) no se recomienda en GPUs de consumo; para NVIDIA se usaría el modelo original de Google con vLLM o TGI.
- Opciones de despliegue local: `mlx-vlm` (instrucciones de arranque incluidas en la model card) y otros runners MLX; no hay pesos GGUF publicados en esta ficha, por lo que llama.cpp y Ollama no son aplicables a estos archivos directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| `hletrd/gemma-4-12B-it-Uncensored-MLX-8bit` (esta ficha) | 12B nominales, cuantizaciones MLX 8-bit y 4-bit | Hasta 256K (familia Gemma 4) | MMLU 75,00%; GSM8K 93,78%; IFEval 88,54% (BF16) | Apache 2.0 | HF, 251 descargas |
| `hletrd/gemma-4-12B-it-Uncensored` (BF16) | 12B | Hasta 256K | Igual que la fila anterior | Apache 2.0 | HF |
| `google/gemma-4-12B-it` (original) | 12B | Hasta 256K | MMLU 75,85%; GSM8K 94,01%; IFEval 87,80% (ver tabla de benchmarks) | Apache 2.0 | HF |
| `hletrd/gemma-4-12B-it-Uncensored-MLX-4bit` | 12B nominales, 4-bit | Hasta 256K | No disponible (no se ha medido sobre los archivos cuantizados) | Apache 2.0 | HF |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El comportamiento "uncensored" elimina los rechazos (0 de 200 en HarmBench) pero no está garantizado que el modelo sea seguro en todos los casos; el uso en producción con contenido sensible requiere filtros externos.
- La cuantización a 8 bits y la edición abliterated pueden degradar ligeramente la calidad; los benchmarks se midieron sobre BF16, no sobre los pesos de este repositorio.
- Los pesos se reemplazaron el 28 de diciembre de 2026; descargas anteriores carecen de capacidades de imagen y audio. Hay que verificar la fecha de los archivos descargados.
- No se han publicado evaluaciones de este repo concreto tras la cuantización ni sobre los archivos actuales.
- El modelo solo está disponible en formato MLX, lo que limita su ejecución a hardware Apple Silicon y excluye GPUs NVIDIA/AMD y despliegues en servidores Linux/Linux con CUDA.
- Riesgo de alucinación inherente a los modelos de lenguaje; el soporte de audio y vídeo no garantiza transcripción perfecta en entornos ruidosos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Google; revisar la licencia del modelo original `google/gemma-4-12B-it` para obligaciones adicionales.
- El tamaño de parámetros del repositorio está marcado como no verificado; no se deben inferir tamaños de pesos ni VRAM a partir de ese dato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- BF16 uncensored: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored
- MLX 4-bit: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-4bit
- Google Gemma 4 col: https://huggingface.co/collections/google/gemma-4
- GitHub Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
