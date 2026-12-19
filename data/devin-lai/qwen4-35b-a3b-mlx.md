# devin-lai/Qwen4-35B-A3B-mlx

## Resumen

Qwen4-35B-A3B-mlx es un repositorio de publicación de pesos cuantizados en formato MLX derivados del modelo base Qwen/Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (según la nomenclatura A3B). El autor de la conversión es devin-lai, que distribuye la release como hub comunitario con tres variantes de precisión independientes (Q4 Fast, Q4 Balanced y Mixed 3/4-bit) más una versión GGUF para llama.cpp.

El objetivo de esta release es permitir la ejecución local del modelo en Apple Silicon mediante el framework MLX, ofreciendo perfiles de cuantización calibrados con tablas de n-gramas completas, tokenizador estándar, manifiestos SHA-256 y mediciones de fidelidad numérica frente a la referencia BF16. Es relevante porque documenta con datos medidos el compromiso entre tamaño de descarga, deriva numérica y rendimiento en hardware de consumo, algo poco habitual en releases comunitarias.

La licencia es Apache 2.0 y el modelo está orientado a generación de texto en inglés y chino. El repositorio principal actúa como punto de entrada: los pesos ejecutables están en los repositorios enlazados de cada variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer) |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | Hasta 32K verificado en las mediciones del autor; máximo oficial no disponible |
| Tipos de cuantizacion | 4-bit calibrado (Q4 Fast), 4-bit/8-bit mixto (Q4 Balanced), 3/4-bit mixto (experimental); GGUF en repositorio separado |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 60 shards y 2.604 tensores por variante; GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. La model card de la release menciona proyecciones de "hyper-connection" y tablas de n-gramas integradas en los pesos, lo que sugiere mecanismos de conexión entre capas y componentes de decodificación especulativa basados en n-gramas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la release comunitaria no documenta el proceso de entrenamiento del modelo base.

La aportación técnica de esta release es la cuantización calibrada para MLX: cada variante aplica precisiones distintas por tipo de tensor (expertos, capas densas, proyecciones de hyper-connection, n-gramas y normas) y el autor publica mediciones de divergencia KL, acuerdo en el token top-1 y perplejidad frente a la referencia BF16 sobre 256 posiciones evaluadas con prefijos en inglés, Python, chino y JSON. También se documenta el uso de decodificación especulativa mediante "Splash 1.8.0 + Inco DFlash2" con verificación forzada de ocho filas, que altera el redondeo en coma flotante respecto a MLX-LM estándar.

## Capacidades

- Generación de texto autoregresiva en inglés y chino.
- Razonamiento y generación de código, inferidos de la evaluación con prefijos en Python y JSON; no hay benchmarks de tareas publicados.
- Modo de razonamiento desactivable: las mediciones se realizaron con "reasoning off", lo que implica que el modelo base soporta un modo de razonamiento explícito.
- Ejecución local en Apple Silicon mediante MLX, con soporte de decodificación especulativa opcional.
- Compatibilidad con el ecosistema MLX-LM (carga con `mlx_lm.load`, plantilla de chat mediante `apply_chat_template`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac de 64 GiB: el modelo puede cargarse con MLX-LM y generar código Python o JSON con latencias de prefill de 2.694 tok/s a 32K de contexto, adecuado para autocompletado y refactorización sin enviar código a la nube.
- Procesamiento de documentos largos en inglés o chino: la ventana de 32K verificada permite resumir contratos, informes o hilos de conversación extensos en una sola pasada, con un TTFT de 12,17 s a 32K en M5 Pro.
- Chat multi-turno con contexto acumulado: el rendimiento de generación se mantiene estable entre 512 y 32.768 tokens (139,71 a 141,94 tok/s), lo que favorece conversaciones largas sin degradación apreciable de velocidad.
- Evaluación de cuantizaciones en investigación: los ficheros `precision-results.json` y `evaluation-corpus.json` permiten reproducir el análisis de deriva numérica entre variantes, útil para estudiar el impacto de la cuantización en modelos MoE.
- Despliegue en estaciones de trabajo Apple Silicon sin GPU dedicada: con 23,79 GB de asignación pico de Metal a 32K, el modelo cabe en un Mac de 64 GiB y evita costes de infraestructura cloud.
- Integración en pipelines de generación con llama.cpp: la variante GGUF enlazada permite ejecutar el modelo fuera del ecosistema MLX, por ejemplo en servidores Linux con CPU o GPU NVIDIA.
- Prototipado de aplicaciones bilingües inglés-chino: el soporte nativo de ambos idiomas cubre casos de atención al cliente o traducción técnica sin modelos auxiliares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica únicamente mediciones de rendimiento de inferencia y fidelidad numérica de la cuantización.

Rendimiento medido en Apple M5 Pro (16 núcleos GPU, 64 GiB, macOS 27.0.1) con Q4 Fast + Splash 1.8.0 + Inco DFlash2, greedy, razonamiento desactivado, 256 tokens generados, tres ensayos en caliente:

| Tokens de prompt | Prefill (tok/s) | Generación (tok/s) | TTFT (s) | Pico Metal (GB) |
|---:|---:|---:|---:|---:|
| 512 | 2.787 | 139,71 | 0,184 | 21,75 |
| 4.096 | 3.331 | 136,52 | 1,230 | 22,09 |
| 32.768 | 2.694 | 141,94 | 12,165 | 23,79 |

Con un trabajo de entrenamiento concurrente, la misma configuración midió 112,95 tok/s y 13,57 s de TTFT a 32K.

Fidelidad numérica frente a la referencia BF16 (256 posiciones evaluadas):

| Checkpoint y runtime | Divergencia KL ↓ | Acuerdo top-token ↑ | Perplejidad |
|---|---:|---:|---:|
| Referencia BF16 original | 0 | 100% | 4,3249 |
| Q4 Balanced · MLX upstream | 0,03554 | 92,19% | 4,3100 |
| Q4 Fast · MLX upstream | 0,05376 | 91,41% | 4,2891 |
| Mixed 3/4-bit · MLX upstream | 0,07523 | 89,06% | 4,3692 |
| Q4 Fast · Splash A8 | 0,05385 | 88,67% | 4,2654 |
| Q4 Fast · Splash BF16 activations | 0,05031 | 91,41% | 4,3148 |

El autor advierte que esta tabla mide fidelidad numérica, no precisión en tareas, y que la muestra es pequeña.

## Requisitos de hardware

- VRAM/RAM unificada: el autor recomienda planificar al menos 48 GiB para un uso cómodo en MLX; el equipo de pruebas tenía 64 GiB. La asignación pico de Metal medida fue de 21,75 a 23,79 GB según la longitud del prompt.
- Tamaño de descarga por variante: Q4 Fast 32,24 GB, Q4 Balanced 33,56 GB, Mixed 3/4-bit 29,47 GB (GB decimales de safetensors, no RAM en ejecución).
- GPU recomendadas: Apple Silicon con memoria unificada de 48-64 GiB (el autor probó un M5 Pro de 16 núcleos GPU). No hay datos para GPU NVIDIA o AMD en esta release.
- Cabe en GPU de consumo: sí, en Mac con 48 GiB o más de memoria unificada; el autor indica que no ha certificado despliegues con menos memoria.
- Opciones de despliegue: MLX-LM (versión fijada `mlx==0.32.5` y commit concreto de mlx-lm), motor Splash 1.8.0 con Inco DFlash2 para la receta rápida, y llama.cpp mediante la variante GGUF enlazada.
- Latencia y throughput: 139,71-141,94 tok/s de generación y TTFT de 0,184 s (512 tokens) a 12,165 s (32K) en M5 Pro con la receta rápida; 112,95 tok/s y 13,57 s de TTFT a 32K bajo carga concurrente.
- Nota: el rendimiento indicado corresponde a Q4 Fast con Splash y DFlash2, no a MLX-LM estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-mlx (Q4 Fast) | 35B totales / ~3B activos | 32K verificado | Apache 2.0 | safetensors MLX | 32,24 GB, 141,94 tok/s a 32K en M5 Pro |
| Qwen4-35B-A3B-mlx (Q4 Balanced) | 35B totales / ~3B activos | 32K verificado | Apache 2.0 | safetensors MLX | 33,56 GB, menor deriva KL (0,03554) |
| Qwen4-35B-A3B-mlx (Mixed 3/4-bit) | 35B totales / ~3B activos | 32K verificado | Apache 2.0 | safetensors MLX | 29,47 GB, experimental, mayor deriva KL (0,07523) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Referencia BF16; perplejidad 4,3249 en la muestra del autor |

No se dispone de datos de rendimiento en tareas para comparar con otros modelos MoE de tamaño similar; la comparativa se limita a las variantes de esta misma release y al modelo base.

## Limitaciones y advertencias

- La release solo documenta inglés y chino; no hay evidencia de rendimiento en castellano.
- Los benchmarks publicados miden fidelidad numérica y velocidad, no calidad de tareas; no hay datos de MMLU, HumanEval ni GSM8K.
- La muestra de evaluación de precisión es de 256 posiciones con cuatro prefijos, demasiado pequeña para conclusiones generales; el propio autor lo advierte.
- El rendimiento de 141,94 tok/s depende de Splash 1.8.0 + Inco DFlash2 y no representa a MLX-LM estándar.
- La decodificación especulativa puede alterar el redondeo en coma flotante y las continuaciones greedy.
- La variante Mixed 3/4-bit está marcada como experimental y presenta la mayor divergencia KL (0,07523) y el menor acuerdo top-token (89,06%).
- El despliegue con menos de 48 GiB de memoria unificada no está certificado por el autor.
- El repositorio principal no contiene pesos ejecutables; es necesario descargar una de las variantes enlazadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del modelo base más allá de las de dicha licencia.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Repositorio principal (hub de release): https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx
- Variante Q4 Fast: https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx-q4-fast
- Variante Q4 Balanced: https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx-q4-balanced
- Variante Mixed 3/4-bit: https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx-q3-5
- Variante GGUF para llama.cpp: https://huggingface.co/devin-lai/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
