# HooRiiTechnology/hoorii-mindgct

## Resumen

HooRii Mind GCT (Graph Context Transformer) es un modelo de recuperación de contexto personal desarrollado por HooRiiTechnology. No es un modelo generativo al uso: su función es leer el grafo de conocimiento personal de un usuario junto con los turnos recientes de conversación en un único forward pass y devolver los hechos que un asistente o agente necesita para responder en ese turno. Se distribuye como adaptador sobre Qwen/Qwen3-0.6B, con Qwen/Qwen3-Embedding-0.6B como referencia de embeddings, y suma 29.302.820 parámetros reales en safetensors.

El modelo resuelve un problema concreto de los asistentes personales: la recuperación de memoria a largo plazo con baja latencia. Frente a pipelines de retrieve-and-rerank (213-238 ms) o sistemas de Graph RAG y memoria como HippoRAG 2 (2,2 s) o Mem0 (385 ms), GCT-0.6B responde en 26,9 ms en una A100-80GB, con un recall@5 de 0,626 en LoCoMo y 0,918 en PerLTQA en chino. La variante GCT-4B, cuyos pesos no están publicados, alcanza 0,686 y 0,934 respectivamente.

La relevancia actual del modelo está en su enfoque de "el modelo recupera, la IA responde": GCT devuelve hechos must-mention (necesarios para la tarea) y, en su variante Pro, también worth-mentioning (fuera de la tarea pero pertinentes). El modelo está pensado para ejecutarse en servidores GPU, CPU x86 e incluso Raspberry Pi 5, y aplica cuatro niveles de privacidad por registro en el grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer adaptado sobre Qwen3-0.6B (Graph Context Transformer, recuperación sobre grafo) |
| Parametros totales | 29.302.820 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

GCT se construye como adaptador sobre Qwen/Qwen3-0.6B, con Qwen/Qwen3-Embedding-0.6B como modelo base de referencia para la parte de embeddings. La arquitectura es un transformer que procesa en un solo forward pass dos entradas conjuntas: el grafo de conocimiento personal del usuario y los turnos recientes de conversación. La salida es un conjunto de hechos recuperados, no texto generado. El grafo emplea un formato propio de HooRii Mind con tipos de nodo para agentes de IA y para personas virtuales, y cada registro lleva asignado uno de cuatro niveles de privacidad que restringen qué parte del grafo puede leer cada aplicación.

El modelo se evalúa sobre cuatro benchmarks públicos (LoCoMo, LongMemEval_S y PerLTQA en inglés y chino), pero la model card indica explícitamente que esas conversaciones, memorias, preguntas y respuestas no forman parte de los datos de entrenamiento. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es la recuperación en un único paso sobre el grafo, con latencias de 26,9 ms (GCT-0.6B) y 50,5 ms (GCT-4B) en A100-80GB a batch 1, muy por debajo de los pipelines de retrieve-and-rerank y de los sistemas de memoria comparados.

## Capacidades

- Recuperación de hechos must-mention: identifica los hechos del grafo necesarios para completar la tarea del turno actual.
- Recuperación de hechos worth-mentioning (variantes Pro): devuelve además hechos fuera de la tarea que merecen mencionarse, como un ascenso reciente de un amigo.
- Procesamiento conjunto de grafo y conversación en un solo forward pass, sin pipeline separado de retrieval y reranking.
- Soporte bilingüe chino-inglés en recuperación.
- Control de privacidad por niveles: cuatro niveles por registro, con acceso restringido a la parte del grafo autorizada para cada IA.
- Formato de grafo con tipos para agentes de IA y personas virtuales, incluyendo escenarios donde los agentes de dos personas planifican algo leyendo cada uno solo el grafo de su propietario.
- No es un modelo generativo: no redacta respuestas, solo devuelve los hechos que el modelo lector utilizará.
- No se documenta soporte de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Asistentes personales con memoria a largo plazo: el modelo lee el grafo del usuario y los últimos turnos para devolver los hechos relevantes en cada interacción, con 26,9 ms de latencia que permiten integrarlo en el bucle conversacional sin penalizar la experiencia.
- Reservas y gestiones con terceros: en una petición como reservar mesa con un amigo, GCT recupera la alergia del amigo (must-mention) y, en variante Pro, su ascenso reciente (worth-mentioning), de modo que el asistente responde con contexto completo.
- Agentes multi-paso con contexto personal: al operar sobre el grafo en cada turno, el agente mantiene coherencia entre pasos sin reinyectar todo el historial en el prompt.
- Despliegue en dispositivos de borde: los pesos de GCT-0.6B funcionan en Raspberry Pi 5 (486 ms) y en servidor CPU x86 de 32 núcleos (201 ms), lo que habilita asistentes locales con memoria personal sin GPU.
- Servicio multiinquilino: en una tarjeta limitada a 40 GB, un proceso de serving ha mantenido 64 usuarios registrados dentro de 10,5 GiB, gracias a los ~5 GiB de memoria GPU que requiere GCT-0.6B.
- Planificación entre dos personas: los agentes de dos usuarios pueden organizar un plan leyendo cada uno únicamente el grafo de su propietario, lo que sirve para agendas compartidas con aislamiento de datos.
- Atención al cliente con historial de cuenta: el modelo recupera los hechos de la cuenta del cliente desde el grafo y los combina con la conversación actual para que el agente de soporte responda con datos verificados.

## Benchmarks y rendimiento

Recall@5 de evidencia must-mention sobre grafos HooRii Mind, con latencia p50 en A100-80GB a batch 1. Negrita en el mejor valor de cada columna según la model card.

| Sistema | LoCoMo | LongMemEval_S | PerLTQA (EN) | PerLTQA (ZH) | Latencia media p50 |
|---|---|---|---|---|---|
| BM25 | 0,307 | 0,753 | 0,729 | 0,765 | 0,06 ms (CPU) |
| Qwen3-Embedding-0.6B | 0,454 | 0,807 | 0,746 | 0,840 | 22,6 ms |
| Qwen3-Embedding-8B | 0,577 | 0,855 | 0,853 | 0,886 | 25,9 ms |
| Qwen3-Reranker-0.6B | 0,514 | 0,866 | 0,820 | 0,873 | 213 ms |
| Qwen3-Reranker-4B | 0,556 | 0,903 | 0,834 | 0,887 | 231 ms |
| Qwen3-Reranker-8B | 0,535 | 0,921 | 0,849 | 0,886 | 238 ms |
| MemReranker-4B | 0,468 | 0,934 | 0,697 | 0,734 | 213 ms |
| HippoRAG 2 | 0,530 | 0,740 | 0,784 | 0,843 | 2,2 s |
| Mem0 2.2.1 | 0,398 | 0,837 | 0,752 | 0,806 | 385 ms |
| GPT-6.1 search agent | 0,594 | 0,767 | 0,698 | 0,659 | 13,1 s |
| GCT-0.6B | 0,626 | 0,891 | 0,872 | 0,918 | 26,9 ms |
| GCT-4B | 0,686 | 0,933 | 0,907 | 0,934 | 50,5 ms |

La model card también reporta precisión de respuesta del modelo lector con los cinco hechos principales: GCT-4B obtiene 82,6% en LoCoMo y GCT-0.6B el mejor resultado en PerLTQA inglés (92,8%). Los datos provienen de una única ejecución sobre el split de desarrollo de los cuatro benchmarks.

## Requisitos de hardware

- VRAM estimada: GCT-0.6B sirve desde aproximadamente 5 GiB de GPU; en una tarjeta de 40 GB, un proceso ha atendido 64 usuarios registrados dentro de 10,5 GiB.
- GPU recomendadas: A100-80GB para las latencias reportadas (26,9 ms con GCT-0.6B, 50,5 ms con GCT-4B); A800-40GB con 31,1 ms para GCT-0.6B.
- CPU: servidor x86 de 32 núcleos con 201 ms; Raspberry Pi 5 con 486 ms.
- Cabe en GPU de consumo: no se especifican modelos concretos, pero los ~5 GiB de GCT-0.6B permiten inferencia en GPUs consumer con 8 GB o más, siempre que la implementación de referencia lo soporte.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el repositorio incluye una implementación de referencia en PyTorch.
- Latencia y throughput: p50 de 26,9 ms (GCT-0.6B) y 50,5 ms (GCT-4B) en A100-80GB a batch 1; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LoCoMo recall@5 | LongMemEval_S recall@5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GCT-0.6B | 29,3 M | no disponible | 0,626 | 0,891 | Apache 2.0 | Pesos publicados |
| GCT-4B | no disponible | no disponible | 0,686 | 0,933 | no disponible | Pesos no publicados |
| Qwen3-Reranker-4B | 4B | no disponible | 0,556 | 0,903 | no disponible | Público |
| HippoRAG 2 | no disponible | no disponible | 0,530 | 0,740 | no disponible | Público |
| Mem0 2.2.1 | no disponible | no disponible | 0,398 | 0,837 | no disponible | Público |

## Limitaciones y advertencias

- Solo se publican los pesos de GCT-0.6B; GCT-4B y la etapa worth-mentioning de las variantes Pro no están disponibles en este release.
- Los resultados proceden de una única ejecución sobre el split de desarrollo de los benchmarks, sin repeticiones ni intervalos de confianza.
- El modelo solo recupera hechos; no genera respuestas, por lo que requiere un modelo lector externo y no puede evaluarse de forma aislada en tareas generativas.
- Idiomas limitados a chino e inglés; no se documenta soporte de otras lenguas.
- Depende del formato de grafo propietario de HooRii Mind; su uso fuera de ese ecosistema requiere adaptación.
- No se detallan sesgos conocidos, riesgo de alucinación del pipeline completo, ni la composición del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican condiciones adicionales sobre el formato de grafo ni sobre los datos de usuario.
- Los benchmarks se evaluaron con peticiones que en su mayoría son reescrituras en primera persona de las preguntas, con unos siete de cada diez acompañadas de turnos recientes; el rendimiento en otros formatos de consulta no está medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HooRiiTechnology/hoorii-mindgct
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo de embeddings de referencia: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios o demos adicionales.
