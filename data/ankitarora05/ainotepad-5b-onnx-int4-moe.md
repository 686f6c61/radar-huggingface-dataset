# ankitarora05/ainotepad-5b-onnx-int4-moe

## Resumen

aiNotepad AI es un modelo de lenguaje generativo de tipo Mixture of Experts (MoE) con una clase de 5.000 millones de parámetros, desarrollado por Bubble Media Technology y distribuido en Hugging Face bajo el identificador `ainotepad-5b-onnx-int4-moe`. Se trata de una conversión a formato ONNX con cuantización INT4 del modelo base `zenteiq-ai/Dhir-5B-A1.7B`, orientada a inferencia eficiente en entornos locales y empresariales mediante ONNX Runtime.

El modelo se presenta como un sistema multilingüe pensado para aplicaciones de conocimiento empresarial, cargas analíticas, ingeniería de software y flujos de trabajo con aumento de conocimiento mediante RAG (Retrieval-Augmented Generation). Su propuesta central es separar la inferencia neuronal, la gestión de contexto y la integración de conocimiento en capas independientes y extensibles, de modo que la base de conocimiento pueda actualizarse sin reentrenar los parámetros.

La relevancia del modelo radica en su empaquetado: al ser una distribución ONNX INT4 de un MoE de 5B, el repositorio ocupa 3,2 GB y está pensado para despliegue portable en infraestructura heterogénea. No obstante, la model card es fundamentalmente descriptiva y no publica parámetros activos exactos, composición del dataset de entrenamiento ni resultados de benchmarks, por lo que muchas especificaciones quedan marcadas como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer con cómputo condicional |
| Parámetros totales | Clase de 5.000 millones (5B) |
| Parámetros activos | no disponible (modelo base: Dhir-5B-A1.7B, sugiere ~1,7B activos) |
| Longitud de contexto | 32.768 tokens (ventana configurada) |
| Tipos de cuantización | INT4 (pesos) |
| Idiomas soportados | Multilingüe (idiomas concretos no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime: onnxruntime) |

## Arquitectura y entrenamiento

La arquitectura es un Mixture of Experts con enrutamiento condicional de expertos, distribuida como grafo ONNX y con pesos cuantizados a INT4. La model card describe una separación en capas: inferencia neuronal (MoE + ONNX Runtime), gestión de contexto (instrucciones de sistema, historial conversacional, aplicación de la ventana de contexto, presupuesto dinámico de salida), integración de conocimiento (RAG) y control de generación (temperatura, top-k, top-p, penalización de repetición y remuestreo adaptativo acotado).

El modelo base es `zenteiq-ai/Dhir-5B-A1.7B`, del que esta distribución es una conversión cuantizada. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco detalla el número exacto de expertos ni cuántos se activan por token; el sufijo del modelo base sugiere aproximadamente 1,7B parámetros activos, pero no se confirma de forma explícita. La serialización de conversaciones emplea una plantilla de chat basada en Jinja.

## Capacidades

- Generación de texto autoregresiva con estrategias de decodificación configurables (temperatura, top-k, top-p).
- Razonamiento y generación de contenido en múltiples idiomas (orientación multilingüe declarada).
- Soporte de RAG: integración de conocimiento recuperado en el contexto de generación.
- Gestión de conversaciones multi-turno con historial y plantilla de chat Jinja.
- Procesamiento de contextos largos de hasta 32.768 tokens.
- Control de repetición y remuestreo adaptativo acotado para estabilizar la generación.
- Inferencia portable mediante ONNX Runtime en entornos locales, empresariales y distribuidos.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente de conocimiento empresarial con RAG: el modelo puede recibir documentos internos recuperados por un sistema de búsqueda y responder consultas fundamentadas, aprovechando la capa de integración de conocimiento que la model card describe como independiente de los parámetros.
- Atención al cliente automatizada: la ventana de 32.768 tokens permite mantener conversaciones multi-turno largas con historial extenso y contexto de producto sin truncar información relevante.
- Generación y asistencia de código en pipelines locales: al ejecutarse sobre ONNX Runtime con pesos INT4, puede integrarse en entornos de desarrollo con recursos limitados para autocompletado y explicación de código.
- Análisis documental multilingüe: la orientación multilingüe declarada permite resumir, clasificar y extraer información de documentos en varios idiomas dentro de un mismo flujo.
- Despliegue en infraestructura heterogénea: el formato ONNX facilita ejecutar el mismo artefacto en servidores, estaciones de trabajo y entornos de borde sin depender de un stack de inferencia específico de GPU.
- Procesamiento por lotes de cargas analíticas: la cuantización INT4 reduce el consumo de memoria, lo que permite ejecutar tareas de generación y extracción sobre volúmenes moderados de texto en hardware de gama media.
- Prototipado de agentes con recuperación: combinado con un orquestador externo, el modelo puede actuar como generador final en flujos de pregunta-respuesta sobre bases de conocimiento actualizables sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos INT4 y clase de 5B, el artefacto ocupa 3,2 GB en disco; la VRAM necesaria para inferencia depende del runtime y de la caché KV, pero debería situarse en el rango de 4-8 GB para contextos moderados (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamaño, cabría esperar compatibilidad con GPUs de consumo de 8 GB o más, pero el autor no publica requisitos.
- GPU de consumo: probablemente viable en tarjetas con 8 GB o más de VRAM en INT4; sin confirmación oficial.
- Opciones de despliegue: ONNX Runtime es el runtime declarado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| aiNotepad 5B ONNX INT4 MoE | 5B (MoE) | 32.768 | ONNX INT4 | Apache 2.0 | Distribución cuantizada de Dhir-5B-A1.7B |
| Dhir-5B-A1.7B (base) | 5B (MoE, ~1,7B activos) | no disponible | safetensors | no disponible | Modelo original de zenteiq-ai |
| Alternativas de 5-7B densas | 5-7B | variable | safetensors/GGUF | variable | No se dispone de comparación de rendimiento publicada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card no publica resultados de benchmarks, por lo que el rendimiento real del modelo no está verificado de forma independiente.
- No se especifican los idiomas concretos soportados más allá de la etiqueta "multilingüe".
- No se detalla el número de expertos, los parámetros activos exactos ni la composición del dataset de entrenamiento.
- Riesgo de alucinación inherente a los modelos generativos; la model card no documenta evaluaciones de factualidad.
- Sesgos conocidos: no documentados por el autor.
- El modelo se marca como "release candidate", lo que sugiere que puede no ser una versión estable para producción.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base `zenteiq-ai/Dhir-5B-A1.7B` antes de un uso comercial.
- La ventana efectiva de contexto depende de la arquitectura y del runtime, según la propia model card, por lo que los 32.768 tokens son un máximo configurado y no una garantía de calidad en toda la longitud.
- El repositorio tiene pocas descargas (55) y ningún "like", lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ankitarora05/ainotepad-5b-onnx-int4-moe
- Modelo base: https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B
- ONNX Runtime: https://onnxruntime.ai/
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
