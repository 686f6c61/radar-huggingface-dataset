# j4n4/Bimo-7B-CyberAgent-MLX-6bit

## Resumen

Bimo-7B-CyberAgent-MLX-6bit es una conversión al formato MLX del modelo iBimo-o/Bimo-7B-CyberAgent, un fine-tune de Qwen/Qwen2.5-Coder-7B-Instruct desarrollado por Saim Azam y orientado a auditoría de ciberseguridad defensiva, triaje de vulnerabilidades y tool calling multi-turno en JSON. Esta variante, publicada por el usuario j4n4, aplica una cuantización afín uniforme de 6 bits con `group_size=64` (6,50 bits efectivos por peso) para su ejecución eficiente en Apple Silicon.

El modelo conserva la arquitectura Qwen2ForCausalLM con 7.615.616.512 parámetros y una ventana de contexto de 32.768 tokens extendida mediante YaRN. El repositorio ocupa 6,2 GB en disco y está pensado como un punto de equilibrio para equipos Mac con 16 GB de memoria unificada, dejando margen suficiente para la caché KV con contexto largo.

Su relevancia actual radica en la combinación de un modelo especializado en seguridad con un formato nativo de MLX, lo que permite desplegar asistentes de auditoría y agentes con function calling en hardware de consumo Apple sin depender de GPUs dedicadas ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (extension YaRN) |
| Tipos de cuantizacion | 6-bit afín uniforme, group_size=64, 6,50 bpw efectivos; existen variantes del mismo autor en BF16, 8-bit, OptiQ-8bit y OptiQ-4bit |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2, con 7,62B parámetros densos y atención estándar, sobre el que se aplicó una extensión de contexto YaRN hasta 32.768 tokens. El fine-tune parte de Qwen2.5-Coder-7B-Instruct y fue realizado por Saim Azam con el objetivo de especializarlo en auditoría de seguridad defensiva y triaje de vulnerabilidades. La model card original no detalla en esta información el número exacto de tokens de entrenamiento ni la composición completa del dataset.

Los conjuntos de datos declarados en las etiquetas del repositorio son Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1, lo que sugiere una mezcla de contenido de ciberseguridad, trayectorias de agentes y datos de function calling. No se especifica en la información disponible si se aplicaron fases de RLHF o DPO. Esta variante concreta no reentrena el modelo: solo aplica cuantización afín de 6 bits mediante `mlx-lm 0.32.2` con los parámetros `--q-bits 6 --q-group-size 64`.

## Capacidades

- Generación de texto y razonamiento técnico en el dominio de ciberseguridad defensiva.
- Auditoría de código y detección de vulnerabilidades (por ejemplo, inyección SQL, SSRF, patrones de bypass).
- Triaje y clasificación de vulnerabilidades con recomendaciones de mitigación.
- Generación de código, heredada del modelo base Qwen2.5-Coder.
- Tool calling y function calling en formato JSON, con soporte multi-turno.
- Capacidades de agente y razonamiento multi-paso, apoyadas en los datos de trayectorias de agentes del entrenamiento.
- Contexto largo de 32.768 tokens mediante YaRN, útil para revisiones de código extensas o conversaciones con historial amplio.
- Soporte exclusivo de inglés; no se declaran capacidades multilingües.

## Casos de uso

- Revisión de código en busca de vulnerabilidades: el modelo analiza fragmentos como consultas SQL construidas por concatenación y propone correcciones parametrizadas, aprovechando su especialización en auditoría defensiva.
- Triaje de hallazgos de seguridad: dado un informe de escáner, el modelo clasifica severidad y sugiere mitigaciones, con salida estructurada apta para integrarse en un pipeline de ticketing.
- Agente local de auditoría en Mac: desplegado con `mlx_lm.server`, expone una API compatible con OpenAI para que herramientas de agentes invoquen funciones de análisis de código.
- Asistente para formación en seguridad: responde preguntas sobre patrones de ataque y defensa (por ejemplo, SSRF) en entornos educativos, con la advertencia de uso responsable del autor.
- Automatización de revisiones en CI/CD: mediante function calling, el modelo puede invocar comprobaciones y devolver JSON estructurado para bloquear merges con hallazgos críticos.
- Documentación de mitigaciones: genera explicaciones técnicas de contramedidas para equipos de desarrollo, con contexto largo para abarcar módulos completos.
- Prototipado en hardware de consumo: al ocupar 5,77 GB en disco y 6,38 GB de RAM pico, permite probar flujos de agente de seguridad en un Mac de 16 GB sin GPU dedicada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Sí incluye mediciones de rendimiento de inferencia realizadas en un Apple M1 Max de 64 GB con `mlx 0.32.5` / `mlx-lm 0.32.2`, temperatura 0,0 y 128 tokens máximos:

| Variante | Tamano en disco | RAM pico | Prompt (tok/s) | Generacion (tok/s) |
|---|---|---|---|---|
| BF16 | 14,20 GB | 15,35 GB | 230,3 | 22,95 |
| OptiQ-8bit | 8,95 GB | 9,76 GB | 221,4 | 36,96 |
| 8-bit | 7,55 GB | 8,24 GB | 203,8 | 41,63 |
| 6-bit (este repo) | 5,77 GB | 6,38 GB | 212,6 | 53,10 |
| OptiQ-4bit | 5,08 GB | 5,67 GB | 233,8 | 60,51 |
| 4-bit | 4,00 GB | 4,54 GB | 295,2 | 72,96 |

## Requisitos de hardware

- RAM unificada estimada: 6,38 GB de pico para esta variante de 6 bits, según la medición del autor en M1 Max.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y posteriores); el formato MLX no es compatible con CUDA ni con CPU x86 a través de esta librería.
- Cabe en Macs de consumo con 16 GB de memoria unificada, dejando margen para la caché KV con contexto YaRN de 32K.
- Despliegue mediante `mlx-lm` (CLI `mlx_lm.generate`, servidor `mlx_lm.server` compatible con OpenAI, o API de Python).
- Throughput medido: 212,6 tok/s de prompt y 53,10 tok/s de generación en M1 Max de 64 GB.
- Alternativas del mismo autor para otros presupuestos de memoria: 4-bit (4,54 GB de pico, 72,96 tok/s) y 8-bit (8,24 GB de pico, 41,63 tok/s).
- No se proporcionan datos de latencia ni throughput para GPUs NVIDIA; para esos entornos habría que usar el modelo base en otro formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bimo-7B-CyberAgent-MLX-6bit | 7,62B | 32.768 (YaRN) | MLX 6-bit | Apache 2.0 | Hugging Face (este repo) |
| Bimo-7B-CyberAgent-MLX-4bit | 7,62B | 32.768 (YaRN) | MLX 4-bit | Apache 2.0 | Hugging Face (j4n4) |
| Bimo-7B-CyberAgent (original) | 7,62B | 32.768 (YaRN) | safetensors sin cuantizar | Apache 2.0 | Hugging Face (iBimo-o) |
| Qwen2.5-Coder-7B-Instruct (base) | 7,62B | 32.768 | safetensors, GGUF, MLX | Apache 2.0 | Hugging Face (Qwen) |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento de este modelo frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo especializado en seguridad: puede generar contenido técnico sensible; el autor restringe su uso a auditoría autorizada, ingeniería defensiva e investigación educativa.
- Riesgo de alucinación en la identificación de vulnerabilidades y en las correcciones propuestas; requiere validación humana antes de aplicar parches.
- Solo soporta inglés; no se declaran capacidades en castellano ni en otros idiomas.
- El contexto de 32K depende de YaRN, lo que puede degradar la calidad en secuencias muy largas.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base y los datos de entrenamiento pueden arrastrar condiciones adicionales no detalladas en esta información.
- Esta variante está limitada a Apple Silicon; no es desplegable en GPUs NVIDIA con MLX.
- No se publican evaluaciones de sesgo ni de seguridad en la información disponible.
- El repositorio tiene un volumen muy bajo de descargas (63) y ningún like, por lo que su validación por la comunidad es escasa.

## Enlaces

- Repositorio de esta variante: https://huggingface.co/j4n4/Bimo-7B-CyberAgent-MLX-6bit
- Modelo base: https://huggingface.co/iBimo-o/Bimo-7B-CyberAgent
- Variante BF16: https://huggingface.co/j4n4/Bimo-7B-CyberAgent-MLX-bf16
- Variante OptiQ-8bit: https://huggingface.co/j4n4/Bimo-7B-CyberAgent-MLX-OptiQ-8bit
- Variante 8-bit: https://huggingface.co/j4n4/Bimo-7B-CyberAgent-MLX-8bit
- Variante OptiQ-4bit: https://huggingface.co/j4n4/Bimo-7B-CyberAgent-MLX-OptiQ-4bit
- Variante 4-bit: https://huggingface.co/j4n4/Bimo-7B-CyberAgent-MLX-4bit
- Modelo base original de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset de ciberseguridad: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset de trayectorias de agentes: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
