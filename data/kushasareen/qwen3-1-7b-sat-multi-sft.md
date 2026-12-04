# kushasareen/qwen3-1.7b-sat-multi-sft

## Resumen

qwen3-1.7b-sat-multi-sft es un ajuste fino completo (full fine-tune) del modelo base Qwen3-1.7B, publicado por el usuario kushasareen en Hugging Face. El modelo está especializado en una tarea muy concreta: la resolución del problema 3-SAT en el contexto del benchmark MPLM (label task), entrenado sobre trazas compactas de un solucionador DPLL. Se trata, por tanto, de un modelo de investigación orientado a evaluar capacidades de razonamiento algorítmico y extrapolación, no de un modelo de propósito general.

El entrenamiento se realizó mediante SFT multiagente a lo largo de 1.405 pasos, combinando dos ejecuciones identificadas en la model card como sft_sat_multi_q317b y _v2, con seguimiento en wandb. El modelo deriva de la rama sat-team-sft del proyecto teacher_extrap_upstream, lo que lo sitúa dentro de una línea de trabajo sobre destilación de trazas de razonamiento y extrapolación recursiva.

Por su tamaño (1.720.574.976 parámetros, aproximadamente 1,7 mil millones) y su naturaleza experimental, resulta relevante para investigadores que estudian cómo modelos pequeños se comportan en tareas de satisfacibilidad booleana y razonamiento paso a paso, más que para aplicaciones de producción generales. El repositorio ocupa 6,9 GB y contiene pesos en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen3-1.7B, un transformer decoder-only con atención por causalidad estándar. El ajuste es un full fine-tune, es decir, se actualizan todos los parámetros del modelo base, no solo adaptadores. El entrenamiento se realizó mediante SFT multiagente sobre trazas compactas de un solucionador DPLL para la tarea de etiquetado 3-SAT del benchmark MPLM, a lo largo de 1.405 pasos. La model card menciona dos configuraciones de entrenamiento (sft_sat_multi_q317b y su variante _v2) con seguimiento en wandb, así como la pertenencia a la rama sat-team-sft del proyecto teacher_extrap_upstream.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO posteriores al SFT. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o variantes de atención. La documentación remite a un fichero interno del proyecto (docs/recursive_rl/toy_mplm_2026-11-21_sft_sweep.md) que no está accesible en el repositorio público.

## Capacidades

- Razonamiento algorítmico sobre instancias de 3-SAT en el marco de la tarea de etiquetado MPLM.
- Generación de trazas de resolución paso a paso inspiradas en el algoritmo DPLL.
- Ajuste específico para evaluar extrapolación en problemas de satisfacibilidad booleana.
- Capacidades generales de generación de texto heredadas del modelo base Qwen3-1.7B (no verificadas tras el ajuste).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en razonamiento algorítmico: el modelo permite estudiar cómo un transformer pequeño internaliza procedimientos de búsqueda tipo DPLL sobre instancias 3-SAT, comparando su comportamiento con el del solucionador de referencia.
- Evaluación de extrapolación: sirve para medir si el ajuste sobre trazas compactas generaliza a instancias de mayor tamaño o dificultad dentro del benchmark MPLM.
- Reproducción de experimentos de SFT multiagente: los investigadores pueden replicar el pipeline descrito (1.405 pasos, dos configuraciones) y contrastar resultados con las ejecuciones de wandb citadas.
- Análisis de destilación de trazas: útil para estudiar cómo se transfieren trazas de un profesor (solucionador DPLL) a un alumno neuronal y qué fidelidad se conserva.
- Baseline en estudios de razonamiento: puede emplearse como punto de comparación frente a modelos base sin ajustar o ajustados con otras estrategias en tareas de satisfacibilidad.
- Docencia y experimentación académica: su tamaño reducido permite ejecutarlo en hardware modesto para demostraciones de razonamiento paso a paso en problemas combinatorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 6,9 GB solo para pesos, más overhead de activaciones y caché KV.
- VRAM estimada en bf16/fp16: en torno a 3,5 GB para pesos, más overhead.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,8 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 1 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070) para bf16; A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más en bf16, y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: transformers con safetensors; conversión a GGUF para llama.cpp u Ollama; vLLM y TGI son compatibles con la arquitectura Qwen3, aunque no se han verificado para estos pesos concretos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-sat-multi-sft | 1,72 B | no disponible | 3-SAT / MPLM (SFT) | no disponible | Hugging Face |
| Qwen3-1.7B (base) | 1,72 B | no disponible en esta ficha | Propósito general | Apache 2.0 (según modelo base) | Hugging Face |
| Modelos Qwen2.5-Math pequeños | ~1,5 B | 32 K (referencia) | Matemáticas | Apache 2.0 (referencia) | Hugging Face |

La comparación con alternativas especializadas en razonamiento combinatorio es limitada porque no existen muchos modelos públicos ajustados específicamente para 3-SAT. El modelo base Qwen3-1.7B es la referencia natural para medir el efecto del ajuste, mientras que modelos matemáticos pequeños sirven como contraste en tareas de razonamiento estructurado.

## Limitaciones y advertencias

- Modelo de investigación con muy baja adopción (0 descargas, 0 likes en el momento de la ficha); no hay validación comunitaria de su calidad.
- Especialización estrecha: su rendimiento fuera de la tarea 3-SAT/MPLM no está documentado y probablemente sea inferior al del modelo base.
- Licencia no especificada en el repositorio; no se puede garantizar el uso comercial sin consultar al autor y la licencia del modelo base Qwen3-1.7B.
- Idiomas soportados no documentados; no se recomienda su uso en aplicaciones multilingües sin evaluación previa.
- Longitud de contexto no documentada; asumir la del modelo base sin verificación puede provocar errores en prompts largos.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por el ajuste sobre trazas sintéticas de un solucionador.
- Sesgos conocidos: no documentados; al derivar del modelo base, puede heredar sesgos de sus datos de preentrenamiento.
- Sin datos de benchmarks públicos que permitan verificar la mejora frente al modelo base en la tarea objetivo.
- La documentación remite a ficheros internos del proyecto no accesibles, lo que dificulta la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kushasareen/qwen3-1.7b-sat-multi-sft
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de Qwen3 en GitHub: https://github.com/QwenLM/Qwen3
