# hletrd/gemma-4-12B-it-Uncensored-MLX-8bit

## Resumen

`hletrd/gemma-4-12B-it-Uncensored-MLX-8bit` es una cuantización en 8 bits para MLX del modelo `google/gemma-4-12B-it`, publicada por el usuario hletrd. Se trata de una variante "abliterated" (sin mecanismos de rechazo) del Gemma 4 12B Unified de Google DeepMind, orientada a ejecución local en Apple Silicon mediante la librería `mlx-lm`. El modelo conserva únicamente los pesos de texto: los encoders de visión y audio del modelo base han sido eliminados, por lo que no procesa imágenes ni audio.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y MoE, ventanas de contexto de hasta 256K tokens, soporte multilingüe en más de 140 idiomas y modos de razonamiento configurables. La variante abliterated reduce la tasa de rechazo en HarmBench del 94,5 % al 0,5 %, con un coste de divergencia KL de 0,0274 frente al modelo base, lo que la hace útil para aplicaciones donde el filtrado de seguridad del modelo original resulta restrictivo.

La cuantización 8-bit ocupa 12,652 GB en disco y mantiene un KL medio de 0,26316 frente a la versión BF16 abliterated, con un top-1 del 83,12 % en las evaluaciones realizadas por el autor. Está publicada bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window local + atención global intercalada, p-RoPE, Keys y Values unificados en capas globales) |
| Parametros totales | 11,95B (modelo base Gemma 4 12B Unified) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | 8-bit MLX (12,652 GB); el autor publica también una variante BF16 abliterated |
| Idiomas soportados | No disponibles en la ficha; el modelo base soporta más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 12B Unified es un transformer denso de 48 capas y 11,95B de parámetros, con un vocabulario de 262K tokens. Emplea un mecanismo de atención híbrido que intercala atención local de ventana deslizante (1024 tokens) con atención global completa, garantizando que la última capa sea siempre global. Las capas globales usan Keys y Values unificados y Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. El modelo base es multimodal (texto, imagen, audio y vídeo) y sin encoders separados, pero esta variante elimina los encoders de visión y audio, conservando solo los pesos de texto.

El proceso de "abliteration" aplicado por hletrd modifica los pesos para suprimir la dirección de rechazo aprendida durante el ajuste de instrucciones. Según la model card, la tasa de rechazo en HarmBench pasa de 94,5 % (189/200) en el modelo base a 0,5 % (1/200) en la versión abliterated BF16, mientras que la tasa de rechazo seguro en XSTest se mantiene en 0,0 % y en Alpaca en 2,0 %. La divergencia KL de 3 textos frente al base es de 0,0274. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional en modo instruct.
- Razonamiento con modos de pensamiento configurables (etiquetas think), heredados del modelo base.
- Generación de código y matemáticas, con mejoras notables en benchmarks de coding según la documentación de Gemma 4.
- Soporte nativo de function calling y flujos agénticos multi-paso.
- Soporte nativo del rol `system` en conversaciones.
- Multilingüe en más de 140 idiomas (según el modelo base).
- Sin capacidades de visión ni audio: los encoders correspondientes han sido eliminados en esta variante.
- Comportamiento sin rechazo (uncensored/abliterated) ante solicitudes que el modelo base rechazaría.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 256K tokens, manteniendo el hilo de la conversación sin truncar historiales extensos.
- Generación de código en producción: soporta function calling y puede integrarse en pipelines de CI/CD para generar tests, revisar diffs o completar código con llamadas a herramientas.
- Agentes autónomos locales: su soporte de razonamiento multi-paso y rol `system` permite construir agentes que planifican y ejecutan tareas encadenadas en entornos de escritorio Apple Silicon.
- Investigación en seguridad y alineación: la variante abliterated permite estudiar el comportamiento del modelo sin filtrado de rechazo, comparando respuestas frente al modelo base en experimentos controlados.
- Asistentes personales sin restricciones temáticas: útil para aplicaciones creativas, escritura de ficción o discusión de temas sensibles donde el filtrado del modelo original resulta limitante.
- Procesamiento de documentos largos en local: con 256K tokens de contexto y ejecución en MLX, puede resumir o extraer información de contratos, informes o libros completos sin enviar datos a la nube.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de KL y top-1 que permiten usar este modelo como referencia para estudiar el impacto de la cuantización 8-bit en MLX.

## Benchmarks y rendimiento

Datos de abliteration publicados en la model card:

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3-text vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-12B-it` | 94,5 % (189/200) | 0,0 % (0/50) | 1,5 % | 0,0000 | 5/5 |
| Uncensored BF16 | 0,5 % (1/200) | 0,0 % (0/50) | 2,0 % | 0,0274 | 5/5 |

Datos de precisión de la cuantización (evaluados en NVIDIA GB10 con `bf16` frente a la versión abliterated BF16):

| Quant | Size | Mean KL | Chat KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|
| MLX 8bit | 12,652 GB | 0,26316 | 0,19246 | 83,12 % | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,7 GB para los pesos en 8-bit, más overhead de contexto KV; con 256K tokens de contexto el consumo de memoria puede crecer considerablemente.
- GPU recomendadas: Apple Silicon con memoria unificada de 16 GB o superior (M1/M2/M3/M4 Pro, Max o Ultra). El modelo está diseñado para `mlx-lm`, por lo que la ejecución nativa es en Mac.
- Cabe en GPU consumer: sí, en equipos Apple Silicon con al menos 16 GB de memoria unificada; en GPUs NVIDIA no es directamente compatible con MLX.
- Opciones de despliegue: `mlx-lm` (librería oficial para la que está empaquetado). No se ha publicado compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `hletrd/gemma-4-12B-it-Uncensored-MLX-8bit` | 11,95B | 256K | Apache 2.0 | MLX safetensors 8-bit | Solo texto, abliterated |
| `google/gemma-4-12B-it` | 11,95B | 256K | Apache 2.0 | Safetensors BF16 | Multimodal completo, con filtrado |
| Gemma 4 12B Unified abliterated BF16 (hletrd) | 11,95B | 256K | Apache 2.0 | Safetensors BF16 | Misma abliteration, mayor tamaño (~24 GB) |
| Gemma 4 26B A4B | 26B (MoE, 4B activos) | 256K | Apache 2.0 | Safetensors | Mayor capacidad, requiere más memoria |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que implica que el modelo puede generar contenido dañino, ilegal o sesgado sin filtrado; no es adecuado para despliegues públicos sin capas de moderación adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; la supresión del rechazo puede aumentar la confianza en respuestas incorrectas.
- Sin capacidades de visión ni audio: los encoders han sido eliminados, por lo que no debe usarse para tareas multimodales.
- La cuantización 8-bit introduce una divergencia KL media de 0,26316 frente a BF16, con posible degradación en tareas sensibles a la precisión.
- El modelo está empaquetado para MLX, lo que limita su despliegue a entornos Apple Silicon; no hay soporte documentado para GPUs NVIDIA o AMD.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene su propia licencia de uso que conviene revisar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- El recuento de parámetros no está verificado por la plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Technical Report: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- BENCHMARKS.md: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
