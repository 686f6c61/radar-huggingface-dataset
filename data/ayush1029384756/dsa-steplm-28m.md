# Ayush1029384756/DSA-StepLM-28M

## Resumen

DSA-StepLM-28M es un modelo de lenguaje causal de tipo Llama entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) por el autor independiente Ayush1029384756 y publicado en Hugging Face. Con 27,80 millones de parámetros, su propósito es muy específico: generar trazas paso a paso (dry-runs) de algoritmos de estructuras de datos y análisis de complejidad Big-O. No es un modelo de propósito general, sino un experimento de investigación sobre razonamiento algorítmico en un dominio cerrado y con un tokenizador diseñado a medida.

La arquitectura sigue el patrón de Llama: transformer causal de 8 capas con RoPE, RMSNorm, MLP SwiGLU y weight tying, con una dimensión de modelo de 512, 8 cabezas de atención y una longitud de bloque de 512 tokens. El tokenizador es un BPE a nivel de byte con un vocabulario de 4.096 tokens, entrenado específicamente sobre sintaxis de trazas algorítmicas (por ejemplo, `Step`, `low=`, `high=`, `mid=`, `->`, `O(log n)`).

Su relevancia es acotada pero interesante para quien investiga el entrenamiento desde cero de modelos pequeños especializados: demuestra que un modelo de menos de 30 millones de parámetros puede alcanzar un 90 % de coincidencia exacta en trazas de 20 algoritmos no vistos durante el entrenamiento, a costa de un alcance muy limitado fuera de ese dominio. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se especifica licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal estilo Llama (8 capas, RoPE, RMSNorm, SwiGLU, weight tying) |
| Parámetros totales | 27,80 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (block_size) |
| Tipos de cuantización | no disponible (pesos en checkpoint PyTorch `.pt`; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | inglés (etiqueta `en`) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`, `model_state_dict` + `config`), tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de 8 capas con `d_model=512`, `n_heads=8` y `block_size=512`. Incorpora RoPE para codificación posicional, RMSNorm para normalización, activación SwiGLU en el MLP y weight tying entre la matriz de embeddings y la cabeza de salida. El tokenizador es un BPE a nivel de byte con vocabulario de 4.096 tokens, entrenado ad hoc sobre la sintaxis de trazas algorítmicas, lo que explica que el modelo maneje bien literales como `low=`, `high=`, `mid=` o notaciones asintóticas.

El corpus de entrenamiento consta de 189.000 trazas de ejecución verificadas programáticamente sobre 20 algoritmos de estructuras de datos, incluyendo trazas de tipo chain-of-thought con scratchpad aritmético para el GCD de Euclides. El entrenamiento se realizó desde cero en una NVIDIA Tesla T4, con una pérdida inicial aleatoria de 8,41 que convergió a una pérdida de validación de 0,1233 tras un preentrenamiento multi-etapa. No se documenta uso de RLHF, DPO ni ajuste por preferencias; el entrenamiento es puramente de modelado de lenguaje supervisado sobre trazas verificadas.

## Capacidades

- Generación de trazas paso a paso (dry-runs) de 20 algoritmos concretos: búsqueda binaria, two pointers, Kadane, bubble/selection/insertion/merge/quick sort, ventana deslizante fija, DP de escaleras, mochila 0/1, coin change, GCD de Euclides con scratchpad, criba de Eratóstenes, exponenciación binaria, validación de paréntesis con pila, palíndromo con dos punteros, BFS, DFS y Dijkstra.
- Análisis de complejidad Big-O asociado a cada traza.
- Razonamiento aritmético de tipo scratchpad en el caso del GCD de Euclides.
- Generación de texto estructurado siguiendo el formato de prompt `<|bos|>\nALGO: ...\nINPUT: ...\nTRACE:\n`.
- No soporta tool calling ni function calling.
- No soporta capacidades de agente ni razonamiento multi-paso fuera del dominio algorítmico entrenado.
- Capacidad multilingüe prácticamente nula: solo inglés y vocabulario sintáctico de algoritmos.
- No dispone de modo thinking explícito, visión ni audio.

## Casos de uso

- Generación de trazas didácticas para material educativo: el modelo produce dry-runs paso a paso de los 20 algoritmos soportados, útiles para generar ejemplos resueltos automáticamente en apuntes o plataformas de enseñanza de DSA, con la ventaja de que las trazas siguen un formato consistente y verificable.
- Verificación de trazas en pipelines de corrección automática: dado un enunciado y una entrada, el modelo genera la traza esperada con la que comparar la respuesta de un estudiante, gracias a su 90 % de coincidencia exacta en entradas no vistas.
- Generación de datasets sintéticos de razonamiento algorítmico: sus trazas pueden servir como datos de entrenamiento o evaluación para modelos mayores, aprovechando que el formato es estable y el vocabulario está controlado.
- Análisis de complejidad asistido: el modelo puede etiquetar fragmentos de algoritmos con su notación Big-O, útil como componente auxiliar en herramientas de análisis estático o de revisión de código docente.
- Demostración de entrenamiento desde cero en hardware modesto: sirve como referencia reproducible para investigadores que quieran entrenar modelos pequeños especializados en una única T4, con curvas de convergencia documentadas.
- Prototipado de asistentes de estudio de algoritmos: integrado en un chat o CLI, puede responder consultas del estilo "ejecuta búsqueda binaria sobre este array con este target" produciendo la traza completa, siempre que la consulta caiga dentro de los 20 algoritmos entrenados.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Coincidencia exacta de salida y traza en 20 entradas algorítmicas no vistas | 90,0 % (18/20) |
| Pérdida de validación final | 0,1233 |
| Pérdida inicial (inicialización aleatoria) | 8,41 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (27,8 M de parámetros ≈ 111 MB de pesos) más el overhead de activaciones y caché KV para 512 tokens, holgadamente por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entrenó en una NVIDIA Tesla T4, y una RTX 3060, RTX 4060 o incluso CPU son viables para inferencia.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: el checkpoint se carga con PyTorch puro mediante `torch.load` y la clase `DSAStepLM` incluida en `model.py`; no hay versiones GGUF, por lo que llama.cpp, Ollama o vLLM no son aplicables directamente sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia en GPU, pero no se documentan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSA-StepLM-28M | 27,8 M | 512 | Trazas algorítmicas DSA | no disponible | Hugging Face |
| Modelos tipo TinyLlama / SmolLM (≈100-135 M) | 100-135 M | 2.048-8.192 | Lenguaje general | Apache 2.0 / MIT | Hugging Face |
| GPT-2 small | 124 M | 1.024 | Lenguaje general | MIT | Hugging Face |

No se dispone de comparativas publicadas con modelos de razonamiento algorítmico especializados de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Dominio extremadamente cerrado: solo cubre 20 algoritmos concretos; fuera de ellos la calidad cae drásticamente y el modelo puede producir trazas plausibles pero incorrectas.
- Riesgo alto de alucinación en entradas fuera de distribución, especialmente con arrays, grafos o valores atípicos no representados en el corpus de entrenamiento.
- Longitud de contexto de solo 512 tokens, insuficiente para trazas largas o entradas grandes.
- Vocabulario de 4.096 tokens entrenado sobre sintaxis algorítmica: el texto en lenguaje natural fuera de ese formato se tokeniza de forma ineficiente y probablemente se genere mal.
- Idioma limitado al inglés; no soporta castellano.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Modelo con 0 descargas y 0 likes: no ha pasado por validación comunitaria ni auditoría externa.
- No hay versiones cuantizadas ni formatos estándar (GGUF, safetensors) publicados, lo que complica el despliegue en herramientas de inferencia habituales.
- El 90 % de coincidencia reportado corresponde a 20 entradas de prueba; el tamaño muestral es pequeño y no garantiza generalización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ayush1029384756/DSA-StepLM-28M
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
