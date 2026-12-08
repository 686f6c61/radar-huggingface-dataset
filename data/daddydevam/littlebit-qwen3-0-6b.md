# DaddyDevam/littlebit-qwen3-0.6b

## Resumen

LittleBit Qwen3-0.6B es un modelo de investigación publicado por el usuario DaddyDevam que aplica la técnica de cuantización sub-1-bit LittleBit (descrita en el paper arXiv:2506.13771) sobre Qwen/Qwen3-0.6B. Concretamente, sustituye todas las capas lineales excepto la cabeza de salida por capas LittleBit, que representan cada matriz de proyección como un producto de matrices de signos ±1 con escalas diagonales, y posteriormente reentrena el modelo con destilación desde el original. El resultado es un checkpoint de unos 131 MB en formato GGUF con 0,68 bits por peso, frente a los aproximadamente 639 MB de la versión Q8_0 del modelo base.

La relevancia del proyecto no está en su calidad como modelo conversacional, sino en su valor como banco de pruebas para herramientas de cuantización extrema. El propio autor lo describe explícitamente como "un modelo de investigación, no práctico": en tamaño de fichero comparable, SmolLM2-135M Q6_K supera a este modelo en todos los textos evaluados, y Qwen3-0.6B Q2_K con importance matrix lo supera fuera del dominio de entrenamiento. Es, por tanto, un artefacto para validar pipelines de cuantización por debajo de 1 bit, no para desplegar en producción.

El modelo requiere un build parcheado de llama.cpp (littlebit-gguf) y no funciona en llama.cpp estándar, Ollama ni LM Studio. Está entrenado sobre texto plano, no sobre datos conversacionales, y solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3) con proyecciones lineales sustituidas por capas LittleBit (producto de matrices de signos ±1 y escalas diagonales) |
| Parametros totales | 405.782.528 (safetensors del checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 512`; el modelo base Qwen3-0.6B soporta contexto largo, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | GGUF `Q1_0` en proyecciones (0,6792 bits por peso incluyendo escalas) y `Q4_K` en embeddings y salida; checkpoint en safetensors empaquetado (0,618 bits por peso de proyeccion, signos empaquetados y escalas BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version 1) y safetensors (checkpoint LittleBit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B (revision `c1899de2`) y reemplaza cada proyeccion lineal, salvo la cabeza de salida, por una capa LittleBit. Cada proyeccion se aproxima como `W ≈ diag(h)·U±·diag(l)·V±ᵀ·diag(g)`, donde `U±` y `V±` son matrices de factores ±1 y `h`, `l`, `g` son escalas diagonales, con un camino residual de la misma forma en cada proyeccion. En GGUF esto se materializa como dos multiplicaciones de matrices `Q1_0`. Los embeddings y la cabeza de salida se mantienen en `Q4_K`.

El entrenamiento es quantization-aware training (QAT) con destilacion desde el modelo original. Se usaron 99,2 millones de tokens: WikiText-2 train (cuatro copias) y un shard de C4 train, con rangos de 128 en atención y 256 en MLP, y camino residual activado en todas las proyecciones. El entrenamiento se ejecutó en dos GPUs T4 y se detuvo por límite de tiempo en el paso 24.221 de 24.414, con la tasa de aprendizaje ya cerca de cero. La composición del dataset (WikiText-2 y C4) explica el sesgo de rendimiento observado: el modelo rinde mejor en WikiText-2, próximo a sus datos de entrenamiento, y mucho peor en código Python y en textos fuera de dominio.

## Capacidades

- Generacion de texto plano en inglés: continuación de texto, no diálogo (el modelo fue entrenado sobre texto, no sobre turnos conversacionales).
- Razonamiento y conocimiento general limitados, heredados de un modelo base de 0,6B parámetros y degradados por la cuantización extrema.
- Codigo y matemáticas: capacidad residual muy reducida; los resultados de perplejidad en código Python son notablemente peores que los de alternativas del mismo tamaño.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Agentes y razonamiento multi-paso: no disponible; el modelo no está diseñado para ello.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: ninguna documentada (sin visión, audio ni modo de razonamiento explícito). El interés está en ser un banco de pruebas de cuantización sub-1-bit.

## Casos de uso

- Validación de tooling de cuantización sub-1-bit: usar el checkpoint y el GGUF para comprobar que el conversor `convert_littlebit_to_gguf.py` y el runtime parcheado producen resultados coherentes en distintas plataformas (Linux, WSL) antes de aplicar la técnica a modelos mayores.
- Investigación académica sobre compresión extrema: reproducir el experimento de QAT con destilación sobre WikiText-2 y C4 para estudiar la degradación de perplejidad a 0,68 bits por peso, comparando bits-per-byte con Q2_K y Q8_0.
- Benchmarking de runtimes: medir latencia y consumo de memoria de las multiplicaciones `Q1_0` en CPU con `llama-perplexity` y `llama-cli` del build parcheado, como referencia para optimizar kernels de cuantización de muy baja precisión.
- Pruebas de regresión de pipelines GGUF: verificar que un pipeline de conversión y empaquetado maneja correctamente formatos GGUF versión 1 y metadatos de capas LittleBit, usando el sha256 publicado como control de integridad.
- Docencia y demostraciones: ilustrar en clase o en un artículo cómo se degrada un modelo de 0,6B al comprimirlo por debajo de 1 bit, con métricas de bits-per-byte frente a alternativas de tamaño similar.
- Evaluación comparativa de tokenizadores: aprovechar que los resultados se publican en bits-per-byte para comparar modelos con tokenizadores distintos (Qwen3, SmolLM2) sin sesgo de tokenización.

## Benchmarks y rendimiento

Resultados publicados por el autor con `llama-perplexity -c 2048 -b 2048 -ngl 0` en CPU, sobre la segunda mitad de cada ventana. Bits per byte (menor es mejor), con perplejidad entre paréntesis.

| Modelo | Fichero | WikiText-2 | Book | Codigo Python |
|---|---:|---:|---:|---:|
| Este modelo | 131 MB | 1,168 (32,70) | 1,597 (94,26) | 1,399 (32,45) |
| Qwen3-0.6B Q2_K con importance matrix | 296 MB | 1,185 (34,38) | 1,382 (51,15) | 0,773 (6,84) |
| SmolLM2-135M Q6_K | 138 MB | 0,901 | 1,023 | 0,681 |
| Qwen3-0.6B Q8_0 | 639 MB | 0,966 (17,90) | 1,156 (26,85) | 0,531 (3,75) |

El modelo solo supera a Q2_K en WikiText-2, el conjunto más próximo a sus datos de entrenamiento. En Book y en código Python queda por detrás de Q2_K y de SmolLM2-135M Q6_K pese a tener un fichero de tamaño similar.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 131.172.416 bytes (~125 MiB); la inferencia cabe holgadamente en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no se requieren GPU; el autor ejecuta con `-ngl 0` (todo en CPU). Cualquier GPU con al menos 1 GB de memoria libre puede alojar el modelo si se habilitan capas en GPU en el build parcheado.
- GPU consumer: cabe en cualquier RTX, GTX o iGPU moderna; también en Raspberry Pi y dispositivos similares por tamaño.
- Opciones de despliegue: exclusivamente el build parcheado `littlebit-gguf` de llama.cpp (`build/bin/llama-cli`). No funciona en llama.cpp estándar, Ollama ni LM Studio.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo. El ejemplo de ejecución usa `-t 4 -c 512 -n 32` en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano fichero | WikiText-2 (bpb) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LittleBit Qwen3-0.6B | 405,8 M | No disponible | 131 MB | 1,168 | Apache 2.0 | Hugging Face + GitHub release |
| Qwen3-0.6B Q2_K (importance matrix) | 0,6 B | Contexto del base (no confirmado aqui) | 296 MB | 1,185 | Apache 2.0 | llama.cpp estándar |
| SmolLM2-135M Q6_K | 135 M | No disponible | 138 MB | 0,901 | Apache 2.0 | llama.cpp estándar |
| Qwen3-0.6B Q8_0 | 0,6 B | Contexto del base (no confirmado aqui) | 639 MB | 0,966 | Apache 2.0 | llama.cpp estándar |

## Limitaciones y advertencias

- Modelo de investigación: el propio autor advierte que no es práctico y que no debe usarse para calidad conversacional.
- Requiere runtime parcheado: no funciona en llama.cpp estándar, Ollama ni LM Studio; hay que compilar `littlebit-gguf` desde fuente en Linux o WSL.
- Entrenado sobre texto plano: no es un modelo de chat; sin `--chat-template` adecuado, el CLI aplica la plantilla de Qwen3 y produce respuestas en lugar de continuaciones.
- Sesgo de dominio: entrenado con WikiText-2 y C4, rinde mucho peor en código y en textos fuera de dominio (perplejidad de 32,45 en Python frente a 6,84 de Q2_K).
- Solo inglés declarado; no se documenta soporte multilingüe.
- Riesgo de alucinación y degradación de coherencia por la cuantización extrema a 0,68 bits por peso.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento tienen sus propias licencias (WikiText-2 CC BY-SA 3.0, C4 ODC-BY); revisar `NOTICE`.
- Entrenamiento incompleto: se detuvo en el paso 24.221 de 24.414 por límite de tiempo.
- No afiliado a los autores del paper LittleBit ni al proyecto llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DaddyDevam/littlebit-qwen3-0.6b
- GGUF en Hugging Face: https://huggingface.co/DaddyDevam/littlebit-qwen3-0.6b/resolve/main/littlebit-qwen3-0.6b-q4_k.gguf?download=true
- Runtime y conversor: https://github.com/GeniusDevam/littlebit-gguf
- Release con los mismos ficheros: https://github.com/GeniusDevam/littlebit-gguf/releases/tag/littlebit-qwen3-0.6b-v1
- Paper LittleBit: https://arxiv.org/abs/2506.13771
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Codigo de entrenamiento (commit): https://github.com/GeniusDevam/littlebit-gguf/tree/e593d6553ef640d0a09ce85f49fc31d4f73286b6/train
