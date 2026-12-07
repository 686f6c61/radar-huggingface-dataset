# mradermacher/Tema_Q-X9-Thinking-i1-GGUF

## Resumen

Tema_Q-X9-Thinking-i1-GGUF es una colección de cuantizaciones GGUF del modelo Tema_Q-X9-Thinking, publicada por el usuario mradermacher. El modelo original lo desarrolla la organización temaq-org y se distribuye como un transformer instruction-tuned de aproximadamente 35.500 millones de parámetros (35,5B), con pesos en formato safetensors. Esta versión GGUF está pensada para inferencia local eficiente mediante llama.cpp y herramientas compatibles, con cuantizaciones que van desde i1-Q2_K (13,3 GB) hasta i1-Q6_K (29,3 GB).

El modelo se presenta como orientado a agentes, multilingüe (japonés, inglés y chino), con etiquetas que indican que es "uncensored" o "unfiltered", es decir, sin los filtros de contenido habituales de otros modelos alineados. La model card del cuantizador no aporta información sobre el entrenamiento, la arquitectura interna ni los datos de preentrenamiento del modelo base, por lo que muchos detalles técnicos deben marcarse como no disponibles.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 35B en hardware de consumo mediante cuantización, algo imposible con los pesos originales en precisión completa. Las cuantizaciones "i1" usan ficheros imatrix para preservar mejor la calidad en tamaños reducidos, lo que las hace preferibles frente a cuantizaciones estáticas equivalentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según tag "transformer"); detalles internos no disponibles |
| Parametros totales | 35.505.251.456 (≈35,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (y fichero imatrix) |
| Idiomas soportados | ja, en, zh |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamano del repo | 279,4 GB |
| Cuantizador | mradermacher |
| Modelo base | temaq-org/Tema_Q-X9-Thinking |
| Descargas | 6.208 |
| Fecha de creacion | 2026-12-03 |

## Arquitectura y entrenamiento

La información disponible solo confirma que el modelo base es un transformer instruction-tuned con etiquetas de "agent" y "multilingual". No se detalla el número de capas, la dimensión de los embeddings, el tipo de atención ni si emplea técnicas como atención lineal o decodificación especulativa. Tampoco se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card del cuantizador se limita a listar las cuantizaciones generadas y a remitir a la página del modelo original para más detalles.

La innovación técnica destacable en esta publicación es el uso de cuantización con imatrix (importance matrix), que pondera la cuantización según la relevancia de cada peso para reducir la pérdida de calidad. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamaño similar, y que i1-IQ3_S "supera a Q3_K*". También se menciona que el modelo base es de visión (vision model), aunque los ficheros mmproj, si existen, se alojan en el repositorio estático separado.

## Capacidades

- Generación de texto conversacional e instrucciones multi-turno (tag "instruction-tuned", "conversational").
- Capacidades orientadas a agentes (tag "agent"), presumiblemente con soporte de razonamiento multi-paso, aunque no se detalla el mecanismo.
- Multilingüe en japonés, inglés y chino.
- Posible soporte de visión (la model card indica "This is a vision model"), con ficheros mmproj en el repositorio estático.
- Modo "thinking" inferido del nombre del modelo; no se documenta el formato exacto de las etiquetas think.
- Comportamiento "uncensored"/"unfiltered": sin filtros de contenido declarados.
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de código y matemáticas: no disponibles explícitamente.

## Casos de uso

- Asistencia conversacional multilingüe en japonés, inglés y chino: el modelo puede gestionar diálogos multi-turno en los tres idiomas soportados, adecuado para productos con base de usuarios en Asia Oriental.
- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantización i1-Q4_K_M (21,8 GB) permite ejecutar un modelo de 35B en GPUs con 24 GB de VRAM, algo inviable con los pesos originales.
- Prototipado de agentes autónomos: la etiqueta "agent" sugiere que el modelo está ajustado para tareas de razonamiento multi-paso y orquestación de herramientas, útil en entornos de investigación donde se necesita un modelo local sin dependencia de API.
- Generación de contenido sin restricciones de filtrado: para casos donde se requiere explorar respuestas que otros modelos alineados rechazarían, con la advertencia de que esto implica riesgos de seguridad y de cumplimiento.
- Investigación sobre cuantización: el repositorio incluye el fichero imatrix y múltiples cuantizaciones, lo que permite comparar la degradación de calidad entre tipos (Q2 a Q6, IQ frente a K) en un modelo de 35B.
- Experimentación con modelos de visión: si se descargan los ficheros mmproj del repositorio estático, se puede evaluar el comportamiento multimodal del modelo base en tareas de descripción de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas como MMLU, HumanEval o GSM8K, ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - i1-Q2_K: ~13,3 GB (requiere al menos 16 GB de VRAM para contexto corto).
  - i1-IQ3_S / i1-Q3_K_S: ~15,6–15,7 GB (16 GB de VRAM ajustado).
  - i1-Q4_K_M: ~21,8 GB (cabe en GPU de 24 GB).
  - i1-Q5_K_M: ~25,4 GB (requiere 32 GB de VRAM o descarga parcial a RAM).
  - i1-Q6_K: ~29,3 GB (requiere 32 GB o más).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M; A100 40 GB o H100 para Q5/Q6; RTX 3090/4080 (16–24 GB) para Q2/Q3.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q4_K_M; en RTX 4060 Ti 16 GB con Q3; en GPUs de 8 GB no es viable sin offloading a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. El repositorio incluye el fichero imatrix para generar cuantizaciones propias.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones completas de alternativas comparables en la información proporcionada. Se puede señalar, a nivel estructural, que un modelo de ~35B en GGUF compite en la misma franja de VRAM (24 GB) con modelos como Qwen2.5-32B-Instruct o Gemma-2-27B en cuantización Q4, pero no se aportan cifras de benchmarks que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Tema_Q-X9-Thinking-i1 | ~35,5B | no disponible | no disponible | GGUF |
| Alternativas de ~30B (p. ej. Qwen2.5-32B) | ~32B | no disponible en esta ficha | no disponible | GGUF/safetensors |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base antes de usarlo en producción.
- Modelo "uncensored"/"unfiltered": sin filtros de contenido, lo que implica riesgo de generar material inapropiado, dañino o ilegal; no apto para aplicaciones orientadas al público sin moderación adicional.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad; los modelos de esta familia suelen alucinar en tareas de conocimiento factual.
- Idiomas limitados a ja, en y zh; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin verificar el valor real.
- El repositorio pesa 279,4 GB, lo que exige espacio en disco considerable y una descarga selectiva de la cuantización deseada.
- La model card del cuantizador no aporta información sobre el entrenamiento, los sesgos ni las limitaciones del modelo base; se recomienda consultar la ficha original de temaq-org/Tema_Q-X9-Thinking.
- Las cuantizaciones de menor tamaño (Q2, IQ2) degradan notablemente la calidad; el propio autor recomienda IQ3_XXS o superiores.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/Tema_Q-X9-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/temaq-org/Tema_Q-X9-Thinking
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Tema_Q-X9-Thinking-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tema_Q-X9-Thinking-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
