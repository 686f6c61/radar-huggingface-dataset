# gtungare/mistral-from-scratch-tiny

## Resumen

`gtungare/mistral-from-scratch-tiny` es un modelo de lenguaje de 820.352 parámetros desarrollado por el usuario gtungare con fines exclusivamente educativos. Reproduce la arquitectura de Mistral 7B (atención con ventana deslizante, grouped-query attention y rolling KV cache) implementada desde cero en PyTorch puro y entrenada en la CPU de un portátil en unos dos minutos. No es un modelo útil para generar texto real: su propósito es servir como material didáctico legible que demuestra cómo funcionan las tres ideas clave del artículo de Mistral 7B.

El modelo emplea una arquitectura transformer decoder-only con RMSNorm, RoPE, SwiGLU y conexiones residuales, escalada a dimensiones mínimas: 4 capas, anchura de 128, 8 cabezas de consulta y 2 de clave/valor, ventana deslizante de 32 tokens y contexto de 128 tokens. El vocabulario es de 256 tokens (un byte por token), en lugar de los 32.000 tokens de SentencePiece del Mistral 7B original.

Su relevancia es puramente pedagógica: permite inspeccionar y ejecutar en minutos una implementación completa de los mecanismos de atención que hacen viable el contexto largo en modelos de producción, sin necesidad de GPU ni de pesos propietarios. No guarda relación con los pesos oficiales de Mistral AI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo Llama/Mistral): RMSNorm, RoPE, SwiGLU, grouped-query attention, sliding-window attention, rolling KV cache |
| Parámetros totales | 820.352 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantización | No disponible (entrenado y exportado en precisión completa; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (vocabulario de 256 bytes, sin idioma natural definido) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo replica la arquitectura de Mistral 7B a escala reducida: 4 capas, `dim` = 128, 8 cabezas de consulta y 2 cabezas KV (4 cabezas de consulta comparten cada cabeza KV, reduciendo el KV cache 4x), tamaño de cabeza 16, anchura de feed-forward 384, ventana deslizante de 32 tokens y contexto de 128. Implementa las tres innovaciones del artículo de Mistral 7B: grouped-query attention, sliding-window attention y un rolling buffer cache que conserva solo los últimos W tokens (slot = posición mod W), manteniendo memoria fija independientemente de la longitud del texto. Los tests verifican que el rolling cache produce las mismas puntuaciones que la atención completa. El resto del bloque sigue la receta de Llama: RMSNorm, RoPE, SwiGLU y conexiones residuales.

El entrenamiento se realizó sobre 3.000 frases generadas por script a partir de cuatro listas de palabras (sujeto, verbo, objeto y terminación), con 2.560 frases posibles en total y sin datos reales ni personales. El objetivo fue predicción del siguiente byte con entropía cruzada, durante 600 pasos con batch de 16 × 128 bytes, optimizador AdamW, learning rate 3e-3 con warm-up y decaimiento coseno, y semilla fija. La pérdida bajó de 5,80 (adivinación ciega sobre 256 bytes) a 0,21, cerca del mínimo teórico de ~0,19 dado que cada frase es una selección aleatoria de palabras. No se aplicó RLHF ni DPO.

## Capacidades

- Generación de texto a nivel de byte, limitada a frases cortas generadas a partir de las listas de palabras del entrenamiento.
- Predicción del siguiente byte con entropía cruzada.
- Implementación didáctica y verificable de grouped-query attention, sliding-window attention y rolling KV cache.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (vocabulario de 256 bytes sin idioma natural).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Docencia de arquitecturas transformer: el modelo permite ejecutar en minutos, en CPU, una implementación completa de Mistral 7B para explicar en clase cómo funcionan la atención con ventana deslizante y la grouped-query attention sin depender de GPU ni de pesos propietarios.
- Estudio del rolling KV cache: los tests incluidos verifican que el cache circular produce las mismas puntuaciones que la atención completa, lo que lo convierte en un banco de pruebas para entender la gestión de memoria en contextos largos.
- Prototipado de pipelines de exportación a Hugging Face: el repositorio incluye utilidades (`load_from_folder`, `encode`, `decode`, `generate`) que sirven como plantilla para exportar y cargar modelos propios en formato safetensors.
- Verificación de implementaciones propias: al ser un modelo diminuto con pérdida conocida (~0,19 mínimo teórico), sirve para validar que una reimplementación de atención, RoPE o SwiGLU produce resultados correctos antes de escalar.
- Material de pruebas para docencia de tokenización a nivel de byte: con vocabulario de 256 tokens (un byte por token), permite ilustrar las diferencias frente a tokenizadores BPE/SentencePiece sin coste computacional.
- Referencia para comparativas de escalado: la tabla del model card confronta dimensiones de Mistral 7B con las de este modelo, útil para explicar cómo se dimensionan capas, cabezas y ventanas al reducir un modelo a escala de juguete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la evolución de la pérdida de entrenamiento: de 5,80 a 0,21 en 600 pasos, frente a un mínimo teórico de aproximadamente 0,19.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en precisión completa (820.352 parámetros), ejecutable en CPU sin GPU.
- GPU recomendadas: no se requiere GPU; el entrenamiento se realizó en la CPU de un portátil en unos dos minutos.
- Cabe en cualquier GPU consumer y en CPU; no hay requisitos mínimos relevantes.
- Opciones de despliegue: PyTorch (carga mediante `load_from_folder` del repositorio de GitHub) y la demo en Hugging Face Spaces. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el tamaño del modelo hace que la inferencia sea prácticamente instantánea en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gtungare/mistral-from-scratch-tiny | 820.352 | 128 tokens | MIT | Hugging Face (repo) y GitHub |
| mistralai/Mistral-7B-v0.1 | 7.241.732.096 | 8.192 tokens | Apache 2.0 | Hugging Face |
| nanoGPT (Karpathy) | ~10,6 M (124 M en variante GPT-2) | 1.024 tokens | MIT | GitHub |

La comparación con Mistral 7B oficial es meramente arquitectónica: comparten diseño (GQA, sliding window, RoPE, SwiGLU, RMSNorm) pero difieren en escala en cuatro órdenes de magnitud y en propósito (didáctico frente a producción). Frente a nanoGPT, este modelo destaca por implementar explícitamente los mecanismos específicos de Mistral (ventana deslizante y rolling cache) y por incluir tests que verifican su corrección.

## Limitaciones y advertencias

- Solo conoce 8 sujetos, 8 verbos, 8 objetos y 5 terminaciones de las listas de entrenamiento; cualquier otra entrada en el prompt produce texto sin sentido.
- La decodificación greedy (temperatura 0) tiende a repetirse.
- No es un generador de texto útil: produce frases cortas inventadas como "the robot walked to the river at night".
- No debe confundirse con los pesos oficiales de Mistral AI; no guarda relación con `mistralai/Mistral-7B-v0.1`.
- No se documentan sesgos, riesgos de alucinación en sentido de producción ni restricciones comerciales más allá de la licencia MIT.
- El contexto de 128 tokens y el vocabulario de 256 bytes impiden cualquier uso multilingüe o de contexto largo real.
- No hay datos publicados sobre cuantización, latencia ni throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gtungare/mistral-from-scratch-tiny
- Demo en Spaces: https://huggingface.co/spaces/gtungare/mistral-from-scratch
- Código, tests y guía paso a paso: https://github.com/gtungare/agent-design-foundations/tree/main/part7_mistral_from_scratch
- Artículo Mistral 7B: https://arxiv.org/abs/2310.06825
- Artículo grouped-query attention: https://arxiv.org/abs/2305.13245
- Artículo RoPE: https://arxiv.org/abs/2104.09864
- Artículo SwiGLU: https://arxiv.org/abs/2002.05202
- Artículo RMSNorm: https://arxiv.org/abs/1910.07467
- Mistral 7B oficial: https://huggingface.co/mistralai/Mistral-7B-v0.1
