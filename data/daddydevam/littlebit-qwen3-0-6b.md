# DaddyDevam/littlebit-qwen3-0.6b

## Resumen

LittleBit Qwen3-0.6B es un modelo de investigación publicado por DaddyDevam que aplica la técnica de cuantización sub-1-bit LittleBit sobre el modelo base Qwen/Qwen3-0.6B. En concreto, todas las capas lineales excepto la cabeza de salida se sustituyen por capas LittleBit, que representan cada proyección como una descomposición de rango bajo con factores binarios (±1) y escalas diagonales, más un camino residual de la misma forma. El resultado se empaqueta en GGUF con proyecciones `Q1_0` a 0,6792 bits por peso y embeddings y salida en Q4_K, produciendo un fichero de 131 MB.

El modelo no está pensado para uso práctico: el propio autor lo describe como una herramienta para probar infraestructura de cuantización sub-1-bit, no para calidad de chat. Requiere un build parcheado de llama.cpp (littlebit-gguf) y no funciona en llama.cpp estándar, Ollama ni LM Studio. Con un tamaño de fichero similar, SmolLM2-135M Q6_K obtiene mejores resultados en todos los textos evaluados, y Qwen3-0.6B Q2_K supera al modelo fuera del dominio de entrenamiento.

La relevancia es fundamentalmente metodológica: demuestra que es posible entrenar con conciencia de cuantización (QAT) con destilación desde el modelo original y ejecutar inferencia real a menos de 1 bit por peso con un runtime modificado, a costa de una pérdida notable de calidad fuera del dominio de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con capas lineales LittleBit (proyecciones de rango bajo con factores ±1 y escalas diagonales) |
| Parametros totales | 405.782.528 (safetensors del checkpoint empaquetado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de ejecución usa `-c 512`) |
| Tipos de cuantizacion | GGUF `Q1_0` en proyecciones (0,6792 bpw) + Q4_K en embeddings y salida; checkpoint safetensors con signos empaquetados y escalas BF16 (0,618 bits por peso de proyección) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint LittleBit) y GGUF (fichero `littlebit-qwen3-0.6b-q4_k.gguf`, 131.172.416 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B (revisión `c1899de2`) y reemplaza cada proyección lineal salvo la cabeza de salida por una capa LittleBit. Cada proyección se aproxima como `W ≈ diag(h)·U±·diag(l)·V±ᵀ·diag(g)`, donde `U±` y `V±` son factores con entradas ±1 y `h`, `l`, `g` son escalas diagonales; se añade además un camino residual de la misma forma. En GGUF esto se traduce en dos multiplicaciones de matrices `Q1_0` por capa. Los rangos utilizados son 128 en atención y 256 en MLP, con camino residual en todas las proyecciones.

El entrenamiento es QAT (quantization-aware training) con destilación desde el modelo original, sobre 99,2 millones de tokens: cuatro copias del split de entrenamiento de WikiText-2 y un shard de entrenamiento de C4. Se ejecutó en dos GPU T4 y se detuvo por límite de tiempo en el paso 24.221 de 24.414, con la tasa de aprendizaje ya cerca de cero. El resultado es un modelo ajustado principalmente al dominio de WikiText-2 y a un shard de C4, lo que explica su comportamiento desigual en las evaluaciones.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada de la arquitectura Qwen3-0.6B.
- Razonamiento y código: nominalmente presentes por el modelo base, pero degradados por la cuantización sub-1-bit (perplejidad de 32,45 en código Python frente a 6,84 de Q2_K).
- Tool calling / function calling: no disponible de forma fiable; el autor no lo menciona y la calidad del modelo no lo respalda.
- Soporte de agentes y razonamiento multi-paso: no recomendado por la degradación de calidad.
- Multilingüe: limitado a inglés según la model card.
- Capacidades especiales: ninguna; es un modelo de investigación para validar tooling de cuantización sub-1-bit.
- Ejecución offline con el CLI parcheado de littlebit-gguf.

## Casos de uso

- Validación de tooling de cuantización sub-1-bit: sirve para probar el conversor `convert_littlebit_to_gguf.py`, el runtime parcheado y el pipeline de empaquetado GGUF con proyecciones `Q1_0`.
- Investigación en QAT con destilación: permite reproducir el esquema de entrenamiento (rangos 128/256, camino residual, destilación desde el modelo original) y comparar curvas de perplejidad.
- Benchmarking de perplejidad por bits por byte: útil para comparar modelos con tokenizadores distintos usando `llama-perplexity`, como hace el autor con WikiText-2, Book y código Python.
- Estudio de degradación fuera de dominio: el modelo ilustra cómo un ajuste centrado en WikiText-2 y un shard de C4 pierde calidad en código y textos literarios.
- Pruebas de integración de runtimes alternativos: validar builds parcheados de llama.cpp en Linux o WSL con `-ngl 0` y CPU.
- Docencia y divulgación: ejemplo concreto de hasta dónde se puede comprimir un transformer de 0,6B y qué coste tiene en calidad.

## Benchmarks y rendimiento

Resultados de `llama-perplexity -c 2048 -b 2048 -ngl 0` en CPU, segunda mitad de cada ventana, en bits por byte (menor es mejor), con perplejidad entre paréntesis:

| Modelo | Tamano | WikiText-2 | Book | Codigo Python |
|---|---:|---:|---:|---:|
| Este modelo | 131 MB | 1,168 (32,70) | 1,597 (94,26) | 1,399 (32,45) |
| Qwen3-0.6B Q2_K con importance matrix | 296 MB | 1,185 (34,38) | 1,382 (51,15) | 0,773 (6,84) |
| SmolLM2-135M Q6_K | 138 MB | 0,901 | 1,023 | 0,681 |
| Qwen3-0.6B Q8_0 | 639 MB | 0,966 (17,90) | 1,156 (26,85) | 0,531 (3,75) |

El modelo solo supera a Q2_K en WikiText-2, texto próximo a su dominio de entrenamiento. En Book y código Python queda claramente por detrás de Q2_K y de SmolLM2-135M Q6_K, pese a tener un tamaño de fichero comparable a este último.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 131 MB; la inferencia en CPU es viable con pocos cientos de MB de RAM. En GPU, el ejemplo del autor usa `-ngl 0` (todo en CPU).
- GPU recomendadas: el entrenamiento se hizo en dos T4; para inferencia no se requieren GPU dedicadas.
- Cabe en cualquier GPU consumer, pero el runtime parcheado no está validado para descarga en GPU en el ejemplo publicado.
- Opciones de despliegue: únicamente el build parcheado de littlebit-gguf (`build/bin/llama-cli`). No funciona en llama.cpp estándar, Ollama ni LM Studio.
- Latencia y throughput: no disponibles; el autor no publica medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (bpB WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LittleBit Qwen3-0.6B | 405,8 M (checkpoint empaquetado) | no disponible | 1,168 | apache-2.0 | HF + release GitHub, runtime parcheado |
| Qwen3-0.6B Q2_K (importance matrix) | ~0,6 B | 32k (modelo base) | 1,185 | apache-2.0 | llama.cpp estándar |
| SmolLM2-135M Q6_K | 135 M | 8k (modelo base) | 0,901 | apache-2.0 | llama.cpp estándar |
| Qwen3-0.6B Q8_0 | ~0,6 B | 32k (modelo base) | 0,966 | apache-2.0 | llama.cpp estándar |

La comparativa muestra que la compresión sub-1-bit no compensa en calidad: SmolLM2-135M Q6_K, con un tamaño de fichero similar, obtiene mejor perplejidad en los tres textos evaluados.

## Limitaciones y advertencias

- Modelo de investigación explícitamente no práctico según el autor; no usar para calidad de chat.
- No funciona en llama.cpp estándar, Ollama ni LM Studio; requiere el build parcheado littlebit-gguf.
- Calidad muy degradada fuera del dominio de entrenamiento (WikiText-2 y un shard de C4): perplejidad de 32,45 en código Python frente a 6,84 de Q2_K.
- Solo inglés; sin soporte multilingüe declarado.
- Riesgo elevado de alucinación y texto incoherente por la cuantización extrema.
- Sin datos publicados sobre sesgos; el entrenamiento con WikiText-2 y C4 puede heredar sesgos de esas fuentes.
- Tool calling y uso agéntico no fiables.
- Licencia apache-2.0 heredada del modelo base; los datos de entrenamiento son WikiText-2 (CC BY-SA 3.0) y C4 (ODC-BY), con las obligaciones de atribución correspondientes.
- Longitud de contexto no documentada; el ejemplo de ejecución usa 512 tokens.
- No afiliado a los autores de LittleBit ni al proyecto llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DaddyDevam/littlebit-qwen3-0.6b
- GGUF en Hugging Face: https://huggingface.co/DaddyDevam/littlebit-qwen3-0.6b/resolve/main/littlebit-qwen3-0.6b-q4_k.gguf?download=true
- Runtime y conversor: https://github.com/GeniusDevam/littlebit-gguf
- Release con los mismos ficheros: https://github.com/GeniusDevam/littlebit-gguf/releases/tag/littlebit-qwen3-0.6b-v1
- Paper LittleBit: https://arxiv.org/abs/2506.13771
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
