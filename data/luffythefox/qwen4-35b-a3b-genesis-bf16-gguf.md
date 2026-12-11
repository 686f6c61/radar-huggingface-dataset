# LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF

## Resumen

Qwen4-35B-A3B-Genesis-BF16-GGUF es una reconstrucción numérica del modelo Qwen4-35B-A3B, un transformer multimodal de tipo mixture-of-experts (MoE) desarrollado originalmente por el equipo Qwen (Alibaba). Esta versión concreta la publica el usuario independiente LuffyTheFox bajo el nombre de "Genesis", un procedimiento de "cirugía numérica" sobre los pesos que, según el autor, corrige desajustes de escala, bloques de ceros no dispersos y derivas de la distribución de pesos sin reentrenar el modelo. El resultado se distribuye en formato GGUF a partir del modelo base cuantizado de Unsloth.

El modelo resuelve tareas de generación de texto, razonamiento, código y comprensión de imágenes (pipeline image-text-to-text), con soporte declarado de inglés, chino y otros idiomas multilingües. Su relevancia actual radica en que combina una arquitectura MoE eficiente (35B parámetros nominales con aproximadamente 3B activos por token) con un contexto amplio y capacidades multimodales, y en que el autor afirma que la reconstrucción Genesis mejora la fidelidad al system prompt sin sacrificar conocimiento aprendido (presupuesto declarado de 1 % de norma de Frobenius).

Conviene subrayar que "Genesis" no es un modelo nuevo ni un fine-tuning: es una modificación de pesos sobre el checkpoint de Unsloth, distribuida con licencia Apache 2.0. El repositorio ocupa 118,4 GB y acumula 5.482 descargas y 11 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tags: qwen4_moe, moe, vision, multimodal); incluye capas con tensores `hc_attn_up`, `hc_ffn_up` y `ssm_conv1d` según el registro de reparación |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el nombre comercial indica "35B-A3B" |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B); no confirmado en la información disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (esta release); el autor recomienda además una variante NVFP4 publicada por terceros; no se ofrecen otros quants GGUF en este repo |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe; la model card no detalla la lista completa |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo BF16-GGUF); el modelo base de Unsloth también en GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE multimodal de Qwen4 con capacidades de visión, según los tags del repositorio (`qwen4_moe`, `vision`, `multimodal`, `image-text-to-text`). El registro de reparación del autor menciona tensores propios de atención (`hc_attn_up`), de la red feed-forward (`hc_ffn_up`) y convoluciones de tipo state-space (`ssm_conv1d`), lo que sugiere una arquitectura híbrida con componentes de atención y posibles módulos SSM, aunque la model card no detalla el diseño completo. El modelo base procede de `unsloth/Qwen4-35B-A3B-GGUF`.

El entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO) no se documenta en la información disponible. La contribución específica de esta release, "Genesis", es un algoritmo de reconstrucción de datos descrito por el autor como basado en estadística matemática: restaura bloques corruptos, reajusta escalas y estabiliza el espectro de pesos tensoriales en una base `normalized-sylvester-walsh-hadamard`, preservando el conocimiento aprendido dentro de un presupuesto del 1 % de la norma de Frobenius. El registro de reparación documenta 10 tensores intervenidos con factores de escala α entre 0,5127 y 1,3482, y mejoras declaradas en saturación sigmoide y deriva de Wasserstein. No se aportan métricas de validación independientes de este procedimiento.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de system prompt y plantillas específicas incluidas en el repo.
- Razonamiento con modo "thinking" controlable mediante `reasoning_effort` (niveles que incluyen `xhigh` y `high`) y `preserve_thinking`; por defecto opera en `reasoning_effort=high`.
- Comprensión de imágenes y texto (pipeline image-text-to-text), según los tags del modelo.
- Generación de código y tareas de matemáticas: no se documentan benchmarks, pero la familia Qwen4 los cubre por diseño.
- Capacidades multilingües declaradas para inglés, chino y otros idiomas.
- Uso en roleplay e instrucciones en lenguaje natural, según indica el autor.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional con instrucciones de sistema estrictas: el autor afirma que la reconstrucción Genesis mejora la adherencia al system prompt, lo que resulta útil en despliegues donde el control del comportamiento del modelo es crítico.
- Análisis de documentos con imágenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con preguntas en texto para extracción de información.
- Generación de código asistida: la familia Qwen4 está orientada a tareas de programación; este checkpoint puede integrarse en editores o pipelines de revisión, aunque sin benchmarks publicados que lo confirmen.
- Razonamiento con esfuerzo configurable: para tareas complejas se puede activar `reasoning_effort=xhigh`, y para respuestas rápidas usar el modo no-thinking con los parámetros de muestreo recomendados (temperature 0,7; top_p 0,80; presence_penalty 1,5).
- Roleplay y agentes conversacionales: el autor indica que las instrucciones naturales funcionan bien y proporciona plantillas de system prompt (`System_Prompt_Base.txt`, `System_Prompt_Deep.txt`).
- Despliegue en hardware de consumo: con la configuración recomendada para RTX 3060 de 12 GB (capas MoE en CPU, offload máximo de GPU, semilla 42, caché de expertos MoE de 4096), el modelo puede ejecutarse en equipos modestos.
- Experimentación e investigación sobre reconstrucción de pesos: el registro de reparación y el procedimiento Genesis permiten estudiar el efecto de la estabilización espectral en la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos; solo se documentan métricas internas del procedimiento Genesis (saturación sigmoide y deriva de Wasserstein por tensor), que no son comparables con benchmarks estándar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo pesa 118,4 GB en BF16, por lo que la inferencia en BF16 requiere al menos ~120 GB de memoria total (GPU o GPU+CPU).
- El autor documenta una configuración funcional en RTX 3060 de 12 GB: capas MoE forzadas a CPU al máximo, offload máximo a GPU, semilla 42 y caché de expertos MoE de 4096.
- GPU recomendadas: no especificadas; por tamaño, cabría esperar A100/H100 de 80 GB para inferencia completa en GPU, o configuraciones híbridas GPU+CPU en consumer.
- Cabe en GPU de consumo solo con esquemas de offload parcial y cuantización (el autor recomienda una variante NVFP4 de terceros).
- Opciones de despliegue: formato GGUF, compatible con llama.cpp y derivados (Ollama, LM Studio); el tag `endpoints_compatible` sugiere compatibilidad con endpoints estándar. No se menciona vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Genesis (este) | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | GGUF BF16 | Reconstrucción numérica sobre base Unsloth |
| unsloth/Qwen4-35B-A3B-GGUF (base) | ~35B nominales / ~3B activos | No disponible | Apache 2.0 | GGUF | Modelo base sin la intervención Genesis |
| Variante NVFP4 de jan1k | Misma familia | No disponible | Apache 2.0 (presumible) | GGUF NVFP4 | Cuantización recomendada por el autor para hardware limitado |

No se dispone de datos de rendimiento comparativo entre estas variantes, por lo que la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- El procedimiento Genesis no ha sido validado de forma independiente; las mejoras declaradas (adherencia al system prompt, estabilidad espectral) proceden únicamente del autor.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad factual.
- La modificación de pesos sin reentrenamiento puede degradar conocimiento en áreas no cubiertas por el presupuesto del 1 % de norma de Frobenius; no hay evaluación de regresión publicada.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas.
- Idiomas: solo se declaran inglés, chino y multilingüe genérico; el soporte de castellano no está confirmado explícitamente.
- El autor no ofrece quants adicionales por limitaciones de espacio en Google Colab; la disponibilidad de cuantizaciones depende de terceros.
- El contacto del autor es un correo personal y un canal de Telegram; no hay gobernanza corporativa detrás de esta release.
- Licencia Apache 2.0 permite uso comercial, pero al ser una modificación de pesos conviene verificar la licencia del modelo base de Qwen4.
- Los parámetros de muestreo recomendados difieren entre modo thinking y no-thinking; usarlos incorrectamente puede degradar la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- Discusión importante antes de descargar: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/discussions/3
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantización NVFP4 recomendada: https://huggingface.co/jan1k/Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF
- Paper de referencia: https://arxiv.org/pdf/2605.29843
- Plantilla de system prompt base: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Base.txt
- Plantilla de system prompt profunda: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Deep.txt
- Discord del autor: https://discord.gg/SZ5vacTXYf
