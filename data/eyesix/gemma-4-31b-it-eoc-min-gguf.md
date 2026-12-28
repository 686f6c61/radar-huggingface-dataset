# Eyesix/gemma-4-31B-it-eoc-min-GGUF

## Resumen

Gemma 4 31B It EOC Min GGUF es una cuantización en formato GGUF del modelo google/gemma-4-31B-it, publicada por el usuario Eyesix el 28 de diciembre de 2026. Se trata de un empaquetado de un único archivo de 8,39 GB pensado para su ejecución con llama.cpp y Ollama, y no de un modelo entrenado desde cero: el autor no aporta detalles sobre el proceso de cuantización más allá del nombre "eoc-min".

El modelo base es un transformer denso de aproximadamente 30.697 millones de parámetros (unos 31B nominales), orientado a generación de texto conversacional en inglés, con etiquetas de think para razonamiento explícito. Al ser una cuantización GGUF, el interés práctico está en que reduce el peso del modelo a 8,4 GB, lo que permite ejecutarlo en GPUs de consumo con suficiente VRAM.

La ficha es relevante ahora porque los GGUF de modelos de 31B en cuantizaciones agresivas son la vía habitual para probar modelos grandes en hardware local; sin embargo, la información publicada por el autor es mínima (sin benchmark, sin ficha de cuantización ni idiomas declarados), por lo que esta ficha recoge solo lo verificable en los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de google/gemma-4-31B-it; no se detalla en la model card) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el nombre del archivo sugiere "eoc-min"; sin ficha técnica) |
| Idiomas soportados | No disponible (la model card está en inglés y las etiquetas no declaran idiomas) |
| Licencia | Apache-2.0 en metadatos Hub; la model card remite a la Gemma 4 License de Google |
| Formato de pesos | GGUF (archivo único `gemma-4-31B-it-eoc-min.gguf`, 8,39 GB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en la información proporcionada. Los metadatos indican que google/gemma-4-31B-it es un modelo de generación de texto conversacional de ~30,7B parámetros, y la model card del GGUF lo describe como "compact GGUF build" del modelo original. No hay datos sobre número de capas, dimensiones, mecanismos de atención, longitud de contexto ni configuración de cabezas.

Tampoco se documenta el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) ni el procedimiento de cuantización aplicado por Eyesix. El nombre del archivo ("eoc-min") sugiere una cuantización mínima o mínimo-tamaño, pero no se especifica el tipo de cuantización (por ejemplo, Q4_K_M, Q2_K) ni si hubo fine-tuning o modificación de pesos frente al original.

## Capacidades

- Generación de texto conversacional multi-turno (la etiqueta `conversational` está presente en los metadatos).
- Razonamiento explícito mediante etiquetas think, según la convención de la familia Gemma 4 it.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Ejecutable con llama.cpp (el ejemplo de la model card usa `llama-cli` con `-ngl 99 -fa on`) y con Ollama (`ollama run hf.co/Eyesix/gemma-4-31B-it-eoc-min-GGUF`).
- Capacidades de código, matemáticas, tool calling o visión: no documentadas en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: cargar el GGUF de 8,39 GB con llama.cpp o Ollama permite ejecutar un modelo de ~31B en tarjetas con 10-12 GB de VRAM, útil para prototipos y pruebas offline.
- Chat conversacional en escritorio: el formato GGUF y la etiqueta `conversational` facilitan desplegar un asistente local en herramientas como Ollama sin infraestructura en la nube.
- Integración en pipelines de llama.cpp: el archivo único permite automatizar la descarga y ejecución en scripts de evaluación interna o benchmarking de modelos locales.
- Despliegue en flujos compatibles con endpoints de Hugging Face: la etiqueta `endpoints_compatible` indica que el repositorio puede consumirse desde la API de inferencia de HF.
- Pruebas de reducción de huella de memoria: al ser una cuantización agresiva, sirve para medir la degradación de calidad frente al modelo base en tareas concretas antes de optar por cuantizaciones mayores.
- Servidores de bajo coste o entornos con GPUs limitadas: con 8,4 GB de pesos, se puede servir una única instancia en una A10G o RTX 4090 compartida sin necesidad de modelos distribuidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 8,39 GB, por lo que se necesitan al menos ~9-10 GB de VRAM para carga completa en GPU; con contexto largo se requiere más memoria para la caché KV (no cuantificada en la ficha).
- GPU recomendadas: A10G, L4, RTX 4090 o RTX 3090 permiten cargar todo el modelo en VRAM; en H100/A100 sobra capacidad, aunque no se aportan cifras de throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12GB, RTX 4070, RTX 4070 Ti, RTX 4080, RTX 4090).
- Opciones de despliegue: llama.cpp (`llama-cli`, con `-ngl 99 -fa on`), Ollama (`ollama run hf.co/Eyesix/gemma-4-31B-it-eoc-min-GGUF`) y endpoints compatibles de Hugging Face. No se documenta vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eyesix/gemma-4-31B-it-eoc-min-GGUF | ~30,7B | No disponible | No disponible | Apache-2.0 / Gemma 4 License | Hugging Face, llama.cpp, Ollama |
| google/gemma-4-31B-it (base) | ~30,7B | No disponible | No disponible | Gemma 4 License | Hugging Face |
| Otras cuantizaciones GGUF de Gemma 4 31B | ~30,7B | No disponible | No disponible | Gemma 4 License | No disponible en la información proporcionada |

No se dispone de cifras de rendimiento ni de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y formato de distribución.

## Limitaciones y advertencias

- Sesgos: el modelo base es de Google, pero no se documentan sesgos específicos en la ficha; al ser una cuantización de ~31B en 8,4 GB, es probable cierta pérdida de calidad y de adherencia a instrucciones frente al modelo en precisión completa.
- Riesgo de alucinación: no evaluado por el autor; los GGUF cuantizados de forma agresiva suelen aumentar el riesgo en tareas de razonamiento y código.
- Limitaciones de contexto e idioma: no se declara la longitud de contexto ni la lista de idiomas; la model card está en inglés, así que no hay evidencia de rendimiento en castellano.
- Licencia: los metadatos del Hub indican Apache-2.0, pero la model card remite a la Gemma 4 License de Google; es necesario revisar los términos de la Gemma 4 License antes de un uso comercial, ya que las condiciones de Apache-2.0 y de la licencia de Google pueden ser incompatibles.
- Piezas ausentes: no hay información sobre la quantización aplicada, la longitud de contexto efectiva ni la fecha de conversión al GGUF, lo que dificulta reproducir la conversión o auditar el proceso.
- Reputación: el repositorio tiene 0 descargas y 0 "likes" en el momento de su publicación, y el autor no es el desarrollador original del modelo; conviene verificar el hash del archivo y compararlo con el modelo base antes de usarlo en producción.
- No hay tests de calidad ni comparativas publicadas; el uso en producción debería ir precedido de evaluaciones propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eyesix/gemma-4-31B-it-eoc-min-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
