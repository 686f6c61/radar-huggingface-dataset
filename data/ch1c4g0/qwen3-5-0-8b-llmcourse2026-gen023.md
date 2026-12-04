# Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen023

## Resumen

Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen023 es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B desarrollado por el usuario Ch1c4g0 como entrega final del curso "LLM講座2 2026" del laboratorio Matsuo-Iwasawa. El modelo está especializado en generación de respuestas para un sistema de RAG (retrieval-augmented generation) sobre Wikipedia en japonés: recibe una pregunta junto con siete documentos recuperados y devuelve un JSON con la respuesta y el identificador del fragmento que la respalda.

Técnicamente es un modelo de aproximadamente 873 millones de parámetros (0,8B nominales) con la misma arquitectura, configuración, tokenizador y plantilla de chat que el modelo base. El ajuste se realizó mediante LoRA (r=16, alpha=32, dropout=0,05) aplicado a las capas lineales del transformer y posteriormente fusionado en los pesos originales, por lo que el artefacto publicado es un modelo denso estándar sin adaptadores separados.

Su relevancia es acotada pero concreta: demuestra un flujo completo de especialización de un LLM pequeño para una tarea de question answering con citación de fuentes, entrenado íntegramente en Google Colab sin APIs externas ni otros LLM, lo que lo convierte en un ejemplo reproducible de fine-tuning de bajo coste para RAG en japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), misma estructura que el modelo base |
| Parámetros totales | 873.438.784 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el modelo base admite cuantizaciones estándar) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 1,8 GB |
| Modelo base | Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) |
| Pipeline | question-answering |
| Método de ajuste | LoRA (r=16, alpha=32, dropout=0,05), 3 épocas, fusionado en los pesos |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3.5-0.8B original: un transformer denso con las mismas dimensiones, configuración, tokenizador y plantilla de chat. El ajuste consistió en añadir adaptadores LoRA a doce tipos de capas lineales (down_proj, gate_proj, in_proj_a, in_proj_b, in_proj_qkv, in_proj_z, k_proj, o_proj, out_proj, q_proj, up_proj, v_proj) durante 3 épocas, y posteriormente integrar la diferencia aprendida en los pesos originales mediante la suma "peso original + delta LoRA". No se modificó la estructura ni los nombres, formas o tipos de los tensores.

El entrenamiento se realizó sobre 2.372 ejemplos construidos a partir de tres fuentes: JEMHopQA (train, ver1.2), una selección aleatoria de 1.000 preguntas de JSQuAD (JGLUE, v1.3) y 1.710 preguntas multi-salto generadas a partir de auto-wiki-qa mediante reglas de sustitución de cadenas. Todos los ejemplos se reformatearon para incluir siete documentos recuperados y se filtraron para conservar únicamente aquellos en los que el fragmento con la respuesta estaba presente entre los documentos. La salida esperada es un JSON con las claves `answer` y `chunk_id`. Todo el proceso (construcción de datos y entrenamiento) se ejecutó en Google Colab sin uso de APIs externas ni de otros LLM.

## Capacidades

- Generación de respuestas extractivas y abstractivas a preguntas en japonés, condicionadas a un conjunto de documentos recuperados.
- Citación de la fuente: devuelve el identificador del fragmento (`chunk_id`) que respalda la respuesta, en formato JSON estructurado.
- Question answering multi-salto: parte del entrenamiento incluye preguntas que requieren encadenar información de dos artículos de Wikipedia.
- Manejo de hasta siete documentos de contexto por consulta, según el formato de entrenamiento.
- Salida estructurada JSON con dos campos fijos, adecuada para integración en pipelines.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al japonés según la model card (etiqueta `ja`).

## Casos de uso

- Generación de respuestas en un sistema RAG sobre Wikipedia en japonés: el modelo recibe la pregunta y siete fragmentos recuperados y devuelve la respuesta junto con el `chunk_id` de respaldo, que es exactamente la tarea para la que fue entrenado.
- Evaluación de pipelines de recuperación: al devolver el identificador del fragmento usado, permite medir si el retriever ha colocado el pasaje correcto entre los siete documentos de entrada.
- Prototipado educativo de RAG de bajo coste: al ejecutarse en Google Colab y estar basado en un modelo de 0,8B, sirve como referencia reproducible para cursos y talleres sobre fine-tuning y RAG.
- Asistentes de consulta documental interna en japonés: con un índice de documentos propio formateado igual que los fragmentos de entrenamiento, puede responder preguntas citando la fuente.
- Extracción de respuestas estructuradas en pipelines de datos: la salida JSON con `answer` y `chunk_id` facilita el parseo automático y la validación en producción.
- Filtrado y anotación de datasets de QA: puede emplearse para generar respuestas candidatas y su justificación sobre corpus japoneses, que luego se revisan manualmente.
- Demostración de ajuste LoRA fusionado: útil como caso de estudio de cómo especializar un modelo pequeño sin cambiar su arquitectura ni su tokenizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y caché KV.
- VRAM estimada en fp16/bf16: aproximadamente 1,8 GB para pesos.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,9 GB; en 4 bits: aproximadamente 0,5 GB (estimaciones teóricas a partir de los 873 millones de parámetros; no verificadas con este artefacto concreto).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 (RTX 3060, RTX 4060, RTX 4070 y superiores), y en tarjetas de 4-6 GB con cuantización.
- GPU recomendadas para producción: A100, H100 o L4 para despliegues con concurrencia; RTX 4090 para desarrollo y pruebas.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), transformers con PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un modelo de 0,8B se espera baja latencia en GPU modernas, pero no hay mediciones publicadas para este artefacto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen023 | 873 M | no disponible | QA con citación sobre Wikipedia en japonés | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Otros ajustes del mismo curso (gen*) | ~0,8 B | no disponible | QA RAG en japonés | Apache 2.0 (presumible) | Hugging Face |

La comparación cuantitativa con el modelo base u otros ajustes del curso no está disponible, ya que no se han publicado métricas de rendimiento para este artefacto.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para la tarea de QA con siete documentos de entrada y salida JSON; su uso fuera de ese formato puede degradar gravemente la calidad.
- Idioma limitado al japonés: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Riesgo de alucinación: aunque el entrenamiento filtra ejemplos donde la respuesta está en los documentos, el modelo puede generar respuestas no respaldadas por los fragmentos proporcionados.
- El `chunk_id` devuelto puede ser incorrecto; no debe tratarse como garantía de fidelidad sin validación adicional.
- El filtrado de datos de entrenamiento exige que la respuesta esté entre los siete documentos, lo que puede introducir sesgo hacia preguntas "respondibles" y reducir el rendimiento en consultas sin respuesta en el contexto.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento derivan de JEMHopQA, JSQuAD y auto-wiki-qa, todos bajo CC BY-SA 4.0, y de Wikipedia en japonés (CC BY-SA 4.0); conviene revisar las obligaciones de atribución y compartir-igual si se redistribuyen derivados de esos datos.
- Entrenado en Google Colab con 2.372 ejemplos y 3 épocas: el volumen de datos es reducido y el riesgo de sobreajuste a la distribución del conjunto de entrenamiento es real.
- No se documentan evaluaciones de sesgo, toxicidad ni robustez.
- El repositorio tiene 30 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen023
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JGLUE (incluye JSQuAD): https://github.com/yahoojapan/JGLUE
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset del curso (chunks de Wikipedia en japonés): https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Wikipedia en japonés: https://ja.wikipedia.org/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
