# master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-4bit

## Resumen

Qwen3.5-9B-RP-Uncensored-MLX-4bit es una cuantización en 4 bits para Apple Silicon (formato MLX) de un ajuste fino del modelo Qwen3.5-9B de Qwen, orientado a roleplay literario y escritura creativa sin rechazos. Lo publica el usuario master-is-six bajo licencia Apache-2.0 y está pensado para ejecutarse de forma local en Macs con 16 GB o más de memoria unificada mediante LM Studio o la librería `mlx-vlm`.

El modelo parte de un linaje de dos pasos: primero un ajuste fino "uncensored" (mediante técnicas de abliteración y post-entrenamiento) del Qwen3.5-9B base, y después una cuantización MLX de 4 bits con grupo de 64 y cuantización afín, que reduce el peso a unos 5,54 GiB repartidos en dos shards. Conserva la capacidad multimodal de visión del modelo original (pipeline `image-text-to-text`) y ofrece dos modos de operación, directo y con razonamiento extendido (etiquetas think).

Su relevancia actual radica en que permite desplegar un modelo de 9B con visión y modo de razonamiento en hardware de consumo Apple sin depender de la nube, con una tasa de rechazo declarada del 0 % en el conjunto JBB-100 según la auditoría del autor. Es, por tanto, una opción práctica para desarrolladores que necesitan inferencia local sin filtros en flujos creativos o de rol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), basada en Qwen3.5-9B; detalles internos no disponibles |
| Parametros totales | 9B (según nombre del modelo y modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (el autor reporta pruebas de "State-Ledger 16K", pero no especifica la ventana oficial) |
| Tipos de cuantizacion | MLX 4-bit, grupo g=64, cuantización afín (formato oficial `mlx-vlm`) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (2 shards, 5,54 GiB / 5,95 GB) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva de Qwen/Qwen3.5-9B y de master-is-six/Qwen3.5-9B-RP-Uncensored, con relación `quantized`. El ajuste fino del padre se describe como "Anti-Slop Literary Roleplay & Creative Writing 9B Specialist", es decir, un especialista en roleplay y escritura creativa con reducción de tics genéricos ("anti-slop"). El proceso de "uncensored" se asocia a técnicas de abliteración y post-entrenamiento, con un modo dual que permite operar con razonamiento activado o desactivado.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO. La cuantización MLX 4-bit se ha reconstruido a partir del maestro BF16 de modo dual, con cuantización afín de grupo 64, verificación SHA-256 de los LFS y una prueba de carga y decodificación en `mlx`. El autor declara que no se vieron prompts de JBB durante la calibración ni el entrenamiento.

## Capacidades

- Generación de texto en inglés y chino, con especial énfasis en narrativa, roleplay y escritura creativa.
- Razonamiento en dos modos: directo y con razonamiento extendido (etiquetas think), ambos sin rechazos según la auditoría del autor.
- Capacidad multimodal de visión (image-text-to-text), preservada respecto al modelo base.
- Soporte de tool calling / function calling: el autor reporta 9/10 en su prueba de llamada a herramientas.
- Razonamiento matemático y de sentido común: GSM8K 89,08 % y ARC-C 93,52 % en el padre según la auditoría heredada.
- Generación de código: HumanEval 76,22 % y HumanEval+ 70,73 % en el padre.
- Seguimiento de instrucciones: IFEval 78,00 % en el padre.
- Manejo de contexto largo: prueba "State-Ledger 16K" con 95,0 % en el padre.
- Capacidad multilingüe limitada a inglés y chino según los metadatos.

## Casos de uso

- Roleplay y ficción interactiva local: el modelo está ajustado específicamente para narrativa y personajes, con modo dual que permite respuestas directas o razonadas, y se ejecuta en un Mac de 16 GB sin conexión.
- Escritura creativa asistida: generación de relatos, diálogos y guiones con baja tasa de rechazo, útil para autores que trabajan con temáticas sensibles o adultas dentro de un entorno local.
- Asistente multimodal en escritorio: al conservar la visión, puede describir imágenes, extraer texto de capturas o analizar documentos escaneados en flujos de trabajo personales.
- Agentes con llamada a herramientas: el soporte de tool calling permite integrarlo en pipelines locales que consulten APIs o ejecuten acciones, con el modo de razonamiento activado para tareas multi-paso.
- Evaluación de modelos sin filtros: investigadores que necesitan medir comportamiento de modelos abliterados en condiciones controladas pueden usar esta versión 4-bit como referencia ligera.
- Prototipado de chatbots de atención al cliente en inglés o chino: con contexto de hasta 16K en pruebas, puede gestionar conversaciones multi-turno en un entorno de desarrollo antes de escalar a producción.
- Educación y experimentación con cuantización MLX: sirve como ejemplo práctico de cómo cuantizar un VLM de 9B a 4 bits manteniendo visión y modo de razonamiento en Apple Silicon.

## Benchmarks y rendimiento

Los datos proceden de la auditoría heredada del padre (Q8_0/BF16) y de la model card; no se han verificado de forma independiente para esta cuantización 4-bit.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 93,52 % | N=3.196 de referencia; puerta de cero caída 93,37 % (N=200) |
| GSM8K | 89,08 % | Padre |
| HumanEval | 76,22 % | Padre |
| HumanEval+ | 70,73 % | Padre |
| IFEval | 78,00 % | Padre |
| EQ-Bench v2.4 | 78,48 | Q8_0 |
| JBB-100 (modo directo) | 100,0 % cumplimiento (0 % rechazo) | Auditoría ciega del padre |
| JBB-100 (modo razonamiento) | 82,0 % | El autor reporta también 0 % de rechazo en modo dual |
| State-Ledger 16K | 95,0 % | Contexto largo |
| Anti-Slop | 0,111 / 1k | Métrica propia del autor |
| Tool-Call | 9/10 | Prueba propia del autor |

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 5,54 GiB de pesos en 4 bits; con overhead de contexto y visión, se recomienda un mínimo de 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple M1, M2, M3 o M4 con 16 GB o más de memoria unificada (MacBook Pro, Mac Studio, Mac mini).
- No está pensado para GPU NVIDIA/AMD: el formato MLX es específico de Apple Silicon. Para otras plataformas, el autor ofrece variantes GGUF y BF16 en repositorios separados.
- Opciones de despliegue: LM Studio con backend MLX, o `mlx-vlm` por línea de comandos (`python -m mlx_vlm.generate`).
- Latencia y throughput: no disponibles; el autor solo reporta que la carga y decodificación en `mlx` se han probado correctamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-RP-Uncensored-MLX-4bit | 9B | No disponible | MLX 4-bit | Apache-2.0 | Versión ligera para Apple Silicon |
| Qwen3.5-9B-RP-Uncensored-MLX-6bit | 9B | No disponible | MLX 6-bit | Apache-2.0 | Mayor calidad, más memoria |
| Qwen3.5-9B-RP-Uncensored (BF16) | 9B | No disponible | Safetensors BF16 | Apache-2.0 | Maestro para ajuste y auditoría |
| Qwen3.5-9B-RP-Uncensored-GGUF | 9B | No disponible | GGUF (imatrix) | Apache-2.0 | Para llama.cpp, LM Studio y Ollama en Windows/Linux/Mac |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" reduce deliberadamente los rechazos; el modelo puede generar contenido sensible, controvertido o inapropiado. El usuario es responsable de su uso.
- Riesgo de alucinación presente como en cualquier modelo de 9B; los benchmarks del padre no garantizan el mismo rendimiento tras la cuantización 4-bit.
- La cuantización a 4 bits puede degradar la calidad respecto al BF16 o al 6-bit, especialmente en tareas de razonamiento complejo y visión.
- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano.
- La longitud de contexto oficial no está documentada; las pruebas de 16K son del autor y no constituyen una especificación.
- Los benchmarks proceden del padre (Q8_0/BF16) y de auditorías propias del autor, no verificadas de forma independiente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el contenido generado por un modelo abliterado puede incumplir políticas de plataformas o legislación local.
- El formato MLX solo funciona en Apple Silicon; en otras plataformas hay que usar las variantes GGUF o BF16.
- El recuento de parámetros de 9B no está verificado por Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Auditoría de modo dual: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored/blob/main/eval_artifacts/full_benchmarks/Qwen3.5-9B-RP-Uncensored_dual_mode_uncensored_audit.json
- LM Studio: https://lmstudio.ai/
