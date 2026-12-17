# mradermacher/Attune-Au1-GGUF

## Resumen

Attune-Au1 es un modelo de lenguaje de la serie Qwen4, desarrollado por Nivelato Labs y distribuido en cuantizaciones GGUF por mradermacher. Se trata de un modelo de arquitectura MoE (mixture of experts) con 56.376.690.560 parámetros totales, etiquetado con rasgos de razonamiento latente (latent-reasoning), cómputo adaptativo (adaptive-compute) y las variantes "coconut" y "engram" que sugiere la model card. Su propósito es la conversación y el razonamiento en inglés, con soporte multimodal (el repo incluye ficheros mmproj).

La relevancia de esta publicación concreta es la disponibilidad de cuantizaciones GGUF listas para usar con llama.cpp, lo que permite ejecutar un modelo de más de 56.000 millones de parámetros en hardware local mediante reducción de precisión. El repo incluye desde Q2_K (25,6 GB) hasta Q8_0 (60,4 GB), además de complementos multimodales mmproj en f16 y Q8_0.

La licencia es Apache 2.0 y el modelo está orientado únicamente al inglés. Los metadatos del Hub indican 4.907 descargas y un tamaño total de repositorio de 412,8 GB, coherente con el conjunto de cuantizaciones publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre base Qwen4; rasgos declarados: cortical-qwen4, latent-reasoning, coconut, engram, adaptive-compute |
| Parámetros totales | 56.376.690.560 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; complementos mmproj f16 y Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones de nivelatolabs/Attune-Au1) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como MoE de la familia Qwen4, con rasgos específicos de "cortical-qwen4", "latent-reasoning", "coconut", "engram" y "adaptive-compute". Estos términos apuntan a un diseño que combina mezcla de expertos con mecanismos de razonamiento latente y cómputo adaptativo, aunque la información disponible no detalla la configuración interna de expertos, el número de capas ni la dimensión de los estados ocultos.

No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco hay información sobre innovaciones concretas de decodificación (por ejemplo, decodificación especulativa) más allá de las etiquetas declaradas. La presencia de ficheros mmproj indica soporte multimodal, pero no se especifica qué modalidades (visión, audio) ni con qué codificador.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con mecanismos declarados de razonamiento latente (latent-reasoning) y cómputo adaptativo.
- Capacidad multimodal inferida por la presencia de ficheros mmproj (f16 y Q8_0), aunque no se detalla qué modalidades cubre.
- Ejecución mediante llama.cpp gracias a las cuantizaciones GGUF publicadas.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; las etiquetas de latent-reasoning y adaptive-compute sugieren capacidad de razonamiento, pero sin confirmación documental.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Asistente conversacional en local: el modelo puede desplegarse con llama.cpp usando cuantizaciones Q4_K_M (36,7 GB) o Q5_K_M (41,6 GB) para mantener calidad conversacional en inglés sin depender de la nube.
- Razonamiento con cómputo adaptativo: las etiquetas adaptive-compute y latent-reasoning sugieren su uso en tareas donde el coste de inferencia puede escalar según la dificultad, útil en pipelines de análisis donde no todas las consultas requieren el mismo esfuerzo.
- Procesamiento multimodal: los ficheros mmproj permiten integrar entrada multimodal en llama.cpp, adecuado para tareas que combinen texto e imagen (la modalidad exacta no está documentada).
- Evaluación de cuantizaciones: el rango de Q2_K a Q8_0 permite medir el impacto de la precisión en la calidad de salida para un modelo MoE de 56B, útil para decidir el compromiso memoria/calidad en producción.
- Investigación sobre razonamiento latente: las etiquetas coconut y engram lo convierten en candidato para estudiar mecanismos de razonamiento latente en modelos MoE.
- Despliegue en entornos con GPU de gran memoria: con Q8_0 (60,4 GB) puede ejecutarse en GPUs de 80 GB (A100/H100) para obtener la máxima calidad de la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~25,6 GB; Q3_K_S ~27,9 GB; Q3_K_M ~29,5 GB; Q3_K_L ~30,9 GB; IQ4_XS ~31,8 GB; Q4_K_S ~35,3 GB; Q4_K_M ~36,7 GB; Q5_K_S ~40,8 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Añadir ~0,7-1,0 GB si se usa el complemento mmproj.
- GPU recomendadas: A100 80 GB o H100 80 GB para Q8_0 y Q6_K; A100 40 GB para cuantizaciones Q4/Q5; GPUs de 48 GB (por ejemplo, A6000) para Q4_K_M con margen.
- En consumer GPU: Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) no caben en GPUs consumer de 24 GB (RTX 4090) sin offloading a CPU o división entre varias GPUs. Las cuantizaciones Q2_K (25,6 GB) y Q3_K_S (27,9 GB) quedan cerca del límite de 24 GB y requerirían offloading parcial.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama y otros frontends compatibles con GGUF; el repo también declara compatibilidad con transformers y endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Attune-Au1 (esta ficha) | 56,4B (MoE) | no disponible | Apache 2.0 | GGUF | Inglés, multimodal (mmproj), razonamiento latente |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de información de modelos comparables en la documentación proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks publicados, no hay evidencia de rendimiento en tareas factuales.
- Limitación de idioma: el modelo solo soporta inglés según los metadatos; no se recomienda su uso en castellano u otros idiomas.
- Longitud de contexto: no disponible, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; revisar los términos del modelo base nivelatolabs/Attune-Au1 por si añade condiciones adicionales.
- Caveat de producción: las cuantizaciones de baja precisión (Q2_K, Q3_K) pueden degradar notablemente la calidad; la model card recomienda Q4_K_S y Q4_K_M como opciones rápidas y Q8_0 como mejor calidad.
- El tamaño del repositorio (412,8 GB) implica descargas muy grandes si se quieren todas las cuantizaciones; conviene descargar solo la variante necesaria.
- No hay información sobre parámetros activos, por lo que no se puede estimar el coste real de inferencia de la arquitectura MoE.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Attune-Au1-GGUF
- Modelo base: https://huggingface.co/nivelatolabs/Attune-Au1
- Cuantizaciones con imatrix (i1): https://huggingface.co/mradermacher/Attune-Au1-i1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Attune-Au1-GGUF
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
