# j4n4/Bimo-7B-CyberAgent-MLX-8bit

## Resumen

Bimo-7B-CyberAgent-MLX-8bit es una conversión al formato MLX del modelo iBimo-o/Bimo-7B-CyberAgent, un ajuste fino de Qwen/Qwen2.5-Coder-7B-Instruct orientado a auditoría de seguridad defensiva, triaje de vulnerabilidades y tool calling multi-turno en JSON. La conversión la firma el usuario j4n4 y está pensada específicamente para ejecutar el modelo en Apple Silicon mediante la librería mlx-lm, con una cuantización afín uniforme de 8 bits (group_size=64, 8,50 bits efectivos por peso).

El modelo base lo desarrolló Saim Azam (iBimo-o) y conserva la arquitectura Qwen2ForCausalLM con 7.615.616.512 parámetros (7,62B), ventana de contexto de 32.768 tokens ampliada mediante YaRN y licencia Apache 2.0. La conversión MLX mantiene esa misma licencia y está etiquetada como cuantizada respecto al modelo original.

Su relevancia actual radica en que permite desplegar un modelo de seguridad ofensiva/defensiva especializado en un Mac con memoria unificada de 16 GB o más, con una calidad prácticamente sin pérdida para tareas de revisión de código y generación de JSON estricto, algo crítico en pipelines de agentes y function calling. El repo ocupa 7,55 GB en disco y alcanza 8,24 GB de RAM pico según las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only denso) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (ampliado con YaRN) |
| Tipos de cuantizacion | MLX 8-bit afín uniforme, group_size=64, 8,50 bpw efectivos; el autor publica además variantes bf16, 6-bit, 4-bit y OptiQ 8-bit/4-bit |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx-lm) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen/Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso de la familia Qwen2. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, pero sí lista los conjuntos de datos utilizados: Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1. Esta combinación sugiere un entrenamiento orientado a tres ejes: conocimiento de seguridad, trayectorias de agentes y datos de function calling en formato JSON.

No se especifica en la información disponible si se aplicó RLHF, DPO u otra etapa de alineamiento posterior al SFT. La ampliación de contexto a 32.768 tokens se realiza mediante YaRN (Yet another RoPE extensioN), técnica de interpolación de posiciones rotatorias que permite extender la ventana efectiva del modelo original sin reentrenar desde cero. La conversión MLX aplica cuantización afín uniforme de 8 bits con group_size=64 usando mlx-lm 0.32.2, lo que produce 8,50 bits efectivos por peso y un tamaño de repo de 7,55 GB.

## Capacidades

- Generación de texto y razonamiento técnico en el dominio de ciberseguridad.
- Auditoría de seguridad defensiva: revisión de código en busca de inyecciones SQL, SSRF, XSS y patrones similares.
- Triaje de vulnerabilidades y explicación de mitigaciones.
- Generación de código, con especial énfasis en código seguro y parcheo.
- Tool calling y function calling en JSON estricto, con soporte multi-turno.
- Capacidades de agente: razonamiento multi-paso orientado a trayectorias de herramientas.
- Ventana de contexto larga (32K tokens) para analizar ficheros y conversaciones extensas.
- Capacidades multilingües limitadas: el modelo está etiquetado solo para inglés.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Revisión de código en CI/CD: el modelo puede analizar diffs o ficheros completos y devolver hallazgos estructurados en JSON, integrándose como paso de un pipeline de seguridad antes del merge. Su soporte de tool calling y su contexto de 32K lo hacen adecuado para ficheros grandes.
- Triaje automatizado de vulnerabilidades: a partir de un informe de escáner (SAST/DAST), el modelo clasifica severidad, explica el vector de ataque y propone mitigación, devolviendo la salida en un esquema JSON consumible por un sistema de tickets.
- Asistente de auditoría en local para equipos con Mac: al ejecutarse con mlx-lm en Apple Silicon, permite auditar código sensible sin enviar datos a la nube, algo relevante en entornos con requisitos de confidencialidad.
- Agente de pentesting autorizado: con trayectorias de agente en el dataset de entrenamiento (cx-cmu/agent_trajectories), puede orquestar llamadas a herramientas de reconocimiento y explotación controlada en laboratorios y CTFs.
- Generación de parches seguros: dado un fragmento vulnerable, el modelo produce una versión corregida y justifica el cambio, útil en tareas de remediación masiva.
- Formación y concienciación: sirve como tutor que explica patrones de ataque y defensa (por ejemplo, bypass de SSRF) en un entorno local sin dependencia de API externa.
- Servidor local compatible con OpenAI: mediante `mlx_lm.server` se expone una API compatible con OpenAI en el puerto 8080, lo que permite conectarlo a frameworks de agentes existentes sin modificar el código cliente.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Sí incluye mediciones de rendimiento de inferencia realizadas en un Apple M1 Max con 64 GB de memoria unificada, con mlx 0.32.5 / mlx-lm 0.32.2, temperatura 0.0 y max-tokens 128:

| Variante | Tamano en disco | RAM pico | Prompt (tok/s) | Generacion (tok/s) |
|---|---|---|---|---|
| BF16 | 14,20 GB | 15,35 GB | 230,3 | 22,95 |
| OptiQ-8bit (oQ8) | 8,95 GB | 9,76 GB | 221,4 | 36,96 |
| 8-bit (este repo) | 7,55 GB | 8,24 GB | 203,8 | 41,63 |
| 6-bit | 5,77 GB | 6,38 GB | 212,6 | 53,10 |
| OptiQ-4bit (oQ4) | 5,08 GB | 5,67 GB | 233,8 | 60,51 |
| 4-bit | 4,00 GB | 4,54 GB | 295,2 | 72,96 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para esta variante 8-bit: 8,24 GB de RAM pico según el autor (8,50 bpw efectivos).
- Hardware de referencia de las mediciones: Apple M1 Max con 64 GB de memoria unificada.
- Cabe en Mac con 16 GB o más de memoria unificada; el autor indica explícitamente Macs de 16 GB+ para esta variante.
- No está pensado para GPU NVIDIA: al ser formato MLX, requiere Apple Silicon (serie M).
- Despliegue mediante `mlx-lm` (CLI `mlx_lm.generate`), servidor compatible con OpenAI (`mlx_lm.server`) y API Python (`mlx_lm.load` / `mlx_lm.generate`).
- Throughput medido en M1 Max: 203,8 tok/s de prompt y 41,63 tok/s de generación para esta variante 8-bit.
- Alternativas de menor huella: la variante 4-bit del mismo autor ocupa 4,00 GB y alcanza 72,96 tok/s de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Bimo-7B-CyberAgent-MLX-8bit (este) | 7,62B | 32.768 | MLX 8-bit | Apache 2.0 | Especializado en ciberseguridad y tool calling; solo Apple Silicon |
| iBimo-o/Bimo-7B-CyberAgent (base) | 7,62B | 32.768 | safetensors (bf16) | Apache 2.0 | Modelo original sin cuantizar; requiere más memoria y no está optimizado para MLX |
| Qwen/Qwen2.5-Coder-7B-Instruct | ~7,6B | 32.768 (nativo 128K en la familia Qwen2.5) | safetensors | Apache 2.0 | Modelo generalista de código del que deriva; no especializado en seguridad |
| j4n4/Bimo-7B-CyberAgent-MLX-4bit | 7,62B | 32.768 | MLX 4-bit | Apache 2.0 | Misma base, menor huella (4,00 GB) y mayor velocidad, con posible pérdida de calidad |

No se dispone de datos de benchmarks comparativos de calidad entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está etiquetado únicamente para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente en explicaciones de vulnerabilidades poco comunes o en la generación de exploits.
- Es un modelo orientado a seguridad ofensiva/defensiva: un uso indebido (explotación no autorizada) queda fuera de la licencia y de las recomendaciones del autor, que exige uso solo para auditoría autorizada, ingeniería defensiva e investigación educativa.
- La cuantización a 8 bits puede introducir degradaciones menores en tareas de JSON estricto o razonamiento complejo; el autor la describe como "near-lossless" pero no aporta métricas de calidad que lo respalden.
- Solo funciona en Apple Silicon mediante MLX; no es portable a CUDA ni a otros backends sin reconversión.
- La model card no documenta sesgos específicos, composición del dataset de entrenamiento ni evaluaciones de seguridad.
- El contexto de 32K se obtiene con YaRN; el comportamiento más allá de esa ventana no está validado.
- La licencia Apache 2.0 permite uso comercial, pero el autor recomienda restringir el uso a fines defensivos y autorizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/j4n4/Bimo-7B-CyberAgent-MLX-8bit
- Modelo base: https://huggingface.co/iBimo-o/Bimo-7B-CyberAgent
- Modelo del que deriva el base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Variante bf16: https://huggingface.co/j4n4/Bimo-7B-CyberAgent-MLX-bf16
- Variante OptiQ-8bit: https://huggingface.co/j4n4/Bimo-7B-CyberAgent-MLX-OptiQ-8bit
- Variante 6-bit: https://huggingface.co/j4n4/Bimo-7B-CyberAgent-MLX-6bit
- Variante OptiQ-4bit: https://huggingface.co/j4n4/Bimo-7B-CyberAgent-MLX-OptiQ-4bit
- Variante 4-bit: https://huggingface.co/j4n4/Bimo-7B-CyberAgent-MLX-4bit
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
