# hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-050

## Resumen

Este repositorio contiene un checkpoint de ajuste fino (step 50) de Qwen3-4B-Instruct-2507, desarrollado por el equipo hyunlp-evateam3 dentro de la ejecución `261018_medicine_static_pilot_seed42` (semilla 42). Se trata de un modelo de 4.000 millones de parámetros orientados a generación de texto conversacional, especializado en el dominio de la medicina mediante un proceso de entrenamiento estático con normalización a 6.400 muestras y entrenamiento con el framework veRL sobre FSDP.

El modelo hereda la arquitectura Qwen3 del modelo base y se distribuye en dos formatos: una exportación BF16 estándar de Transformers en la raíz del repositorio y un checkpoint nativo de veRL/FSDP en `original_checkpoint/` con metadatos para reproducibilidad. Su relevancia radica en servir como punto de control intermedio de un pipeline experimental de ajuste fino médico con verificación de integridad SHA256 de los ficheros antes de eliminar el checkpoint local, lo que facilita la auditoría del proceso.

La licencia Apache 2.0 y la compatibilidad con text-generation-inference y endpoints permiten integrarlo en infraestructura de producción sin restricciones comerciales significativas, aunque su naturaleza de checkpoint experimental (step 50, 0 descargas) lo posiciona como un artefacto de investigación más que como un modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), heredada de Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No se especifican cuantizaciones precomputadas; exportacion en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportacion Transformers BF16) y checkpoint nativo veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4B parámetros con afinado instructivo previo para seguir conversaciones y resolver tareas generales. Sobre esa base se ha aplicado un ajuste fino adicional en el dominio médico, ejecutado con el framework veRL sobre FSDP (Fully Sharded Data Parallel) dentro del run `261018_medicine_static_pilot_seed42`, con semilla 42 y un conjunto estático normalizado a 6.400 muestras (`norm6400`). El checkpoint publicado corresponde al paso 50 de ese entrenamiento.

No se detalla en la información disponible la composición del dataset médico, el número de tokens totales consumidos, ni si se emplearon técnicas de RLHF o DPO posteriores al ajuste. Tampoco se documenta ninguna innovación técnica específica (decodificación especulativa, atención lineal u otras). El proceso de publicación incluyó la verificación de tamaños y hashes SHA256 de todos los ficheros remotos antes de eliminar el checkpoint local, lo que aporta trazabilidad sobre la integridad del artefacto.

## Capacidades

- Generación de texto conversacional en el dominio médico, según el pipeline declarado (`text-generation`, `conversational`).
- Hereda las capacidades del modelo base Qwen3-4B-Instruct-2507 en razonamiento general, código y matemáticas, aunque no se especifica el grado de conservación tras el ajuste fino.
- Soporte de diálogo multi-turno (tag `conversational`).
- Compatibilidad con text-generation-inference y endpoints (tags `text-generation-inference`, `endpoints_compatible`).
- Capacidades multilingües: no disponibles (los idiomas no se listan en la metadata).
- Tool calling, agentes y modo de razonamiento extendido: no se confirman para esta variante; el modelo base Qwen3-Instruct soporta etiquetas think, pero no hay evidencia de que el ajuste las preserve ni se documenta en la model card.

## Casos de uso

- Asistente clínico de triaje conversacional: el modelo puede gestionar diálogos multi-turno orientados a recabar síntomas y ofrecer orientación preliminar, aprovechando el ajuste específico sobre datos médicos estáticos.
- Educación médica y elaboración de material formativo: generación de explicaciones de conceptos clínicos o resúmenes de casos para profesionales en formación, con un tamaño que permite ejecución en GPUs de consumo.
- Soporte a documentación clínica: reescritura y estructuración de notas médicas o informes en formato consistente, integrable vía TGI en un endpoint interno.
- Investigación en NLP clínico: punto de partida reutilizable para comparativas de ajuste fino médico, dado que el checkpoint nativo veRL permite reanudar o auditar el entrenamiento.
- Sistemas de preguntas y respuestas sobre guías clínicas: con la ventana de contexto extraíble de la arquitectura Qwen3 (no confirmada aquí), serviría para consultas sobre protocolos y recomendaciones.
- Prototipado de chatbots especializados en un entorno controlado: la licencia Apache 2.0 y la exportación BF16 facilitan pruebas en vLLM o llama.cpp antes de decidir si escalar a un modelo mayor.
- Generación de resúmenes de literatura biomédica: condensación de abstracts y artículos para revisiones rápidas, siempre con validación humana de los datos extraídos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 8-9 GB para los pesos (4B parámetros a 2 bytes) más la memoria de activaciones y caché KV, lo que sitúa el rango práctico en 10-16 GB según la longitud de contexto configurada.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB de pesos; en 4 bits, alrededor de 3-4 GB.
- GPU recomendadas para producción: A100 40 GB, H100, L40S o A10G para servir vía TGI/vLLM con concurrencia moderada; una RTX 4090 (24 GB) o RTX 4080 (16 GB) son suficientes para inferencia BF16 en un único lote.
- GPUs de consumo: cabe en RTX 4090, RTX 4080, RTX 3090 (24 GB) y, en cuantizaciones de 4 bits, en GPUs de 8-12 GB como RTX 3070 o RTX 4060 Ti.
- Opciones de despliegue: text-generation-inference (tag oficial), vLLM, llama.cpp (requiere conversión a GGUF desde el export safetensors de la raíz), Ollama con importación manual, y endpoints compatibles con la API de TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Tamaño del repositorio: 25,7 GB (incluye las dos copias de los pesos: export BF16 y checkpoint nativo veRL/FSDP), por lo que se recomienda descargar selectivamente solo el export de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hyunlp-evateam3/20261018 rar-medicine (este) | 4B denso | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Checkpoint step 50 de ajuste fino médico con veRL |
| Qwen/Qwen3-4B-Instruct-2507 | 4B denso | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, amplia adopcion | Modelo base instructivo; referencia directa de este ajuste |
| Qwen3-8B / Qwen3-1.7B | 8B / 1.7B | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face | Alternativas de la misma familia para escalar o reducir presupuesto de hardware |
| Otros modelos médicos 4B (p. ej. variantes de Llama 3.1 8B o Phi-3) | 4-8B | No disponible en la informacion proporcionada | Variables | Variable | No se dispone de datos de comparación en la informacion facilitada |

La comparación cuantitativa no es posible porque el modelo no ha publicado benchmarks ni datos de idioma y contexto; la referencia directa es su base Qwen/Qwen3-4B-Instruct-2507, cuyo comportamiento general debería ser el punto de partida esperado antes del ajuste médico.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un ajuste fino sobre datos médicos estáticos, el modelo puede reflejar los sesgos presentes en ese conjunto, cuya composición no se detalla.
- Riesgo de alucinación: elevado en un modelo de 4B aplicado a dominio médico; cualquier salida clínica requiere validación humana antes de su uso.
- Limitaciones de contexto e idioma: no disponibles; no se confirman los idiomas soportados ni la longitud máxima de contexto tras el ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, redistribución y modificación; se debe conservar el aviso de licencia y no existe cláusula de no uso médico, por lo que la responsabilidad legal corresponde al integrador.
- Caveat de investigación: checkpoint intermedio (step 50) de un run experimental con 0 descargas y 0 likes; no hay evidencia pública de estabilidad, calidad ni regresión frente al modelo base.
- Tamaño del repo (25,7 GB) debido a la duplicación de pesos; descargar solo el directorio raíz si no se necesita el checkpoint veRL.
- No se proporcionan datos de idioma ni de cuantizaciones verificadas: los requisitos de hardware cuantizados son estimaciones basadas en el tamaño de parámetros.
- El contenido de la model card se limita a los metadatos del run; no hay guía de uso, plantilla de chat ni ejemplos, por lo que la integración debe basarse en la documentación de Qwen3-4B-Instruct-2507.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-050
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Organización autora: https://huggingface.co/hyunlp-evateam3
- Framework veRL (referencia técnica del entrenamiento): https://github.com/volcengine/verl
- Documentación de text-generation-inference: https://huggingface.co/docs/text-generation-inference
- Documentación de Qwen3: https://huggingface.co/docs/transformers/model_doc/qwen3
