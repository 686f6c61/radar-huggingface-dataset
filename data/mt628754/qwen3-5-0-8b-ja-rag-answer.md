# mt628754/qwen3.5-0.8b-ja-rag-answer

## Resumen

qwen3.5-0.8b-ja-rag-answer es un modelo derivado de Qwen/Qwen3.5-0.8B, publicado por el usuario mt628754, especializado en la generación de respuestas dentro de un pipeline de RAG (retrieval-augmented generation) en japonés. El modelo recibe una pregunta junto con los documentos recuperados y produce una respuesta corta acompañada de los identificadores de los documentos que respaldan esa respuesta, todo ello en formato JSON. Resuelve, por tanto, el paso final de un sistema RAG: la síntesis de una contestación fundamentada y trazable.

Técnicamente se trata de un ajuste fino mediante LoRA sobre el modelo base, en el que se entrenaron 13 componentes independientes y se fusionaron después por media de pesos (weight averaging), diferenciando los pesos de atención y los de las capas MLP. El resultado es un checkpoint completo de aproximadamente 873 millones de parámetros, con licencia Apache-2.0 y un tamaño de repositorio de 3,5 GB.

Su relevancia es acotada pero específica: ofrece un modelo pequeño, de menos de mil millones de parámetros, optimizado para una tarea concreta de question answering sobre contexto recuperado en japonés, lo que permite desplegarlo en hardware modesto. No obstante, se trata de un modelo de nicho con muy poca difusión (8 descargas y ninguna interacción en el momento de la consulta) y sin datos de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5; pipeline image-text-to-text) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (longitud máxima de entrada durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors sin cuantizar) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 873 millones de parámetros. El ajuste se realizó con LoRA, entrenando 13 componentes con configuraciones heterogéneas: r=16 o r=64, con alpha igual al doble de r, tasas de aprendizaje de 2e-04 y entre 1 y 3 épocas según el componente. Posteriormente se aplicó media de pesos para integrar los componentes en un único checkpoint: los pesos de atención promedian cuatro componentes ligeros (r=16, 1 época) entrenados sobre los conjuntos B y C, mientras que los pesos de las capas MLP promedian nueve componentes más intensivos (r=64 o 3 épocas) entrenados sobre los conjuntos A, B, C, D y E.

Los datos de entrenamiento combinan cinco corpus: JSQuAD, NIILC y JEMHopQA junto con preguntas comparativas sintéticas generadas con el propio Qwen3.5-0.8B (conjunto A); la incorporación de TyDi QA en japonés (conjunto B); filas adicionales derivadas de párrafos de TyDi QA (conjunto C); preguntas de dos saltos construidas a partir de auto-wiki-qa con contextos recuperados mediante un sistema de recuperación con reordenación (conjunto D); y las mismas preguntas del conjunto D pero con contextos recuperados mediante el título del siguiente artículo a consultar (conjunto E). El formato de entrenamiento es siempre el mismo: pregunta más documentos recuperados como entrada, y respuesta breve más números de los documentos de respaldo como salida en JSON. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generación de respuestas cortas a preguntas en japonés a partir de documentos de contexto recuperados.
- Salida estructurada en JSON con la respuesta y los identificadores de los documentos que la fundamentan, lo que facilita la trazabilidad y la citación.
- Question answering extractivo y de dos saltos (preguntas que requieren combinar información de varios documentos).
- Manejo de contextos de hasta 8192 tokens, adecuado para concatenar varios fragmentos recuperados.
- Capacidad de generación de texto conversacional heredada del modelo base (pipeline text-generation).
- Soporte declarado de image-text-to-text por la clase de transformers utilizada, aunque no se documentan capacidades de visión específicas en la model card.
- No se documenta soporte explícito de tool calling ni de razonamiento agéntico multi-paso más allá de las preguntas de dos saltos del entrenamiento.

## Casos de uso

- Atención al cliente en japonés sobre base documental: el modelo recibe la consulta del usuario junto con los fragmentos recuperados de un manual o FAQ y devuelve una respuesta breve con las referencias de los documentos usados, lo que permite mostrar citas al usuario y auditar la respuesta.
- Asistentes de búsqueda interna corporativa: integrado al final de un pipeline RAG, sintetiza la respuesta a partir de los resultados de un buscador semántico sobre documentación interna en japonés, aprovechando su ventana de 8192 tokens para concatenar varios fragmentos.
- Preguntas de dos saltos sobre Wikipedia japonesa: el modelo fue entrenado específicamente con preguntas que requieren combinar información de dos artículos, por lo que encaja en asistentes de consulta enciclopédica con recuperación multi-documento.
- Verificación de respuestas con trazabilidad: al devolver los números de los documentos de respaldo en JSON, es adecuado para sistemas que necesitan mostrar la fuente de cada afirmación, por ejemplo en entornos regulados o de compliance.
- Despliegue en hardware modesto: con menos de mil millones de parámetros, puede ejecutarse en una única GPU de consumo o incluso en CPU con cuantización, lo que lo hace apto para prototipos y entornos con recursos limitados.
- Evaluación de pipelines de recuperación: como la salida incluye los documentos citados, puede usarse para medir la calidad del recuperador comparando los documentos referenciados con los relevantes esperados.
- Generación de respuestas extractivas en dominios especializados en japonés: con un ajuste adicional o mediante prompting, puede adaptarse a dominios como normativa, documentación técnica o atención sanitaria, siempre que se disponga de corpus de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 1,8-2 GB para los pesos, más memoria para el contexto de hasta 8192 tokens; en la práctica, unos 4-6 GB con overhead.
- En cuantización de 8 bits: aproximadamente 1 GB de pesos; en 4 bits: en torno a 0,5-0,7 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto largo (RTX 3060/4060, RTX 4070, RTX 4090); A100 o H100 no son necesarias para este tamaño y solo tendrían sentido para servir muchas peticiones en paralelo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más; también en CPU con llama.cpp u Ollama si se generan pesos GGUF.
- Opciones de despliegue: transformers (soporte nativo, tal como indica la model card), vLLM y TGI para serving, y llama.cpp u Ollama si se convierte a GGUF. El tag endpoints_compatible sugiere compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt628754/qwen3.5-0.8b-ja-rag-answer | 873 M | 8192 | RAG QA en japonés con salida JSON y citas | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (modelo base) | 873 M | no disponible | Modelo generalista multilingüe | Apache-2.0 | Hugging Face |
| Modelos QA japoneses de tamaño similar (p. ej. derivados de llm-jp o Swallow) | ~1 B | variable | QA y generación en japonés | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de nicho con muy poca adopción: 8 descargas y 0 likes en el momento de la consulta, sin validación externa ni benchmarks publicados.
- Entrenado exclusivamente para japonés; su rendimiento en otros idiomas, incluido el castellano, no está documentado y probablemente sea deficiente.
- La tarea está muy acotada: espera una pregunta y documentos de contexto y devuelve JSON con respuesta y números de documento; usarlo fuera de ese formato puede producir salidas malformadas.
- Riesgo de alucinación: aunque el entrenamiento busca fundamentar la respuesta en los documentos, no hay garantía de que las citas sean correctas ni de que la respuesta no incluya información ajena al contexto.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Qwen3.5 y de corpus japoneses (Wikipedia, JSQuAD, TyDi QA), puede heredar sesgos de esas fuentes.
- Restricciones de licencia: el modelo es Apache-2.0, pero los datos de entrenamiento incluyen corpus con licencia CC BY-SA 4.0 (NIILC, JSQuAD, JEMHopQA, auto-wiki-qa y fragmentos de Wikipedia japonesa), lo que puede imponer obligaciones de atribución y compartir-al-igual sobre obras derivadas; conviene revisar cada licencia antes de un uso comercial.
- El autor no redistribuye los datasets, solo el modelo integrado.
- No se documentan versiones cuantizadas ni métricas de latencia o throughput, lo que dificulta planificar un despliegue en producción.
- La fecha de creación del repositorio (2026) y la referencia a Qwen3.5 deben tomarse tal como aparecen en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mt628754/qwen3.5-0.8b-ja-rag-answer
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- NIILC QA: https://github.com/mynlp/niilc-qa
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Corpus de chunks de Wikipedia japonesa: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
