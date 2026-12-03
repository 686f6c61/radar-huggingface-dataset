# AstoriasAI/GLM-5.3-Flash-Abliterated-MXFP4

## Resumen

GLM-5.3-Flash-Abliterated-MXFP4 es una versión cuantizada y modificada del modelo zai-org/GLM-5.3-Flash, publicada por el usuario AstoriasAI en Hugging Face. Se trata de un modelo de arquitectura MoE (Mixture of Experts) orientado a tareas multimodales de imagen-texto-a-texto, distribuido en formato safetensors con cuantización MXFP4 (4 bits en formato microscaling) mediante la herramienta Quark. El repositorio contiene 168.591.645.534 parámetros totales y ocupa 185,1 GB.

La modificación "abliterated" indica que el modelo ha sido sometido a una técnica de eliminación de la dirección de rechazo en el espacio de activaciones, un procedimiento habitual para reducir las negativas del modelo ante ciertas peticiones. Esta versión está pensada para despliegue en infraestructuras de inferencia como vLLM o SGLang, y declara compatibilidad con endpoints. El modelo base pertenece a la familia GLM-5.3 de Zhipu AI (zai-org), sucesora de la línea GLM-4.5 y GLM-4.6.

La relevancia de esta ficha radica en que combina tres factores poco habituales: cuantización de baja precisión para un modelo de gran tamaño, capacidades multimodales de entrada de imagen, y una licencia MIT declarada en el repositorio (aunque el modelo base puede tener condiciones propias). El acceso está restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tag `glm5_next`, transformer multimodal |
| Parametros totales | 168.591.645.534 (≈168,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (4 bits microscaling), etiquetado como 8-bit en los tags; herramienta Quark |
| Idiomas soportados | en, zh |
| Licencia | MIT (declarada en el repo); el modelo base puede tener condiciones adicionales |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 185,1 GB |
| Acceso | restringido (gated) |
| Descargas / likes | 22 / 3 |
| Fecha de creacion | 2026-11-24 |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada del GLM-5.3-Flash de zai-org, construido sobre la arquitectura `glm5_next`, que corresponde a la generación siguiente de la familia GLM con mezcla de expertos. La información disponible no detalla el número de expertos, el ratio de activación, la dimensión oculta ni la composición exacta del dataset de entrenamiento del modelo base. El pipeline declarado es `image-text-to-text`, lo que confirma que el modelo acepta imágenes como entrada además de texto.

La modificación principal respecto al modelo base es doble: por un lado, la cuantización a MXFP4 realizada con Quark, que reduce el peso del checkpoint a 185,1 GB para 168,6 B de parámetros; por otro, la técnica de abliteration, que elimina selectivamente la dirección de rechazo en las activaciones internas. No se dispone de información sobre el proceso de RLHF, DPO o el número de tokens de entrenamiento del modelo original en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento de entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y respuesta multi-turno (etiqueta `conversational`).
- Compatibilidad declarada con endpoints y con motores de inferencia vLLM y SGLang.
- Capacidad de function calling / tool calling: no confirmada explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Modo thinking o razonamiento extendido: no disponible en la información.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue en producción con vLLM o SGLang: el modelo declara soporte para ambos motores y formato safetensors, lo que permite servirlo con atención paginada y batching continuo en clústeres con GPUs de gran memoria.
- Análisis de documentos con imágenes: al aceptar entrada image-text-to-text, puede extraer información de capturas, diagramas o formularios combinando texto e imagen en una sola llamada.
- Asistentes conversacionales multilingües en inglés y chino: el modelo cubre ambos idiomas de forma nativa, adecuado para productos dirigidos a mercados asiáticos o comunidades bilingües.
- Investigación sobre alineación y seguridad: la variante abliterated es útil para estudiar el comportamiento del modelo sin la capa de rechazo, comparando respuestas frente al modelo base.
- Evaluación de cuantización MXFP4: sirve como referencia para medir la degradación de calidad de un MoE de 168 B al pasar a 4 bits con Quark, frente al checkpoint en precisión completa.
- Prototipado de pipelines multimodales con la librería transformers: al estar publicado en formato transformers, se puede cargar directamente para experimentación sin infraestructura de servido dedicada.
- Fine-tuning ligero o adaptación de dominio: el checkpoint cuantizado puede servir de base para LoRA sobre tareas específicas, aunque la cuantización limita algunas técnicas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 185,1 GB en MXFP4, por lo que se necesita al menos esa cantidad de memoria agregada entre GPUs para cargarlo en memoria.
- GPU recomendadas: clústeres multi-GPU con A100 80 GB, H100 80 GB o H200; se requieren al menos 3 GPUs de 80 GB solo para los pesos, más overhead de KV cache y activaciones.
- No cabe en GPUs de consumo (RTX 4090, 3090, etc.) de forma completa; requeriría offloading a CPU/RAM, con latencia muy alta.
- Opciones de despliegue: vLLM y SGLang (soportados explícitamente por los tags); transformers para carga directa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Abliterated-MXFP4 (este) | 168,6 B (MoE) | no disponible | MIT (repo) | safetensors MXFP4 | Cuantizado 4-bit, abliterated, multimodal |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | no disponible | no disponible | Modelo base sin cuantizar ni modificar |
| Otros MoE abliterated de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información |

## Limitaciones y advertencias

- La técnica de abliteration elimina la dirección de rechazo, lo que puede aumentar la probabilidad de respuestas dañinas, sesgadas o inapropiadas; no es recomendable para aplicaciones orientadas al usuario final sin filtros adicionales.
- La cuantización MXFP4 introduce pérdida de precisión respecto al modelo base; la degradación exacta en benchmarks no está documentada.
- Solo se declaran idiomas inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado.
- El acceso al repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Aunque el repo declara licencia MIT, el modelo base zai-org/GLM-5.3-Flash puede tener condiciones de uso propias que prevalezcan; conviene revisar la licencia del modelo original antes de uso comercial.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de fidelidad para esta variante.
- El tamaño del checkpoint (185,1 GB) y los requisitos de VRAM limitan su uso a infraestructuras con múltiples GPUs de alta gama.
- No se dispone de información sobre la longitud de contexto soportada, lo que impide planificar aplicaciones con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AstoriasAI/GLM-5.3-Flash-Abliterated-MXFP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Herramienta Quark (cuantización): no disponible en la información proporcionada
- Documentación de vLLM: no disponible en la información proporcionada
- Documentación de SGLang: no disponible en la información proporcionada
