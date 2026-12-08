# mradermacher/NeuralsirkrishnaShadow_YamStrangemerges_32-GGUF

## Resumen

NeuralsirkrishnaShadow_YamStrangemerges_32 es un modelo de lenguaje de 7.241.732.096 parámetros (aproximadamente 7,2 mil millones) resultado de un merge (fusión) de modelos, publicado por MaziyarPanahi. La versión aquí descrita es la cuantización GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base original está disponible en formato safetensors y la versión cuantizada conserva la licencia Apache 2.0.

Se trata de un merge de tipo "passthrough" o fusión de pesos, una técnica habitual en la comunidad para combinar las capacidades de dos o más modelos afinados. El nombre sugiere la combinación de los modelos NeuralSirkrishna y Shadow/YamStrangemerges, aunque la model card no detalla la receta exacta de la fusión ni los modelos originales implicados. El modelo está etiquetado únicamente para inglés (`language: en`) y no declara pipeline específico.

La relevancia de esta ficha reside en que ofrece una vía práctica para desplegar el modelo en entornos con recursos limitados: los cuantizados GGUF van desde 2,8 GB (Q2_K) hasta 14,6 GB (f16), lo que permite ejecutarlo en GPUs de consumo de gama media y alta. No obstante, la información técnica publicada es escasa: no se detallan datos de entrenamiento, benchmarks ni longitud de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (merge de modelos; detalles no disponibles) |
| Parámetros totales | 7.241.732.096 (≈7,2 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (versión cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna más allá de que se trata de un transformer de aproximadamente 7,2 mil millones de parámetros. El modelo es un merge: los pesos se obtienen fusionando los tensores de dos o más modelos preentrenados o afinados, sin un entrenamiento adicional documentado. La model card del cuantizador no especifica la receta de fusión (método de merge, pesos relativos, modelos de origen exactos).

No hay datos publicados sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El cuantizador indica que los cuantizados con imatrix/weighted no estaban disponibles en el momento de la publicación; solo se ofrecen cuantizados estáticos.

## Capacidades

- Generación de texto en inglés: el modelo está etiquetado exclusivamente para inglés, por lo que su rendimiento en otros idiomas no está garantizado.
- Razonamiento y conversación: al ser un merge de modelos afinados, se espera capacidad de diálogo multi-turno, aunque no hay evaluaciones publicadas que lo confirmen.
- Generación de código: no documentada explícitamente; depende de los modelos fusionados, que no se detallan.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (thinking mode, visión, audio): no documentadas.

## Casos de uso

- Despliegue local en estaciones de trabajo: con cuantizados Q4_K_M (4,5 GB) el modelo puede ejecutarse en GPUs de consumo como la RTX 3060 de 12 GB o la RTX 4060 Ti, permitiendo prototipado sin conexión a la nube.
- Experimentación con merges de modelos: útil para investigadores que quieran evaluar el comportamiento de fusiones de modelos de 7B en tareas de generación de texto en inglés.
- Generación de texto asistida en inglés: redacción de borradores, resúmenes y respuestas conversacionales en entornos donde solo se requiere inglés.
- Chatbot de propósito general autoalojado: al ser Apache 2.0 y caber en hardware modesto, puede integrarse en servicios internos de atención al usuario en inglés.
- Fine-tuning posterior: la versión safetensors del modelo base puede servir como punto de partida para ajuste fino con LoRA en tareas específicas de inglés.
- Evaluación comparativa de cuantizaciones: los múltiples formatos GGUF (desde Q2_K hasta f16) permiten estudiar el impacto de la cuantización en la calidad de salida para este merge concreto.
- Pruebas de integración con llama.cpp / Ollama: útil como modelo de prueba en pipelines de inferencia local antes de migrar a modelos más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~2,8 GB
  - Q3_K_M: ~3,6 GB
  - Q4_K_M: ~4,5 GB (recomendado por el autor)
  - Q5_K_M: ~5,2 GB
  - Q6_K: ~6,0 GB
  - Q8_0: ~7,8 GB
  - f16: ~14,6 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizados altos; A100/H100 no necesarias para este tamaño.
- Cabe en GPU de consumo: sí, desde una GTX 1660 6 GB (Q4_K_S) hasta una RTX 4090 (f16).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Para la versión safetensors: transformers, TGI, vLLM.
- Latencia y throughput: no disponibles (no publicados).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NeuralsirkrishnaShadow_YamStrangemerges_32 (este) | 7,2 B | no disponible | Apache 2.0 | GGUF, safetensors | Merge comunitario; sin benchmarks |
| Mistral-7B-v0.1 | 7,2 B | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Base ampliamente evaluada; benchmarks públicos |
| Llama-3.1-8B | 8,0 B | 128.000 tokens | Llama 3.1 Community | safetensors, GGUF | Contexto largo; benchmarks públicos |
| Qwen2.5-7B | 7,6 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Multilingüe; benchmarks públicos |

La comparación es orientativa: los tres modelos alternativos cuentan con documentación técnica y evaluaciones publicadas, mientras que este merge carece de ambas. En términos de licencia, Apache 2.0 es permisiva para uso comercial, igual que Mistral y Qwen2.5.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad, por lo que no se recomienda para producción sin evaluación previa.
- Idiomas: solo inglés etiquetado; el rendimiento en castellano u otros idiomas es incierto.
- Contexto no documentado: se desconoce la ventana de contexto máxima, lo que impide planificar casos de uso con documentos largos.
- Riesgo de alucinación: inherente a los modelos de 7B sin evaluaciones de fidelidad; no hay datos que lo cuantifiquen.
- Sesgos: no documentados; al ser un merge sin model card detallada, no se han realizado auditorías de sesgo.
- Receta de merge desconocida: al no especificarse los modelos de origen ni los pesos de fusión, la reproducibilidad es nula.
- Licencia Apache 2.0: permite uso comercial, pero el autor del merge no ofrece garantías sobre los derechos de los modelos subyacentes.
- Cuantizados estáticos únicamente: no hay versiones imatrix/weighted, que suelen ofrecer mejor calidad por tamaño.
- Fecha de creación (2024-12-30) y actualización (2026-12-08): verificar que el modelo base sigue disponible y que no ha sido retirado.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/NeuralsirkrishnaShadow_YamStrangemerges_32-GGUF
- Modelo base (safetensors): https://huggingface.co/MaziyarPanahi/NeuralsirkrishnaShadow_YamStrangemerges_32
- Página de descargas del cuantizador: https://hf.tst.eu/model#NeuralsirkrishnaShadow_YamStrangemerges_32-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
