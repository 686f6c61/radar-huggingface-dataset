# Inferock/DANE

## Resumen

DANE (Decision Aware Neural Engine) es un modelo de lenguaje desarrollado por Inferock, presentado como un modelo híbrido de clase frontier y distribuido exclusivamente a través de API. No publica pesos en Hugging Face; el repositorio actúa únicamente como punto de descubrimiento y ficha técnica. El acceso se realiza mediante una API compatible con el formato de chat completions de OpenAI, con el identificador de modelo `dane`.

La propuesta del modelo se centra en la fiabilidad de la respuesta: el autor declara que DANE supera a los modelos frontier existentes en cada petición. El dato de rendimiento publicado es una puntuación de 79,4 sobre 100 en HLE Diamond (Humanity's Last Exam, conjunto de 1.000 preguntas), ejecutado con herramientas y evaluado con el prompt oficial del juez HLE y GPT-5.6 Luna (medium) como juez, en modalidad pass@1.

Es relevante ahora porque se posiciona en el segmento de modelos de razonamiento de gama alta con uso de herramientas, y porque su modelo de negocio es puramente API con precios publicados (8 USD por millón de tokens de entrada y 30 USD por millón de salida). La información técnica sobre arquitectura, tamaño y contexto es muy limitada: el autor no publica parámetros, ventana de contexto ni composición del entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | híbrida (sin detalle de componentes; no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (remite a https://inferock.ai/models/) |
| Tipos de cuantización | no disponible (modelo solo API, sin pesos) |
| Idiomas soportados | inglés |
| Licencia | inferock-terms (licencia propia, acceso solo vía API) |
| Formato de pesos | no disponible (no se publican pesos en el Hub) |

## Arquitectura y entrenamiento

El autor describe DANE como un modelo híbrido de clase frontier, pero no especifica qué componentes combina (transformer denso, mezcla de expertos, capas de estado recurrente u otros). Tampoco se publican el número de parámetros, la longitud de contexto, el volumen de tokens de entrenamiento ni la composición del dataset. La model card no menciona fases de RLHF, DPO ni ningún otro método de alineación.

La única innovación declarada es de tipo metodológico, no arquitectónico: el principio de que la respuesta de un modelo es una predicción y no un veredicto, lo que se traduce en un énfasis en la medición y verificación de resultados. El rendimiento publicado se obtiene con uso de herramientas y con un procedimiento de evaluación explícito (juez GPT-5.6 Luna en modo medium, prompt oficial de HLE, pass@1). No hay información sobre decodificación especulativa, atención lineal ni otras técnicas de inferencia.

## Capacidades

- Generación de texto conversacional en inglés mediante peticiones de chat completions estándar.
- Razonamiento de alta dificultad con uso de herramientas, según la evaluación en HLE Diamond.
- Integración en flujos de API compatibles con el esquema de mensajes rol/contenido.
- Capacidad declarada de superar a modelos frontier en fiabilidad de respuesta (afirmación del autor, no verificada de forma independiente).
- Soporte de tool calling: no confirmado explícitamente en la documentación; la evaluación se realiza con herramientas, lo que sugiere capacidad de uso de las mismas.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explícita.
- Multilingüismo: limitado al inglés según la model card.
- Modos especiales (thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Respuesta a preguntas de alta dificultad técnica o científica: el modelo está evaluado en HLE Diamond, un conjunto de preguntas de nivel experto, por lo que encaja en asistentes de investigación que necesitan razonamiento profundo con acceso a herramientas.
- Asistentes conversacionales de gama alta vía API: al exponerse como endpoint de chat completions, se puede integrar en productos de atención al cliente o asistentes internos sin gestionar infraestructura propia.
- Automatización de análisis con herramientas externas: la evaluación con herramientas sugiere que puede orquestar llamadas a calculadoras, buscadores o intérpretes de código dentro de un pipeline de razonamiento.
- Prototipado rápido de aplicaciones de razonamiento: al ser solo API, un equipo puede validar un producto basado en LLM sin invertir en GPUs ni en despliegue de pesos.
- Evaluación comparativa interna: útil como referencia frontier contra la que medir modelos propios en tareas de razonamiento difícil, usando el mismo protocolo de juez que publica el autor.
- Flujos de decisión asistida con verificación: el énfasis del autor en la fiabilidad de la respuesta encaja en escenarios donde el coste de un error es alto y se acepta un precio de salida elevado (30 USD por millón de tokens).
- Generación de documentación técnica en inglés: adecuado para equipos cuyo idioma de trabajo sea el inglés y que necesiten síntesis de material complejo.

## Benchmarks y rendimiento

| Benchmark | DANE | Notas |
|---|---|---|
| HLE Diamond (con herramientas) | 79,4 (794/1.000) | pass@1; juez GPT-5.6 Luna (medium) con prompt oficial HLE; ejecutado por Inferock el 4 de noviembre de 2026; no verificado de forma independiente |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La puntuación de HLE Diamond es un dato declarado por el autor y marcado como no verificado en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo no se distribuye en pesos y solo se accede por API.
- GPU recomendadas: no aplica para el usuario final; la inferencia la ejecuta Inferock.
- Ejecución en GPU de consumo: no es posible, al no publicarse pesos.
- Opciones de despliegue: exclusivamente API compatible con chat completions (endpoint `https:///v1/chat/completions`); no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Coste de uso: 8 USD por millón de tokens de entrada y 30 USD por millón de tokens de salida (tokens facturados).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HLE Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DANE (Inferock) | no disponible | no disponible | 79,4 (con herramientas, no verificado) | inferock-terms | solo API |
| Alternativas frontier de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de modelos comparables (parámetros, contexto ni puntuaciones en HLE Diamond) para establecer una comparativa rigurosa. La referencia a "superar a los modelos frontier" es una afirmación del autor sin cifras de contraste publicadas.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente el idioma inglés, lo que limita su uso en productos en castellano u otros idiomas.
- Sin pesos publicados: imposible auditar el modelo, ejecutarlo en local o fine-tunearlo; dependencia total del proveedor.
- Dato de benchmark no verificado: la puntuación de 79,4 en HLE Diamond está marcada como `verified: false` y fue ejecutada por el propio autor, no por un tercero independiente.
- Riesgo de alucinación: no documentado por el autor; como todo LLM, es esperable en tareas abiertas, y no hay información sobre tasas de error.
- Sesgos conocidos: no documentados.
- Contexto y modalidades no especificados en la ficha: el autor remite a su página de modelos, lo que impide planificar cargas de contexto largo sin consultar la documentación externa.
- Licencia restrictiva: `inferock-terms` es una licencia propia; hay que revisar sus condiciones para uso comercial, redistribución y tratamiento de datos enviados a la API.
- Coste elevado en salida: 30 USD por millón de tokens de salida condiciona la viabilidad económica de aplicaciones con respuestas largas.
- Fecha de publicación futura en la información disponible (noviembre de 2026), lo que exige verificar el estado real del servicio antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Inferock/DANE
- Sitio del desarrollador: https://inferock.ai
- Página de modelos: https://inferock.ai/models/
- Documentación de precios: https://inferock.ai/docs/pricing/
- Fuente del benchmark: https://inferock.ai (Inferock, ejecución del 4 de noviembre de 2026)
- Dataset de evaluación: cais/hle-diamond (Humanity's Last Exam, conjunto Diamond)
