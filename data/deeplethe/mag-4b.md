# DeepLethe/MAG-4B

## Resumen

MAG-4B ("Model as RAG") es un modelo de recuperación de evidencia para preguntas multi-salto desarrollado por DeepLethe, construido como un ajuste fino LoRA fusionado sobre Qwen/Qwen3.5-4B. Su propuesta central es integrar todo el pipeline de RAG —recuperación de primera fase, reranking y planificación de búsqueda agéntica— en un único conjunto de pesos, en lugar de encadenar un modelo de embeddings, un reranker y un agente independientes. Para ello expone tres "profundidades" de lectura del mismo transformer: las capas 1-4 para recuperación mediante late interaction (MaxSim), las capas 1-12 para reranking con salida temprana y las 32 capas para el agente de búsqueda multi-turno y la selección final.

El modelo tiene 4.659.865.088 parámetros (aproximadamente 4,6B), un repositorio de 9,3 GB y una ventana de contexto que no se especifica en la información disponible. Está entrenado exclusivamente sobre preguntas multi-salto basadas en Wikipedia (MuSiQue, HotpotQA y 2WikiMultihopQA) y solo soporta inglés. Su relevancia radica en que un único motor vLLM sobre una GPU de 24 GB cubre el ciclo completo de recuperación y reranking, lo que simplifica el despliegue de sistemas RAG frente a arquitecturas multi-modelo. Se publica bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con salidas tempranas en las capas 4 y 12; 32 capas en total |
| Parametros totales | 4.659.865.088 (~4,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se declaran pesos safetensors; no se detallan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) únicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repositorio de 9,3 GB) |
| Modelo base | Qwen/Qwen3.5-4B |
| Dimensiones de late interaction | Primeras 128 dimensiones de los estados de la capa 4, sin cabeza adicional |
| Fecha de creación / actualización | 2026-12-15 / 2026-12-23 |
| Descargas / likes | 68 / 2 |

## Arquitectura y entrenamiento

MAG-4B reutiliza el backbone Qwen3.5-4B de 32 capas y añade un adaptador LoRA de rango 64 sobre las capas de atención completa y todas las capas feed-forward, fusionado en los pesos publicados. La innovación es leer el mismo modelo a tres alturas: los estados de la capa 4 se usan para late interaction (MaxSim) sobre las primeras 128 dimensiones y se fusionan con BM25 para la recuperación inicial; la salida temprana de la capa 12 puntúa cada candidato con un logit sí/no para el reranking; y las 32 capas completas ejecutan el agente de búsqueda multi-turno, el reescorado a profundidad completa, el ranking del pool, la reparación de saltos faltantes y la selección final.

El entrenamiento parte de un adaptador nuevo y se ejecuta en tres etapas, cada una a un número fijo de pasos sin selección de checkpoint: 4.000 pasos sobre pares de relevancia, estados de selección, ejemplos de reparación y trayectorias de búsqueda; 1.200 pasos añadiendo el conjunto actual de trayectorias; y 1.200 pasos conjuntos que incorporan la salida de la capa 12 y la recuperación de primera fase. Los datos son los splits de entrenamiento de MuSiQue (CC BY 4.0), 2WikiMultihopQA (Apache-2.0) y HotpotQA (CC BY-SA 4.0). Las trayectorias de búsqueda se generaron sobre preguntas de entrenamiento con un agente anterior y solo se conservaron las que recuperaban todos los pasajes gold. No se usaron preguntas de evaluación ni de desarrollo durante el entrenamiento. Los detalles de la receta y del plugin de vLLM que expone las salidas de las capas 4 y 12 están en el paper y el repositorio de código.

## Capacidades

- Recuperación de evidencia de primera fase mediante late interaction (MaxSim) sobre los estados de la capa 4, fusionada con BM25.
- Reranking de candidatos mediante salida temprana en la capa 12 con un logit de decisión sí/no.
- Ranking de pool y reescorado a profundidad completa usando las 32 capas.
- Planificación de búsqueda agéntica multi-turno para preguntas multi-salto.
- Reparación de saltos faltantes (missing-hop repair) cuando la trayectoria inicial no cubre toda la cadena de razonamiento.
- Selección final de los pasajes que necesita un lector posterior (persona o LLM).
- Modo conversacional y text-generation como pipeline declarado, heredando las capacidades de generación del base Qwen3.5-4B.
- Soporte de entrada image-text-to-text según los tags del Hub (heredado del base; no se detalla su uso en el pipeline RAG).
- Capacidades de tool calling, function calling y visión/audio: no disponibles en la documentación proporcionada.

Nota: el modelo devuelve evidencia ranking; no está diseñado para redactar la respuesta final de la pregunta.

## Casos de uso

- **Preguntas multi-salto sobre una colección documental**: dado un corpus (por ejemplo, artículos de Wikipedia o documentación interna), el modelo recupera y ordena los pasajes que requiere una cadena de razonamiento de varios saltos, integrando recuperación inicial, reranking y reparación de saltos en un único motor.
- **Pipelines RAG con un solo modelo en producción**: sustituir el trío embeddings + reranker + agente por MAG-4B reduce el número de servicios y permite ejecutar todo en un único motor vLLM sobre una GPU de 24 GB.
- **Búsqueda agéntica de evidencia**: el agente de las 32 capas planifica búsquedas multi-turno y decide cuándo detenerse, útil en asistentes que deben justificar respuestas con citas verificables.
- **Reranking de candidatos de un retriever existente**: la salida temprana de la capa 12 aporta una puntuación de relevancia barata para reordenar los resultados de BM25 o de otro índice, sin cargar un modelo adicional.
- **Verificación y auditoría de respuestas de LLM**: dado un borrador de respuesta, MAG-4B recupera los pasajes de soporte para comprobar si la afirmación está respaldada, integrándolo en un paso de fact-checking.
- **Sistemas de preguntas y respuestas sobre dominios documentales en inglés**: documentación técnica, normativa o bases de conocimiento en inglés, donde el cuello de botella es encontrar toda la evidencia dispersa en varios documentos.
- **Búsqueda de evidencia en entornos con presupuesto de hardware limitado**: investigacion y prototipos que solo disponen de una GPU de 24 GB y necesitan el pipeline completo sin servidores separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pipeline completo necesita una GPU CUDA con aproximadamente 24 GB (dato del autor).
- GPU recomendadas: una única GPU de 24 GB (por ejemplo, RTX 3090/4090 o A10/L4 con 24 GB); el autor menciona "one 24 GB GPU".
- Cabe en GPU de consumo: sí, siempre que tenga 24 GB; no se especifican opciones de cuantización para GPUs con menos memoria.
- Motores de despliegue: vLLM (con el plugin del repositorio de código que expone las salidas tempranas de las capas 4 y 12); el repositorio incluye también paquete de serving y API HTTP. No se confirma soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 9,3 GB en safetensors; a escala de millones de pasajes, los vectores por token se mantienen en memoria host detrás de un índice aproximado según el repositorio de código.

## Comparativa con modelos similares

No hay datos de benchmarks ni métricas cuantitativas en la información disponible que permitan una comparativa de rendimiento fiable. Comparativa estructural con alternativas del mismo orden de tamaño:

| Modelo | Parametros | Contexto | Rol en RAG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepLethe/MAG-4B | ~4,6B | No disponible | Recuperación + reranking + agente en un modelo | Apache-2.0 | Hugging Face, repo de código con serving y API |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | LLM generalista, no especializado en recuperación | Apache-2.0 | Hugging Face |
| Approach separado: embedding + reranker + agente | Variable (varios modelos) | Variable | Pipeline multi-modelo | Variable | Variable |

En ausencia de resultados de benchmarks, la única ventaja verificable de MAG-4B frente a alternativas es la integración en un único conjunto de pesos y un único motor, no una mejora de precisión demostrada.

## Limitaciones y advertencias

- Solo inglés: entrenado sobre preguntas multi-salto basadas en Wikipedia; otros idiomas no han sido evaluados.
- El agente de búsqueda a veces se detiene un salto antes o escribe una cadena de relaciones incompleta; el propio autor lo señala como la principal fuente de error.
- Posible contaminación parcial: aunque no se usaron preguntas de evaluación ni desarrollo para entrenar, algunos pasajes gold de los conjuntos de evaluación aparecen en el entrenamiento como pasajes de otras preguntas, lo que puede inflar métricas.
- Riesgo de alucinación: en su rol de agente, el modelo planifica y puede elaborar cadenas de relaciones incorrectas; no es un oráculo de relevancia.
- No genera la respuesta final: la evaluación aguas abajo debe combinar el ranking con un lector.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento tienen licencias propias (MuSiQue CC BY 4.0, 2WikiMultihopQA Apache-2.0, HotpotQA CC BY-SA 4.0) que conviene revisar en un contexto comercial.
- Requiere GPU CUDA de aproximadamente 24 GB para el pipeline completo; no hay opciones documentadas de cuantización ni de ejecución en hardware más modesto.
- A millones de pasajes, el índice aproximado en memoria host introduce error de recuperación y un requisito de memoria adicional no cuantificado.
- No se informa longitud de contexto, throughput ni latencia, por lo que el dimensionado en producción debe medirse antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/DeepLethe/MAG-4B
- Paper (arXiv): https://arxiv.org/abs/2612.37124
- Repositorio de código, paquete de serving y API HTTP: https://github.com/deeplethe/mag
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Datasets de entrenamiento: MuSiQue (CC BY 4.0), HotpotQA (CC BY-SA 4.0), 2WikiMultihopQA (Apache-2.0).
