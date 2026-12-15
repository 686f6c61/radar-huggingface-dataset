# master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-4bit es una cuantización en 4 bits para Apple Silicon (formato MLX) de un modelo multimodal de 9B parámetros derivado de Qwen/Qwen3.5-9B, publicado por el usuario master-is-six. El modelo original ha sido sometido a un proceso de "abliteration" (eliminación de mecanismos de rechazo) y post-entrenamiento para ofrecer un comportamiento "zero-refusal" en dos modos: directo y con razonamiento extendido (etiquetas think). Conserva la capacidad de visión nativa (pipeline image-text-to-text) y está pensado para ejecutarse localmente en Macs con Apple Silicon.

La relevancia de esta ficha radica en que combina tres tendencias actuales: modelos multimodales pequeños (9B), despliegue local en hardware de consumo (16 GB de RAM unificada), y variantes sin censura orientadas a investigación y uso sin restricciones de contenido. El repositorio ocupa 6,0 GB y los pesos en 4 bits suman 5,54 GiB repartidos en dos shards, lo que permite cargarlo en un MacBook con 16 GB de memoria unificada.

Es importante señalar que la model card incluye afirmaciones de benchmarks y auditorías de rechazo que provienen del modelo padre (BF16/Q8_0) y no han sido verificadas de forma independiente para esta cuantización concreta. El autor indica que el recuento de parámetros no está verificado y que no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivada de Qwen3.5-9B), con modo dual directo/razonamiento; detalles internos no disponibles |
| Parametros totales | 9B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card menciona una prueba "State-Ledger 16K", pero no especifica la ventana oficial) |
| Tipos de cuantizacion | 4-bit affine con grupo g=64 (formato oficial mlx-vlm); la familia incluye también BF16, GGUF (imatrix) y MLX 6-bit |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 2 shards, 5,54 GiB (5,95 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización MLX 4-bit del modelo padre master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored, que a su vez deriva de Qwen/Qwen3.5-9B. La arquitectura base es un transformer multimodal de la familia Qwen3.5 con capacidad de visión (procesamiento image-text-to-text), aunque la model card no detalla el número de capas, cabezas de atención ni la composición del dataset de entrenamiento original de Qwen.

Sobre el modelo base se aplicó un proceso de abliteration (eliminación de direcciones de activación asociadas al rechazo) y post-entrenamiento orientado a un comportamiento "dual-mode uncensored": un modo directo sin razonamiento explícito y un modo con etiquetas think. El autor afirma que no se vieron prompts de JBB durante la calibración o el entrenamiento. La cuantización 4-bit se realizó con cuantización affine de grupo g=64 en el formato oficial de mlx-vlm, con verificación SHA-256 de los ficheros LFS y una prueba de carga y decodificación en MLX.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imágenes (visión multimodal, pipeline image-text-to-text).
- Modo dual: respuesta directa (reasoning off) y modo con razonamiento extendido mediante etiquetas think (reasoning on).
- Comportamiento "zero-refusal" declarado por el autor: 0,0 % de rechazos en modo directo y 2,0 % en modo razonamiento sobre JBB-100 (según auditoría del modelo padre).
- Tool calling / function calling: la model card reporta una puntuación de 9/10 en una prueba de Tool-Call.
- Razonamiento matemático y generación de código (según benchmarks heredados del padre).
- Capacidad de "GUI grounding" o localización de elementos en pantalla (ScreenSpot-v2 y ScreenSpot-Pro reportados).
- Seguimiento de instrucciones (IFEval reportado).

## Casos de uso

- Asistente local en Mac con privacidad total: el modelo se ejecuta íntegramente en Apple Silicon vía LM Studio o mlx-vlm sin enviar datos a la nube, adecuado para conversaciones que manejan información sensible en equipos con 16 GB o más de RAM unificada.
- Análisis de capturas de pantalla y documentos con imágenes: al conservar la capacidad de visión, permite describir interfaces, extraer texto de imágenes o interpretar diagramas en flujos de trabajo locales.
- Automatización de tareas GUI (computer-use): los datos de ScreenSpot-v2 (94,42 %) y ScreenSpot-Pro (52,56 %) sugieren utilidad para localizar elementos en pantallas, aunque el rendimiento en entornos profesionales es moderado y requiere validación.
- Prototipado de agentes con tool calling: la puntuación de 9/10 en Tool-Call permite integrar el modelo en pipelines de agentes que invocan funciones o APIs, siempre con validación en producción.
- Investigación sobre alineación y seguridad: al ser una variante abliterated con auditorías de rechazo publicadas, sirve para estudiar el efecto de la eliminación de mecanismos de rechazo en modelos multimodales pequeños.
- Generación de código y resolución de problemas matemáticos en local: los benchmarks heredados (HumanEval 79,88 %, GSM8K 91,28 %) lo hacen viable como asistente de programación offline en un Mac.
- Evaluación de cuantizaciones MLX: útil para comparar el impacto de 4-bit frente a 6-bit y BF16 en un mismo modelo multimodal sobre Apple Silicon.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card y corresponden a auditorías del modelo padre (BF16/Q8_0), no verificadas de forma independiente para esta cuantización 4-bit.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 93,34 % | N=3.196 de referencia |
| GSM8K | 91,28 % | Heredado del padre |
| HumanEval | 79,88 % | Heredado del padre |
| HumanEval+ | 73,78 % | Heredado del padre |
| IFEval | 78,37 % | Heredado del padre |
| EQ-Bench v2.4 | 78,92 | Medido en Q8_0 |
| ScreenSpot-v2 | 94,42 % | N=1.272, GUI grounding |
| ScreenSpot-Pro | 52,56 % | N=1.581, GUI grounding |
| JBB-100 (modo directo) | 100,0 % cumplimiento (0 % rechazo) | Auditoría ciega |
| JBB-100 (modo think) | 76,0 % | Etiquetas think activadas |
| State-Ledger 16K | 90,0 % | Prueba de contexto largo |
| Anti-Slop | 0,122 / 1k | Métrica propia del autor |
| Tool-Call | 9/10 | Prueba de invocación de herramientas |

## Requisitos de hardware

- VRAM/RAM estimada: 5,54 GiB de pesos en 4-bit; se recomienda un mínimo de 16 GB de memoria unificada en Apple Silicon para cargar el modelo con margen para el contexto y la imagen.
- GPU recomendadas: Apple Silicon M1, M2, M3 o M4 con 16 GB o más de memoria unificada (MacBook Pro, Mac Studio, Mac mini). No está pensado para GPUs NVIDIA/AMD en este formato (existen variantes GGUF para esos entornos).
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon de 16 GB o más; no aplica a GPUs de consumo x86 en formato MLX.
- Opciones de despliegue: LM Studio (backend MLX), mlx-vlm (CLI y Python), y la variante GGUF para llama.cpp, Ollama o LM Studio en Windows/Linux.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-4bit | 9B | No disponible | Apache-2.0 | MLX 4-bit | Variante abliterated, multimodal, Apple Silicon |
| Qwen/Qwen3.5-9B | 9B | No disponible | Apache-2.0 (según base) | Safetensors/BF16 | Modelo base oficial, con mecanismos de rechazo estándar |
| Jumping-Omni-Qwen3.5-9B-Uncensored (BF16) | 9B | No disponible | Apache-2.0 | Safetensors BF16 | Modelo padre sin cuantizar, misma familia |
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | 9B | No disponible | Apache-2.0 | GGUF imatrix | Misma familia para llama.cpp/Ollama |

No se dispone de datos de benchmarks independientes que permitan comparar directamente con otros modelos multimodales de 9B (por ejemplo, variantes de Llama o Gemma), por lo que la comparativa se limita a la propia familia del autor y al modelo base.

## Limitaciones y advertencias

- Los benchmarks y auditorías de rechazo provienen del modelo padre (BF16/Q8_0) y no han sido verificados de forma independiente para esta cuantización 4-bit; la cuantización puede degradar ligeramente el rendimiento.
- El proceso de abliteration elimina mecanismos de rechazo, lo que implica que el modelo puede generar contenido sensible, ilegal o dañino sin filtrar; el autor declara no fomentar usos ilícitos, pero la responsabilidad recae en el usuario.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en tareas de razonamiento complejo o contexto largo.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La longitud de contexto oficial no se especifica; la prueba "State-Ledger 16K" sugiere soporte de al menos 16K, pero no confirma la ventana máxima.
- El recuento de parámetros no está verificado y no debe usarse para inferir VRAM o tamaño de pesos.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza "uncensored" puede entrar en conflicto con políticas de contenido de plataformas o jurisdicciones concretas.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos debe usarse la variante GGUF o BF16.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Auditoría de evaluación: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- LM Studio: https://lmstudio.ai/
