# hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit

## Resumen

GLM-4.7-Flash-Uncensored-MLX-8bit es una versión cuantizada a 8 bits en formato MLX del modelo zai-org/GLM-4.7-Flash, publicada por el usuario hletrd. Se trata de un ajuste derivado que aplica técnicas de "abliteration" (eliminación de direcciones de rechazo en los pesos) para reducir las negativas del modelo base ante peticiones sensibles, comercializado bajo la etiqueta "uncensored". El objetivo es ofrecer un modelo de conversación y generación de texto con menos restricciones de alineación, listo para ejecutarse en hardware Apple Silicon mediante el framework MLX.

El modelo base pertenece a la familia GLM-4.7 de zai-org y utiliza la arquitectura glm4_moe_lite, una variante de mezcla de expertos (MoE) ligera. La cuantización a 8 bits reduce el peso del repositorio a 31,8 GB, lo que facilita su despliegue en equipos con memoria unificada de Apple (Mac Studio, MacBook Pro con chip M-series de gama alta). Su relevancia actual radica en la combinación de un MoE eficiente con cuantización de baja precisión y una licencia MIT permisiva, aunque el acceso al repositorio está restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | glm4_moe_lite (mezcla de expertos, familia GLM-4) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es glm4_moe_lite, una variante de mezcla de expertos de la familia GLM-4 desarrollada por zai-org. Este tipo de arquitectura activa solo un subconjunto de expertos por token, lo que reduce el coste computacional en inferencia frente a un modelo denso de tamaño equivalente. El repositorio referencia el paper con identificador arXiv:2508.06471, asociado al modelo base.

La versión publicada por hletrd no es un entrenamiento desde cero, sino una transformación del modelo base zai-org/GLM-4.7-Flash: se ha aplicado abliteration para suprimir comportamientos de rechazo y posteriormente se ha cuantizado a 8 bits en formato MLX. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de la propia cuantización MLX y el proceso de abliteration.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta a instrucciones heredadas del modelo base GLM-4.7-Flash.
- Comportamiento "uncensored": menor probabilidad de rechazo ante peticiones que el modelo base declinaría, gracias a la abliteration.
- Ejecución nativa en Apple Silicon mediante MLX, con soporte de cuantización 8-bit.
- Capacidades multilingües: no disponibles en los metadatos (el campo de idiomas no está informado).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Generación de texto creativo sin filtros restrictivos: el ajuste abliterated reduce las negativas del modelo base, lo que resulta útil en escritura de ficción, guiones o narrativa con temáticas adultas o controvertidas, siempre que el usuario asuma la responsabilidad del contenido generado.
- Asistente conversacional local en Mac: al estar en formato MLX y cuantizado a 8 bits, puede desplegarse en un Mac con memoria unificada para conversaciones privadas sin salida a la nube, aprovechando la aceleración de Apple Silicon.
- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo abliterated frente al base GLM-4.7-Flash permite estudiar el efecto de la eliminación de direcciones de rechazo en las respuestas.
- Prototipado de chatbots con licencia permisiva: la licencia MIT facilita integrar el modelo en productos o pruebas internas sin las restricciones de licencias más estrictas de otros modelos.
- Evaluación de cuantización 8-bit en MLX: sirve como referencia para medir la pérdida de calidad frente al modelo base en tareas de generación y razonamiento en hardware Apple.
- Procesamiento de texto por lotes en local: para tareas de resumen, reescritura o clasificación donde se prioriza la privacidad y la ejecución en el propio equipo con MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 31,8 GB en cuantización 8-bit; se recomienda al menos 32 GB de memoria unificada para cargar los pesos, y 48-64 GB para margen de contexto y KV cache.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (Mac Studio M2 Ultra/M3 Ultra, MacBook Pro M3 Max de 64 GB o superior). No está pensado para GPUs NVIDIA por el formato MLX.
- ¿Cabe en GPU de consumo? En GPUs de consumo NVIDIA no es directamente compatible al estar en formato MLX; en Apple Silicon de gama alta con 32 GB o más sí es viable.
- Opciones de despliegue: MLX (framework nativo), mlx-lm para inferencia local en macOS. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored-MLX-8bit (este) | no disponible | no disponible | MLX safetensors 8-bit | MIT | Gated (requiere aceptar condiciones) |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre modelos comparables del mismo tamaño o tarea en la información proporcionada.

## Limitaciones y advertencias

- La abliteration reduce los rechazos pero no garantiza la ausencia de contenido problemático; puede aumentar el riesgo de generar respuestas dañinas o inexactas en temas sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización a 8 bits puede introducir una ligera degradación adicional frente al modelo base.
- Idiomas soportados no informados: no se puede garantizar un buen rendimiento en castellano u otros idiomas.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que puede limitar su uso automatizado.
- Licencia MIT: permisiva para uso comercial, pero el usuario es responsable del cumplimiento legal del contenido generado con un modelo "uncensored".
- Compatibilidad limitada a MLX; no es directamente utilizable en entornos CUDA/NVIDIA sin conversión previa.
- No hay información sobre longitud de contexto máximo, lo que impide planificar aplicaciones que requieran ventanas extensas.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Paper de referencia (arXiv): https://arxiv.org/abs/2508.06471
