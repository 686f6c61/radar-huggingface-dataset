# mradermacher/tau-1.8B-GGUF

## Resumen

tau-1.8B es un modelo de lenguaje de 1.836.828.672 parámetros (aproximadamente 1,8 mil millones) desarrollado por M4-ai. Esta ficha corresponde a la versión cuantizada en formato GGUF publicada por mradermacher, que facilita su ejecución en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo está orientado a conversación y fue entrenado sobre el dataset Locutusque/UltraTextbooks-2.0, con soporte para inglés y chino.

La relevancia de esta publicación radica en que ofrece cuantizaciones estáticas en múltiples niveles de precisión (desde Q2_K hasta f16), lo que permite desplegar el modelo en equipos con recursos limitados de VRAM o RAM. La licencia tongyi-qianwen-research, heredada del modelo base Qwen1.5-0.5B (según el enlace de licencia de la model card), restringe el uso comercial y debe revisarse antes de cualquier despliegue productivo.

No se dispone de información detallada sobre la arquitectura interna, la longitud de contexto ni los datos de entrenamiento del modelo original M4-ai/tau-1.8B en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 1.836.828.672 (aproximadamente 1,8B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | tongyi-qianwen-research (etiquetada como "other") |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base está en formato transformers |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la documentación disponible. Los metadatos indican que el modelo base es M4-ai/tau-1.8B y que fue entrenado sobre el dataset Locutusque/UltraTextbooks-2.0, pero no se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La model card de esta publicación se limita a documentar el proceso de cuantización estática en formato GGUF realizada por mradermacher, incluyendo una tabla de variantes con sus tamaños en GB. Se menciona además la disponibilidad de cuantizaciones ponderadas/imatrix en un repositorio separado (mradermacher/tau-1.8B-i1-GGUF), que suelen ofrecer mejor calidad que las cuantizaciones estáticas de tamaño similar.

## Capacidades

- Generación de texto conversacional en inglés y chino, según los idiomas declarados en los metadatos.
- No se documentan capacidades específicas de razonamiento avanzado, código, matemáticas o visión en la información disponible.
- No se menciona soporte de tool calling ni function calling.
- No se menciona soporte para agentes o razonamiento multi-paso.
- No se documentan modos especiales como thinking mode, visión o audio.
- El modelo está etiquetado como "conversational", lo que sugiere un ajuste orientado a diálogo.

## Casos de uso

- Chat conversacional ligero en local: el modelo puede ejecutarse en equipos de consumo gracias a las cuantizaciones de 0,9 a 2,1 GB, siendo adecuado para asistentes personales o prototipos de chatbot en inglés y chino.
- Despliegue en dispositivos con recursos limitados: las variantes Q2_K (0,9 GB) y Q3_K_S (1,1 GB) permiten ejecutar el modelo en Raspberry Pi, portátiles sin GPU dedicada o entornos con poca RAM.
- Evaluación de modelos pequeños en investigación: útil como baseline de 1,8B parámetros para comparar técnicas de cuantización (Q4_K_M frente a Q8_0, por ejemplo) en tareas de perplejidad y generación.
- Prototipado rápido con llama.cpp u Ollama: al estar en formato GGUF, se integra directamente en flujos de trabajo locales sin necesidad de infraestructura GPU.
- Generación de texto en inglés y chino para aplicaciones bilingües sencillas: traducción básica o generación de contenido en ambos idiomas dentro de las limitaciones de un modelo de 1,8B.
- Filtrado o clasificación de texto en pipelines ligeros: aunque no se documenta fine-tuning específico, el modelo puede emplearse para tareas de generación corta en entornos con restricciones de cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: aproximadamente 1 GB para Q2_K, 1,3 GB para Q4_K_M, 2,1 GB para Q8_0 y 3,8 GB para f16 (tamaños de archivo en disco; la VRAM real depende del contexto y del backend).
- GPU recomendadas: no se especifican; por el tamaño del modelo, cualquier GPU con 4 GB o más de VRAM puede ejecutar las cuantizaciones de menor precisión.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, así como en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (LM Studio, kobold.cpp, entre otros). No se menciona compatibilidad con vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparativa rigurosa. Como referencia estructural, se puede comparar con otros modelos de tamaño similar en formato GGUF:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| tau-1.8B (esta ficha) | 1,8B | no disponible | tongyi-qianwen-research | GGUF |
| Qwen1.5-0.5B | 0,5B | no disponible en esta ficha | tongyi-qianwen-research | GGUF disponible |
| Modelos de 1-2B en GGUF (genéricos) | 1-2B | variable | variable | GGUF |

No se han encontrado en la información proporcionada comparativas directas con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación; al ser un modelo pequeño entrenado sobre un dataset específico (UltraTextbooks-2.0), es probable que presente sesgos heredados de dichos datos, pero no se documentan.
- Riesgo de alucinación: inherente a modelos de 1,8B parámetros; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: solo se declaran inglés y chino; no hay información sobre la longitud de contexto soportada, lo que impide garantizar ventanas largas.
- Restricciones de licencia: la licencia tongyi-qianwen-research (heredada de Qwen1.5-0.5B según el enlace de la model card) es una licencia de investigación; debe revisarse antes de cualquier uso comercial.
- Caveats para producción: la ausencia de benchmarks, de documentación sobre arquitectura y de información sobre contexto hace que este modelo no sea recomendable para producción sin una evaluación previa propia. Las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan la calidad de forma notable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/tau-1.8B-GGUF
- Modelo base: https://huggingface.co/M4-ai/tau-1.8B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/tau-1.8B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#tau-1.8B-GGUF
- Enlace de licencia: https://huggingface.co/Qwen/Qwen1.5-0.5B/blob/main/LICENSE
- Dataset de entrenamiento: Locutusque/UltraTextbooks-2.0 (referenciado en metadatos)
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes del cuantizador: https://huggingface.co/mradermacher/model_requests
