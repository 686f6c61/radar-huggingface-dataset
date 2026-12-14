# lmnglzd/Qwen3.5-35B-FACEBOOK-PDEFAULT-E2-BF16

## Resumen

Qwen3.5-35B-FACEBOOK-PDEFAULT-E2-BF16 es un ajuste fino (finetune) del modelo Qwen3.5 de 35B, publicado por el usuario lmnglzd en Hugging Face. Se trata de un modelo de arquitectura MoE (mixture of experts) orientado a tareas multimodales de imagen-texto a texto, segun indica el pipeline image-text-to-text y la etiqueta qwen3_5_moe. El repositorio tiene un tamano de 72 GB y contiene 35.951.822.704 parametros totales en pesos completos.

El modelo se ha entrenado utilizando Unsloth y la libreria TRL de Hugging Face, segun declara el autor, con una licencia Apache 2.0. La model card es extremadamente escasa: no incluye informacion sobre datos de entrenamiento, hiperparametros, composicion del dataset ni resultados de evaluacion. El sufijo "FACEBOOK-PDEFAULT-E2" del nombre sugiere un ajuste orientado a algun tipo de tarea o dataset relacionado con Facebook, pero no hay documentacion que lo confirme.

La relevancia de este modelo es limitada como referencia publica: cuenta con 0 descargas y 0 likes en el momento de la consulta, y el autor no ha publicado detalles tecnicos sustanciales. Aun asi, se documenta aqui por su interes como ejemplo de finetune de la familia Qwen3.5 con soporte multimodal y por su licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen3.5 (tag qwen3_5_moe) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 segun el nombre del repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Qwen3.5 con arquitectura MoE, segun la etiqueta qwen3_5_moe del repositorio. El nombre del repo indica pesos en BF16 y un tamano de 72 GB, coherente con 35.951.822.704 parametros en precision bfloat16 (aproximadamente 2 bytes por parametro). No se dispone de informacion sobre el numero de expertos, la distribucion de parametros activos por token ni la longitud de contexto nativa.

El entrenamiento se realizo con Unsloth y TRL, segun la model card, que afirma un entrenamiento "2x mas rapido" gracias a Unsloth. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni los hiperparametros utilizados. El modelo base declarado es el mismo identificador del repo, lo que sugiere que el autor no ha documentado correctamente la cadena de ascendencia (el campo base_model apunta al propio modelo). No hay informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational.
- Procesamiento multimodal imagen-texto a texto (pipeline image-text-to-text), lo que implica capacidad de recibir imagenes y texto como entrada.
- Compatible con text-generation-inference (etiqueta endpoints_compatible), lo que facilita su despliegue en infraestructura TGI.
- Entrenado con Unsloth y TRL, lo que sugiere soporte para fine-tuning posterior eficiente.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles (en).

## Casos de uso

- Descripcion de imagenes en ingles: el modelo puede recibir una imagen y generar una descripcion textual, adecuado para tareas de alt-text o catalogacion visual en entornos de habla inglesa.
- Preguntas y respuestas sobre imagenes (VQA): util para prototipos de asistentes que respondan a preguntas sobre el contenido de una imagen, dado su pipeline image-text-to-text.
- Base para fine-tuning multimodal: al estar entrenado con Unsloth y TRL y tener licencia Apache 2.0, sirve como punto de partida para ajustes especificos en dominios visuales concretos.
- Experimentacion academica con arquitecturas MoE multimodales: su tamano de 35B en BF16 permite estudiar el comportamiento de mezcla de expertos en tareas vision-lenguaje.
- Despliegue en TGI para servicios de inferencia: la etiqueta endpoints_compatible indica compatibilidad con text-generation-inference, lo que facilita su integracion en pipelines de serving estandar.
- Generacion de texto conversacional en ingles: para chatbots o asistentes de proposito general en ingles, aunque sin datos de evaluacion que respalden su calidad.
- Prototipado de pipelines multimodal en investigacion: como modelo de referencia para comparar con otras variantes de Qwen3.5 en tareas de imagen-texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 72 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB para inferencia basica.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 36-40 GB; en 4 bits, alrededor de 18-22 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 80GB, H100 80GB o multiples GPU para BF16. Para cuantizacion 4 bits, una RTX 4090 (24 GB) podria ser suficiente en teoria, aunque no hay confirmacion.
- Cabe en GPU consumer: solo en cuantizaciones agresivas (4 bits) y con margen ajustado en RTX 4090 o similar; no cabe en BF16 en ninguna GPU consumer actual.
- Opciones de despliegue: text-generation-inference (TGI) por la etiqueta endpoints_compatible, transformers, y potencialmente llama.cpp/Ollama si se generan GGUF (no confirmado).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-35B-FACEBOOK-PDEFAULT-E2-BF16 (este) | 35,95B | no disponible | Apache 2.0 | Si (image-text-to-text) | Hugging Face, 0 descargas |
| Qwen3.5 base (familia) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros finetunes Qwen3.5 en Unsloth | variable | no disponible | variable | variable | Hugging Face |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas concretas; la informacion publica sobre este modelo y sobre la familia Qwen3.5 en el momento de la consulta es insuficiente.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, evaluacion ni limitaciones declaradas por el autor.
- El campo base_model apunta al propio repositorio, lo que impide trazar la ascendencia real del modelo.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion no cuantificado: sin benchmarks ni evaluaciones publicadas.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos de genero, raza o dominio.
- 0 descargas y 0 likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), la ausencia de documentacion tecnica desaconseja su uso en produccion sin una evaluacion propia exhaustiva.
- El nombre del repo sugiere un ajuste orientado a un dominio concreto (posiblemente relacionado con Facebook), pero no hay confirmacion; usarlo fuera de ese dominio podria dar resultados pobres.
- No se especifica la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/lmnglzd/Qwen3.5-35B-FACEBOOK-PDEFAULT-E2-BF16
- Unsloth (GitHub): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
- Text-generation-inference: https://github.com/huggingface/text-generation-inference
