# mradermacher/Qwen3.8-9B-Distill-abliterated-i1-GGUF

## Resumen

Qwen3.8-9B-Distill-abliterated-i1-GGUF es una colección de cuantizaciones GGUF (con calibración imatrix) del modelo Qwen3.8-9B-Distill-abliterated, publicada por mradermacher sobre el modelo abliterado de orztrickster, a su vez derivado de la familia Qwen3.8 de ~9.200 millones de parámetros. El término "abliterated" indica que se han eliminado o atenuado las direcciones de activación asociadas al rechazo, de modo que el modelo responde con menos negativas a peticiones que el modelo base rechazaría. La cuantización imatrix reduce el tamaño y permite ejecutar el modelo en GPU de consumo y en CPU.

El repositorio incluye 24 variantes de cuantización, desde 3,1 GB (i1-IQ1_S) hasta 6,8 GB (i1-Q5_K_M), pensadas para distintos presupuestos de VRAM. Según la model card, el modelo base es multimodal (visión): los ficheros mmproj, si existen, se alojan en el repositorio estático de cuantizaciones del mismo autor.

La relevancia práctica es alta para desarrolladores que necesitan un modelo de ~9B en local con licencia Apache 2.0 y sin filtros de rechazo, ideal para experimentación en entornos sin censura editorial, aunque con los riesgos de seguridad que implica retirar las salvaguardas. Las características declaradas incluyen etiquetas qwen3_5 y qwen3.8, imatrix, conversacional y compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, segun tags qwen3_5/qwen3.8); detalles de atencion y capas no disponibles |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (se desconoce si es MoE; la nomenclatura no indica MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: i1-IQ1_S/M, IQ2_XXS/XS/S/M, Q2_K_S/K, IQ3_XXS/XS/S/M, Q3_K_S/M/L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S/M (calibradas con imatrix) |
| Idiomas soportados | ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); fichero imatrix incluido para generar cuantizaciones propias |

## Arquitectura y entrenamiento

No hay información detallada en la model card sobre la arquitectura interna (número de capas, dimensiones, mecánica de atención) ni sobre el proceso de entrenamiento del modelo base Qwen3.8, el destilado ni la abliteración aplicada por orztrickster. Los tags indican que pertenece a la familia Qwen3.8 (y se etiqueta también qwen3_5), con un recuento de 9.197.093.888 parámetros.

Las cuantizaciones de mradermacher usan calibración imatrix (importance matrix) de tipo i1, que ajusta los errores de cuantización según la importancia estadística de cada matriz, lo que según la tabla de cuantizaciones ofrecida mejora el compromiso calidad/tamaño frente a cuantizaciones estáticas del mismo tamaño. No se han publicado detalles de datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) para este modelo.

## Capacidades

- Generación de texto conversacional (tag conversational), en inglés y chino.
- Modo multimodal (visión) declarado en la model card: "This is a vision model"; los ficheros mmproj correspondientes, si existen, están en el repositorio estático del mismo autor, mradermacher/Qwen3.8-9B-Distill-abliterated-GGUF.
- Ausencia/minimización de respuestas de rechazo (abliterated, refusal-removal): el modelo tiende a responder donde la versión alineada se negaría.
- Razonamiento y código heredados del modelo base Qwen3.8-9B-Distill: no se detallan en la model card; no disponible a nivel de capacidades explícitas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Etiquetas think: no se documenta un modo de razonamiento extendido en la model card.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M (5,9 GB) y Q4_K_S (5,6 GB) permiten ejecutar el modelo en una GPU de 8–12 GB con llama.cpp u Ollama, útil para prototipos sin coste de API.
- Despliegue en servidores sin GPU con cuantizaciones IQ3/IQ4: la versión IQ3_S (4,6 GB) o IQ4_XS (5,5 GB) pueden correr en CPU con alto número de hilos, relevante para entornos de desarrollo con RAM modesta.
- Análisis de documentos e imágenes (si se dispone de mmproj del repositorio estático): el modelo base declara capacidades de visión, adecuado para extracción de texto, transcripción de imágenes y preguntas sobre capturas o diagramas.
- Aplicaciones de chat bilingüe inglés-chino: el soporte declarado en, zh lo hace utilizable en productos con usuarios en ambos idiomas, especialmente en atención al cliente o asistentes de documentación.
- Experimentación en investigación sobre alineación y abliteración: comparar i1-Q4_K_M frente al modelo alineado de Qwen3.8-9B permite estudiar cómo cambian las distribuciones de salida al eliminar la dirección de rechazo, con 6.812 descargas ya registradas en el hub como indicio de uso.
- Generación de contenido creativo sin filtros editoriales: guionización, escritura de ficción y exploración de temas que el modelo base rechazaría, siempre que el operador asuma la responsabilidad del contenido producido.
- Fine-tuning ligero o LoRA sobre el modelo abliterado en local: al ser Apache 2.0 y ~9B, se puede ajustar con adaptadores en una single-GPU para tareas de dominio (por ejemplo, estilos conversacionales) sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye orientaciones cualitativas en la tabla de cuantizaciones (por ejemplo, "beats Q3_K*" para i1-IQ3_S, "fast, recommended" para i1-Q4_K_M, "very low quality" para i1-Q2_K_S), sin métricas numéricas.

## Requisitos de hardware

- VRAM estimada para pesos (sin activaciones ni KV cache): 3,1 GB con i1-IQ1_S; 4,0–4,9 GB con Q2/IQ3; 5,5–6,1 GB con IQ4_XS/Q4_K_M/Q4_1; 6,6–6,8 GB con Q5_K_S/M. Hay que añadir 1–2 GB para contexto y activaciones.
- GPU recomendadas: RTX 3060/4060 Ti (8–12 GB) para cuantizaciones IQ3–Q4 con contexto moderado; RTX 4080/4090 (16–24 GB) para Q5_K_M con contexto amplio; A100/H100 solo si se despliega en lotes o con el modelo completo en bf16.
- Cabe en GPU de consumo: sí, desde una RTX 3060 de 8 GB con Q4_K_S o IQ3_S, y en iGPU/APU con cuantizaciones de 3–4 GB (IQ2/IQ3_XXS).
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), LM Studio, y entornos compatibles con endpoints GGUF; el repositorio declara endpoints_compatible. Los ficheros multimodales (mmproj) han de descargarse del repositorio estático de mradermacher.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-9B-Distill-abliterated-i1-GGUF (este) | ~9,2B | no disponible | Apache 2.0 | GGUF (imatrix) | 24 cuantizaciones, 3,1–6,8 GB, abliterado |
| Qwen3.8-9B-Distill-abliterated (repo base de orztrickster) | ~9,2B | no disponible | Apache 2.0 | safetensors/original | Modelo abliterado antes de cuantizar, con capacidades de visión |
| mradermacher/Qwen3.8-9B-Distill-abliterated-GGUF (cuantizaciones estáticas) | ~9,2B | no disponible | Apache 2.0 | GGUF estático | Mismas variantes sin calibración imatrix; incluye mmproj si aplica |
| Qwen3.8-9B (modelo base alineado, si existe en el hub) | ~9,2B | no disponible | Apache 2.0 | safetensors | Mantiene salvaguardas de rechazo; no verificado en la información disponible |

## Limitaciones y advertencias

- Riesgo de contenido: la abliteración elimina parcialmente el rechazo; el modelo puede generar contenido sensible, ilegal o dañino sin advertencia. Es responsabilidad del operador implementar filtros externos.
- Sesgos conocidos: no documentados en la model card; los modelos Qwen suelen presentar sesgos derivados de datos en inglés/chino, pero no hay evaluación específica disponible.
- Alucinaciones: no se reportan evaluaciones; la cuantización IQ2/IQ3 puede degradar la coherencia y aumentar errores de contexto largo.
- Contexto: no se ha publicado la longitud máxima; las cuantizaciones de baja precisión (Q2/IQ1) degradan más el rendimiento con contextos extensos.
- Idiomas: el soporte declarado es inglés y chino; español no está listado, lo que puede degradar la calidad en castellano.
- Licencia: Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin salvaguardas recae en el despliegue.
- Modelo derivado: al no proceder de un entrenamiento propio verificable y combinar destilado + abliteración, no hay garantía de calidad superior al modelo base en tareas estándar; los resultados de la tabla de cuantizaciones son orientativos.

## Enlaces

- [Hugging Face: mradermacher/Qwen3.8-9B-Distill-abliterated-i1-GGUF](https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-abliterated-i1-GGUF)
- [Modelo base: orztrickster/Qwen3.8-9B-Distill-abliterated](https://huggingface.co/orztrickster/Qwen3.8-9B-Distill-abliterated)
- [Cuantizaciones estáticas: mradermacher/Qwen3.8-9B-Distill-abliterated-GGUF](https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-abliterated-GGUF)
- [Página de vista general del modelo en hf.tst.eu](https://hf.tst.eu/model#Qwen3.8-9B-Distill-abliterated-i1-GGUF)
- [README de referencia sobre uso de GGUF citado en la model card](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
