# mdh-1011/MDH-Humanizer-8B-GGUF

## Resumen

MDH-Humanizer-8B-GGUF es un modelo derivado de Qwen/Qwen3-8B, ajustado mediante un proceso que el autor denomina "reverse-distilled QLoRA SFT + DPO" y publicado en formato GGUF cuantizado en Q4_K_M (aproximadamente 4,9 GB). Lo desarrolla Mohamed Hashim (MDH) bajo el identificador mdh-1011 y está pensado específicamente como motor local del proyecto MDH Advanced Humanizer, integrable tanto vía MCP nativo en Claude Code como mediante un servidor `llama-server`.

El modelo hereda la arquitectura y el tamaño del Qwen3-8B original (8.190.735.360 parámetros según los metadatos del Hub) y se distribuye con licencia Apache 2.0. Su propósito declarado es la "humanización" de texto, es decir, reescribir contenido generado por máquina para que resulte más natural, aunque la model card no detalla el dataset ni los métodos exactos empleados.

La relevancia de esta ficha es limitada: el repositorio no presenta métricas de benchmarks, no especifica idiomas soportados ni documenta el proceso de entrenamiento más allá de una línea. Se trata de un modelo muy reciente (creado en diciembre de 2026) sin descargas ni likes registrados, por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-8B (familia Qwen3); detalles internos no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8B parámetros de la familia Qwen3. Sobre esa base, el autor aplica un ajuste que describe como "reverse-distilled QLoRA SFT + DPO": supervisión fina con QLoRA (adaptadores de bajo rango sobre el modelo cuantizado) y optimización directa de preferencias (DPO) posterior, presumiblemente para alinear el estilo de salida hacia texto más natural o humano.

La model card no aporta información sobre el número de tokens de entrenamiento, la composición del dataset, la naturaleza de los pares de preferencia usados en DPO ni el procedimiento concreto de "reverse distillation". Tampoco se documentan innovaciones técnicas adicionales más allá del propio objetivo de humanización estilística. Los pesos publicados son una conversión a GGUF en cuantización Q4_K_M, sin que se indique si el ajuste se realizó antes o después de la cuantización.

## Capacidades

- Generación de texto conversacional, heredada de Qwen3-8B (tag `conversational`).
- Reescritura y humanización de texto generado por máquina, objetivo declarado del ajuste.
- Integración como backend de herramientas: el autor lo diseña para su proyecto MDH Advanced Humanizer, con soporte de MCP en Claude Code y servidor local `llama-server`.
- Capacidades multilingües: no documentadas en la model card (no disponibles).
- Tool calling / function calling: no documentado explícitamente, aunque Qwen3-8B base lo soporta; el ajuste podría haberlo alterado.
- Modo razonamiento (etiquetas think): Qwen3-8B lo incorpora de base, pero la model card no confirma si se preserva tras el ajuste.
- Capacidades de agente o multi-step reasoning: no documentadas.

## Casos de uso

- Humanización de borradores generados por IA: el modelo reescribe textos producidos por otros LLM para reducir marcas estilísticas típicas de texto automático, que es exactamente el caso para el que fue ajustado.
- Integración en flujos de edición con Claude Code: mediante el servidor MCP nativo del proyecto MDH Advanced Humanizer, un desarrollador puede invocar el modelo local para reescribir documentación o mensajes de commit generados automáticamente.
- Despliegue local con `llama-server`: al ser un GGUF Q4_K_M de ~4,9 GB, puede servirse en una máquina de desarrollo sin GPU dedicada o con una GPU de consumo, exponiendo una API compatible con OpenAI.
- Reescritura de correos y comunicaciones internas: en un pipeline de automatización documental, el modelo puede reformular plantillas generadas por máquina antes de enviarlas a revisión humana.
- Post-procesado de contenido en CMS o blogs: un editor puede pasar los borradores por el modelo para suavizar el estilo antes de la publicación, manteniendo el contenido semántico.
- Prototipado de asistentes conversacionales con estética natural: al heredar la naturaleza conversacional de Qwen3-8B, sirve para experimentar con respuestas menos "robóticas" en demos locales.
- Evaluación comparativa de técnicas de humanización: investigadores pueden usar el modelo como referencia para estudiar el efecto de SFT + DPO sobre el estilo de salida respecto al Qwen3-8B base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantización Q4_K_M publicada (~4,9 GB de pesos más overhead de contexto).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A100, H100). En GPUs de gama alta el modelo quedará infrautilizado.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM. También puede ejecutarse en CPU con `llama.cpp`, aunque con mayor latencia.
- Opciones de despliegue: `llama.cpp` / `llama-server` (mencionado explícitamente por el autor), Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI requerirían convertir los pesos a safetensors, no incluidos en el repo.
- Latencia y throughput estimados: no disponibles. Con Q4_K_M en una RTX 4090 se esperaría un throughput alto para un 8B cuantizado, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MDH-Humanizer-8B-GGUF | 8,19B | No disponible | Apache 2.0 | GGUF Q4_K_M | Ajuste específico para humanización; sin benchmarks |
| Qwen/Qwen3-8B | 8,19B | No disponible en esta ficha | Apache 2.0 | Safetensors, GGUF (oficial) | Modelo base; benchmarks públicos disponibles en su model card |
| Otros humanizers GGUF (p. ej. adaptaciones de Qwen/Llama) | Variable | Variable | Variable | GGUF | No disponible información verificable en el contexto proporcionado |

La comparación más directa es con el propio Qwen3-8B: el MDH-Humanizer hereda su tamaño y licencia, pero no publica métricas que permitan cuantificar la mejora estilística ni comprobar si se han degradado capacidades como tool calling o razonamiento.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste mejore la humanización ni de que no degrade otras capacidades del modelo base.
- Proceso de entrenamiento opaco: "reverse-distilled QLoRA SFT + DPO" no se documenta con detalle (datasets, hiperparámetros, pares de preferencia), lo que dificulta reproducir o auditar el ajuste.
- Idiomas no especificados: no se indica si el ajuste se realizó en inglés, español o multilingüe; podría degradar el rendimiento en idiomas distintos del usado en el SFT.
- Riesgo de alucinación: heredado de Qwen3-8B y potencialmente incrementado por un ajuste de estilo que prioriza la naturalidad sobre la fidelidad factual.
- Sesgos: no documentados; al no publicarse la composición del dataset, no es posible evaluar sesgos introducidos por el ajuste.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base Qwen3-8B y los datos de ajuste sean compatibles con dicha licencia.
- Madurez: repositorio creado en diciembre de 2026 con 0 descargas y 0 likes; no hay evidencia de uso en producción ni de mantenimiento.
- Solo se publica Q4_K_M: no hay otras cuantizaciones (Q5, Q8, FP16) en el repo, lo que limita la evaluación de la pérdida de calidad por cuantización.
- Longitud de contexto no documentada: no se puede asumir la ventana nativa de Qwen3-8B sin verificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mdh-1011/MDH-Humanizer-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Perfil del autor: https://huggingface.co/mdh-1011
