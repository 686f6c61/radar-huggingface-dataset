# Convergent-ch/Quasar-3.2-Max-800M

## Resumen

Quasar 3.2 Max 800M es un modelo de lenguaje de tipo chat, desarrollado por Convergent-ch, que constituye la tercera iteración de su familia Quasar. Se trata de un modelo pequeño de 805.400.064 parámetros, entrenado desde cero para inglés, que parte del modelo base Quasar 3.0 800M y amplía su preentrenamiento con 3,53B tokens adicionales de texto educativo, matemáticas y libros de texto, alcanzando unos 7B tokens totales. La arquitectura es un decoder estilo Llama con 30 capas, tamaño oculto de 1536 y atención con 24 cabezas y 8 cabezas KV (GQA), con embeddings de entrada y salida atados.

El modelo incorpora un ajuste fino conversacional sobre 167M tokens de conversaciones, instrucciones, código, matemáticas y uso de herramientas, seguido de una etapa de preferencias mediante DPO cuyos pesos se promedian al 25 % con el modelo ajustado. Esta mezcla busca conservar el conocimiento del ajuste fino mientras se mejora la adherencia a instrucciones. La ventana de contexto es de 2.048 tokens y el tokenizador es un BPE propio de 32.768 tokens.

Su relevancia radica en que demuestra mejoras medibles frente a su predecesor en pruebas internas de chat (79 de 111 comprobaciones automáticas frente a 73) y en tareas de aritmética (del 49 % al 75 %) y Python (de 13/50 a 30/50), manteniendo un tamaño que permite ejecución en CPU con aproximadamente 1 GB en cuantización Q8_0. Está publicado bajo licencia Apache 2.0 y disponible en formatos safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama, 30 capas, hidden size 1536, 24 cabezas / 8 KV heads (GQA), SwiGLU 4096, RoPE |
| Parametros totales | 805.400.064 (embeddings de entrada y salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (857 MB); safetensors en bf16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |
| Tokenizador | BPE Convergent (procedente de Zynthos-1), 32.768 tokens |
| Modelo base | Convergent-ch/Quasar-3.0-800M |
| Tamano del repositorio | 2,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de estilo Llama con 30 capas, dimensión oculta de 1536, 24 cabezas de atención y 8 cabezas KV (atención con query grouping), FFN SwiGLU de 4096 y embeddings rotatorios (RoPE). Los embeddings de entrada y salida están atados, lo que reduce el recuento de parámetros a 805.400.064. No emplea mezcla de expertos ni mecanismos de atención lineal o híbridos.

El entrenamiento se estructuró en tres etapas. La primera consistió en un preentrenamiento continuado de 3,53B tokens partiendo del modelo base Quasar 3.0 (que ya había visto 3,44B tokens) junto con su estado del optimizador: 6.726 pasos de 524.288 tokens (256 secuencias de 2.048 tokens), con calentamiento de la tasa de aprendizaje hasta 3e-4 durante 1.000 pasos y decaimiento lineal hasta 3e-5. La mezcla de datos fue 65 % FineWeb-Edu (rastreos de 2025), 20 % FineMath-4plus y 15 % Cosmopedia v2. La segunda etapa fue un ajuste fino de todos los pesos sobre 167M tokens (100.531 secuencias empaquetadas de 2.048 tokens, dos épocas, 6.282 pasos de 32 secuencias, tasa 5e-5 con 30 pasos de calentamiento y decaimiento coseno al 10 %, pérdida solo en las respuestas del modelo), combinando un mix de chat de 95,6M tokens (conversaciones, matemáticas paso a paso, razonamiento, código en cinco lenguajes, uso de herramienta de búsqueda web, comprensión lectora y chats de persona) y un mix Max de 71,2M tokens (subconjuntos de SmolTalk, Wikipedia en inglés simple y chats de identidad). Se filtraron conversaciones donde el asistente afirmaba ser de otra empresa, rechazaba con fórmulas del tipo "as an AI I can't" o adoptaba roles. La tercera etapa aplicó DPO sobre 552 pares de respuestas propias generadas con seis muestras por prompt y verificación automática de restricciones comprobables, con beta 0,1, término de verosimilitud sobre la respuesta elegida (peso 0,2), LoRA de rango 64, tasa 3e-5 y una época; la precisión de preferencias en held-out fue 0,86. Finalmente, los pesos del modelo DPO se promediaron al 25 % con el modelo ajustado, porcentaje elegido mediante la prueba de chat.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con formato de chat propio y plantilla aplicable mediante `apply_chat_template`.
- Razonamiento paso a paso y tareas de matemáticas, con mejora declarada en aritmética (del 49 % al 75 % en la prueba interna).
- Generación de código en cinco lenguajes, con mejora en tareas de Python (de 13/50 a 30/50).
- Uso de herramientas (tool calling / function calling): cuando se ofrece una herramienta `web_search` y la pregunta requiere datos, el modelo la invoca (20 de 20 preguntas factuales de prueba); para aritmética responde directamente (10 de 10).
- Comprensión lectora y tareas de resumen y reescritura, según la composición del mix de ajuste.
- Respuestas más largas y completas que la versión 3.0 Max, según la model card.
- Capacidad multilingüe: limitada al inglés; no se declaran otros idiomas.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional ligero en inglés para atención al cliente: puede gestionar diálogos multi-turno dentro de su ventana de 2.048 tokens y ejecutarse en CPU con unos 1 GB en Q8_0, lo que permite desplegarlo en entornos sin GPU.
- Agente con búsqueda web: integrado con una herramienta `web_search`, el modelo decide cuándo invocarla para preguntas factuales (20 de 20 en la prueba del autor) y responde directamente a cálculos, lo que encaja en asistentes de preguntas y respuestas con verificación externa.
- Generación de código asistida en entornos con recursos limitados: soporta cinco lenguajes y puede integrarse en editores o pipelines ligeros; su tamaño permite inferencia local, aunque conviene revisar la salida por su tasa de acierto limitada en Python (30/50).
- Prototipado rápido y experimentación educativa: al ser un modelo de 805M con licencia Apache 2.0, sirve para enseñar ajuste fino, DPO y evaluación de modelos pequeños sin requerir hardware dedicado.
- Tareas de resumen y reescritura de textos cortos en inglés: el mix de ajuste incluye subconjuntos de SmolTalk de summarizing y rewriting, adecuado para procesar documentos que quepan en 2.048 tokens.
- Filtrado y clasificación de texto con formato restringido: el DPO se entrenó con restricciones comprobables (número de ítems de lista, frases, límites de palabras, respuestas sí/no y de una palabra), por lo que puede emplearse en tareas donde se exige un formato de salida estricto.
- Chatbot de identidad y persona para demos: el mix incluye chats de identidad y de persona, útil para asistentes con personalidad definida en prototipos.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación interna del autor, no de benchmarks estándar publicados.

| Prueba | Quasar 3.0 Max | Quasar 3.2 Max |
|---|---|---|
| Comprobaciones automáticas superadas (de 111, 60 prompts, tres semillas) | 73 | 79 |
| Preguntas de conocimiento (de 36) | 26 | 32 |
| Aritmética | 49 % | 75 % |
| Tareas de Python | 13/50 | 30/50 |

| Métrica de validación (menor es mejor) | Valor |
|---|---|
| Bits por byte en 300 documentos held-out de FineWeb-Edu (primeros 4.000 caracteres) | 0,8179 (SmolLM2-135M: 0,8209; SmolLM2-360M: 0,7552; Quasar 3.0 base: 0,8425) |
| Pérdida de validación final en FineWeb-Edu | 2,7006 |
| Pérdida de validación final en FineMath | 1,6779 |
| Pérdida de validación final en Cosmopedia | 1,6583 |
| Pérdida de validación del ajuste fino (etapa 2) | de 1,763 a 1,141 |
| Precisión de preferencias en held-out (DPO) | 0,86 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para el GGUF Q8_0 (857 MB); en bf16, alrededor de 1,6 GB solo para pesos.
- RAM mínima indicada por el autor: 4 GB; no requiere GPU.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM puede ejecutar el modelo en Q8_0 o bf16; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. Para despliegues de mayor concurrencia, A100 o H100 no son necesarias por tamaño, pero permitirían mayor throughput.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU dedicadas modernas e incluso en CPU.
- Opciones de despliegue: Ollama (Modelfile incluido con plantilla de chat, formato de tool calling y parámetros de muestreo: temperature 0,3, top_p 0,9, repeat_penalty 1,15), llama.cpp mediante GGUF, Transformers, y text-generation-inference (el repositorio incluye la etiqueta correspondiente).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Quasar 3.2 Max 800M | 805M | 2.048 | Apache 2.0 | Hugging Face, GGUF Q8_0 | Modelo en inglés, chat y tool use; evaluación interna propia |
| SmolLM2-135M | 135M | no disponible en la información | Apache 2.0 | Hugging Face | Mejor bits por byte en FineWeb-Edu (0,8209) que Quasar 3.0, peor que Quasar 3.2 (0,8179); entrenado con unos 2 billones de tokens |
| SmolLM2-360M | 360M | no disponible en la información | Apache 2.0 | Hugging Face | Mejor bits por byte (0,7552) que Quasar 3.2 en la misma prueba |
| Quasar 3.0 Max 800M | 805M | 2.048 | Apache 2.0 | Hugging Face | Predecesor directo; 73/111 comprobaciones y 26/36 en conocimiento |

La comparación con SmolLM2 se limita a la métrica de bits por byte reportada por el autor; no hay datos de benchmarks estándar que permitan una comparación completa.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeño que inventa hechos, recetas y números; debe verificarse cualquier dato importante.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo soporta inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación en conocimiento factual, a pesar de la mejora en las preguntas de conocimiento de la prueba interna (32/36).
- Rendimiento limitado en código: 30/50 en tareas de Python en la prueba del autor, no apto para generación de código en producción sin revisión.
- La evaluación se basa en pruebas internas del autor (60 prompts, tres semillas), no en benchmarks estándar independientes; los resultados pueden no ser comparables con otras publicaciones.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrecen garantías sobre el comportamiento del modelo en producción.
- El ajuste fino filtró conversaciones con rechazos del tipo "as an AI I can't" y roles, lo que puede reducir la frecuencia de rechazos ante solicitudes problemáticas; conviene aplicar salvaguardas externas.
- No se dispone de información sobre sesgos específicos medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
- Modelo base Quasar 3.0 800M: https://huggingface.co/Convergent-ch/Quasar-3.0-800M
- Modelo predecesor Quasar 3.0 Max 800M: https://huggingface.co/Convergent-ch/Quasar-3.0-Max-800M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset SmolLM corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
