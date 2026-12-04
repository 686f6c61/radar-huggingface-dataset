# kjarni-ai/Mistral-7B-Instruct-v0.3

## Resumen

Mistral-7B-Instruct-v0.3 es la tercera iteración del modelo instructivo de 7 mil millones de parámetros desarrollado originalmente por Mistral AI, distribuido en este repositorio por el usuario kjarni-ai bajo una licencia Apache 2.0. Se trata de un transformer decoder-only denso de 7.248.023.552 parámetros, pensado para tareas conversacionales, generación de texto, razonamiento y código, con una ventana de contexto ampliada respecto a versiones anteriores del mismo linaje.

La relevancia de esta versión reside en su combinación de tamaño contenido (7B), licencia permisiva y compatibilidad con el ecosistema de despliegue estándar (safetensors, GGUF, endpoints compatibles). El repositorio incluye además un fichero de cuantización con técnica imatrix, lo que facilita su ejecución en hardware de consumo.

No obstante, la model card de este repositorio concreto está marcada como "Card in progress" y no aporta detalles técnicos adicionales sobre entrenamiento, datos o evaluación. La información técnica disponible se limita a los metadatos del repositorio y a las características conocidas del linaje Mistral-7B-Instruct-v0.3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (linaje Mistral 7B) |
| Parámetros totales | 7.248.023.552 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | GGUF (incluye fichero con técnica imatrix); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Mistral 7B: un transformer decoder-only denso con atención por ventanas deslizantes (sliding window attention) y activación SwiGLU, tal como se define en el linaje original de Mistral AI. El recuento exacto de parámetros (7.248.023.552) coincide con el de Mistral-7B-v0.3 y sus variantes instructivas, lo que confirma que se trata de una redistribución de ese checkpoint y no de un modelo reentrenado desde cero.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO en esta versión concreta, más allá de lo que corresponde al linaje Mistral-7B-Instruct-v0.3 original. La model card del repositorio no aporta detalles adicionales.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas de complejidad media.
- Generación y explicación de código en lenguajes habituales.
- Matemáticas básicas e intermedias.
- Soporte de tool calling y function calling (heredado de la versión v0.3 del linaje).
- Capacidad de razonamiento multi-paso y uso en pipelines de agentes.
- Capacidades multilingües (idiomas concretos no disponibles en la información proporcionada).
- Formato instructivo con plantilla de chat propia del linaje Mistral Instruct.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto suficiente para resolver consultas habituales, y su licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones adicionales.
- Generación de código en producción: soporta tool calling, lo que permite conectarlo a pipelines de CI/CD o a entornos de desarrollo para autocompletar, explicar o refactorizar código.
- Asistente de documentación técnica: con 7B de parámetros y cuantización GGUF, puede desplegarse en una sola GPU para generar y resumir documentación a partir de repositorios o wikis.
- Prototipado rápido de agentes: su tamaño contenido y compatibilidad con endpoints estándar lo hacen adecuado para construir agentes multi-paso en fases de prueba sin grandes inversiones en infraestructura.
- Clasificación y extracción de información: puede usarse para tareas de etiquetado, extracción de entidades y resumen estructurado en flujos por lotes.
- Despliegue en local para desarrollo: gracias a los ficheros GGUF e imatrix, es viable ejecutarlo en estaciones de trabajo con GPU de consumo para pruebas de integración y evaluación de prompts.
- Educación y tutoría: generación de explicaciones paso a paso en matemáticas y ciencias, con la ventaja de poder ejecutarse en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 14-15 GB (7.248 millones de parámetros × 2 bytes), más overhead de contexto.
- VRAM estimada en cuantización de 8 bits: en torno a 8 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): en torno a 4-5 GB.
- GPU recomendadas para FP16: A100 40 GB, H100, L40S, RTX A6000.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 con margen; en RTX 3090/4080 (16 GB) en 8 bits; en RTX 3060/4060 Ti (8-12 GB) en 4 bits.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI, Transformers con safetensors, endpoints compatibles con la API de OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3 (este repo) | 7.248 M | no disponible | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Mistral-7B-Instruct-v0.2 | ~7.248 M | 32k (según linaje original) | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | ~8.000 M | 128k | Llama 3.1 Community License | Hugging Face |
| Qwen2.5-7B-Instruct | ~7.600 M | 32k (ampliable) | Apache 2.0 | Hugging Face |

Nota: los datos de contexto y rendimiento de los modelos comparados corresponden a sus fichas oficiales; para este repositorio concreto no se dispone de esa información en la documentación proporcionada.

## Limitaciones y advertencias

- La model card está incompleta ("Card in progress"), por lo que no hay garantías documentadas sobre el proceso de entrenamiento ni sobre evaluaciones de seguridad.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente en tareas de conocimiento factual especializado.
- No se dispone de información sobre sesgos conocidos ni sobre evaluaciones de sesgo para esta distribución concreta.
- La longitud de contexto no está documentada en este repositorio; conviene verificarla antes de usarla en producción con ventanas largas.
- Los idiomas soportados no están especificados; el rendimiento en castellano puede ser inferior al de modelos entrenados explícitamente para ello.
- Aunque la licencia es Apache 2.0, el usuario debe verificar que la redistribución cumple con las condiciones del linaje original de Mistral AI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se han publicado benchmarks en este repositorio; el rendimiento debe evaluarse empíricamente antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kjarni-ai/Mistral-7B-Instruct-v0.3
- Modelo original de referencia (linaje): https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Paper de Mistral 7B: https://arxiv.org/abs/2310.06825
