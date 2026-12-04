# eliiii1/Llama-3.1-8B-Instruct__project-oracle_10

## Resumen

Llama-3.1-8B-Instruct__project-oracle_10 es un ajuste fino del modelo Llama-3.1-8B-Instruct de Meta, publicado por el usuario eliiii1 en Hugging Face. No se trata de un modelo de propósito general, sino de un clasificador de triaje de mensajes de atención al cliente para una tienda online malasia: recibe un mensaje en inglés, malayo o una mezcla de ambos y devuelve exclusivamente un objeto JSON con tres campos (category, urgency y needs_human). El autor lo describe como un proyecto de curso, entrenado con QLoRA en Unsloth Studio y exportado como GGUF Q4_K_M para su uso en Ollama.

El modelo parte de la arquitectura transformer densa de Llama 3.1 con 8.030.261.312 parámetros totales y una ventana de contexto nativa de 128.000 tokens (aunque el entrenamiento se realizó con 2.048 tokens de contexto). El ajuste fino es muy ligero: 514 ejemplos de entrenamiento, 81 de validación, 3 épocas y unos 3 minutos de entrenamiento en una RTX 4090. El resultado es un adaptador LoRA de rango 16 fusionado y cuantizado a Q4_K_M, con un tamaño de repositorio de 4,9 GB.

Su relevancia es acotada pero ilustrativa: demuestra cómo un modelo de 8B parámetros puede especializarse en una tarea de formato estricto con muy pocos datos y recursos mínimos, alcanzando un 76% en el benchmark del curso (frente al 31% del modelo base sin ajustar) y un 100% de cumplimiento de salida JSON válida. Es un caso práctico de destilación de comportamiento estructurado mediante QLoRA sobre datos pequeños y sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), ajuste fino QLoRA sobre Llama-3.1-8B-Instruct |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens nativos en Llama 3.1; entrenado con 2.048 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado); el base admite el resto de cuantizaciones GGUF habituales |
| Idiomas soportados | Inglés y malayo (incluye mensajes mixtos) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (llama.cpp); incluye Modelfile para Ollama |
| Modelo base | unsloth/Llama-3.1-8B-Instruct |
| Metodo de entrenamiento | QLoRA (rango 16, alpha 16, dropout 0), 4-bit |
| Epocas / pasos | 3 épocas, 195 pasos |
| Learning rate | 2e-4 (warmup 3 pasos, decaimiento lineal) |
| Batch size | 2 |
| Optimizador | AdamW 8-bit |
| Hardware de entrenamiento | NVIDIA GeForce RTX 4090 |
| Tiempo de entrenamiento | Aproximadamente 3 minutos 13 segundos |
| Tamano del repositorio | 4,9 GB |
| Descargas | 1.159 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer denso de Llama 3.1 8B, con atención por grupos (GQA) y RoPE, y una ventana de contexto nativa de 128.000 tokens. Sobre esa base, el autor aplicó un ajuste fino QLoRA: el modelo base se cargó en 4 bits y se entrenó un adaptador LoRA de rango 16 y alpha 16, sin dropout, durante 3 épocas y 195 pasos con un learning rate de 2e-4, batch size 2 y optimizador AdamW de 8 bits. El entrenamiento se realizó en Unsloth Studio sobre una RTX 4090 y duró aproximadamente 3 minutos y 13 segundos. Posteriormente, el adaptador se fusionó y se exportó a GGUF Q4_K_M para su despliegue en Ollama y llama.cpp.

Los datos de entrenamiento son deliberadamente escasos: 514 ejemplos de entrenamiento y 81 de validación, en formato JSONL con un mensaje de sistema, un mensaje de usuario y la respuesta JSON del asistente. Los ejemplos provienen de los datos del curso (train_raw.jsonl y data_starter.xlsx) más ejemplos adicionales escritos con asistencia de IA en inglés, malayo y mezcla de ambos, siguiendo las reglas de etiquetado del curso. El autor advierte que las etiquetas generadas por IA no fueron revisadas individualmente a mano. La distribución de etiquetas de categoría es: delivery 106, payment_billing 96, product_fault 84, refund_return 79, general_enquiry 76 y account_access 73; en urgencia: low 129, medium 247, high 138; y en needs_human: true 220, false 294. La pérdida de entrenamiento terminó en 0,0025 y la de evaluación bajó de aproximadamente 0,075 a 0,013, con un pequeño repunte alrededor del paso 90. El propio autor señala que una pérdida de entrenamiento tan baja en un conjunto tan pequeño sugiere sobreajuste, por lo que los resultados en el conjunto de test son la referencia fiable.

La innovación técnica no está en la arquitectura, sino en el enfoque: especializar un modelo de 8B en un formato de salida estricto (JSON con tres campos) con muy pocos datos y un coste computacional mínimo, y empaquetarlo como GGUF Q4_K_M con un Modelfile de Ollama que fija el system prompt y la temperatura 0. El modelo requiere obligatoriamente ese system prompt para funcionar como clasificador; sin él, según el autor, responde como un chatbot normal en lugar de devolver JSON.

## Capacidades

- Clasificación de mensajes de atención al cliente en una de seis categorías: delivery, refund_return, product_fault, payment_billing, account_access y general_enquiry.
- Asignación de urgencia en tres niveles: low, medium, high.
- Determinación booleana de escalado a humano (needs_human: true o false).
- Salida exclusiva en JSON válido (100% en las pruebas del autor y en el benchmark del curso).
- Comprensión de inglés, malayo y mensajes mixtos entre ambos idiomas.
- Manejo de casos difíciles: mensajes en malayo, mensajes con dos problemas simultáneos, tono del cliente y pedidos incluidos dentro del texto.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido; es un clasificador de una sola pasada.
- No es un modelo conversacional de propósito general en su configuración publicada: sin el system prompt específico, el comportamiento queda fuera del dominio para el que fue ajustado.

## Casos de uso

- Triaje automático de tickets de soporte en una tienda online malasia: el modelo recibe el texto del cliente y devuelve la categoría, la urgencia y si requiere intervención humana, lo que permite enrutar cada ticket al equipo adecuado sin revisión manual previa. Es adecuado porque su formato de salida es fijo y validable por máquina.
- Enrutamiento por urgencia en colas de atención: los tickets marcados como high pueden saltar a un agente senior o a una cola prioritaria, mientras que los low se acumulan para respuesta diferida. La clasificación de urgencia alcanzó el 92% en el benchmark del curso y el 100% en las 30 pruebas propias del autor.
- Detección de escalado a humano: el campo needs_human permite derivar automáticamente a un operador los casos que el modelo considera que no debe resolver un bot, con un recall del 85% en el benchmark del curso y del 100% en las pruebas propias.
- Preclasificación en un pipeline de e-commerce: integrar el modelo como primer paso de un flujo que, tras la clasificación, derive a respuestas automáticas para general_enquiry y a gestión especializada para refund_return o product_fault.
- Procesamiento bilingüe inglés-malayo: útil para tiendas que operan en Malasia y reciben mensajes en ambos idiomas o mezclados, un escenario que el modelo cubre explícitamente en su entrenamiento.
- Despliegue ligero en local con Ollama: al ser un GGUF Q4_K_M de unos 4,9 GB, puede ejecutarse en una máquina de desarrollo o en un servidor modesto sin GPU dedicada de gran tamaño, lo que facilita prototipos y pruebas de concepto.
- Etiquetado asistido de datos históricos: usar el modelo para preetiquetar grandes volúmenes de mensajes antiguos y que un humano revise solo los casos de baja confianza, reduciendo el coste de anotación.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. El benchmark del curso (leaderboard del profesor, instantánea del 26 de noviembre de 2026) sitúa al modelo en el puesto 3 de 10, con número de modelo 1795679437 y una nota de corte del 75%.

| Medida | Resultado |
|---|---|
| Puntuación global (leaderboard del curso) | 76% |
| Cambio respecto al modelo base sin ajustar | +45 puntos (base sin ajustar: aproximadamente 31%) |
| Categoría | 93% |
| Urgencia | 92% |
| Recall de needs_human | 85% |
| Solo JSON | 100% |
| Casos difíciles | 79% |

Pruebas propias del autor sobre 30 casos reservados (15 estándar, 15 difíciles), temperatura 0 y con el system prompt de system_prompt.txt:

| Modelo | Los tres campos correctos | Categoría | Urgencia | Recall de needs_human | Solo JSON |
|---|---|---|---|---|---|
| Este modelo | 90% | 90% | 100% | 100% | 100% |

| Subconjunto | Casos | Los tres campos correctos | Categoría |
|---|---|---|---|
| Estándar | 15 | 93% | 93% |
| Difíciles (malayo, dos problemas, tono, pedido dentro del mensaje) | 15 | 87% | 87% |

El autor advierte que sus 30 casos dieron una puntuación superior a la del benchmark del curso (90% frente a 76%) y que, con solo 30 casos, la cifra más baja del leaderboard es la estimación más prudente. No se ejecutó el modelo sin ajustar sobre los 30 casos propios. El análisis de errores identificó 3 fallos de 30, todos en la categoría; por ejemplo, un mensaje sobre la página de pago que se congela al elegir banca online se clasificó como payment_billing cuando se esperaba general_enquiry, probablemente porque la mención a la banca online sesga la predicción.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M de un modelo de 8B ocupa aproximadamente 4,9 GB en disco y requiere del orden de 5 a 6 GB de VRAM o memoria unificada para cargarse en GPU, más overhead de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM puede ejecutar la cuantización Q4_K_M; una RTX 4090 (24 GB) es holgada y fue la utilizada para el entrenamiento. Para producción con mayor concurrencia, se recomiendan A100 o H100 con cuantizaciones mayores o el modelo en precisión completa.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, entre otras). También puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: Ollama (soporte directo desde Hugging Face con `ollama run hf.co/...:Q4_K_M` o mediante el Modelfile incluido), llama.cpp, y cualquier runtime compatible con GGUF. Para servir en producción con mayor throughput, vLLM o TGI requerirían una versión en safetensors o convertir el modelo.
- Latencia y throughput: no disponibles. El autor no publica mediciones de latencia ni de tokens por segundo. El entrenamiento completo tardó unos 3 minutos en una RTX 4090, lo que da una idea del bajo coste computacional del ajuste, pero no del rendimiento en inferencia.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros modelos de triaje en la información proporcionada. La comparación más directa es con su propio modelo base, Llama-3.1-8B-Instruct de Meta:

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (project-oracle_10) | 8,03B | 128.000 tokens nativos; entrenado a 2.048 | 76% global en el leaderboard del curso; 100% JSON válido | llama3.1 | GGUF Q4_K_M en Hugging Face, 1.159 descargas |
| Llama-3.1-8B-Instruct (base, sin ajustar) | 8,03B | 128.000 tokens | Aproximadamente 31% global en el mismo benchmark | llama3.1 | Amplia disponibilidad en múltiples formatos |
| Alternativas de triaje especializado | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen en la información proporcionada otros modelos comparables de la misma categoría (clasificadores de triaje de atención al cliente ajustados sobre Llama 3.1 8B) con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo está diseñado para triaje de mensajes de una tienda online malasia; fuera de ese contexto su comportamiento no está garantizado.
- Dependencia crítica del system prompt: sin el prompt de system_prompt.txt y sin temperatura 0, el modelo responde como un chatbot normal en lugar de devolver JSON, según el propio autor.
- Sobreajuste probable: la pérdida de entrenamiento de 0,0025 con solo 514 ejemplos sugiere un ajuste muy estrecho a los datos; el autor recomienda fiarse de los resultados en test, no de la pérdida.
- Datos de entrenamiento pequeños y parcialmente sintéticos: 514 ejemplos, muchos escritos con asistencia de IA y con etiquetas no revisadas individualmente a mano, lo que puede introducir ruido y sesgos de etiquetado.
- Evaluación limitada: el benchmark del curso tiene 10 participantes y las pruebas propias solo 30 casos; las cifras de rendimiento tienen un margen de error amplio y no deben extrapolarse a producción sin validación adicional.
- El archivo GGUF Q4_K_M publicado no fue probado por separado según el autor; las pruebas se hicieron en Unsloth Studio sobre el modelo ajustado, no sobre la cuantización final.
- Riesgo de alucinación en la clasificación: el análisis de errores muestra confusiones entre categorías cuando el mensaje menciona términos propios de otra (por ejemplo, banca online en un problema de página de pago), lo que puede provocar enrutamientos incorrectos.
- Idiomas limitados a inglés, malayo y mezclas; no hay evidencia de soporte para otros idiomas, y el modelo no está entrenado para ellos.
- Licencia Llama 3.1 Community License: permite uso comercial con condiciones, pero impone restricciones (por ejemplo, obligaciones de atribución y límites para usuarios con más de 700 millones de usuarios mensuales); conviene revisar los términos antes de desplegarlo en producción.
- Sin soporte de tool calling, agentes, visión ni audio: no es adecuado para tareas que requieran esas capacidades.
- Sin métricas de latencia ni throughput publicadas, lo que dificulta planificar un despliegue en producción con requisitos de rendimiento estrictos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eliiii1/Llama-3.1-8B-Instruct__project-oracle_10
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct
- Llama 3.1 (Meta): https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- Ollama (runtime de despliegue): https://ollama.com
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
