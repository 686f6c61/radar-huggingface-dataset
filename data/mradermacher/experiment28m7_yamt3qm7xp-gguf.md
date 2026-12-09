# mradermacher/Experiment28M7_YamT3qm7xp-GGUF

## Resumen

Experiment28M7_YamT3qm7xp-GGUF es una cuantización en formato GGUF del modelo Experiment28M7_YamT3qm7xp, un merge de modelos publicado por MaziyarPanahi en Hugging Face. El trabajo de cuantización lo realiza mradermacher, un perfil conocido en la comunidad por generar versiones GGUF de modelos populares para su uso con llama.cpp y otras herramientas de inferencia local. El modelo original es un merge, es decir, una combinación de pesos de otros modelos, sin una model card técnica detallada que describa el proceso de entrenamiento o los datos utilizados.

Con aproximadamente 7.240 millones de parámetros, se sitúa en la categoría de modelos de tamaño medio, adecuado para despliegue en GPUs de consumo con cuantizaciones agresivas. La licencia Apache 2.0 facilita su uso comercial, aunque la falta de documentación sobre el modelo base limita la evaluación rigurosa de sus capacidades. El único idioma declarado es el inglés.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 7B en hardware modesto mediante GGUF, pero el comprador técnico debe ser consciente de que la información disponible sobre el modelo original es mínima y que no se han publicado benchmarks ni detalles de arquitectura más allá de lo inferible de los parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida por el tamaño y el pipeline de transformers; no confirmada en la model card) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y Safetensors (modelo base) |

## Arquitectura y entrenamiento

La model card no proporciona información sobre la arquitectura interna del modelo original. Por el número de parámetros (7.240 millones) y el pipeline declarado (transformers, text-generation-inference), se trata con alta probabilidad de un transformer decoder-only de la familia Llama o Mistral, pero esto no está confirmado en la documentación disponible. El modelo es un merge, lo que implica que sus pesos se obtuvieron combinando los de otros modelos, presumiblemente mediante técnicas como SLERP, TIES o DARE, aunque el método concreto no se especifica.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La información disponible se limita a los metadatos de la cuantización: el modelo base es MaziyarPanahi/Experiment28M7_YamT3qm7xp, y mradermacher ha generado cuantizaciones estáticas (no imatrix) en el rango de Q2_K a f16.

## Capacidades

- Generación de texto en inglés: el modelo está etiquetado únicamente para el idioma inglés, por lo que su uso en castellano no está garantizado ni documentado.
- Razonamiento y generación de código: no hay evidencia publicada de capacidades específicas en código o matemáticas; se desconoce su rendimiento en estas tareas.
- Tool calling / function calling: no disponible; no se menciona en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible; sin documentación al respecto.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (thinking mode, vision, audio): no disponible; no se documentan.

## Casos de uso

- Experimentación local con modelos de 7B: gracias a las cuantizaciones Q4_K_M (4,5 GB) y Q5_K_M (5,2 GB), el modelo puede ejecutarse en GPUs de consumo como la RTX 3060 de 12 GB o la RTX 4060 Ti de 16 GB, lo que lo hace útil para pruebas de concepto y desarrollo de prototipos en inglés.
- Generación de texto creativo en inglés: el modelo puede emplearse para redacción de borradores, resúmenes o correos en inglés, aunque la falta de benchmarks impide garantizar una calidad competitiva frente a modelos documentados.
- Sustituto ligero en pipelines de CI/CD para pruebas: al ser un GGUF de 7B, puede integrarse en tests automatizados de generación de texto donde no se requiera máxima calidad sino velocidad y bajo coste de infraestructura.
- Despliegue en entornos con recursos limitados: la cuantización Q2_K (2,8 GB) permite ejecución en CPU o en GPUs con poca VRAM, útil para demos o entornos de desarrollo sin acelerador dedicado.
- Fine-tuning posterior (con cautela): al estar bajo Apache 2.0, podría servir como base para experimentos de ajuste, aunque la falta de información sobre el modelo original desaconseja usarlo en producción sin una evaluación previa.
- Evaluación comparativa de cuantizaciones: investigadores que estudien el impacto de la cuantización en modelos de 7B pueden usar esta familia de GGUF (de Q2_K a f16) como caso de estudio, ya que mradermacher publica el conjunto completo de variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~2,8 GB de pesos, ~4 GB de VRAM total con overhead.
  - Q4_K_M: ~4,5 GB de pesos, ~6 GB de VRAM total.
  - Q5_K_M: ~5,2 GB de pesos, ~7 GB de VRAM total.
  - Q8_0: ~7,8 GB de pesos, ~10 GB de VRAM total.
  - f16: ~14,6 GB de pesos, ~16-18 GB de VRAM total.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, desde una GTX 1660 6 GB con Q2_K hasta una RTX 4090 con f16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. No se menciona soporte para vLLM o TGI en formato GGUF (TGI requiere safetensors).
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Documentación |
|---|---|---|---|---|---|
| Experiment28M7_YamT3qm7xp-GGUF | 7,24B | no disponible | Apache 2.0 | GGUF | Mínima (solo cuantización) |
| Mistral-7B-Instruct-v0.3 | 7,24B | 32.768 tokens | Apache 2.0 | Safetensors, GGUF | Extensa, con benchmarks |
| Llama-3.1-8B-Instruct | 8,03B | 131.072 tokens | Llama 3.1 Community | Safetensors, GGUF | Extensa, con benchmarks |
| Qwen2.5-7B-Instruct | 7,62B | 131.072 tokens | Apache 2.0 | Safetensors, GGUF | Extensa, con benchmarks |

La comparativa se basa en el tamaño y la licencia, ya que no hay benchmarks del modelo evaluado. Frente a alternativas como Mistral-7B o Llama-3.1-8B, el modelo de esta ficha carece de documentación técnica y de resultados publicados, lo que lo sitúa en desventaja para uso en producción. Su principal ventaja es la licencia Apache 2.0 y la disponibilidad de cuantizaciones GGUF, pero modelos como Qwen2.5-7B ofrecen lo mismo con documentación completa y contexto mucho mayor.

## Limitaciones y advertencias

- Falta de documentación: no hay model card técnica del modelo original que describa arquitectura, datos de entrenamiento o alineación, lo que impide evaluar sesgos y capacidades reales.
- Riesgo de alucinación: sin benchmarks ni evaluación, se desconoce la fiabilidad del modelo; en un merge sin alineación documentada, el riesgo de respuestas inventadas es alto.
- Idioma: solo se declara inglés; su uso en castellano no está soportado ni evaluado.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide planificar aplicaciones que requieran ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un merge de modelos cuyo origen no se detalla, conviene verificar que los modelos base no impongan restricciones adicionales.
- Cuantizaciones estáticas: mradermacher indica que no hay cuantizaciones imatrix (weighted) para este modelo, lo que puede reducir la calidad frente a versiones imatrix de otros modelos.
- Sin soporte de la comunidad: 0 likes y 83 descargas en el momento de la consulta, lo que sugiere poca validación por parte de terceros.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Experiment28M7_YamT3qm7xp-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment28M7_YamT3qm7xp
- Página de descargas de mradermacher: https://hf.tst.eu/model#Experiment28M7_YamT3qm7xp-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
