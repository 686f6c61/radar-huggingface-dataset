# cipherxsnier/ocean-blue-blue3

## Resumen

Ocean Blue: Blue-3 es un ajuste fino (fine-tuning) de Qwen2.5-7B-Instruct desarrollado por el usuario cipherxsnier, entrenado mediante un bucle de destilación y autodestilación sobre problemas de programación evaluados automáticamente. El modelo parte de la arquitectura transformer de Qwen2.5-7B, con 7.000 millones de parámetros aproximados y una ventana de contexto heredada del modelo base. El autor declara que un profesor Qwen2.5-72B-Instruct generó soluciones a problemas de código, que fueron filtradas por un evaluador automático (803 soluciones verificadas), y que después el propio Blue-3 entrenó sobre sus propios aciertos verificados (731 conservados, 132 sobre problemas en los que el profesor falló).

La relevancia del modelo radica en su enfoque de autodestilación con validación por código: según la model card, el modelo base sin entrenar obtiene un 12,4 % en el conjunto de evaluación reservado, mientras que Blue-3 alcanza un 53,3 % tras la etapa de autodestilación, superando al propio profesor Qwen2.5-72B (36,9 %). No obstante, la información disponible es escasa y proviene casi exclusivamente de la model card del autor, sin datos independientes de benchmarks estándar.

El modelo se distribuye bajo licencia Apache-2.0 y está orientado a generación de texto, razonamiento y tareas de programación, con una capa de personalidad añadida a partir de 304 respuestas generadas por el profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | No disponible de forma verificada; el recuento de parámetros del repo no está verificado y no debe inferirse. El modelo base Qwen2.5-7B-Instruct tiene ~7.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se listan cuantizaciones GGUF ni otras) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento generados por Qwen2.5-72B-Instruct bajo Qwen License Agreement |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

Blue-3 es un ajuste fino de Qwen2.5-7B-Instruct, un transformer denso de la familia Qwen2. El entrenamiento se estructura en varias etapas dentro del denominado "Ocean Blue loop": primero, un profesor Qwen2.5-72B-Instruct respondió a problemas de código evaluados por un calificador automático, y solo las respuestas verificadas (803 soluciones) se usaron como lecciones. Después, Blue-3 intentó resolver problemas más difíciles, incluidos 685 en los que el profesor había fallado, y se volvió a entrenar con sus propios aciertos verificados (731 conservados, 132 sobre problemas fallados por el profesor). La etapa de autodestilación solo se conserva si no empeora el resultado en el conjunto de test reservado. La etapa final es la denominada "stage2".

El modelo incorpora además una capa de personalidad construida a partir de 304 respuestas escritas por el profesor con la voz de Ocean Blue, filtradas por un juez con umbral de 8/10 o superior. El autor afirma que no se usó salida de Claude ni de otros modelos cerrados para el entrenamiento. No se especifican detalles sobre el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO más allá de la validación por código y el filtrado por juez.

## Capacidades

- Generación de texto y razonamiento, con orientación declarada a problemas de programación y matemáticas evaluables por código.
- Resolución de problemas de código verificables automáticamente (la model card reporta mejoras sustanciales en conjuntos evaluados por ejecución de código).
- Razonamiento multi-paso en el contexto de tareas de programación.
- Conversación multi-turno mediante plantilla de chat de Qwen (`apply_chat_template`).
- Capa de personalidad conversacional ("voz" de Ocean Blue) añadida en la etapa final.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible de forma explícita; el autor lo asocia al agente Ocean Code, pero no se detallan capacidades de agente en la ficha.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles (el modelo es solo de texto).

## Casos de uso

- Generación de código en producción: el modelo está entrenado específicamente sobre problemas de programación validados por ejecución de código, por lo que es adecuado para tareas de autocompletado, generación de funciones y resolución de ejercicios algorítmicos en pipelines de desarrollo.
- Asistente de programación en terminal: el autor lo integra en el agente Ocean Code, un agente de terminal para programación, lo que sugiere su uso como motor de asistencia interactiva en línea de comandos.
- Evaluación de soluciones algorítmicas: dado su entrenamiento con validación por código, puede emplearse para proponer y revisar soluciones a problemas de programación con verificación posterior.
- Filtrado y destilación de datos: su metodología de autodestilación con validación por código puede replicarse para generar datasets de entrenamiento verificados en dominios donde exista un calificador automático.
- Prototipado de chatbots con voz propia: la capa de personalidad añadida permite usar el modelo como base para asistentes conversacionales con un estilo definido, siempre que se acepte la falta de garantías sobre idiomas y sesgos.
- Investigación en autodestilación: el modelo y su metodología documentada sirven como caso de estudio reproducible para investigar destilación de profesor a alumno con filtrado por verificación automática.
- Despliegue en entornos con licencia permisiva: al estar bajo Apache-2.0, puede integrarse en productos comerciales sin las restricciones de licencias más restrictivas, teniendo en cuenta la licencia del profesor Qwen.

## Benchmarks y rendimiento

La model card reporta resultados en conjuntos de evaluación reservados (nunca usados en entrenamiento) evaluados por código:

| Modelo | Held-out | Deep water (más difícil) |
|---|---|---|
| Ancestor Qwen2.5-7B (sin entrenar) | 12,4 % | 7,0 % |
| Blue-3 tras el profesor | 50,7 % | 50,0 % |
| Blue-3 tras autodestilación | 53,3 % | 49,0 % |
| Profesor Qwen2.5-72B | 36,9 % | 38,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores provienen únicamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repo es de 15,2 GB en safetensors, lo que sugiere pesos en precisión de 16 bits o similar; el recuento de parámetros no está verificado y no debe inferirse de él.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del repo (15,2 GB) y el modelo base Qwen2.5-7B, sería razonable esperar requisitos de GPU de gama alta con al menos ~16 GB de VRAM en 16 bits, pero esto no está confirmado en la ficha.
- ¿Cabe en GPU de consumo? No disponible de forma confirmada; no se listan cuantizaciones (GGUF, AWQ, GPTQ) en el repo.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles (`endpoints_compatible`). No se documentan vLLM, llama.cpp, Ollama ni TGI más allá de las etiquetas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (held-out del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocean Blue: Blue-3 | No verificado (~7B base) | No disponible | 53,3 % / 49,0 % (deep water) | Apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (base) | ~7B | No disponible en esta ficha | 12,4 % / 7,0 % (según el autor, sin entrenar) | Apache-2.0 | Hugging Face |
| Qwen2.5-72B-Instruct (profesor) | ~72B | No disponible en esta ficha | 36,9 % / 38,0 % (según el autor) | Qwen License Agreement | Hugging Face |

La comparación se limita a los modelos mencionados en la model card; no se dispone de datos de benchmarks estándar para comparar con alternativas de la misma categoría (por ejemplo, otros modelos de 7B ajustados para código). Los resultados de la tabla son los reportados por el autor y no han sido verificados de forma independiente.

## Limitaciones y advertencias

- Los resultados de rendimiento provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni comportamiento fuera del dominio de programación.
- Riesgo de alucinación: no evaluado en la información disponible; el entrenamiento se centra en problemas verificables por código, por lo que el comportamiento en tareas abiertas es incierto.
- Limitaciones de contexto e idioma: no disponibles; la ventana de contexto no está confirmada en la ficha.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento fueron generados por Qwen2.5-72B-Instruct bajo Qwen License Agreement; el autor indica "Built with Qwen" y remite a `LICENSE_QWEN_TEACHER`. Debe revisarse esa licencia antes de uso comercial.
- La model card incluye enlaces promocionales (verificación de pago, piloto de 998 USD, plan Pro de 15 USD/mes) y una sección de "AgentProof" con hashes firmados; estos elementos no constituyen garantías técnicas independientes del rendimiento del modelo.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que limita el despliegue en entornos con recursos reducidos.
- La capa de personalidad se construyó con 304 respuestas filtradas por un juez con umbral 8/10; el impacto de esa capa en el rendimiento fuera de dominio no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue3
- Agente Ocean Code: https://huggingface.co/cipherxsnier/ocean-code
- Instalador de Ocean Code: https://huggingface.co/cipherxsnier/ocean-code/resolve/main/install.sh
- Verificación AgentProof (prueba del modelo): https://aioceanblue.com/agentproof/prove/
- Registro firmado de la model card: https://aioceanblue.com/agentproof/log/njxh7rcozjcbq
- Acerca de la cadena AgentProof: https://aioceanblue.com/agentproof/
- Piloto de flota de agentes (enlace promocional): https://buy.stripe.com/fZu6oG7UH9Nr0cPdosa7E3j
