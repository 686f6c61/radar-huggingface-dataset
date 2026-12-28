# alexever/Litho-Qwen4-Wan

## Resumen

Litho-Qwen4-Wan es un conector de 116.813.571 parámetros (FP32, 467 MB en `safetensors`) publicado por el usuario `alexever` bajo el paraguas del proyecto Litho Apparatus (Pulseweave Lab). No es un modelo generativo completo: es un puente que sustituye la ruta de condicionamiento umT5 de Wan2.2-T2V-A14B-Diffusers en tiempo de inferencia, consumiendo tres flujos de características de Qwen4 de 2.048 dimensiones y produciendo un tensor de condicionamiento rellenado de 512 × 4.096, además de predecir la longitud objetivo. Una rama negativa separada se obtiene con un prompt vacío.

El interés del artefacto es metodológico: demuestra que se puede reemplazar el codificador de texto original de un modelo de texto a vídeo por las representaciones internas de un LLM grande congelado, entrenando únicamente un conector ligero (6.500 pasos sobre 59.040 pares de texto, sin fotogramas de vídeo). El repositorio ocupa 0,5 GB, no tiene descargas ni valoraciones en el momento de la consulta y la licencia es Apache 2.0.

Su relevancia práctica es limitada pero clara para investigación: permite experimentar con condicionamiento basado en Qwen4 sobre Wan2.2 sin reentrenar los backbones, y publica trazas de validación y benchmarks comparativos con la ruta nativa umT5 en ocho escenas de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conector (bridge) sobre backbones congelados: Qwen4-35B-A3B-FP8 como extractor de características y Wan2.2-T2V-A14B como generador de vídeo; sustituye la ruta umT5 |
| Parametros totales | 116.813.571 (solo el conector; los backbones son externos y congelados) |
| Parametros activos | No aplica al conector (el backbone Qwen4 es MoE, pero sus parámetros activos no se detallan en la información disponible) |
| Longitud de contexto | Entradas truncadas a 190 tokens de texto |
| Tipos de cuantizacion | Conector en FP32; el backbone Qwen4 se distribuye en FP8 y requiere entorno CUDA con soporte nativo de FP8 |
| Idiomas soportados | No disponible (los ejemplos publicados incluyen escenas en inglés y en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`connector.safetensors`, SHA-256 `21000dda6e057ecd010ff708d8f9d2fc084b57e46a49a148237551ef372e5825`) |

## Arquitectura y entrenamiento

El conector recibe tres flujos de características de Qwen4 de 2.048 dimensiones, predice la longitud objetivo y emite un tensor de condicionamiento de 512 × 4.096 con relleno. La rama negativa, empleada en el muestreo guiado de Wan, se genera a partir de un prompt vacío independiente. El checkpoint está acoplado a los puntos de extracción de capas ("layer taps") y a las etiquetas visuales de la implementación enlazada, por lo que no es portable a otras configuraciones de extracción sin reentrenamiento.

Ambos backbones permanecieron congelados durante el entrenamiento. El conector se ajustó durante 6.500 pasos con 59.040 pares de texto y sin fotogramas de vídeo; la supervisión combinó representaciones umT5 y respuestas calculadas con los pesos de atención congelados de Wan. Sobre 512 pares de validación, la similitud coseno de atención fue de 0,6979 frente a 0,4278 con entradas barajadas. El autor advierte explícitamente de que esta métrica mide alineamiento de características y no calidad de vídeo, vínculo fino de objetos ni precisión temporal.

## Capacidades

- Condicionamiento de texto a vídeo: sustituye a umT5 como codificador de prompt en Wan2.2-T2V-A14B-Diffusers.
- Extracción de características desde Qwen4-35B-A3B-FP8 (tres flujos de 2.048 dimensiones).
- Predicción automática de la longitud objetivo del condicionamiento.
- Generación de rama negativa mediante prompt vacío para clasificador sin guía.
- Generación de clips silenciosos de 576 × 320, 21 fotogramas a 16 fps por defecto.
- Soporte multilingüe indirecto: los ejemplos publicados incluyen prompts en inglés y en chino.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de agente: es un componente de condicionamiento, no un modelo conversacional.
- Ejecución de comprobación en CPU con solo el conector (467 MB); la generación de vídeo requiere GPU con FP8 nativo.

## Casos de uso

- Investigación en condicionamiento alternativo: sustituir umT5 por representaciones de un LLM grande para estudiar cómo afecta el espacio de prompt a la fidelidad semántica del vídeo generado, usando los ocho pares de escenas publicados como línea base reproducible.
- Ablaciones controladas de alineamiento de características: la métrica de coseno de atención sobre 512 pares de validación permite comparar variantes de conector o de puntos de extracción sin generar vídeo completo.
- Evaluación de portabilidad entre backbones: el mismo enfoque (conector ligero sobre backbone congelado) se replica en las otras dos variantes del proyecto (H3 y Drama), lo que facilita estudios comparativos de arquitecturas de condicionamiento.
- Prototipado de prompts multilingües: los ejemplos en inglés y chino permiten comprobar si las representaciones de Qwen4 preservan matices lingüísticos (modismos, narrativa) que umT5 no captura, siempre con la cautela de que no hay validación de calidad de vídeo.
- Docencia y demostración de arquitecturas de puente: el conector es pequeño (467 MB), se carga en CPU para la comprobación inicial y sirve para explicar cómo se acopla un LLM a un difusor de vídeo sin reentrenar ninguno de los dos.
- Integración en pipelines de investigación con Wan2.2: al ser un reemplazo directo de la ruta umT5 en Diffusers, puede insertarse en flujos existentes de generación de vídeo para experimentar con prompts largos o con vocabulario fuera de dominio, respetando el truncado a 190 tokens.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Coseno de atención (validación, 512 pares) | 0,6979 |
| Coseno de atención (entradas barajadas) | 0,4278 |
| Tiempo por clip (sampling + decoding, rama directa) | 20,92–21,20 s |
| Pico de memoria en esa etapa | 57,72 GiB |
| Hardware del experimento | RTX PRO 6000 Blackwell de 96 GiB |

Los tiempos excluyen la extracción con Qwen4 y la carga de modelos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni métricas de vídeo como FVD o CLIP score) en la información disponible.

## Requisitos de hardware

- Conector: 467 MB en FP32; la comprobación inicial (`python -m examples.check_wan`) se ejecuta en CPU.
- Generación de vídeo: requiere descargar el backbone Qwen4-35B-A3B-FP8 congelado, ambos expertos de Wan, el VAE y el scheduler, además de espacio en disco amplio.
- GPU: entorno CUDA con soporte nativo de FP8; el experimento de referencia usó una RTX PRO 6000 Blackwell de 96 GiB.
- Pico medido en la etapa de sampling y decoding: 57,72 GiB (sin contar extracción de Qwen4 ni carga de modelos).
- No hay datos que confirmen que quepa en GPU de consumo (RTX 4090, 24 GB) con la configuración completa.
- Opciones de despliegue: el repositorio oficial usa un entorno Python 3.12 con `requirements.txt` y los módulos `apparatus`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 20,92–21,20 s por clip de 21 fotogramas a 576 × 320 y 16 fps en la etapa de sampling y decoding.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Litho-Qwen4-Wan | Conector Qwen4 → Wan2.2 | 116,8 M (conector) | 190 tokens de entrada | Apache 2.0 | Publicado, 0 descargas |
| Ruta nativa umT5 de Wan2.2-T2V-A14B | Codificador de texto original de Wan | No disponible en esta ficha | No disponible | Según Wan2.2 | Referencia en los ocho pares de escenas |
| Litho-Qwen4-H3 | Conector Qwen4 → H3 | No disponible | No disponible | Apache 2.0 (según la colección) | Publicado en la misma colección |
| Litho-Qwen4-Drama | Conector Qwen4 → Drama | No disponible | No disponible | Apache 2.0 (según la colección) | Publicado en la misma colección |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada; la única comparación objetiva publicada es la métrica de coseno de atención frente a entradas barajadas.

## Limitaciones y advertencias

- La métrica de validación (coseno de atención) mide alineamiento de características, no calidad de vídeo, vínculo fino de objetos ni precisión temporal; el autor lo indica de forma explícita.
- El checkpoint está acoplado a los puntos de extracción de capas y a las etiquetas visuales de la implementación enlazada; cambiar esos puntos invalida los pesos.
- Entradas truncadas a 190 tokens de texto: los prompts largos pierden información.
- El CLI independiente que combina las tres etapas para un único prompt no ha sido validado de extremo a extremo en una GPU limpia; los vídeos de ejemplo provienen del pipeline original de tres etapas.
- Requiere entorno CUDA con FP8 nativo y un pico de 57,72 GiB en la etapa de sampling y decoding, lo que descarta de facto GPU de consumo.
- El repositorio no registra descargas ni valoraciones, y el proyecto se autodefine como estudio de investigación; no hay evidencia de uso en producción.
- No hay información sobre sesgos, tasas de alucinación visual ni comportamiento fuera de los idiomas inglés y chino.
- La licencia Apache 2.0 permite uso comercial del conector, pero el uso de los backbones (Qwen4 y Wan2.2) se rige por sus propias licencias, no detalladas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/alexever/Litho-Qwen4-Wan
- Pesos del conector: https://huggingface.co/alexever/Litho-Qwen4-Wan/resolve/main/connector.safetensors
- Métricas de validación: https://huggingface.co/alexever/Litho-Qwen4-Wan/blob/main/metrics.json
- Benchmarks y prompts: https://huggingface.co/alexever/Litho-Qwen4-Wan/blob/main/benchmark.json
- Repositorio GitHub (Apparatus): https://github.com/ac1982/Apparatus
- Receta de entrenamiento: https://github.com/ac1982/Apparatus/tree/main/training
- Código del conector: https://github.com/ac1982/Apparatus/blob/main/apparatus/wan.py
- Colección Litho Apparatus: https://huggingface.co/collections/alexever/litho-apparatus-6b31b0bad558bc54c065b72d
- Variante Litho-Qwen4-H3: https://huggingface.co/alexever/Litho-Qwen4-H3
- Variante Litho-Qwen4-Drama: https://huggingface.co/alexever/Litho-Qwen4-Drama
- Backbone Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Wan2.2-T2V-A14B-Diffusers: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B-Diffusers
