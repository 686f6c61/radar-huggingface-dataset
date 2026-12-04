# Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen025

## Resumen

Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen025 es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B (Alibaba Cloud, licencia Apache 2.0) orientado a generacion de respuestas en un pipeline de RAG sobre Wikipedia en japones. Lo desarrolla el usuario Ch1c4g0 en el contexto del curso "LLM講座2 2026" del laboratorio Matsuo-Iwasawa, como entrega para una competicion de RAG con Wikipedia. El modelo resuelve una tarea muy concreta: recibe una pregunta y hasta siete fragmentos de documentacion recuperados, y devuelve un JSON con la respuesta y el identificador del fragmento que la respalda.

Tecnicamente es un transformer decoder-only de 873 millones de parametros (0,87B), derivado de Qwen3.5-0.8B, al que se le han aplicado tres ajustes LoRA independientes sobre el mismo modelo base y posteriormente se han promediado sus pesos (model averaging o soup) en float32. El resultado se ha fusionado con los pesos originales, sin entrenamiento adicional tras el promedio. La ventana de contexto, la tokenizacion y la plantilla de chat son identicas a las del modelo base.

Su relevancia es acotada pero clara: es un ejemplo reproducible de ajuste fino de bajo coste (todo el entrenamiento se hizo en Google Colab, sin APIs externas ni otros LLM) para una tarea de question answering con citacion de fuentes, un patron cada vez mas comun en sistemas RAG de produccion. Su limitacion principal es que solo esta entrenado y evaluado para japones y para el formato de salida especifico del curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B) |
| Parametros totales | 873.438.784 (~0,87B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 1,8 GB) |

## Arquitectura y entrenamiento

El modelo conserva integramente la arquitectura, config, tokenizador, plantilla de chat y nombres, formas y tipos de los pesos del Qwen3.5-0.8B original. La unica modificacion afecta a 186 tensores (las capas lineales donde el ajuste LoRA introdujo diferencias): esos pesos se promediaron con proporciones 0,375 / 0,375 / 0,25 entre tres modelos derivados, calculando en float32 y devolviendo despues al tipo original. El resto de pesos son identicos entre los tres modelos y se reutilizan sin cambios.

Los tres modelos promediados se entrenaron con LoRA sobre el mismo base: gen022 (2 epocas, learning rate 5e-05, 1.280 ejemplos, partiendo de otro ajuste previo, gen015), gen023 (3 epocas, lr 1e-4, 2.372 ejemplos) y gen020 (3 epocas, lr 1e-4, 1.889 ejemplos). Los datos de entrenamiento combinan JEMHopQA (train, ver1.2), 1.000 preguntas muestreadas de JSQuAD (JGLUE, v1.3) y 1.710 preguntas multi-salto construidas a partir de auto-wiki-qa mediante reglas de sustitucion de cadenas, todas con licencia CC BY-SA 4.0. Cada ejemplo se reformateo al esquema JSON de salida `{"answer": ..., "chunk_id": ...}` y se filtro para conservar solo preguntas cuya respuesta estuviera presente en los fragmentos recuperados (5 o 7 fragmentos, segun el modelo). Todo el proceso se ejecuto en Google Colab sin APIs externas ni otros LLM.

## Capacidades

- Generacion de respuestas extractivas y abstractivas en japones a partir de contexto recuperado.
- Question answering con citacion: devuelve el identificador del fragmento (`chunk_id`) que respalda la respuesta, lo que facilita la verificabilidad.
- Razonamiento multi-salto limitado: parte del entrenamiento incluye preguntas que requieren encadenar dos articulos de Wikipedia.
- Manejo de hasta siete fragmentos de documentacion como contexto de entrada.
- Salida estructurada en JSON con el esquema fijo `{"answer": ..., "chunk_id": ...}`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue limitada al japones segun la model card.

## Casos de uso

- Generacion de respuestas en pipelines RAG sobre Wikipedia en japones: el modelo esta entrenado exactamente para recibir una pregunta y hasta siete fragmentos y devolver respuesta con `chunk_id`, por lo que encaja sin adaptacion en un retriever + generator clasico.
- Sistemas de QA con trazabilidad de fuentes: al emitir el identificador del fragmento de respaldo, permite mostrar al usuario de donde sale cada respuesta y auditar el origen.
- Preguntas multi-salto en dominios enciclopedicos: el entrenamiento con preguntas encadenadas de auto-wiki-qa le permite resolver consultas que requieren combinar informacion de dos articulos.
- Prototipado rapido en entornos con recursos limitados: con menos de 1B de parametros y 1,8 GB de pesos, se puede desplegar en una sola GPU de consumo para experimentar con arquitecturas RAG.
- Evaluacion de estrategias de recuperacion: al fijar el modelo generador, sirve como componente constante para comparar retrievers y tamanos de contexto (5 frente a 7 fragmentos) en experimentos controlados.
- Docencia y reproduccion de ajustes finos: el flujo completo (LoRA sobre tres variantes, promediado de pesos, entrenamiento en Colab) es un caso practico replicable para cursos de LLM.
- Base para futuros ajustes: su licencia Apache 2.0 y su tamano permiten reentrenarlo o fusionarlo con otras variantes sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 1,8-2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 3-4 GB para contextos moderados.
- En cuantizacion de 8 bits: aproximadamente 1 GB de pesos; en 4 bits, alrededor de 0,5 GB (no se distribuyen variantes GGUF oficiales, habria que generarlas).
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) es suficiente; tambien A100/H100 para despliegues por lotes, aunque estan sobredimensionadas para este tamano.
- Cabe holgadamente en GPU de consumo, incluidas portatiles con 6-8 GB de VRAM.
- Opciones de despliegue: transformers con safetensors, vLLM o TGI para servir en produccion, llama.cpp/Ollama tras conversion a GGUF (no incluida en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| qwen3.5-0.8b-llmcourse2026-gen025 | ~0,87B | no disponible | ja | Apache 2.0 | RAG QA con citacion (fine-tune) |
| Qwen/Qwen3.5-0.8B (base) | ~0,87B | no disponible | multilingue | Apache 2.0 | Modelo generalista |
| Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen020 | ~0,87B | no disponible | ja | Apache 2.0 | Variante individual promediada en este modelo |
| Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen023 | ~0,87B | no disponible | ja | Apache 2.0 | Variante individual promediada en este modelo |

Comparado con el modelo base, este ajuste sacrifica generalidad a cambio de un formato de salida JSON estricto y de un sesgo hacia japones y hacia QA sobre Wikipedia. Frente a las variantes individuales (gen020, gen023), el promediado de pesos busca reducir la varianza entre entrenamientos y mejorar la robustez, aunque no se publican metricas que lo confirmen.

## Limitaciones y advertencias

- Entrenado exclusivamente para japones; su rendimiento en castellano u otros idiomas no esta validado y probablemente sea deficiente.
- Formato de salida rigido: espera una pregunta y hasta siete fragmentos y devuelve `{"answer": ..., "chunk_id": ...}`; usos fuera de ese esquema pueden producir salidas malformadas.
- Riesgo de alucinacion: aunque el entrenamiento filtro preguntas sin respaldo en los fragmentos, el modelo puede generar respuestas no sustentadas o citar un `chunk_id` incorrecto.
- Sesgos derivados de los datos: JEMHopQA, JSQuAD y auto-wiki-qa provienen de Wikipedia en japones y heredan sus sesgos de cobertura y sesgo editorial.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento son CC BY-SA 4.0; conviene revisar las obligaciones de atribucion si se redistribuye el modelo o derivados.
- No se documentan variantes cuantizadas oficiales ni soporte verificado en vLLM, llama.cpp u Ollama; habria que validar el despliegue.
- Modelo de 0,87B: capacidad de razonamiento y conocimiento factual limitada en comparacion con modelos de mayor tamano, incluso dentro de tareas RAG.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen025
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante gen022: https://huggingface.co/Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen022
- Variante gen023: https://huggingface.co/Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen023
- Variante gen020: https://huggingface.co/Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen020
- Variante gen015: https://huggingface.co/Ch1c4g0/qwen3.5-0.8b-llmcourse2026-gen015
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset JGLUE (JSQuAD): https://github.com/yahoojapan/JGLUE
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Datos del curso (chunks de Wikipedia): https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Wikipedia en japones: https://ja.wikipedia.org/
