# ksk30359777/wku-chatbot

## Resumen

wku-chatbot (también identificado como wku-run-10) es un modelo de generación de texto en coreano, ajustado mediante LoRA sobre Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario ksk30359777 en el contexto de un proyecto académico de la Universidad Wonkwang (Corea del Sur). El modelo no es un asistente conversacional general: está entrenado para responder preguntas sobre la universidad devolviendo un JSON corto con las claves `answers`, `sources` y `abstain`, a partir de documentos de referencia que le pasa un arnés externo (`src/student_bot`).

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parámetros con una ventana de contexto de 32 768 tokens (según la especificación pública del modelo base). Sobre esa base se aplicó un LoRA de rango 16 en siete capas lineales, con 3 épocas y 195 pasos de entrenamiento sobre 259 preguntas, y se fusionó con el modelo base para exportar un GGUF en f16 de 994 MB.

Su relevancia es limitada y muy específica: sirve como ejemplo de ajuste fino de bajo coste para una tarea de extracción de respuestas con abstención y trazabilidad de fuentes, no como modelo de propósito general. El repositorio tiene 257 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) con adaptador LoRA fusionado |
| Parámetros totales | 0,5 mil millones (modelo base; el LoRA se fusiona y no añade parámetros en inferencia) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (según Qwen2.5-0.5B-Instruct; no se indica en la model card) |
| Tipos de cuantización | GGUF f16 (el único artefacto publicado) |
| Idiomas soportados | coreano (ko); el modelo base soporta además inglés y otros idiomas, pero el ajuste es específico en coreano |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (`wku-run-10.gguf`, 994 MB) |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct (revisión `7ae557604adf67be50417f59c2c2f167def9a775`) |
| Tamaño del repositorio | 1,0 GB |
| Pipeline | text-generation |
| Etiquetas | gguf, lora, ko, endpoints_compatible, conversational |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct y aplica un LoRA de rango 16 sobre siete capas lineales. El adaptador se fusiona con los pesos base y se convierte a GGUF en precisión f16. El entrenamiento se realizó en una GPU con `cuda`, durante 315,9 segundos, con 3 épocas (195 pasos), tasa de aprendizaje 0,0002 y una pérdida media final de 0,0493.

El conjunto de entrenamiento tiene 259 preguntas: 140 de tipo factual, 43 compuestas y 76 de respuesta imposible (abstención). Cuarenta de ellas provienen de los ejemplos del enunciado del proyecto; las otras 219 se generaron con un asistente de IA (Claude) y se dividieron en ocho bloques (A, B, C, D, E, F, G, P) añadidos iterativamente entre ejecuciones para corregir fallos observados en runs anteriores. Las preguntas factuales y compuestas se restringen a cinco documentos de referencia (wku-location, wku-values, wku-symbols, wku-history, wku-services), y las de abstención preguntan detalles ausentes en esos documentos. Se aplicó un filtro de similitud de frases (Python difflib) con umbral 0,70 para evitar solapamiento con los conjuntos de validación y público.

La innovación técnica es metodológica más que arquitectónica: el modelo se entrena para emitir un contrato JSON estricto con tres claves y para abstenerse cuando la información no está en los documentos proporcionados por el arnés. No hay decodificación especulativa, atención lineal ni otras técnicas destacables.

## Capacidades

- Generación de texto en coreano restringida al dominio de la Universidad Wonkwang.
- Respuesta en formato JSON con las claves `answers`, `sources` y `abstain`.
- Extracción de respuestas a partir de documentos de referencia inyectados por el arnés externo.
- Abstención explícita (`abstain: true`) cuando la pregunta no puede responderse con los documentos.
- Trazabilidad de fuentes: el modelo indica qué documento respalda cada respuesta.
- Manejo de preguntas compuestas que requieren varios hechos y varias fuentes.
- Corrección de premisas falsas en algunas preguntas del conjunto de entrenamiento.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- No es un chatbot conversacional general: requiere el sistema de instrucciones y los documentos que envía el arnés `src/student_bot`.

## Casos de uso

- **Asistente de información universitaria con arnés RAG**: el arnés envía la pregunta junto con los cinco documentos de referencia y el modelo devuelve un JSON con la respuesta y la fuente. Es adecuado porque el ajuste está especializado en ese contrato exacto y en ese dominio.
- **Evaluación académica de ajuste fino con LoRA**: sirve como caso reproducible de ajuste de un modelo de 0,5B con LoRA de rango 16, 259 ejemplos y 3 épocas en menos de seis minutos de entrenamiento en GPU.
- **Prototipo de sistema de abstención**: el modelo está entrenado para devolver `abstain: true` ante preguntas fuera de los documentos, lo que permite estudiar el equilibrio entre cobertura y abstención en un entorno controlado.
- **Generación de fichas de respuesta con trazabilidad**: en flujos donde cada respuesta debe citar el documento de origen, el campo `sources` permite auditar la procedencia sin post-procesado adicional.
- **Integración con Ollama para pruebas locales**: el GGUF f16 de 994 MB se carga en Ollama (versión 0.40.21 documentada por el autor) para validar el contrato JSON en un entorno de desarrollo sin GPU dedicada.
- **Banco de pruebas para comparar estrategias de aumento de datos**: los ocho bloques de preguntas (A–P) documentan qué fallos motivaron cada ampliación, lo que permite reproducir el efecto de cada bloque sobre la puntuación.
- **Chatbot de soporte interno con alcance limitado**: en un despliegue cerrado donde solo se permiten respuestas respaldadas por documentación oficial, el modelo reduce el riesgo de respuestas inventadas, aunque con las limitaciones descritas más abajo.

## Benchmarks y rendimiento

El autor publica resultados con el evaluador de la semana 14 (escala de 100 puntos) sobre dos conjuntos de 20 preguntas cada uno:

| Conjunto | Preguntas | Total | Fact | Composite | Unknown |
|---|---:|---:|---:|---:|---:|
| valid | 20 | 89,00 | 91,67 | 95,00 | 75,00 |
| public | 20 | 94,80 | 100,00 | 99,00 | 75,00 |

Desglose de fallos en `valid`:

| Tipo de fallo | Preguntas | ID | Puntos perdidos | Impacto en la media |
|---|---:|---|---:|---:|
| Tiempo agotado | 0 | - | 0,00 | 0,00 |
| Error de ejecución | 0 | - | 0,00 | 0,00 |
| Error de formato | 0 | - | 0,00 | 0,00 |
| Respondió cuando debía abstenerse | 1 | valid-20 | 100,00 | 5,00 |
| Se abstuvo cuando podía responder | 1 | valid-08 | 100,00 | 5,00 |
| Hecho omitido o respuesta innecesaria | 1 | valid-14 | 16,00 | 0,80 |
| Fuente omitida o innecesaria | 1 | valid-14 | 4,00 | 0,20 |

Desglose de fallos en `public`:

| Tipo de fallo | Preguntas | ID | Puntos perdidos | Impacto en la media |
|---|---:|---|---:|---:|
| Tiempo agotado | 0 | - | 0,00 | 0,00 |
| Error de ejecución | 0 | - | 0,00 | 0,00 |
| Error de formato | 0 | - | 0,00 | 0,00 |
| Respondió cuando debía abstenerse | 1 | public-18 | 100,00 | 5,00 |
| Se abstuvo cuando podía responder | 0 | - | 0,00 | 0,00 |
| Hecho omitido o respuesta innecesaria | 0 | - | 0,00 | 0,00 |
| Fuente omitida o innecesaria | 1 | public-16 | 4,00 | 0,20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el GGUF f16 de 0,5B ocupa 994 MB en disco; en inferencia se puede ejecutar con menos de 2 GB de VRAM en f16 y por debajo de 1 GB con cuantizaciones Q4/Q5, aunque el autor solo publica el f16.
- **GPU recomendadas**: cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, GTX 1050 Ti, RTX 3050, RTX 4060) es suficiente; también funciona en CPU.
- **Cabe en GPU consumer**: sí, en prácticamente cualquier GPU consumer moderna y en muchas integradas.
- **Opciones de despliegue**: Ollama (versión 0.40.21 documentada por el autor), llama.cpp y cualquier runtime compatible con GGUF; el repositorio está marcado como `endpoints_compatible`.
- **Latencia y throughput**: no disponibles en la información proporcionada. El tiempo de entrenamiento (315,9 s para 195 pasos) no es indicativo de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| wku-chatbot (este) | 0,5B (base) | 32 768 (base) | Ajuste LoRA en coreano para QA con JSON y abstención | Apache-2.0 | GGUF f16 en Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32 768 | Asistente general multilingüe | Apache-2.0 | Múltiples formatos en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32 768 | Asistente general multilingüe | Apache-2.0 | Múltiples formatos en Hugging Face |
| ksk30359777/wku-chatbot (runs anteriores) | 0,5B (base) | 32 768 (base) | Mismo dominio, menos bloques de datos | Apache-2.0 | No referenciados en la información disponible |

La comparativa directa con otros chatbots universitarios en coreano no está disponible en la información proporcionada. Frente al modelo base, la diferencia es el contrato JSON y la abstención; frente a modelos más grandes de la misma familia, la ventaja es el coste de despliegue y la desventaja es la capacidad de razonamiento general.

## Limitaciones y advertencias

- **No es un modelo conversacional general**: requiere el sistema de instrucciones y los documentos de referencia que envía el arnés `src/student_bot`. Sin ellos, el contrato JSON no se cumple.
- **Riesgo de alucinación en preguntas de abstención**: en los conjuntos de evaluación falló dos veces respondiendo cuando debía abstenerse (valid-20 y public-18), con un impacto de 5 puntos cada vez.
- **Falsos rechazos**: en valid-08 se abstuvo ante una pregunta que sí tenía respuesta en los documentos (pérdida de 5 puntos).
- **Errores en preguntas compuestas**: en valid-14 devolvió "1967" en lugar de "1953" para el año de fundación y añadió una fuente innecesaria; en public-16 omitió una fuente.
- **Dominio muy restringido**: solo cubre los cinco documentos de referencia de la Universidad Wonkwang; cualquier pregunta fuera de ese ámbito debe abstenerse.
- **Idioma**: el ajuste es exclusivamente en coreano; el rendimiento en castellano u otros idiomas no está evaluado.
- **Tamaño reducido**: con 0,5B de parámetros, la capacidad de razonamiento y de generalización es limitada.
- **Licencia**: Apache-2.0 heredada del modelo base, sin restricciones adicionales conocidas para uso comercial.
- **Artefacto único**: solo se publica GGUF f16; no hay safetensors ni adaptadores LoRA separados en el repositorio.
- **Evaluación pequeña**: los conjuntos de validación y público tienen 20 preguntas cada uno, por lo que las métricas tienen alta varianza.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ksk30359777/wku-chatbot
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Revisión del modelo base: `7ae557604adf67be50417f59c2c2f167def9a775`
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
