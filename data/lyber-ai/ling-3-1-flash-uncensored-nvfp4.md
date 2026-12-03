# lyber-ai/Ling-3.1-flash-UNCENSORED-NVFP4

## Resumen

Ling-3.1-flash-UNCENSORED-NVFP4 es una cuantización en NVFP4 (4 bits en formato de coma flotante de NVIDIA) del modelo Ling-3.1-flash-UNCENSORED, publicado por el usuario lyber-ai sobre la base del modelo Ling-3.1-flash de InclusionAI. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con arquitectura híbrida denominada bailing_hybrid y bailing-moe-v3, que combina atención con mecanismos de estado, y que declara una ventana de contexto de hasta 1 millón de tokens. El modelo base ha sido modificado para eliminar restricciones de alineación (etiqueta "uncensored") y posteriormente cuantizado a FP8 y, finalmente, a NVFP4 mediante compressed-tensors.

Con 298.316.515.648 parámetros totales según los pesos en safetensors, el modelo está pensado para despliegues de inferencia de gran escala donde el ahorro de memoria y el rendimiento en GPU NVIDIA con soporte de FP4 resultan críticos. La licencia MIT y el soporte declarado de inglés y chino lo hacen atractivo para investigación y para productos multilingües en esos dos idiomas, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

Es relevante ahora porque representa una de las primeras cuantizaciones NVFP4 publicadas de un MoE de casi 300.000 millones de parámetros con contexto de 1M, lo que permite evaluar en la práctica el equilibrio entre compresión, calidad y latencia en hardware Blackwell. No obstante, la información pública disponible es escasa: no hay model card detallada, benchmarks ni documentación de entrenamiento más allá de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (bailing_hybrid, bailing-moe-v3) |
| Parametros totales | 298.316.515.648 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (según etiqueta 1m-context) |
| Tipos de cuantizacion | NVFP4 (4 bits), con base FP8 disponible en el modelo padre |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), requiere custom_code |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es bailing_hybrid con variante bailing-moe-v3, lo que indica un diseño Mixture of Experts con componentes híbridos (probablemente combinación de atención y capas de estado recurrente, aunque el detalle exacto no está disponible). El modelo requiere código personalizado (custom_code) para cargarse, lo que sugiere capas no estándar en la implementación de transformers. El checkpoint aquí publicado es una cuantización NVFP4 del modelo Ling-3.1-flash-UNCENSORED-FP8, que a su vez deriva de Ling-3.1-flash de InclusionAI; el proceso de cuantización se realizó con compressed-tensors.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o ajuste fino con instrucciones. Tampoco se documenta el proceso de "uncensoring" aplicado por lyber-ai sobre el modelo base, ni qué técnicas de decodificación especulativa o atención lineal incorpora. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento explícito: la etiqueta "reasoning" sugiere soporte de modo de pensamiento con etiquetas think, aunque no se detalla su funcionamiento.
- Tool calling y function calling: declarado en los tags del repositorio.
- Capacidades de agente y razonamiento multi-paso, derivadas del soporte de tool calling y del contexto de 1M tokens.
- Procesamiento de contextos muy largos (hasta 1.000.000 tokens), adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Multilingüismo limitado a inglés y chino.
- Modelo sin censura (uncensored): reduce los rechazos de contenido, lo que amplía el espacio de respuestas pero incrementa el riesgo de contenido inapropiado.
- No se declaran capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Análisis de documentación técnica extensa: con 1M tokens de contexto, el modelo puede ingerir manuales, bases de código o expedientes completos y responder preguntas sobre ellos sin fragmentación.
- Agentes de automatización con tool calling: integrable en pipelines donde el modelo decide qué funciones invocar (APIs, bases de datos, shell) y encadena varios pasos de razonamiento.
- Atención al cliente multilingüe (inglés/chino): conversaciones multi-turno con memoria larga y sin rechazos por contenido sensible, útil en sectores regulados que requieren respuestas directas.
- Generación y revisión de código en producción: el soporte de function calling permite conectarlo a linters, compiladores o sistemas de CI/CD para tareas de revisión y corrección automática.
- Investigación sobre alineación y seguridad: al ser un modelo "uncensored", sirve como referencia para estudiar comportamientos sin filtros y comparar con versiones alineadas.
- Despliegue en clústeres con GPU NVIDIA Blackwell: la cuantización NVFP4 reduce la huella de memoria frente a FP8/BF16, lo que facilita servir un MoE de ~300B en menos GPUs.
- Procesamiento por lotes de corpus largos: resumen, extracción de entidades y clasificación sobre documentos de cientos de miles de tokens en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 298.316 millones de parámetros en NVFP4 (4 bits), el peso ronda los 150 GB, a los que hay que sumar caché KV para contexto largo; para 1M tokens la memoria adicional puede ser de decenas de GB según la configuración.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200) por soporte nativo de NVFP4; también posible en H100/H200 mediante kernels de cuantización compatibles, con menor eficiencia.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones multi-GPU de gama alta convencionales; requiere nodos de varios aceleradores.
- Opciones de despliegue: transformers con custom_code y compressed-tensors; vLLM y TGI solo si soportan la arquitectura bailing_hybrid y NVFP4 (no confirmado). llama.cpp y Ollama no son viables por el formato y el tamaño.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.1-flash-UNCENSORED-NVFP4 | ~298B (MoE) | 1M | MIT | Gated en HF |
| Ling-3.1-flash (InclusionAI) | ~298B (MoE, estimado) | 1M (estimado) | no disponible | no disponible |
| Modelos MoE abiertos de ~300B (p. ej. familia DeepSeek) | ~300B | 128K-1M | variable | abiertos |

No se dispone de datos de rendimiento comparativos verificables en la información proporcionada; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo "uncensored": la eliminación de alineación aumenta el riesgo de generar contenido dañino, sesgado o ilegal; no apto para producción sin filtros externos.
- Riesgo elevado de alucinación, agravado por la falta de benchmarks y de documentación de entrenamiento.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- El contexto de 1M tokens puede degradar la calidad en el extremo superior de la ventana y dispara el consumo de memoria.
- Licencia MIT permite uso comercial, pero el acceso es gated y el modelo base puede arrastrar condiciones adicionales no documentadas.
- Requiere código personalizado y versiones específicas de transformers/compressed-tensors; la compatibilidad con frameworks de serving no está confirmada.
- Sin métricas publicadas de calidad, sesgo o robustez: no recomendable para decisiones automatizadas de alto riesgo sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Ling-3.1-flash-UNCENSORED-NVFP4
- Modelo base FP8: https://huggingface.co/lyber-ai/Ling-3.1-flash-UNCENSORED-FP8
- Repositorio de InclusionAI (referencia del modelo original): no disponible en la información proporcionada
- Paper o blog de Ling-3.1-flash: no disponible en la información proporcionada
- Resultado de búsqueda web no relacionado (issue de VS Code): https://github.com/microsoft/vscode/issues/287081
