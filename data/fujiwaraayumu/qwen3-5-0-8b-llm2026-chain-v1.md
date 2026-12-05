# FujiwaraAyumu/qwen3.5-0.8b-llm2026-chain-v1

## Resumen

qwen3.5-0.8b-llm2026-chain-v1 es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario FujiwaraAyumu para el proyecto final del curso "LLM講座2 2026". No es un modelo de generación de respuestas: es un modelo auxiliar de recuperación (denominado "modelo cadena" o "鎖モデル") que, a partir de una pregunta y de los documentos recuperados por un buscador, emite en JSON el siguiente artículo a consultar y la subpregunta que hay que resolver en él. Su función es orquestar la navegación multi-salto sobre la Wikipedia japonesa dentro de un pipeline RAG.

El modelo parte del checkpoint base Qwen3.5-0.8B (revisión 2fc06364715b967f1860aea9cf38778875588b17, licencia Apache-2.0) y se entrenó a continuación de un modelo de generación de respuestas previo del mismo autor (qwen3.5-0.8b-llm2026-sft-v4). El entrenamiento afectó únicamente a las 24 capas del transformer y a la normalización final; los pesos de visión, los embeddings de vocabulario, los pesos MTP, la configuración, el tokenizer y la plantilla de chat permanecen idénticos al original.

Con 873.438.784 parámetros reales (según safetensors) y un repositorio de 1,8 GB, es un modelo de escala pequeña, pensado para ejecutarse en hardware modesto y para una tarea muy acotada: la selección del siguiente paso de búsqueda. Su relevancia actual radica en que ejemplifica una tendencia práctica de la IA open source: especializar modelos pequeños en subtareas de agentes de recuperación en lugar de emplear un único modelo grande para todo el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), con capas de visión y pesos MTP heredados del modelo base; no disponible el detalle exacto de atención |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, del que se reentrenaron solo las 24 capas y la normalización final mediante SFT completo (sin LoRA). Los embeddings de vocabulario compartidos con la capa de salida, los pesos de visión, los pesos MTP y toda la configuración estructural (config, tokenizer, chat template) se conservan del modelo base. La tarea de entrenamiento es la predicción de un objeto JSON con el siguiente artículo a consultar y la subpregunta asociada, calculando la pérdida únicamente sobre la parte de salida.

Los datos de entrenamiento son mecánicos y derivados de cuatro fuentes: pares de preguntas de cl-nagoya/auto-wiki-qa combinados en preguntas multi-salto y en preguntas de comparación de años; preguntas de comparación generadas a partir de los fragmentos iniciales de la colección de chunks de Wikipedia japonesa proporcionada; y tripletas de JEMHopQA transformadas en el par (artículo siguiente, pregunta de forma fija). Las entradas combinaban entre 4 y 10 documentos recuperados por el buscador y el reranker del curso, más los títulos de artículo candidatos. El conjunto final consta de 2760 filas, con learning rate 1e-05, 2 épocas y actualización cada 16 filas. No se menciona RLHF ni DPO.

## Capacidades

- Emisión de JSON estructurado con el siguiente artículo a consultar y la subpregunta a resolver en él, a partir de una pregunta y de un conjunto de documentos recuperados.
- Navegación multi-salto sobre Wikipedia japonesa dentro de un pipeline RAG: encadena consultas sucesivas hasta agotar la cadena de razonamiento.
- Selección del siguiente artículo entre los títulos candidatos presentes en los documentos y en la pregunta.
- Generación de subpreguntas de forma fija para comparación de años entre dos artículos.
- Manejo de preguntas de comparación y de preguntas que requieren seguir enlaces entre artículos.
- Capacidad multilingüe limitada al japonés (idioma declarado en la model card).
- No está diseñado para generar respuestas finales al usuario; su salida se consume exclusivamente en la etapa de búsqueda.

## Casos de uso

- Orquestación de un RAG multi-salto sobre Wikipedia japonesa: el modelo recibe la pregunta del usuario y los fragmentos recuperados, y devuelve el siguiente artículo y la subpregunta; el pipeline repite la operación hasta obtener la evidencia necesaria para que un modelo de generación responda.
- Desambiguación de entidades en consultas encadenadas: cuando la pregunta menciona varias entidades y la primera recuperación es ambigua, el modelo selecciona el artículo correcto entre los candidatos presentes en los documentos y formula la subpregunta específica.
- Preguntas comparativas entre dos entidades (por ejemplo, años de fundación de dos organizaciones): el modelo emite las dos subpreguntas y los dos títulos de artículo que hay que consultar para extraer cada dato.
- Enrutado de consultas en asistentes documentales: integrado como primer paso de un agente, decide qué artículo consultar a continuación y evita recuperaciones redundantes.
- Evaluación y depuración de pipelines de recuperación: al ser un modelo pequeño y determinista en su formato de salida, sirve para medir la calidad de la etapa de búsqueda de forma aislada de la generación.
- Prototipado de agentes de búsqueda en hardware de consumo: con menos de 900 millones de parámetros, permite iterar sobre la lógica de encadenamiento sin depender de infraestructura de GPU de gran escala.
- Filtrado de candidatos en sistemas de QA sobre corpus japoneses: el JSON de salida puede validarse y usarse como señal para decidir si continuar la cadena o detenerla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,8-2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 3-4 GB para contextos moderados.
- Cuantización a 8 bits: en torno a 1 GB de pesos; a 4 bits, en torno a 0,5-0,6 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente; en datacenter, A100 o H100 no son necesarias para este tamaño.
- Cabe holgadamente en GPU consumer, incluida la gama de entrada con 8 GB.
- Opciones de despliegue: transformers con safetensors (formato publicado); vLLM, llama.cpp, Ollama o TGI requerirían conversión o cuantización previa, no publicadas por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3.5-0.8b-llm2026-chain-v1 | 873 M | No disponible | Apache-2.0 | Hugging Face (74 descargas) | Especializado en selección del siguiente paso de búsqueda; solo japonés |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | No disponible | Apache-2.0 | Hugging Face | Modelo generalista del que deriva; no especializado en encadenamiento |
| qwen3.5-0.8b-llm2026-sft-v4 | No disponible | No disponible | No disponible (repo privado) | Privado | Modelo de generación de respuestas del mismo autor; el chain-v1 se entrenó a partir de él |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: su salida es un JSON de enrutado de búsqueda y no debe usarse para generar respuestas al usuario final.
- Entrenado exclusivamente en japonés; no se garantiza un comportamiento correcto en otros idiomas.
- Depende del formato exacto de entrada (documentos recuperados y títulos candidatos) y del esquema JSON esperado; cambios en el pipeline pueden degradar su salida.
- Riesgo de alucinación en los títulos de artículo emitidos si no aparecen en los documentos de entrada, aunque el diseño del entrenamiento mitiga parcialmente este caso.
- Los datos de entrenamiento derivan de Wikipedia japonesa (CC BY-SA 4.0) y de JEMHopQA; pueden arrastrar sesgos de cobertura y de sesgo de género o geográfico del corpus.
- El modelo se entrenó a partir de un checkpoint privado del mismo autor, lo que limita la reproducibilidad completa del proceso.
- No hay resultados de benchmarks publicados ni versiones cuantizadas oficiales; el rendimiento en producción debe validarse empíricamente.
- Licencia Apache-2.0 permite uso comercial, pero la licencia de los datos de entrenamiento (CC BY-SA 4.0) puede imponer obligaciones de atribución y compartir-igual sobre derivados del corpus.
- Con 74 descargas y 0 likes, es un artefacto de curso con escasa validación externa; no se recomienda para producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FujiwaraAyumu/qwen3.5-0.8b-llm2026-chain-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Modelo de generación previo (privado): https://huggingface.co/FujiwaraAyumu/qwen3.5-0.8b-llm2026-sft-v4
