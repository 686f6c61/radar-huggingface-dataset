# danxx891/shake-the-flass

## Resumen

Shake the Flass es un modelo de lenguaje de tipo GPT minúsculo (17.016.576 parámetros) desarrollado por el usuario danxx891 como parte de un experimento divulgativo sobre colapso de modelos (model collapse). Concretamente, es la quinta generación de una cadena en la que cada modelo se entrena exclusivamente con el texto generado por su predecesor, sin acceso a datos humanos reales. La generación 0 se entrenó con 90 libros infantiles de Project Gutenberg; a partir de ahí, cada generación aprendió solo de las historias escritas por la anterior.

El modelo es relevante no por su rendimiento —que es deliberadamente pobre— sino como demostración empírica de la degradación progresiva que sufre un sistema generativo cuando se alimenta con datos sintéticos. Tras cinco iteraciones, el vocabulario se ha reducido drásticamente, el modelo repite estructuras como "There was once a…" y produce palabras inexistentes como "flass". Es un caso de estudio útil para investigadores que trabajan en data curation, detección de datos sintéticos y dinámicas de entrenamiento recursivo.

Arquitectura transformer decoder-only de 6 capas, dimensión 384 y 6 cabezas de atención, con posiciones aprendidas y una ventana de contexto de solo 256 tokens. Fue implementado desde cero en MLX (la librería de Apple) y se distribuye también con una implementación equivalente en PyTorch. El repositorio ocupa 0,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), 6 capas, 384 de dimensión, 6 cabezas de atención |
| Parametros totales | 17.016.576 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizar; el repo no documenta variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX y PyTorch) |

## Arquitectura y entrenamiento

El modelo es un GPT clásico escrito desde cero en MLX: 6 capas transformer, dimensión de modelo 384, 6 cabezas de atención, embeddings posicionales aprendidos y contexto máximo de 256 tokens. El tokenizador es un BPE a nivel de byte con 8.192 piezas, entrenado sobre los 90 libros originales, con el token 0 (`<|endoftext|>`) como separador entre libros. No hay innovaciones arquitectónicas: ni atención lineal, ni MoE, ni decodificación especulativa. La elección de una arquitectura tan pequeña es intencionada para que el entrenamiento quepa en un Mac.

El entrenamiento sigue una cadena de cinco generaciones. La generación 0 leyó los 90 libros de entrenamiento (4,7 millones de palabras, 6.548.384 tokens) cuatro veces. Después generó 6.548.384 tokens de historias propias (512 libros, temperatura 0,8). La generación 1 partió de pesos aleatorios y entrenó solo con esas historias sintéticas, también cuatro pasadas, y así sucesivamente hasta la generación 5. Todas las generaciones usaron el mismo protocolo: AdamW, learning rate 0,0015 con warm-up corto y decaimiento coseno, batches de 32 × 256 tokens y 3.198 pasos. El entrenamiento tardó unos 10 minutos por generación en un M1 Max, más 2 minutos de generación de datos. No se documenta RLHF, DPO ni ningún ajuste posterior.

## Capacidades

- Generación de texto narrativo en inglés, específicamente en el dominio de cuentos infantiles al estilo de Project Gutenberg.
- Continuación de prompts cortos ("Once upon a time", "The cat", "The little girl") con historias de hasta 300 tokens.
- Generación de títulos de capítulo en mayúsculas, una convención aprendida de los libros originales.
- Control de temperatura de muestreo (por defecto 0,8; 0 para greedy) y de semilla para reproducibilidad.
- Generación de libros completos desde cero usando el token de inicio de libro como prompt vacío.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión ni audio.
- Capacidad multilingüe nula: solo inglés, y degradado tras cinco generaciones.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Investigación sobre colapso de modelos: el modelo sirve como punto de comparación empírico para estudiar cómo se degrada la distribución de salida al entrenar recursivamente con datos sintéticos. Se puede reproducir la cadena completa con los scripts incluidos y comparar métricas entre generaciones.
- Docencia y divulgación: demostración práctica y de bajo coste (10 minutos de entrenamiento en un portátil Apple Silicon) de cómo funciona un transformer a pequeña escala y de los riesgos de los datos sintéticos.
- Detección de texto generado: las repeticiones características ("There was once a…", "he was a king, and he was a king") y los neologismos ("flass") son patrones útiles para calibrar detectores de datos sintéticos o de degeneración textual.
- Pruebas de pipelines de inferencia: al ser tan pequeño y tener dos implementaciones (MLX y PyTorch) con paridad numérica verificada, sirve para validar herramientas de serving, tokenización o exportación de pesos sin consumir recursos.
- Arte generativo y experimentos creativos: la producción de texto deliberadamente absurdo y repetitivo puede usarse en instalaciones, demos interactivas o proyectos de escritura experimental.
- Benchmark de juguete para hardware: permite medir latencia y throughput de MLX frente a PyTorch en Apple Silicon con un modelo de 17M parámetros, sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

La model card incluye una tabla parcial sobre la evolución a lo largo de cinco generaciones (palabras reales retenidas, palabras raras que aún se usan, frases de cuatro palabras repetidas, sorpresa sobre libros no vistos y aperturas de capítulo). El texto proporcionado se interrumpe antes de mostrar los valores numéricos de esa tabla, por lo que no se pueden reproducir las cifras.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB en precisión completa (17M parámetros en fp32 ocupan unos 68 MB); en la práctica cabe en cualquier dispositivo.
- GPU recomendadas: no requiere GPU. Funciona en CPU y, de forma nativa y más rápida, en Apple Silicon (M1 o superior) mediante MLX.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU; también en Raspberry Pi y en el navegador (existe una demo en Hugging Face Spaces que corre en el dispositivo del usuario).
- Opciones de despliegue: MLX (`generate.py`) en Mac con Apple Silicon; PyTorch + safetensors (`generate_torch.py`) en cualquier plataforma; descarga vía `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica. El autor indica que la generación de 6,5 millones de tokens (512 libros) tardó unos 2 minutos en un M1 Max, lo que da una referencia aproximada de decenas de miles de tokens por minuto en ese hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Shake the Flass (gen 5) | 17M | 256 | MIT | Hugging Face | Entrenado solo con datos sintéticos de su predecesor |
| GPT-2 small | 124M | 1.024 | MIT | Hugging Face | Referencia clásica de GPT pequeño entrenado con datos humanos |
| TinyStories (modelos de ~1M–33M) | 1M–33M | 512 | MIT / variable | Hugging Face | Entrenados con cuentos sintéticos generados por GPT-3.5/4, pero con datos de alta calidad |
| Karpathy nanoGPT (variantes) | ~10M–124M | 256–1.024 | MIT | GitHub | Implementación educativa de referencia para GPT desde cero |

La comparación relevante no es de rendimiento sino de propósito: Shake the Flass es el único de la lista diseñado explícitamente para ilustrar el colapso por entrenamiento recursivo. TinyStories demuestra lo contrario: que modelos pequeños pueden producir texto coherente si los datos sintéticos son de alta calidad y supervisados.

## Limitaciones y advertencias

- El modelo está en un estado avanzado de colapso: vocabulario reducido, repeticiones patológicas, neologismos y pérdida de coherencia global. No es apto para producción.
- Riesgo de alucinación total: el texto generado no tiene base factual y a menudo carece de sentido.
- Contexto muy limitado (256 tokens), lo que impide mantener coherencia más allá de unos pocos párrafos.
- Solo inglés, y con un registro restringido a cuentos infantiles antiguos (autores fallecidos antes de 1955).
- Los datos de entrenamiento no se distribuyen con el modelo; solo se documenta su procedencia (Project Gutenberg).
- La licencia MIT permite uso comercial, pero el autor no ofrece ninguna garantía sobre la calidad o idoneidad del modelo.
- Las implementaciones MLX y PyTorch producen las mismas probabilidades pero distintas secuencias con la misma semilla, lo que puede confundir en experimentos de reproducibilidad.
- No hay información sobre sesgos más allá de la mención del autor a que se excluyeron libros con insultos raciales del corpus original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danxx891/shake-the-flass
- Demo interactiva en el navegador: https://huggingface.co/spaces/danxx891/shake-the-flass
- Vídeo del experimento (Simulated Seeds): https://www.youtube.com/watch?v=Ow7eIjz9ZBQ
- Project Gutenberg: https://www.gutenberg.org
- MLX (librería de Apple): https://github.com/ml-explore/mlx
