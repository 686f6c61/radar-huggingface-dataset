# Lucasgitguy-co/minicpm-mermaid-heretic

## Resumen

MiniCPM-V 4.7 1B Mermaid Heretic es un checkpoint de tipo vision-language model publicado por el usuario Lucasgitguy-co en Hugging Face. Se presenta como una variante del modelo MiniCPM-V 4.7 de 1B de parámetros, orientada específicamente a la generación de código Mermaid a partir de diagramas e imágenes. El modelo se distribuye en formato Safetensors con pesos BF16, tokenizer, chat template y configuración de procesador, y declara compatibilidad con la arquitectura `MiniCPMV4_7ForConditionalGeneration` de Transformers.

El modelo resuelve el problema de convertir diagramas visuales en código Mermaid válido, una tarea relevante para equipos de documentación técnica, ingeniería de software y generación automatizada de diagramas. Con 1.554.476.272 parámetros totales (aproximadamente 1,55 mil millones) y un tamaño de repositorio de 3,1 GB, se posiciona en la gama de modelos pequeños de visión-lenguaje, lo que facilita su despliegue en hardware modesto.

La relevancia actual del checkpoint radica en su especialización en una tarea concreta (diagram-to-code) y en su licencia Apache 2.0, que permite uso comercial. No obstante, la model card advierte explícitamente que los datos de entrenamiento, el procedimiento de entrenamiento y los resultados de benchmarks no están documentados en los artefactos inspeccionados, por lo que la información sobre calidad medible es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MiniCPMV4_7ForConditionalGeneration (vision-language model) |
| Parámetros totales | 1.554.476.272 |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 en el repo principal; variante GGUF disponible en repo separado |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio alternativo |

## Arquitectura y entrenamiento

El modelo declara la arquitectura `MiniCPMV4_7ForConditionalGeneration`, propia de la familia MiniCPM-V, que combina un codificador visual con un modelo de lenguaje para tareas image-text-to-text. El checkpoint se distribuye con pesos en BF16 y requiere una versión de Transformers que incluya esta arquitectura (la model card menciona Transformers 5.18.0). El repositorio incluye tokenizer, chat template y configuración de procesador, lo que permite su carga con la librería transformers.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. La model card indica que "detailed training data, training procedure, and benchmark results are not documented in the inspected artifacts". El término "Heretic" en el nombre parece referirse a una herramienta o procedimiento de modificación del modelo, cuya licencia es independiente de la del modelo, pero no se detalla su función en la información disponible. Tampoco se documentan innovaciones técnicas como decodificación especulativa o attention lineal.

## Capacidades

- Generación de código Mermaid a partir de diagramas e imágenes (tarea principal declarada).
- Procesamiento image-text-to-text: entrada conjunta de imagen y texto.
- Conversación multi-turno (tag "conversational").
- Generación de texto descriptivo sobre contenido visual.
- Capacidades multilingües limitadas al inglés según el campo `language: en`.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni multi-step reasoning.
- No se documenta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Documentación técnica automatizada: convertir diagramas de arquitectura de software en código Mermaid para insertar en READMEs y wikis, validando el resultado antes de su publicación.
- Generación de diagramas de flujo en pipelines de CI/CD: a partir de capturas de pizarras o esquemas, producir código Mermaid versionable junto al código fuente.
- Asistencia a equipos de ingeniería: transformar diagramas de clases o de secuencia en Mermaid para revisiones de diseño y documentación de APIs.
- Digitalización de material educativo: convertir figuras de apuntes o libros en diagramas Mermaid editables para plataformas de e-learning.
- Prototipado rápido de diagramas: generar borradores de diagramas Mermaid a partir de esquemas dibujados a mano, que luego se refinan manualmente.
- Integración en herramientas de documentación: como componente de un flujo que recibe imágenes de diagramas y devuelve bloques Mermaid para Markdown, con validación sintáctica posterior.
- Experimentación en investigación: al ser un modelo pequeño (1,55B) con licencia Apache 2.0, sirve como base para estudiar técnicas de diagram-to-code y ajuste fino en dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de evaluación no están documentados en los artefactos inspeccionados y que los ejemplos de carga son orientativos, no una afirmación de calidad medida.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y codificador visual; se recomienda al menos 6-8 GB de VRAM para uso cómodo.
- VRAM estimada con cuantización GGUF (Q4): aproximadamente 1-1,5 GB para pesos, más overhead; viable en GPUs de 4 GB o superiores.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más en BF16 y en GPUs de 4 GB con cuantización GGUF.
- Opciones de despliegue: transformers (versión que incluya `MiniCPMV4_7ForConditionalGeneration`), llama.cpp/Ollama mediante la variante GGUF, y potencialmente vLLM/TGI si soportan la arquitectura (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM-V 4.7 1B Mermaid Heretic | 1,55B | no disponible | Apache 2.0 | Hugging Face (Safetensors + GGUF) |
| MiniCPM-V base (familia) | variable (1B-8B según versión) | no disponible en esta ficha | según versión | Hugging Face |
| Alternativas especializadas en diagram-to-code | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este checkpoint con alternativas de la misma categoría. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card advierte que los datos de entrenamiento, el procedimiento y los benchmarks no están documentados; no hay evidencia medida de calidad.
- El campo de idioma declara únicamente inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación en la generación de código Mermaid: la propia model card recomienda validar el Mermaid generado antes de usarlo.
- No se documentan sesgos conocidos, pero al ser un modelo derivado de MiniCPM-V podría heredar sesgos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de atribución upstream y de terceros indicados en NOTICE.
- La licencia de la herramienta Heretic es independiente de la del modelo; conviene revisarla si se redistribuye.
- El modelo tiene solo 112 descargas y 0 likes, lo que sugiere escasa validación por parte de la comunidad.
- La longitud de contexto no está documentada, lo que dificulta planificar casos de uso con entradas largas.
- Requiere una versión de Transformers que incluya la arquitectura `MiniCPMV4_7ForConditionalGeneration` (la model card menciona 5.18.0), lo que puede limitar la compatibilidad con entornos existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-gguf
- Colección Mermaid models: https://huggingface.co/collections/Lucasgitguy-co/mermaid-models-6aec32e19fcffdc51361686e
- Dataset de diagramas texto-imagen: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-diagram-text-images
- Dataset de texto original inglés/neerlandés: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-text-en-nl
- Technical report (paper): docs/paper.md (referenciado en la model card)
- PDF del paper: docs/paper.pdf (referenciado en la model card)
- BibTeX: docs/citation.bib (referenciado en la model card)
- Índice de modelos: docs/MODEL_INDEX.md (referenciado en la model card)
- Instrucciones de uso: docs/USAGE.md (referenciado en la model card)
- Estructura de archivos: docs/FILE_STRUCTURE.md (referenciado en la model card)
- Procedencia y reproducibilidad: docs/PROVENANCE.md (referenciado en la model card)
- Historial de versiones: CHANGELOG.md (referenciado en la model card)
