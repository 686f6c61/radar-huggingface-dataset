# halfbit/Qwen4-35B-A3B-omp-GSQ-RCO-GGUF

## Resumen

halfbit/Qwen4-35B-A3B-omp-GSQ-RCO-GGUF es una variante en formato GGUF del modelo Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones de parámetros activos. El autor, halfbit, ha fusionado (merge) el LoRA de agente de programación omp-v3 de wolfiesch sobre la build cuantizada IQ3_XXS del proyecto GSQ-RCO de ISTA-DASLab, de modo que el adaptador queda integrado en los pesos y se carga como un único fichero GGUF sin necesidad de aplicar un LoRA en tiempo de ejecución.

El objetivo es un modelo orientado a agentes de programación que genera respuestas más cortas y rápidas que la build base: según la model card, escribe entre un 17 % y un 36 % menos de tokens por respuesta y responde entre un 13 % y un 41 % antes en HumanEval+ y MBPP+, con tasas de acierto dentro del ruido estadístico. La distribución es en dos partes: el fichero de pesos (16,09 GB) y una tabla de n-gramas compartida por todas las builds GSQ-RCO, que se mantiene en el repositorio de ISTA-DASLab.

Es relevante ahora porque ofrece un agente de código cuantizado en ~28-38 GB totales, ejecutable en llama.cpp con decodificación especulativa MTP y contexto de 65.536 tokens, lo que permite desplegarlo en GPUs de consumo alto o en una única GPU de datacenter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con capa MTP para borrador especulativo |
| Parámetros totales | 35B (35.000 millones) |
| Parámetros activos | 3B (3.000 millones) |
| Longitud de contexto | 65.536 tokens (configuración de ejemplo); hasta 128K en Splash |
| Tipos de cuantización | IQ3_XXS (pesos) + tabla de n-gramas Q8_0 (recomendada) o IQ4_NL (11,52 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en dos partes: pesos + tabla de n-gramas) |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture of Experts de Qwen4 con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional de inferencia frente a un denso equivalente. Sobre esa base, ISTA-DASLab aplica su método GSQ-RCO, que combina cuantización de pesos IQ3_XXS con una tabla de n-gramas (RCO) que corrige la salida mediante un mecanismo de recuperación de contexto. Esta tabla es un artefacto compartido entre todas las builds GSQ-RCO y se puede reutilizar entre modelos del mismo proyecto.

El adaptador omp-v3 de wolfiesch es un LoRA de agente de programación ("harness-adapter") que halfbit fusiona directamente en los pesos cuantizados. El resultado es un GGUF autónomo que no requiere aplicar el LoRA por separado, por lo que funciona en aplicaciones que no soportan LoRA. La build incluye soporte para la capa MTP (Multi-Token Prediction) que actúa como borrador especulativo en llama.cpp (`--spec-type draft-mtp --spec-draft-n-max 3`), acelerando la decodificación. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y código en el dominio de agentes de programación.
- Razonamiento multi-paso y ejecución de tareas de agente (harness-adapter).
- Tool calling y function calling a través de la API OpenAI-compatible de llama-server (`--jinja`).
- Decodificación especulativa con capa MTP para mayor velocidad de generación.
- Respuestas más concisas que la build base (17-36 % menos tokens por respuesta).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Modo thinking (etiquetas think): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Agentes de programación autónomos: el modelo está específicamente ajustado como harness-adapter para tareas de codificación multi-paso; su menor longitud de respuesta reduce el coste de contexto y acelera bucles de agente.
- Integración en pipelines de CI/CD: gracias al soporte de tool calling y a la API OpenAI-compatible de llama-server, puede conectarse a herramientas de revisión de código y ejecución de tests.
- Asistentes de código en IDE con recursos limitados: al caber en ~28-38 GB con cuantización IQ3_XXS, puede ejecutarse en estaciones de trabajo con una GPU de 24-48 GB.
- Generación de parches y correcciones: la velocidad de respuesta (-41 % en HumanEval+) lo hace adecuado para tareas interactivas donde la latencia importa.
- Prototipado de agentes con contexto largo: la ventana de 65.536 tokens permite manejar repositorios o conversaciones extensas en una sola pasada.
- Evaluación comparativa de adaptadores LoRA: al estar el LoRA fusionado, sirve como referencia reproducible frente a builds base o abliterated.
- Despliegue en local con LM Studio o Splash: la distribución en dos ficheros con enlace simbólico facilita el uso en aplicaciones de escritorio.

## Benchmarks y rendimiento

| Build | HumanEval+ | MBPP+ | Tareas estrictas | Segundos/respuesta (HumanEval+ / MBPP+) |
|---|---|---|---|---|
| Base IQ3_XXS (ISTA-DASLab, 15,54 GB) | 86,6 % | 72,0 % | 83,3 % | 5,8 / 6,4 |
| omp (este repo, 16,09 GB) | 91,5 % | 69,3 % | 71,9 % | 3,4 / 5,6 |
| abliterated + omp (16,09 GB) | 88,4 % | 70,1 % | 76,0 % | 4,1 / 5,2 |

Diferencias respecto a la base: HumanEval+ +4,9 ± 2,6 puntos; MBPP+ −2,6 ± 1,8; tareas estrictas −11,5 ± 5,5 puntos (69/96 frente a 80/96). Reducción de tokens por respuesta: −36 % en HumanEval+, −17 % en MBPP+ y −30 % en tareas estrictas. Reducción de tiempo por respuesta: −41 %, −13 % y −31 % respectivamente. Los fallos en tareas estrictas se concentran en glob matching y rutas JSON.

## Requisitos de hardware

- VRAM estimada: ~16 GB para los pesos IQ3_XXS más ~11,5-41 GB de la tabla de n-gramas según cuantización; total ~28 GB con tabla IQ4_NL o ~38 GB con tabla Q8_0.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de consumo de gama alta con 24-48 GB (RTX 4090, RTX A6000) para la configuración con tabla IQ4_NL.
- Cabe en consumer GPU de 24 GB solo con la tabla IQ4_NL y contexto reducido; con tabla Q8_0 se recomienda 40 GB o más.
- Opciones de despliegue: llama.cpp (llama-server con soporte Qwen4, PR #33626), Splash, LM Studio, y cualquier cliente OpenAI-compatible.
- Latencia y throughput: 3,4 s por respuesta en HumanEval+ y 5,6 s en MBPP+ (build omp), frente a 5,8 s y 6,4 s de la base; la decodificación especulativa MTP mejora el throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halfbit omp (este repo) | 35B MoE (3B activos) | 65.536 | 91,5 % | Apache 2.0 | GGUF, 2 ficheros |
| ISTA-DASLab base IQ3_XXS | 35B MoE (3B activos) | 65.536 | 86,6 % | Apache 2.0 | GGUF, 2 ficheros |
| halfbit abliterated + omp | 35B MoE (3B activos) | 65.536 | 88,4 % | Apache 2.0 | GGUF, 2 ficheros |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Menor rendimiento en tareas estrictas con tests ocultos: 69/96 frente a 80/96 de la base (−11,5 puntos), con fallos concentrados en glob matching y rutas JSON.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe.
- La tabla de n-gramas debe descargarse por separado y enlazarse correctamente; algunas aplicaciones no siguen enlaces simbólicos.
- Requiere una versión de llama.cpp con soporte para Qwen4 (PR #33626); versiones anteriores no cargarán el modelo.
- El contexto máximo práctico depende de la VRAM disponible; 65.536 tokens es la configuración de ejemplo, no un límite garantizado en todos los entornos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el LoRA tienen sus propias condiciones que deben verificarse.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/halfbit/Qwen4-35B-A3B-omp-GSQ-RCO-GGUF
- Modelo base GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA omp-v3: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- Tabla de n-gramas IQ4_NL: https://huggingface.co/halfbit/Qwen4-35B-A3B-ngram-IQ4_NL-GGUF
- Build abliterated + omp: https://huggingface.co/halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Paper arXiv 2604.18556: https://arxiv.org/abs/2604.18556
- Paper arXiv 2605.00649: https://arxiv.org/abs/2605.00649
