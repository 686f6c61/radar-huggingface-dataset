# lugman/Qwen2.5-1.5B-KK-EGR-No-Anchor-GPT-OSS-120B-3K-SFT

## Resumen

El modelo `lugman/Qwen2.5-1.5B-KK-EGR-No-Anchor-GPT-OSS-120B-3K-SFT` es un ajuste fino (fine-tuning) del modelo base `unsloth/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario lugman y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones), construido sobre la arquitectura Qwen2 de Alibaba, y entrenado con la librería Unsloth y TRL de Hugging Face, lo que según el autor permitió un entrenamiento "2x más rápido".

El modelo se presenta como un derivado conversacional orientado a instrucciones, heredando las capacidades del Qwen2.5-1.5B-Instruct original. El nombre del repositorio sugiere un ajuste fino supervisado (SFT) sobre un conjunto de datos de aproximadamente 3.000 ejemplos ("3K"), posiblemente relacionado con la generación de datos sintéticos a partir de un modelo mayor ("GPT-OSS-120B"), aunque la model card no documenta el proceso de entrenamiento ni el dataset empleado.

La relevancia de este modelo es limitada: cuenta con cero descargas y cero "likes" en el momento de la consulta, y la documentación publicada es mínima (la model card estándar generada automáticamente por Unsloth). Se trata, por tanto, de un experimento de ajuste fino personal más que de un modelo con validación comunitaria o benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero no se confirma para este fine-tuning) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 9,3 GB, lo que sugiere posible presencia de multiples precisiones o checkpoints) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atención de múltiples cabezas, normalización RMSNorm y activación SwiGLU, tal como se implementa en la familia Qwen2.5. El modelo base `unsloth/Qwen2.5-1.5B-Instruct` es una versión optimizada por Unsloth del Qwen2.5-1.5B-Instruct de Alibaba, que ya incorpora ajuste por instrucciones y preferencias (RLHF/DPO) por parte del equipo original de Qwen.

El ajuste fino realizado por lugman se llevó a cabo con Unsloth y TRL, según indica la model card, pero no se especifican detalles sobre el dataset, el número de pasos, la tasa de aprendizaje, el uso de LoRA/QLoRA ni si se aplicó RLHF o DPO adicional. El nombre del repositorio ("KK-EGR-No-Anchor-GPT-OSS-120B-3K-SFT") sugiere un SFT sobre aproximadamente 3.000 ejemplos, posiblemente generados con un modelo mayor (GPT-OSS-120B), pero esta información no está confirmada en la documentación. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones, heredadas del Qwen2.5-1.5B-Instruct original.
- Razonamiento básico y resolución de problemas sencillos, limitado por el tamaño del modelo (1,5 B).
- Generación de código y matemáticas a nivel básico-intermedio, según las capacidades del modelo base.
- Soporte de tool calling / function calling: no confirmado explícitamente para este fine-tuning, aunque el modelo base Qwen2.5-Instruct lo soporta.
- Capacidades multilingües: la model card declara únicamente inglés; el modelo base Qwen2.5 soporta múltiples idiomas, pero no se garantiza su preservación tras el ajuste fino.
- Capacidad especial: no se documentan modos de razonamiento extendido, visión ni audio.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: el modelo puede desplegarse en entornos de desarrollo con recursos limitados (1,5 B de parámetros) para validar flujos de diálogo multi-turno antes de escalar a modelos mayores.
- Generación de texto en aplicaciones de bajo coste: adecuado para tareas de resumen, reescritura o clasificación simple donde la latencia y el coste computacional sean críticos.
- Experimentación académica con fine-tuning: sirve como ejemplo de pipeline Unsloth + TRL para investigadores que quieran reproducir ajustes finos sobre modelos pequeños.
- Generación de código en entornos educativos: puede asistir en tareas de programación básica, aunque con limitaciones frente a modelos mayores.
- Chatbots de dominio específico: si el ajuste fino se orientó a un dominio concreto (sugerido por el nombre del repo), podría emplearse en asistentes especializados, aunque no hay documentación que lo confirme.
- Despliegue en dispositivos con GPU de consumo: al ser un modelo de 1,5 B, cabe en GPUs consumer (por ejemplo, RTX 3060/4060) con cuantización, lo que permite inferencia local para prototipos.
- Evaluación comparativa de fine-tunings: útil como caso de estudio para medir el impacto de un SFT de 3K ejemplos sobre un modelo base pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en FP16 (1,5 B × 2 bytes + overhead); alrededor de 1-2 GB con cuantización de 4 bits (GGUF/AWQ/GPTQ).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (GTX 1650, RTX 3050, RTX 4060); para mayor throughput, A10G, L4 o A100.
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas de consumo (RTX 3060, 4060, 4070, etc.) incluso sin cuantización.
- Opciones de despliegue: transformers (nativo), text-generation-inference (TGI, etiqueta presente), vLLM, llama.cpp/Ollama (previa conversión a GGUF), Unsloth para inferencia optimizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en GPUs consumer se espera un throughput del orden de decenas a cientos de tokens por segundo, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-KK-EGR-No-Anchor-GPT-OSS-120B-3K-SFT | 1,5 B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tuning comunitario sin benchmarks |
| Qwen2.5-1.5B-Instruct (Alibaba) | 1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| SmolLM2-1.7B-Instruct (Hugging Face) | 1,7 B | 8.192 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa pequeña con documentación completa |
| Llama-3.2-1B-Instruct (Meta) | 1,2 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Requiere aceptación de licencia; contexto muy amplio |

## Limitaciones y advertencias

- Sesgos conocidos: heredados del modelo base Qwen2.5-1.5B-Instruct y del dataset de ajuste fino, no documentado; posible amplificación de sesgos presentes en los datos de entrenamiento.
- Riesgo de alucinación: elevado en un modelo de 1,5 B, especialmente en tareas de razonamiento complejo, matemáticas avanzadas o generación de código en producción.
- Limitaciones de contexto o idioma: la model card declara únicamente inglés; el contexto máximo no está confirmado para este fine-tuning (el modelo base soporta 32K, pero el ajuste podría haberlo reducido).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar que el modelo base y los datos de ajuste fino cumplan con dicha licencia.
- Caveats para producción: el modelo no tiene benchmarks publicados, cero descargas y documentación mínima; no se recomienda para producción sin una evaluación exhaustiva previa. El tamaño del repositorio (9,3 GB) es inusualmente grande para 1,5 B parámetros, lo que podría indicar la presencia de múltiples checkpoints o pesos en varias precisiones.
- Falta de trazabilidad: no se documenta el dataset, la metodología de entrenamiento ni las métricas de evaluación, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-EGR-No-Anchor-GPT-OSS-120B-3K-SFT
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
- Qwen2.5 (familia de modelos): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
