# junafinity/Ornith-1.5-35B-A3B-uncensored

## Resumen

Ornith-1.5-35B-A3B-uncensored es un ajuste fino (finetune) del modelo multimodal Ornith-1.5-35B-A3B, desarrollado por el usuario junafinity y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de una variante "abliterated" y "uncensored", es decir, con las capas de rechazo y alineación de seguridad atenuadas o eliminadas mediante técnicas de abliteration, orientada a usos donde el modelo base aplicaría filtros de contenido. El modelo conserva la arquitectura del original, identificada en los metadatos como `qwen3_5_moe`, lo que sugiere una arquitectura Mixture of Experts derivada de la familia Qwen 3.5.

El modelo cuenta con 35.951.822.704 parámetros totales según los pesos en safetensors, y el sufijo A3B indica aproximadamente 3.000 millones de parámetros activos por token, coherente con un diseño MoE disperso. El repositorio ocupa 71,9 GB, lo que corresponde a pesos en precisión de 16 bits. La pipeline declarada es `image-text-to-text`, por lo que mantiene capacidad de entrada de imágenes junto con texto.

Su relevancia es acotada: se publicó el 24 de agosto de 2026 y se actualizó el 1 de noviembre de 2026, con solo 11 descargas y 3 likes en el momento de la consulta. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. Es un modelo de nicho, sin documentación pública de benchmarks ni model card detallada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (tag `qwen3_5_moe`, derivada de Qwen 3.5) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | aproximadamente 3B (por el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), según el tag `qwen3_5_moe`, heredada del modelo base ornith-ai/Ornith-1.5-35B-A3B. Con 35.951 millones de parámetros totales y aproximadamente 3.000 millones activos por token, el modelo sigue el patrón de dispersión típico de la familia Qwen 3.5 MoE: un router selecciona un subconjunto de expertos por token, lo que reduce el coste de cómputo en inferencia frente a un modelo denso del mismo tamaño. Incorpora codificador visual, dado que la pipeline es `image-text-to-text`.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. El ajuste de junafinity se describe como "abliterated" y "uncensored", lo que implica una modificación de los pesos orientada a suprimir la dirección de rechazo aprendida durante el alineamiento; no se detalla la metodología concreta (por ejemplo, si se aplicó abliteration por proyección ortogonal sobre las direcciones de rechazo, LoRA de desalineación u otro procedimiento). Tampoco se documenta el dataset de ajuste ni el número de pasos.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarada `conversational`.
- Comprensión de imágenes combinada con texto (image-text-to-text), incluyendo descripción, respuesta a preguntas visuales y razonamiento sobre contenido gráfico.
- Razonamiento y matemáticas heredados del modelo base Qwen 3.5, aunque sin métricas publicadas para esta variante.
- Generación de código, presumiblemente con las mismas capacidades que el modelo base.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; el tag `endpoints_compatible` sugiere compatibilidad con la infraestructura de Inference Endpoints de Hugging Face.
- Capacidades de agente y razonamiento multi-paso: no documentadas para esta variante.
- Multilingüismo: no disponible; los idiomas no están declarados en los metadatos.
- Modo "uncensored": ausencia o atenuación de rechazos ante peticiones que el modelo base declinaría.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como objeto de estudio para analizar cómo la abliteration afecta a la distribución de respuestas, la calibración y la tasa de rechazos en comparación con el modelo base. Es adecuado porque permite medir el delta entre un modelo alineado y su variante abliterated con la misma arquitectura y pesos de partida.
- Generación de contenido creativo sin filtros editoriales: escritura de ficción, guiones o narrativa con temáticas adultas o violentas que el modelo base rechazaría. El contexto MoE con 3B activos permite iterar con latencia moderada.
- Análisis de imágenes en flujos de trabajo de investigación: descripción y extracción de información de capturas, diagramas o fotografías dentro de pipelines de anotación, aprovechando la entrada multimodal.
- Red teaming y pruebas de robustez: generación de prompts adversarios y evaluación de la resistencia de sistemas de moderación, usando el modelo como generador de contenido límite en entornos controlados.
- Experimentación con arquitecturas MoE multimodales: al tener 35B totales y 3B activos, es un banco de pruebas asequible para estudiar routing de expertos, cuantización de modelos dispersos y despliegue con vLLM.
- Prototipado de asistentes conversacionales especializados: en dominios donde los filtros genéricos resultan contraproducentes (por ejemplo, asistencia en ciberseguridad ofensiva autorizada o análisis de malware), el modelo puede mantener conversaciones multi-turno sin bloqueos.
- Evaluación comparativa de finetunes comunitarios: útil para medir la degradación de capacidades (benchmarks estándar) tras un proceso de abliteration respecto al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 72 GB solo para pesos, más overhead de KV cache y activaciones; requiere al menos 80 GB y, en la práctica, 2× A100 80 GB o 1× H100 80 GB con margen ajustado.
- Cuantización a 8 bits (INT8/FP8): alrededor de 36 GB de pesos, viable en una A100 40 GB o H100 80 GB con holgura.
- Cuantización a 4 bits (GPTQ/AWQ/GGUF Q4): alrededor de 18-20 GB, lo que permite ejecución en una RTX 4090 (24 GB) o RTX 3090, siempre que existan pesos cuantizados publicados; no se confirma su disponibilidad en el repositorio.
- GPU recomendadas: H100 80 GB, A100 80 GB, A100 40 GB (con cuantización), L40S 48 GB (con cuantización), RTX 4090 24 GB (solo con cuantización agresiva y contexto reducido).
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización a 4 bits y ventana de contexto limitada; no en bf16.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servir en producción con soporte MoE, llama.cpp/Ollama solo si se generan GGUF (no confirmado). El tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles. Con 3B parámetros activos, el throughput esperado es comparable al de un modelo denso de 3-4B en cómputo, pero condicionado por el ancho de banda de memoria al cargar los 35B totales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-uncensored (este) | 35,9B totales / ~3B activos | no disponible | Apache 2.0 | Gated | Finetune abliterated multimodal |
| ornith-ai/Ornith-1.5-35B-A3B | 35,9B totales / ~3B activos | no disponible | no disponible | no disponible | Modelo base alineado, con filtros de seguridad |
| Qwen 3.5 MoE de referencia (familia) | variable | no disponible | Apache 2.0 (habitual en la familia) | Abierto | Arquitectura de origen; sin datos de esta variante |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration degrada la alineación de seguridad: el modelo puede producir contenido dañino, ilegal o sexualmente explícito sin rechazo. No es apto para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación: no hay benchmarks publicados que verifiquen la fidelidad factual tras el finetune; el proceso de abliteration puede afectar a la coherencia en tareas de razonamiento.
- Idiomas no declarados: no se puede asumir un rendimiento multilingüe equivalente al del modelo base.
- Longitud de contexto no documentada: no se debe asumir la ventana del modelo base sin verificar la configuración de `config.json`.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de contenido generado sin filtros puede contravenir normativas locales (por ejemplo, la Ley de Servicios Digitales de la UE o la regulación sobre contenido generado).
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la distribución automatizada.
- Comunidad mínima (11 descargas, 3 likes): no hay validación externa, informes de errores ni garantías de mantenimiento.
- Tamaño del repositorio de 71,9 GB: descarga costosa y almacenamiento significativo; no se confirma la disponibilidad de cuantizaciones oficiales.
- Sin model card detallada: se desconoce el dataset de ajuste, los hiperparámetros y la metodología exacta de abliteration, lo que dificulta la auditoría.

## Enlaces

- [Hugging Face: junafinity/Ornith-1.5-35B-A3B-uncensored](https://huggingface.co/junafinity/Ornith-1.5-35B-A3B-uncensored)
- [Modelo base: ornith-ai/Ornith-1.5-35B-A3B](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B)
