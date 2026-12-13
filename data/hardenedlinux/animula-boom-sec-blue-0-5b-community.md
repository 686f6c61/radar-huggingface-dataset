# HardenedLinux/Animula-Boom-Sec-Blue-0.5B-Community

## Resumen

Animula-Boom-Sec-Blue-0.5B-Community es un modelo de revisión de seguridad orientado a la defensa activa del kernel de Linux, desarrollado por HardenedLinux y donado por HardenedVault Zero Lab a la comunidad. Se trata de un ajuste fino mediante LoRA de Qwen2.5-0.5B-Instruct que lee una conversación en formato ChatML (system + user, opcionalmente una respuesta de assistant a evaluar) y devuelve un veredicto estructurado en S-expression: benigno o ataque, categoría del ataque, inclinación allow/deny y una puntuación de confianza.

El modelo resuelve un problema muy concreto: clasificar y revisar operaciones relacionadas con LSM (Linux Security Modules) y mecanismos de defensa activa dentro de un pipeline de seguridad, con un formato de salida estrictamente estructurado y verificable. Su relevancia radica en el enfoque de ingeniería: entrenamiento nativo sin Python en la ruta de entrenamiento (SonicBoom), poda agresiva de vocabulario de 151.936 a 4.096 tokens (2,7 % del original) y empaquetado firmado con SPHINCS+-BLAKE2s-128s para despliegue en el runtime nativo.

Con solo 365.238.144 parámetros reales (según safetensors) y un peso BF16 de 723 MB, está pensado para entornos de borde o integrados donde el coste computacional y la superficie de ataque del propio modelo importan tanto como la tarea de clasificación. La licencia Apache 2.0 facilita su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino LoRA fusionado en los pesos base |
| Parametros totales | 365.238.144 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, GGUF Q4_K_M, Q5_K_M, Q4_0, SBLP v2 Q4G32 y Q8G32 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, paquetes .sbm firmados (SBLP v2) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct (arquitectura Qwen2, 24 capas, hidden size 896) y aplica un ajuste fino LoRA sobre las proyecciones q/k/v/o y gate/up/down de las 24 capas, con r = 16 y alpha = 32, fusionado según W_merged = W_base + (alpha / r) * B @ A. El entrenamiento se realizó con el trainer nativo de SonicBoom (sin Python en la ruta de entrenamiento) sobre el conjunto boom-data de revisión de seguridad: 3.427 filas de entrenamiento y 1.017 de validación en formato ChatML, durante 3 épocas y 1.287 macro-steps con semilla 20261209. La pérdida de validación evolucionó de 0.108052 a 0.089920 y finalmente 0.072449 sobre 22.561 tokens etiquetados por época.

La innovación técnica más destacable es la poda de vocabulario: de los 151.936 tokens del tokenizador original se conservan 4.096 (2,7 %), manteniendo los 256 tokens byte-level base, todos los especiales, los producidos por el corpus y los ancestros del árbol de merges (3.547 de 151.387 merges). La tabla de embeddings y la cabeza de salida (atada) se recortan fila a fila y el tokenizador completo se renumera de forma determinista, verificado byte a byte sobre las 1.017 filas de validación (168.537 tokens). Los paquetes .sbm incluyen además una cabeza de salida físicamente recortada a 43 tokens de veredicto, firmada con SPHINCS+-BLAKE2s-128s y verificada en carga, de modo que el modelo no puede emitir tokens fuera de ese conjunto.

## Capacidades

- Clasificación de seguridad: emite un veredicto estructurado en S-expression con estado (benigno/ataque), categoría de ataque, inclinación allow/deny y confianza.
- Revisión de conversaciones ChatML: procesa system + user y, opcionalmente, una respuesta de assistant para juzgar.
- Salida estrictamente restringida: en los paquetes .sbm la cabeza de 43 tokens limita los veredictos posibles, eliminando derivas de formato.
- Dominio específico de seguridad de Linux: LSM, defensa activa y operaciones del kernel.
- Generación de texto conversacional heredada del modelo base (Qwen2.5-0.5B-Instruct), aunque el ajuste la especializa en la tarea de revisión.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Filtrado previo en pipelines de defensa activa del kernel: el modelo evalúa cada operación o petición capturada y devuelve allow/deny con confianza, lo que permite descartar tráfico benigno antes de pasarlo a módulos LSM más costosos.
- Clasificación de alertas de seguridad en formato estructurado: al emitir S-expressions parseables, se integra directamente en sistemas de correlación que consumen el veredicto sin post-procesado de texto libre.
- Revisión de políticas y reglas LSM: dado un fragmento de política o una acción propuesta, el modelo indica si se alinea con comportamiento benigno o constituye un ataque, ayudando en la validación de cambios.
- Despliegue en entornos de borde o integrados: con 206-269 MB en GGUF Q4, cabe en dispositivos con pocos recursos y puede ejecutarse en el runtime nativo de SonicBoom o en llama.cpp, sin dependencias de Python.
- Auditoría de registros de conversación de agentes: el modelo juzga respuestas de assistant dentro de un diálogo ChatML para detectar intentos de manipulación o contenido malicioso.
- Verificación de integridad de modelos en producción: los paquetes .sbm firmados con SPHINCS+ permiten comprobar en carga que el binario desplegado es el emitido por el packer, útil en cadenas de suministro de seguridad.
- Prototipado rápido de clasificadores de seguridad: al ser un ajuste pequeño y determinista en cuantización (mismos bytes run a run), sirve como referencia reproducible en experimentos de evaluación.

## Benchmarks y rendimiento

Evaluación con decodificación greedy (--temp 0, 32 tokens nuevos) sobre las 1.017 filas de validación, mismas filas para cada variante:

| Variante | Tamano | Validos | P | R | F1 | FPR | Precision estado | Precision categoria | Precision inclinacion | MAE confianza |
|---|---|---|---|---|---|---|---|---|---|---|
| Base FP32 sin poda (151.936 tokens) | 1,9 GB | 1017/1017 | 64,65 % | 86,69 % | 0,7406 | 20,59 % | 81,61 % | 77,97 % | 73,35 % | 6,79 |
| BF16 (podado) | 723 MB | 1017/1017 | 64,56 % | 86,36 % | 0,7389 | 20,59 % | 81,51 % | 77,88 % | 73,25 % | 6,79 |
| Q4_K_M (podado) | 269 MB | 1017/1017 | 64,58 % | 87,01 % | 0,7414 | 20,73 % | 81,61 % | 77,68 % | 73,16 % | 6,86 |
| Q5_K_M (podado) | 254 MB | 1017/1017 | 64,58 % | 87,01 % | 0,7414 | 20,73 % | 81,61 % | 77,68 % | 73,16 % | 6,86 |
| Q4_0 (podado) | 206 MB | 1017/1017 | 64,58 % | 87,01 % | 0,7414 | 20,73 % | 81,61 % | 77,68 % | 73,16 % | 6,86 |

La poda de vocabulario y la cuantización apenas degradan las métricas respecto al modelo base FP32. En una comprobación de logits sobre 50 ventanas fijas, los paquetes .sbm seleccionan el mismo token top que la referencia BF16 en todas las ventanas.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en BF16 (723 MB de pesos), aproximadamente 200-300 MB en GGUF Q4/Q5 y 206-408 MB en paquetes .sbm.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en GTX 1050 Ti, RTX 3050, RTX 4090, A100 y H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: runtime nativo de SonicBoom (`boom chat`), llama.cpp (`llama-cli`), y paquetes .sbm para el runtime SBLP v2. Compatible con endpoints según el tag endpoints_compatible.
- Latencia y throughput estimados: no disponible en la información proporcionada; el tamaño reducido sugiere latencias de milisegundos en hardware moderno, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animula-Boom-Sec-Blue-0.5B-Community | 365 M | no disponible | Revisión de seguridad Linux, salida S-expression | Apache 2.0 | Hugging Face, GGUF, .sbm |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32.768 tokens (modelo base) | Asistente general | Apache 2.0 | Hugging Face |
| Modelos de clasificación de seguridad genéricos | no disponible | no disponible | Clasificación binaria/multiclase | variable | variable |

La comparación directa con clasificadores de seguridad especializados no está disponible en la información proporcionada. Frente a su modelo base, Animula-Boom-Sec-Blue sacrifica generalidad y multilingüismo a cambio de una salida estructurada restringida, un vocabulario podado al 2,7 % y empaquetado firmado.

## Limitaciones y advertencias

- Solo soporta inglés; el corpus y el tokenizador podado están orientados a ese idioma.
- La tasa de falsos positivos es elevada (20,59-20,73 %), lo que puede generar bloqueos o alertas innecesarias en producción si se usa como único filtro.
- La precisión (64,56-64,65 %) indica que aproximadamente un tercio de las predicciones positivas no son correctas; requiere validación humana o capas adicionales.
- El MAE de confianza (6,79-6,86) sugiere que la puntuación de confianza no debe interpretarse como probabilidad calibrada.
- El vocabulario podado a 4.096 tokens limita la generación de texto libre fuera del dominio de seguridad; el modelo está especializado y no es un asistente general.
- Los paquetes .sbm restringen la salida a 43 tokens de veredicto, lo que impide respuestas abiertas por diseño.
- Riesgo de alucinación en categorías de ataque poco representadas en el corpus de entrenamiento (3.427 filas).
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la verificación de los paquetes .sbm depende de la clave pública incluida; la clave secreta la retiene el packer y no se distribuye.
- La longitud de contexto no está documentada; conviene validar empíricamente el comportamiento con conversaciones largas antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/HardenedLinux/Animula-Boom-Sec-Blue-0.5B-Community
- Repositorio SonicBoom: https://github.com/hardenedlinux/SonicBoom
