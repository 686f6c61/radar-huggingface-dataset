# Leon-Zhao408/Victoria-594M-Embodied-DPO

## Resumen

Victoria-594M-Embodied-DPO es un modelo de lenguaje autorregresivo bilingüe (inglés y chino) de 593.838.080 parámetros, desarrollado por Leon-Zhao408 y entrenado desde cero en una única GPU NVIDIA RTX 6000D. El modelo parte de un preentrenamiento sobre 10.110 millones de tokens con anealing WSD y precisión FP8, y posteriormente se alinea específicamente para la planificación de tareas robóticas encarnadas (embodied) con restricciones multi-paso.

La relevancia de este modelo radica en su pipeline de alineación: Chat-SFT, seguido de LoRA con rango 32 y finalmente un DPO on-policy anclado con KL/NLL fuerte. Este proceso le permite generar planes de robot en JSON válido y ejecutable, con una tasa de objetos alucinados del 0 % y sin ejecuciones inseguras en tareas infeasibles según el benchmark estricto OOD del autor.

Arquitectura transformer tipo GPT moderno con 30 capas, atención de consultas agrupadas (GQA) con 20 cabezas Q y 4 KV, QK-Norm, RoPE con theta 100.000 y ventana máxima de 2.048 tokens, FFN SwiGLU y vocabulario BPE bilingüe de 49.152 tokens. Está publicado con licencia MIT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo tipo GPT moderno (decoder-only) |
| Parametros totales | 593.838.080 (530,92 M sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (max_seq_len de RoPE) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) con código de modelado custom (modeling_embodied_gpt.py, configuration_embodied_gpt.py, native_gpt.py) y tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 30 capas con dimensión oculta d_model = 1280. Emplea atención de consultas agrupadas (GQA) con 20 cabezas de consulta y 4 cabezas KV (d_head = 64), QK-Norm, normalización Pre-RMSNorm, embeddings posicionales rotatorios RoPE con theta = 100.000 y FFN SwiGLU con d_ff = 3.584. El vocabulario es un BPE byte-level bilingüe personalizado de 49.152 tokens con embeddings atados, con una eficiencia de 4,35 bytes/token en inglés y 4,28 bytes/token en chino.

El preentrenamiento se realizó desde cero sobre 10.110 millones de tokens con precisión FP8 y anealing WSD (Warmup-Stable-Decay), en una sola GPU RTX 6000D. La alineación sigue tres fases: Chat-SFT sobre el 100 % de los parámetros, LoRA con rango 32 (3,55 % de parámetros entrenables) y DPO on-policy con anclaje fuerte de KL/NLL, que entrena el 100 % de los parámetros. El objetivo del DPO es reducir alucinaciones de objetos y ejecuciones inseguras en la planificación robótica sin provocar olvido catastrófico en benchmarks generales.

## Capacidades

- Generación de texto conversacional bilingüe (inglés y chino) con plantilla de chat propia (apply_chat_template).
- Planificación de tareas robóticas encarnadas multi-paso con salida JSON válida y ejecutable.
- Razonamiento con restricciones: genera planes que respetan precondiciones y herramientas disponibles.
- Capacidad de rechazo (refusal) ante tareas infeasibles, con una precisión del 98,57 % en el benchmark del autor.
- Razonamiento general y respuesta a preguntas (por ejemplo, explicaciones científicas cotidianas) según el ejemplo de quickstart.
- No se documenta soporte de tool calling ni function calling nativo.
- No se documenta soporte de agentes autónomos fuera del dominio de planificación robótica.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Planificación de tareas para robots de manipulación: el modelo genera secuencias de acciones en JSON que respetan precondiciones (por ejemplo, abrir un contenedor antes de extraer un objeto), lo que lo hace adecuado para integrarse en un planificador de alto nivel que valide y ejecute los pasos.
- Generación de políticas de rechazo en sistemas embebidos: gracias a su alta precisión de refusal (98,57 %), puede usarse como filtro de seguridad que detecte instrucciones infeasibles o inseguras antes de enviarlas al controlador del robot.
- Asistente conversacional bilingüe en entornos industriales: con solo 594 M de parámetros y licencia MIT, puede desplegarse en hardware modesto para consultas de operarios en inglés o chino.
- Generación de datos sintéticos de planificación: el modelo puede producir trayectorias JSON etiquetadas para entrenar o evaluar otros sistemas de planificación robótica.
- Prototipado rápido de agentes encarnados en investigación: al ser entrenado desde cero y con código de modelado incluido, sirve como base reproducible para experimentos de alineación (SFT, LoRA, DPO) en dominios restringidos.
- Evaluación de robustez OOD: su benchmark estricto de 500 ítems y su comportamiento conocido lo convierten en un punto de referencia para estudiar olvido catastrófico y alineación en modelos pequeños.
- Educación y demostraciones: su tamaño reducido permite ejecutarlo en una sola GPU consumer para clases o talleres sobre entrenamiento de LLM desde cero.

## Benchmarks y rendimiento

Resultados publicados por el autor en el benchmark estricto OOD de 500 ítems (430 ejecutables y 70 de rechazo) y en 9 tareas generales:

| Modelo | JSON válido | Ejecutable (430) | Step F1 | Refusal Acc (70) | Media general (9 tareas) |
|---|---:|---:|---:|---:|---:|
| Victoria-594M-Base (Final-Soup) | 0,0 % | 0,00 % | 0,00 % | 0,00 % | 38,78 % |
| Victoria-594M-Chat-SFT | 0,0 % | 0,00 % | 0,00 % | 0,00 % | 38,93 % |
| Victoria-594M-Embodied-Full | 99,4 % | 70,70 % | 88,63 % | 94,29 % | 39,14 % |
| Victoria-594M-Embodied-LoRA | 99,8 % | 73,72 % | 89,58 % | 97,14 % | 38,78 % |
| Victoria-594M-Embodied-DPO | 99,8 % | 74,19 % | 88,45 % | 98,57 % | 38,90 % |

El autor reporta además 0 objetos alucinados, 0 ejecuciones inseguras en tareas infeasibles, una reducción del 62,5 % en errores de tipo closed_container (de 8 a 3) y del 29,1 % en errores de precondición o herramienta faltante (de 55 a 39) frente a la variante LoRA. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 1,2 GB para los pesos (594 M de parámetros), más el overhead de activaciones y caché KV para 2.048 tokens; en la práctica, entre 2 y 4 GB según el lote y la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor lo entrenó en una RTX 6000D, pero para inferencia basta una RTX 3060, RTX 4060 o superior.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna con 4 GB o más de VRAM.
- Opciones de despliegue: transformers con trust_remote_code=True (requerido por el código de modelado custom); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF limita el despliegue en llama.cpp sin conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---:|---:|---|---|---|
| Victoria-594M-Embodied-DPO | 594 M | 2.048 | en, zh | MIT | Planificación robótica encarnada |
| SmolLM2-360M-Instruct | 360 M | 8.192 | en (principalmente) | Apache 2.0 | Propósito general |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 | multilingüe | Apache 2.0 | Propósito general |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 | en | Apache 2.0 | Propósito general |

La comparación directa con estos modelos no está disponible en términos de benchmarks comunes; Victoria-594M se distingue por su especialización en planificación robótica con salida JSON y su pipeline de alineación DPO documentado, mientras que los modelos citados priorizan capacidades generales y contextos más largos.

## Limitaciones y advertencias

- Ventana de contexto limitada a 2.048 tokens, insuficiente para conversaciones o documentos largos.
- Solo soporta inglés y chino; no se documenta cobertura de otros idiomas.
- Los benchmarks publicados son del propio autor y se centran en un dominio específico (planificación robótica encarnada); no hay validación independiente.
- Riesgo de alucinación en dominios fuera de la planificación robótica: aunque el autor reporta 0 objetos alucinados en su benchmark, no hay datos sobre su comportamiento en tareas generales abiertas.
- La media general en 9 tareas (38,90 %) es baja en términos absolutos, lo que sugiere capacidades generales limitadas.
- Requiere trust_remote_code=True por el código de modelado custom, lo que implica revisar el código antes de ejecutarlo en producción.
- No se documentan sesgos conocidos ni evaluaciones de seguridad más allá del benchmark de refusal del autor.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ), lo que dificulta el despliegue en entornos de bajo consumo.

## Enlaces

- Hugging Face: https://huggingface.co/Leon-Zhao408/Victoria-594M-Embodied-DPO
- Checkpoint base preentrenado: https://huggingface.co/Leon-Zhao408/Victoria-594M-Base
- Repositorio de código: https://github.com/0C5A2Z8H/Victoria
