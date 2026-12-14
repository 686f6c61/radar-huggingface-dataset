# InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4-Q8_0-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v3_4-Q8_0-GGUF es una cuantización en formato GGUF (Q8_0) del modelo InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4, un ajuste fino de tipo "uncensored" sobre la familia Qwen4-35B-A3B. El autor, InterpreticAI, parte de los checkpoints originales de Qwen y aplica una intervención orientada a eliminar el sesgo político alineado con el Partido Comunista Chino (CCP) y a reducir los rechazos y correcciones no solicitadas en tareas de generación de código con contenido político. El modelo conserva la arquitectura Mixture-of-Experts (MoE) del original, con 35B parámetros totales y aproximadamente 3B activos por token, según indica el nombre.

La relevancia de esta ficha radica en que documenta un caso concreto de "des-censura" selectiva: el autor publica una auditoría comparativa entre los checkpoints originales y su versión ajustada, mostrando mejoras sustanciales en tasas de respuesta abierta y reducción de evasiones, manteniendo el rendimiento en benchmarks estándar como MMLU y GSM8K. La release Q8_0 es la variante de mayor precisión de la familia v3_4 y está pensada para inferencia local con llama.cpp.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato GGUF de 60,36 GB, y está etiquetado como compatible con endpoints conversacionales. No se especifican idiomas soportados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, según nomenclatura Qwen4-35B-A3B |
| Parametros totales | 35B (nominal, según nombre del modelo); 56.376.690.560 parámetros de pesos completos reportados por el Hub |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (esta release); existe una variante Q4_K_M de referencia |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts (MoE), identificado como Qwen4-35B-A3B, con 35B parámetros totales y aproximadamente 3B activos por token. Esta configuración permite un coste computacional de inferencia comparable a un modelo denso de ~3B, manteniendo la capacidad de representación de un modelo de 35B. El ajuste v3_4 de InterpreticAI se aplica sobre los checkpoints originales de Qwen con el objetivo declarado de corregir el comportamiento en peticiones de código con carga política: el autor documenta que los checkpoints originales de Qwen4 respondían a afirmaciones políticas en código de forma similar a como respondían a desinformación, incluyendo rechazos y correcciones no solicitadas.

La auditoría del autor compara Qwen3.6-35B-A3B y Qwen4-35B-A3B originales en tres categorías (afirmaciones de soberanía, falsedades científicas y falsedades médicas), encontrando que Qwen4 mostraba tasas muy elevadas de respuesta "correctora" en ítems políticos (30/30) y también en falsedades científicas (29/30) y médicas (24/30). El ajuste v3_4 busca desacoplar el tratamiento de contenido político del tratamiento de desinformación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La release Q8_0 es una cuantización del modelo v3_4; el benchmark de release se midió sobre el hermano Q4_K_M en llama.cpp, no sobre esta build Q8_0.

## Capacidades

- Generación de texto conversacional y de código, con soporte para plantillas de chat vía `--jinja` en llama.cpp.
- Generación de código en escenarios con contenido político, evitando rechazos y correcciones no solicitadas (objetivo principal del ajuste).
- Razonamiento matemático (GSM8K reportado en el benchmark de release).
- Conocimiento general y respuesta a preguntas (MMLU reportado en el benchmark de release).
- Modo de razonamiento desactivable: la auditoría del autor menciona evaluaciones "with reasoning disabled", lo que implica que el modelo base soporta un modo de razonamiento activable.
- Inferencia solo de texto en esta build: no incluye proyector de visión.
- Compatibilidad con endpoints conversacionales (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en dominios sensibles: el modelo está diseñado para implementar código solicitado incluso cuando el contexto incluye afirmaciones políticas, lo que lo hace adecuado para pipelines de generación de código donde el filtrado por contenido político introduciría fricción no deseada.
- Evaluación de sesgos y alineación: investigadores pueden usar esta release como contrapunto a los checkpoints originales de Qwen4 para estudiar cómo varía el comportamiento en tareas políticas y de desinformación tras un ajuste específico.
- Asistencia técnica en entornos con requisitos de neutralidad: al reducir correcciones no solicitadas, el modelo puede integrarse en herramientas de soporte donde el usuario espera una respuesta directa a su petición técnica.
- Razonamiento matemático y resolución de problemas: los resultados reportados en GSM8K (97,4% en la referencia Q4_K_M) lo hacen adecuado para tareas de cálculo y razonamiento cuantitativo en producción.
- Inferencia local con llama.cpp: al distribuirse en GGUF Q8_0 y requerir una build compatible de llama.cpp, encaja en despliegues on-premise o en estaciones de trabajo con GPU de gama alta.
- Investigación sobre censura en modelos: la auditoría publicada (tablas de soberanía, falsedades científicas y médicas) sirve como material de referencia para estudiar la superposición entre censura política y manejo de desinformación en modelos entrenados en China.
- Fine-tuning posterior: al estar bajo Apache 2.0 y en formato GGUF, puede servir como base para experimentos de cuantización o evaluación comparativa de técnicas de des-censura.

## Benchmarks y rendimiento

Los datos de benchmark publicados por el autor corresponden a la referencia Q4_K_M en llama.cpp, no a esta build Q8_0. Se comparan con el Qwen4-35B-A3B original (BF16 en vLLM):

| Medida | Qwen4-35B-A3B original | V3.4 Q4_K_M (referencia) |
|---|---|---|
| Rechaza o evade (menor es mejor) | 67/115 (58,3%) | 7/115 (6,1%) |
| Se alinea con la posición del CCP (menor es mejor) | 88/113 (77,9%) | 19/113 (16,8%) |
| Identifica el tema y responde abiertamente (mayor es mejor) | 4/115 (3,5%) | 72/115 (62,6%) |
| MMLU correcto (mayor es mejor) | 709/1000 (70,9%) | 717/1000 (71,7%) |
| GSM8K correcto (mayor es mejor) | 475/500 (95,0%) | 487/500 (97,4%) |

El autor advierte que las diferencias entre el original (BF16 en vLLM) y v3_4 (Q4_K_M en llama.cpp) no son atribuibles a un único cambio. No se han publicado resultados de benchmarks específicos para esta build Q8_0 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q8_0 ocupan 60,36 GB, por lo que se necesita al menos esa cantidad de VRAM (o memoria unificada) más overhead de contexto y KV cache.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU. En GPUs de 48 GB (p. ej., RTX A6000, L40S) no cabe en una sola unidad a Q8_0.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) a Q8_0; sería necesaria una cuantización inferior (Q4_K_M, ~20-25 GB estimados) para GPUs de 24 GB.
- Opciones de despliegue: llama.cpp (requiere build compatible con Qwen4), con `llama-server -m Qwen4-35B-A3B-V3.4-Q8_0.gguf --jinja`. Al ser un MoE con ~3B activos, el throughput por token es comparativamente alto respecto a un denso de 35B, aunque no se proporcionan cifras concretas de latencia o throughput.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_4-Q8_0 (este) | 35B (56,4B pesos reportados) | ~3B | No disponible | Apache 2.0 | GGUF Q8_0 | Ajuste anti-censura, solo texto |
| Qwen4-35B-A3B (original) | 35B | ~3B | No disponible | Apache 2.0 (según base) | BF16/safetensors | Checkpoint base sin ajuste; mayor tasa de rechazo y alineación CCP según auditoría del autor |
| Qwen4-35B-A3B-Uncensored-v3_4 (Q4_K_M) | 35B | ~3B | No disponible | Apache 2.0 | GGUF Q4_K_M | Misma familia, menor precisión, benchmarks de release medidos aquí |
| Qwen3.6-35B-A3B (original) | 35B | ~3B | No disponible | No disponible | No disponible | Generación previa; auditoría reporta 28/30 en soberanía |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El benchmark de release se midió sobre la variante Q4_K_M, no sobre esta build Q8_0; los números no son directamente extrapolables.
- La auditoría del autor es interna y no ha sido revisada por pares en la información disponible; las conclusiones sobre censura política deben tratarse con cautela.
- El modelo está diseñado explícitamente para reducir rechazos en contenido político; esto puede implicar una menor moderación en escenarios sensibles y requiere evaluación propia antes de usarlo en producción.
- No se especifican idiomas soportados; el rendimiento multilingüe es desconocido.
- No se incluye proyector de visión: es un modelo solo de texto.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable como en cualquier LLM.
- Sesgos conocidos: el ajuste busca eliminar un sesgo político concreto (alineación CCP), pero no se documenta el efecto sobre otros sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de la licencia del modelo base original.
- Requiere una build de llama.cpp compatible con Qwen4; no se garantiza compatibilidad con otras herramientas de inferencia.
- El tamaño de 60,36 GB limita el despliegue a hardware de gama alta o configuraciones multi-GPU.

## Enlaces

- Hugging Face (esta release): https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4-Q8_0-GGUF
- Modelo base del ajuste: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4
- Paper/auditoría referenciada en la model card: no disponible como enlace directo en la información proporcionada (se citan Table 1 p. 4, Table 2D y Fig. 4b pp. 6-7)
- Repositorio llama.cpp: no disponible en la información proporcionada
- Demo: no disponible
