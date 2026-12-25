# HLDKNotFound/SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-original-recovered

## Resumen

SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-original-recovered es un checkpoint de investigación publicado por el usuario HLDKNotFound en Hugging Face, derivado mediante ajuste fino de Qwen/Qwen3-VL-4B-Instruct. Se trata de un modelo multimodal de tipo image-text-to-text orientado a tareas de visión y lenguaje en el ámbito biomédico, concretamente al ajuste sobre el conjunto PMC-VQA en su fase de entrenamiento documentada. El repositorio ocupa 8,9 GB y contiene los pesos fusionados completos (full merged weights) junto con el tokenizador, la plantilla de chat y el procesador de imagen correspondientes.

El modelo se enmarca en una serie de experimentos denominada "SMART-Med tokenizer experiment", en su etapa 6 de adaptación. Según la model card, el método se inspira en un artículo de ACL 2025 sobre alineamiento de tokenizadores, utilizando anclas relativas GloVe y recuperación progresiva mediante LoRA, aunque el autor aclara explícitamente que no es una reproducción exacta. El checkpoint se distribuye como material de investigación para ajuste fino posterior, no como sistema clínico validado.

Su relevancia es limitada y de nicho: cuenta con 0 descargas y 0 likes en el momento de la consulta, no declara idiomas soportados y no publica resultados de evaluación en la información disponible. Resulta útil únicamente como punto de partida reproducible para quien quiera continuar el pipeline de adaptación de tokenizador sobre modelos Qwen3-VL pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-language, clase `Qwen3VLForConditionalGeneration`) |
| Parametros totales | 4.437.815.808 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión completa; no se listan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-4B-Instruct, un transformer multimodal de aproximadamente 4,44 mil millones de parámetros que procesa entradas conjuntas de imagen y texto y genera texto. El pipeline declarado es `image-text-to-text`, con soporte conversacional y compatibilidad con endpoints. El repositorio incluye el tokenizador adaptado, la plantilla de chat y el procesador de imagen necesarios para cargar el modelo con `AutoProcessor` y `Qwen3VLForConditionalGeneration`.

El entrenamiento documentado corresponde a la etapa 6 (adaptación) del experimento SMART-Med. El método de referencia es el artículo ACL 2025 (aclanthology.org/2025.acl-long.207/), que emplea anclas relativas basadas en GloVe y recuperación progresiva con LoRA; el autor indica que no es una reproducción exacta. El ajuste sobre PMC-VQA utiliza únicamente `train_2.csv`. El ajuste fino sobre PathVQA, VQA-RAD y SLAKE está planificado como fase posterior y no forma parte de este checkpoint. No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) mediante la arquitectura Qwen3-VL.
- Respuesta visual a preguntas (VQA) en dominio biomédico, dado el ajuste sobre PMC-VQA.
- Conversación multi-turno mediante plantilla de chat incluida en el repositorio.
- Procesamiento de imágenes con procesador de imagen propio del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación sobre adaptación de tokenizadores: el checkpoint sirve como punto de partida reproducible para estudiar el efecto de anclas GloVe y recuperación LoRA progresiva en modelos Qwen3-VL, comparando contra el modelo base Qwen/Qwen3-VL-4B-Instruct.
- Ajuste fino posterior en VQA biomédico: el autor indica que PathVQA, VQA-RAD y SLAKE se abordan en una fase posterior, por lo que este modelo puede emplearse como inicialización para esos experimentos.
- Evaluación de pipelines de visión-lenguaje en dominio médico: permite montar un banco de pruebas con `AutoProcessor` y `Qwen3VLForConditionalGeneration` para medir el impacto del tokenizador adaptado frente al original.
- Reproducción de experimentos académicos: los artefactos de ejecución publicados en el dataset asociado permiten auditar procedencia de datos, exclusiones y resultados medidos.
- Prototipado de asistentes de lectura de imágenes médicas en entornos de laboratorio, siempre que se trate como sistema no validado clínicamente.
- Integración en pipelines de investigación con endpoints compatibles, aprovechando la etiqueta `endpoints_compatible` del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a los manifiestos de ejecución del dataset asociado para consultar los resultados de evaluación medidos, pero dichos valores no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (safetensors, ~4,44 mil millones de parámetros): aproximadamente 9-10 GB solo para pesos, más memoria para el procesador de imagen y el contexto; el repositorio ocupa 8,9 GB.
- Con cuantización a 8 bits se podría reducir a unos 5-6 GB; a 4 bits, a unos 3-4 GB (estimación orientativa, no confirmada por el autor; no se publican cuantizaciones en el repo).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de 16-24 GB (por ejemplo, RTX 4090 o A10) en precisión completa, y en GPUs consumer de 8-12 GB con cuantización.
- Opciones de despliegue: `transformers` con `AutoProcessor` y `Qwen3VLForConditionalGeneration` (documentado); vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-original-recovered | 4.437.815.808 | no disponible | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-VL-4B-Instruct (modelo base) | ~4B (familia Qwen3-VL-4B) | no disponible | no disponible en la información | apache-2.0 (según el repo derivado) | Hugging Face |
| Otros modelos de la misma categoría (VQA biomédico multimodal) | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base Qwen/Qwen3-VL-4B-Instruct, del que este checkpoint deriva mediante ajuste fino. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: la model card advierte explícitamente de que no es un sistema clínico validado; no debe usarse en decisiones médicas reales.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al ser un modelo de visión-lenguaje de 4B ajustado sobre un único conjunto (PMC-VQA, `train_2.csv`), el riesgo de generalización deficiente fuera de ese dominio es relevante.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados ni longitud de contexto; el ajuste se realizó únicamente sobre datos en inglés de PMC-VQA según la información disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas aquí.
- Trazabilidad: el método no es una reproducción exacta del artículo ACL 2025; los resultados deben interpretarse con cautela y consultando los manifiestos de ejecución.
- El nombre del repositorio incluye "original-recovered", lo que sugiere un proceso de recuperación de pesos no documentado en la información disponible.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/HLDKNotFound/SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-original-recovered
- Dataset de artefactos de ejecución: https://huggingface.co/datasets/HLDKNotFound/smart-med-base-model-tokalign-10gb-balanced-v2-full
- Artículo de referencia (ACL 2025): https://aclanthology.org/2025.acl-long.207/
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
