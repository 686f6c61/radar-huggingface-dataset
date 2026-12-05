# mradermacher/Eduardo-4b-GGUF

## Resumen

Eduardo-4b-GGUF es la versión cuantizada en formato GGUF del modelo Eduardo-4b, desarrollado originalmente por eth-nlped y empaquetado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 4.841 millones de parámetros (4,84B) orientado específicamente al ámbito educativo: tutoría, pedagogía y resolución de problemas matemáticos. El modelo base fue sometido a un proceso de aprendizaje por refuerzo (reinforcement learning), incluyendo RL multi-turno, sobre el dataset dmacjam/eduardoRL-transfer-dataset, lo que sugiere un entrenamiento orientado a mantener conversaciones pedagógicas coherentes a lo largo de múltiples intercambios.

La relevancia de esta ficha radica en que ofrece una vía práctica de despliegue local del modelo mediante cuantizaciones GGUF, desde Q2_K (2,3 GB) hasta f16 (9,8 GB), lo que permite ejecutarlo en hardware de consumo. El modelo está etiquetado como conversacional y compatible con endpoints, y su licencia CC-BY-4.0 facilita el uso comercial con atribución.

No obstante, la información publicada es limitada: la model card del repositorio GGUF es fundamentalmente un envoltorio de cuantización y no detalla arquitectura interna, datos de entrenamiento ni resultados de benchmarks. Esta ficha refleja únicamente los datos verificables disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base eth-nlped/Eduardo-4b; transformer presumible por el pipeline transformers, sin confirmar) |
| Parametros totales | 4.841.450.496 (4,84B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; además mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (eth-nlped/Eduardo-4b). El pipeline declarado es "reinforcement-learning" y las etiquetas incluyen "multi-turn-rl", lo que indica que el modelo fue ajustado mediante aprendizaje por refuerzo orientado a conversaciones multi-turno en el dominio educativo. El dataset de entrenamiento declarado es dmacjam/eduardoRL-transfer-dataset, aunque no se especifica su composición, número de tokens ni el algoritmo de RL empleado (por ejemplo, PPO, DPO u otro).

El repositorio GGUF es una conversión estática realizada por mradermacher mediante su pipeline de cuantización (convert_type: hf, output_tensor_quantised: 1, quantize_version: 2). No se han generado cuantizaciones ponderadas/imatrix según indica el propio autor, y se incluyen ficheros mmproj (suplemento multimodal) en Q8_0 y f16, lo que sugiere que el modelo base podría tener capacidades multimodales, aunque esto no se confirma en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, orientada a tutoría y pedagogía.
- Resolución de problemas matemáticos y apoyo educativo (etiquetas math, education, tutoring, pedagogy).
- Conversación multi-turno, reforzada mediante RL multi-turno según las etiquetas del modelo.
- Posible soporte multimodal: el repositorio incluye ficheros mmproj, lo que apunta a entrada de imagen, aunque no se detalla en la model card.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información.

## Casos de uso

- Tutoría matemática conversacional: el modelo puede mantener diálogos pedagógicos multi-turno para guiar al estudiante en la resolución de problemas, aprovechando su ajuste por RL multi-turno en el dominio educativo.
- Asistente de refuerzo escolar en local: al disponer de cuantizaciones desde 2,3 GB, puede desplegarse en un portátil o equipo de sobremesa para ofrecer apoyo educativo sin conexión.
- Generación de explicaciones paso a paso: adecuado para producir razonamientos pedagógicos en inglés sobre conceptos matemáticos y educativos.
- Prototipado de chatbots educativos: su compatibilidad con endpoints y formato GGUF permite integrarlo rápidamente en aplicaciones de demostración con llama.cpp u Ollama.
- Evaluación de técnicas de RL en educación: investigadores pueden usar el modelo como referencia para estudiar el efecto del RL multi-turno en la calidad de la tutoría.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S y Q4_K_M (3,0-3,2 GB), marcadas como "fast, recommended" por el autor, permiten inferencia en GPUs de consumo.
- Filtrado y generación de material didáctico: puede redactar ejercicios y explicaciones en inglés para plataformas de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~2,3 GB; Q3_K_S ~2,4 GB; Q3_K_M ~2,7 GB; Q3_K_L ~2,9 GB; IQ4_XS ~3,0 GB; Q4_K_S ~3,0 GB; Q4_K_M ~3,2 GB; Q5_K_S ~3,5 GB; Q5_K_M ~3,6 GB; Q6_K ~4,1 GB; Q8_0 ~5,3 GB; f16 ~9,8 GB. Añadir ~0,5-0,8 GB si se usa el suplemento mmproj.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 3060 de 12 GB o superior puede alojar cualquier cuantización; una RTX 4090 o A100/H100 quedan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, desde GPUs con 4 GB (Q2_K) hasta 12 GB para f16. Modelos integrados con suficiente memoria compartida también podrían ejecutar las cuantizaciones más pequeñas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Se indica "no disponible".

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Eduardo-4b-GGUF | 4,84B | no disponible | cc-by-4.0 | GGUF |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo se declara inglés; no hay evidencia de soporte para castellano u otros idiomas.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo educativo entrenado con RL, podría reflejar sesgos del dataset dmacjam/eduardoRL-transfer-dataset, cuya composición no se detalla.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir explicaciones matemáticas incorrectas, especialmente en cuantizaciones de baja precisión (Q2_K, Q3_K).
- Contexto: la longitud de contexto no está especificada, lo que impide garantizar conversaciones largas.
- Licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor original (eth-nlped) y respetar los términos.
- Cuantizaciones: el autor advierte que Q3_K_M es de "lower quality" y que f16 es "overkill"; las cuantizaciones ponderadas/imatrix no están disponibles.
- Producción: la ausencia de benchmarks y de documentación sobre el modelo base desaconseja su uso en producción sin una evaluación previa propia.
- Multimodalidad: la presencia de ficheros mmproj sugiere capacidades de visión, pero no se confirma ni se documenta su funcionamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Eduardo-4b-GGUF
- Modelo base: https://huggingface.co/eth-nlped/Eduardo-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/dmacjam/eduardoRL-transfer-dataset
- Página de descargas del autor: https://hf.tst.eu/model#Eduardo-4b-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
