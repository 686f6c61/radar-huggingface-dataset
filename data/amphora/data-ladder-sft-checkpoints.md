# amphora/data-ladder-sft-checkpoints

## Resumen

`amphora/data-ladder-sft-checkpoints` es una colección de checkpoints de ajuste fino supervisado (SFT) sobre los modelos base Qwen/Qwen3.5-4B y Qwen/Qwen3.5-9B, publicada por el usuario amphora. No es un modelo único, sino un repositorio de 48 directorios de modelos cargables que documentan una "escalera de datos" (data ladder): seis niveles (r1, r2, r3a, r3b, r4 y r4p) en los que se mantiene fija la receta de entrenamiento y el número de instancias (9.830 filas, salvo r4p con 20.503) mientras varía la naturaleza de los datos de entrenamiento, desde preguntas de investigación abiertas hasta trazas agénticas verificadas.

El propósito es experimental: comparar cómo distintas calidades y formatos de datos afectan al rendimiento del modelo ajustado, usando diferentes profesores (Qwen3-30B-A3B, Qwen3.8-27B y GPT-6.1 Sol) para generar las trazas. El repositorio ocupa 2.100,8 GB y contiene pesos en fp32, configuraciones, tokenizers y plantillas de chat, además de logs en algunos niveles.

Es relevante para investigadores interesados en metodologías de destilación y SFT, ya que ofrece checkpoints intermedios (cerca del final de las épocas 3, 4 y 5) y finales para cada nivel, permitiendo estudiar la evolución del entrenamiento. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B y Qwen3.5-9B; detalles no disponibles) |
| Parametros totales | 4B y 9B (según el tamaño del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (límite usado durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (directorios HF cargables con config, tokenizer y chat template) |

## Arquitectura y entrenamiento

Los checkpoints se derivan de los modelos Qwen3.5-4B y Qwen3.5-9B mediante ajuste fino completo (full fine-tune) con TRL SFTTrainer y FSDP2 sobre 2 GPU. La receta es idéntica en todos los niveles y tamaños: learning rate 1e-5, schedule coseno, 5% de warm-up, 32 filas por paso de optimizador, 6 épocas y un límite de 65.536 tokens. Las trazas de Qwen reciben supervisión completa (razonamiento y respuesta), lo que implica el uso de etiquetas think en el formato de entrenamiento.

La "escalera de datos" define seis niveles con 9.830 filas cada uno (excepto r4p): r1 usa ResearchMath-77k con una traza `\boxed{}` por problema generada por Qwen3-30B-A3B; r2 usa los mismos problemas con respuestas de Qwen3.8-27B; r3a y r3b emplean tareas de investigación verificables con y sin filtrado por checker; r4 añade trazas agénticas de terminal (Harbor) verificadas; y r4p combina r4 con 10.673 filas de GPT-6.1 Sol sin razonamiento (CoT-proxy loss), totalizando 20.503 filas. Esto da 1.848 pasos para r1–r4 y 3.846 pasos para r4p.

## Capacidades

- Generación de texto y razonamiento matemático, orientado a problemas de investigación y tareas verificables.
- Resolución de problemas con trazas de razonamiento (etiquetas think) y respuestas en formato `\boxed{}`.
- Capacidades agénticas en el nivel r4: trazas de terminal (Harbor) con verificación de resultados.
- Soporte de tool calling y uso de herramientas en el nivel r3a (respuestas sin herramientas) y r4 (con terminal).
- Razonamiento multi-paso en tareas de investigación con checker automático.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Modo de razonamiento extendido (CoT) en las trazas de Qwen; r4p incluye respuestas sin razonamiento de GPT-6.1 Sol.

## Casos de uso

- Investigación en metodologías de SFT: comparar el efecto de distintos profesores (Qwen3-30B-A3B, Qwen3.8-27B, GPT-6.1 Sol) y formatos de datos sobre el rendimiento final, usando los checkpoints intermedios y finales de cada nivel.
- Evaluación de destilación de razonamiento: analizar cómo las trazas con etiquetas think de un profesor de 30B se transfieren a modelos de 4B y 9B, midiendo la calidad de las respuestas `\boxed{}` en problemas matemáticos.
- Desarrollo de agentes de terminal: el nivel r4 proporciona checkpoints entrenados con trazas agénticas verificadas de Harbor, adecuados para prototipar agentes que ejecutan comandos y comprueban resultados.
- Estudio de filtrado de datos: comparar r3a (respuestas libres) frente a r3b (filtradas por checker) para cuantificar el impacto del filtrado en la calidad del modelo.
- Análisis de pérdida CoT-proxy: r4p permite estudiar el efecto de mezclar respuestas sin razonamiento (GPT-6.1 Sol) con trazas de razonamiento, útil para investigar cuándo el razonamiento explícito aporta valor.
- Reproducción de experimentos: la receta fija (lr, épocas, pasos, límite de contexto) y los checkpoints intermedios permiten reproducir curvas de entrenamiento y validar hipótesis sobre escalado de datos.
- Base para fine-tuning posterior: los checkpoints finales de 4B y 9B en fp32 sirven como punto de partida para ajustes específicos en dominios matemáticos o agénticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para modelos de 4B y 9B en fp32, los pesos ocupan aproximadamente 16 GB y 36 GB respectivamente; en cuantizaciones de 4 bits se reducirían a unos 2-3 GB y 5-6 GB, pero estos cálculos no proceden de la ficha del autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (los pesos en fp32 de 9B no caben en GPU de consumo típicas de 24 GB sin cuantizar).
- Opciones de despliegue: los directorios son modelos HF cargables (config, tokenizer, chat template), por lo que son compatibles con frameworks estándar de Hugging Face; no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amphora/data-ladder-sft-checkpoints (Qwen3.5-4B/9B) | 4B y 9B | 65.536 tokens (límite de entrenamiento) | Sin benchmarks publicados | Apache 2.0 | Hugging Face (47/48 checkpoints subidos) |
| Qwen/Qwen3.5-4B | 4B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos base en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto de entrenamiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser ajustes sobre Qwen3.5, heredan los sesgos de los modelos base y de los datos sintéticos generados por profesores.
- Riesgo de alucinación: no evaluado; los datos de entrenamiento incluyen respuestas generadas por modelos (Qwen3-30B-A3B, Qwen3.8-27B, GPT-6.1 Sol) que pueden contener errores no filtrados en los niveles r1, r2 y r3a.
- Limitaciones de contexto o idioma: el entrenamiento usa un límite de 65.536 tokens; los idiomas soportados no están especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base y de los datos de entrenamiento (ResearchMath-77k, trazas de GPT-6.1 Sol) antes de uso en producción.
- Caveats para producción: es un repositorio experimental de investigación con checkpoints intermedios, no un modelo optimizado para despliegue; los pesos están en fp32 (2.100,8 GB en total), lo que dificulta su uso directo sin cuantización; el checkpoint final de qwen3.5-9b/r4p estaba pendiente en la última comprobación (47/48 subidos); no hay benchmarks publicados que avalen el rendimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amphora/data-ladder-sft-checkpoints
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
