# COSTRCorporation/gemma-4-E4B-it-qat-q4_0-gguf

## Resumen

Gemma 4 E4B es un modelo de lenguaje de tipo decoder-only publicado por Google DeepMind y distribuido en formato GGUF con cuantización q4_0 y quantisation-aware training (QAT). Esta ficha describe la réplica sin modificar que COSTR Corporation aloja en Hugging Face para garantizar la reproducibilidad de los artefactos que consume su software; el autor original del modelo es Google DeepMind.

El modelo está orientado a generación de texto conversacional e integra tool calling, con 7.463.013.674 parámetros en los pesos completos según los metadatos del Hub y un repositorio de 5,2 GB. La variante aquí publicada parte de google/gemma-4-E4B-it-qat-q4_0-unquantized, es decir, un checkpoint sometido a QAT y cuantizado posteriormente a 4 bits por peso en formato q4_0.

Su relevancia práctica radica en que combina una cuantización de 4 bits con entrenamiento consciente de la cuantización, lo que permite ejecutar el modelo en GPUs de gama consumidor o incluso en CPU con llama.cpp, manteniendo una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla variante concreta; familia Gemma) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_0 (QAT, quantisation-aware training) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `gemma-4-E4B_q4_0-it.gguf`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Gemma de Google DeepMind, un transformer decoder-only orientado a generación de texto y conversación. El checkpoint base, google/gemma-4-E4B-it-qat-q4_0-unquantized, ha sido sometido a quantisation-aware training (QAT) antes de su cuantización a 4 bits, lo que reduce la pérdida de calidad habitual en cuantizaciones agresivas.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del propio proceso de QAT.

## Capacidades

- Generación de texto conversacional en un solo turno y multi-turno.
- Soporte de tool calling / function calling, según la etiqueta `conversational` y la compatibilidad con endpoints inferidos de las etiquetas del Hub.
- Capacidades multilingües: no disponible (no se declaran idiomas soportados).
- Razonamiento y matemáticas: no disponible.
- Visión: no disponible.
- Audio: no disponible.
- Modo thinking con etiquetas think: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente.

## Casos de uso

- Asistente conversacional en producto: el modelo puede gestionar diálogos multi-turno y mantener el estado de la conversación; su cuantización q4_0 lo hace viable en GPUs de gama consumidor para prototipos y despliegues de bajo coste.
- Atención al cliente automatizada: integrado detrás de una API compatible con endpoints, permite respuestas coherentes y puede enrutar consultas a sistemas externos mediante tool calling.
- Generación asistida de código en editores: soporta la generación de texto y function calling, lo que facilita la construcción de asistentes de autocompletado y refactorización en IDE.
- Automatización de flujos con agentes: la combinación de tool calling y generación de texto permite construir pipelines donde el modelo decide qué función invocar y redacta la respuesta final.
- Despliegue en entornos con restricciones de memoria: el tamaño de 5,2 GB del repositorio y la cuantización q4_0 permiten ejecutar el modelo en máquinas con 8-12 GB de VRAM o en CPU mediante llama.cpp.
- Reproducibilidad de artefactos en CI/CD: al estar publicada una copia sin modificar con SHA-256 verificable, el modelo puede fijarse en pipelines de integración continua que requieren versiones inmutables.
- Extracción y resumen de texto en producción: el modelo puede procesar documentación y generar resúmenes o extracciones estructuradas mediante prompts y tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con cuantización q4_0 (repo de 5,2 GB); margen adicional para la caché KV según la longitud de contexto, dato no disponible.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para un uso holgado; perfiles como RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 funcionan, aunque el modelo no aprovecha la capacidad de las GPUs de centro de datos.
- Cabe en GPUs de gama consumidor: sí, previsiblemente en modelos con 8 GB o más de VRAM gracias a la cuantización q4_0.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF nativo), vLLM y TGI con soporte para GGUF o tras conversión, y endpoints compatibles con los servicios del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B (esta ficha) | 7.463.013.674 | no disponible | Apache 2.0 | GGUF q4_0 | QAT, copia verificable de COSTR |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | no disponible | no disponible | Apache 2.0 | pesos sin cuantizar | Checkpoint base del que deriva esta variante |
| google/gemma-4-E4B-it-qat-q4_0-gguf | no disponible | no disponible | Apache 2.0 | GGUF q4_0 | Original de Google DeepMind |
| Otras variantes Gemma 4 | no disponible | no disponible | Apache 2.0 | GGUF / safetensors | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; los modelos de la familia Gemma suelen heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: inherente a los modelos generativos; conviene validar las respuestas en producción, especialmente en dominios sensibles.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la ficha del modelo, por lo que deben verificarse antes de desplegarlo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con obligación de conservar el aviso de licencia y la atribución correspondiente.
- Esta publicación es una copia sin modificar de google/gemma-4-E4B-it-qat-q4_0-gguf; los autores originales no avalan a COSTR Corporation.
- Verificar la integridad del archivo con el SHA-256 publicado (`676c35070db6dbe52f93e9c864ee0fba4eddea94b9c875d9cb10daff453fbaee`) antes de usarlo en producción.
- No se han publicado benchmarks ni datos de rendimiento en la información disponible; cualquier estimación de calidad debe validarse con evaluaciones propias.

## Enlaces

- [COSTRCorporation/gemma-4-E4B-it-qat-q4_0-gguf en Hugging Face](https://huggingface.co/COSTRCorporation/gemma-4-E4B-it-qat-q4_0-gguf)
- [google/gemma-4-E4B-it-qat-q4_0-gguf (original)](https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf/tree/4b4a2c1d584be7264f87aac328a1bc739ce81b6c)
- [google/gemma-4-E4B-it-qat-q4_0-unquantized (checkpoint base)](https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized)
- [Google DeepMind - Gemma](https://deepmind.google/models/gemma/)
- [Licencia Apache 2.0](LICENSE)
