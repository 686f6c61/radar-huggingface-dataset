# BH-Language-AI/bs-qwen35-9b-mt-v01

## Resumen

BS-QWEN35-9B-MT-v01 es un adaptador LoRA de traducción bidireccional bosnio↔inglés desarrollado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B (Apache-2.0). Se trata del primer modelo de la colección BH-Translate, una línea orientada a cubrir las necesidades lingüísticas del bosnio, una lengua con recursos limitados en el ecosistema de modelos abiertos. El adaptador se entrena sobre 60.000 pares de traducción extraídos de OPUS-100 y resuelve el problema de la baja calidad de traducción automática para bosnio en modelos generalistas.

El modelo no es un modelo completo, sino un adaptador PEFT (LoRA r16, α32) que debe cargarse sobre el modelo base Qwen3.5-9B. El repositorio ocupa únicamente 0,1 GB, lo que refleja que solo contiene los pesos del adaptador y no los del modelo base. Requiere el tokenizador y el processor del modelo base para funcionar correctamente.

Su relevancia actual radica en que demuestra que un ajuste fino ligero (una época, 7.500 pasos, ~1,5 horas en LUMI-G MI250X) puede especializar un modelo grande de 9B en una tarea concreta de traducción con un coste computacional muy bajo. La licencia Apache-2.0 facilita su uso comercial, aunque los datos de entrenamiento tienen licencias mixtas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r16, α32) sobre transformer Qwen3.5-9B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (el autor menciona merge + Q8 como trabajo futuro) |
| Idiomas soportados | bs (bosnio), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B (revisión c20223623576), un transformer de 9.000 millones de parámetros. El ajuste fino emplea LoRA con rango 16 y alpha 32, tasa de aprendizaje 2e-5, una época, empaquetado de secuencias y 7.500 pasos de entrenamiento ejecutados en hardware LUMI-G MI250X durante aproximadamente 1,5 horas. No se menciona el uso de RLHF ni DPO; el entrenamiento es supervisado sobre pares de traducción.

Los datos provienen del dataset bs-lang-mt-enbs-v01, derivado de OPUS-100 en el par bs-en, con 895.000 pares limpiados de los cuales se usaron 60.000. La pérdida de entrenamiento fue de 1,02 y la de validación de 1,10, con una brecha de 0,08 que el autor interpreta como ausencia de sobreajuste. El modelo requiere desactivar el modo de razonamiento (thinking OFF) durante la inferencia, ya que de lo contrario el modelo base razona en inglés en lugar de traducir, y exige cadenas de parada para evitar que genere turnos de diálogo adicionales.

## Capacidades

- Traducción bidireccional bosnio↔inglés (en→bs y bs→en).
- Generación de texto conversacional heredada del modelo base Qwen3.5-9B.
- Soporte de plantilla de chat mediante `apply_chat_template` con `enable_thinking=False`.
- Capacidad multimodal potencial heredada del base (el código de ejemplo usa `AutoModelForImageTextToText` y `AutoProcessor`), aunque el adaptador está especializado en traducción de texto.
- No se documentan capacidades de tool calling, agentes ni multi-step reasoning específicas para este adaptador.
- Capacidades multilingües limitadas a bs y en; el resto de idiomas del base no se han evaluado tras el ajuste.

## Casos de uso

- Traducción de subtítulos y contenido audiovisual: el modelo se entrenó predominantemente con estilo de subtítulos de OPUS-100, por lo que es adecuado para traducir diálogos breves y coloquiales entre bosnio e inglés en plataformas de vídeo o localización.
- Localización de documentación técnica y software: integrado en pipelines de CI/CD para traducir cadenas de interfaz y documentación de inglés a bosnio, aprovechando que el adaptador es ligero y puede servirse junto al base.
- Atención al cliente en bosnio: desplegado sobre el base Qwen3.5-9B, permite responder consultas de usuarios bosnios traduciendo internamente al inglés o generando respuestas directas, con la ventaja de un modelo de 9B que cabe en GPUs de gama alta de consumo.
- Investigación lingüística sobre bosnio: sirve como punto de partida para estudiar la calidad de traducción automática en una lengua de bajos recursos y para construir conjuntos de evaluación dorados (golden sets) que el autor tiene planificados.
- Generación de corpus paralelos: puede producir traducciones alineadas inglés-bosnio para aumentar datos de entrenamiento de otros sistemas, con la cautela de que la calidad en bs→en es notablemente inferior.
- Prototipado rápido de sistemas de traducción: al ser un adaptador LoRA de 0,1 GB, se puede cargar y descargar rápidamente en entornos de experimentación sin necesidad de almacenar un modelo completo adicional.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test OPUS-100 (1.966 pares, held-out), con thinking OFF y corte en `\nuser`, métrica chrF++:

| Dirección | chrF++ |
|---|---|
| en→bs | 35,5 |
| bs→en | 19,3 |

El autor advierte que las referencias de OPUS-100 son ruidosas (desalineaciones y presencia de ekavica en las referencias en→bs mientras el modelo produce ijekavica), por lo que los valores son una cota inferior y no una afirmación de estado del arte. No se reporta BLEU porque sacrebleu 2.6.0 `corpus_bleu` devuelve 0,0 incluso para frases idénticas (bug de esa versión). La evaluación externa limpia (Flores/Tatoeba) está bloqueada por acceso restringido en el Hub. No se ha publicado comparación con el modelo base en el mismo test.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB; el modelo base Qwen3.5-9B requiere aproximadamente 18 GB en bf16 para inferencia.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de consumo con al menos 24 GB (RTX 3090, RTX 4090) para el base en bf16; con cuantización a 8 bits o 4 bits podría caber en GPUs de 16 GB o menos, aunque el autor no ha publicado todavía la versión merge + Q8.
- Cabe en GPU de consumo: sí, el base de 9B en bf16 cabe en RTX 4090 (24 GB) y en RTX 3090; en cuantización Q4 podría caber en 12-16 GB.
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card), vLLM o TGI tras fusionar el adaptador con el base (merge), llama.cpp/Ollama tras conversión a GGUF (no disponible todavía).
- Latencia y throughput: no disponibles. El entrenamiento se realizó en MI250X, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BS-QWEN35-9B-MT-v01 | 9B (base) + LoRA | no disponible | Traducción bs↔en | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Modelos NLLB de Meta | 600M–54B | 512 tokens aprox. | Traducción multilingüe | CC-BY-NC (mayoría) | Hugging Face |
| Helsinki-NLP opus-mt-en-bs | ~77M | 512 tokens aprox. | Traducción específica | Apache-2.0/CC-BY | Hugging Face |

No se dispone de datos de rendimiento comparativos publicados entre este adaptador y las alternativas en la información proporcionada. La comparación con NLLB y opus-mt es orientativa por categoría de tarea, no por resultados medidos.

## Limitaciones y advertencias

- El estilo de subtítulos domina el entrenamiento; textos largos o especializados rinden peor (el autor lo sitúa en una fase 2).
- La calidad en bs→en (chrF++ 19,3) es sustancialmente inferior a en→bs (35,5), lo que limita su uso en esa dirección.
- Es solo un adaptador LoRA: requiere cargar el modelo base Qwen3.5-9B y su processor; no funciona de forma autónoma.
- Sin `enable_thinking=False`, el modelo razona en inglés en lugar de traducir; sin cadenas de parada, inventa turnos de diálogo adicionales.
- Los datos de entrenamiento tienen licencias mixtas de los corpus originales de OPUS, por lo que el autor los restringe a investigación; la licencia Apache-2.0 del adaptador no exime de revisar las licencias de los datos.
- Las referencias de evaluación de OPUS-100 son ruidosas, por lo que las métricas son una cota inferior.
- No se ha publicado comparación con el modelo base en el mismo test, ni evaluación en Flores/Tatoeba (bloqueada).
- Riesgo de alucinación y de deriva conversacional si no se aplican las cadenas de parada recomendadas.
- Los espejos en GitCode/AtomGit pueden no estar actualizados (correcciones como el tokenizador del 2026-12-05 podrían faltar).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-mt-v01
- Colección BH-Translate: https://huggingface.co/collections/BH-Language-AI/bh-translate
- Dataset de entrenamiento: https://huggingface.co/datasets/BH-Language-AI/bs-lang-mt-enbs-v01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmark GUI-grounding (cua): https://doi.org/10.5281/zenodo.24732632
- Repositorio cua: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas (gama-mandate): https://doi.org/10.5281/zenodo.24732646
