# alphaedge-ai/gemma-3-4b-it-new-16384

## Resumen

`gemma-3-4b-it-new-16384` es una version recortada (trimmed) del modelo multimodal `google/gemma-3-4b-it` de Google, publicada por el usuario `alphaedge-ai`. El recorte se ha aplicado sobre el vocabulario del tokenizador, reduciendolo de 262.144 a 16.384 tokens (un 93,75% menos), lo que elimina los tokens poco frecuentes en nevari (newari) y reduce el numero total de parametros del modelo en un 14,63%, pasando de 4.300.079.472 a 3.670.770.032 parametros.

El objetivo es obtener una variante mas ligera y con menor huella de memoria para generacion de texto y conversacion en nevari, manteniendo un comportamiento cercano al modelo original dentro de ese idioma. El recorte se realizo con el metodo de trimming documentado por Hugging Face, usando 89.471 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes.

Es relevante porque demuestra una tecnica de compresion de vocabulario aplicada a un modelo Gemma 3 instruct de 4B, con pipeline `image-text-to-text` en el Hub (hereda la naturaleza multimodal del modelo base) y compatibilidad con `text-generation-inference`, lo que facilita su despliegue en endpoints. El modelo conserva la licencia Gemma y no esta afiliado ni respaldado por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 3 (modelo multimodal base); detalles de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 3.670.770.032 (frente a 4.300.079.472 del original) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada (el sufijo "16384" del nombre alude al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el repo contiene pesos en safetensors |
| Idiomas soportados | Nevari (newari), segun la model card; el resto de idiomas puede degradarse por la eliminacion de tokens |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del Hub: tamano del repositorio 7,3 GB, pipeline `text-generation`, etiquetas `image-text-to-text`, `trimmed`, `conversational`, `text-generation-inference`, `endpoints_compatible`, `region:eu`. Modelo base: `google/gemma-3-4b-it`.

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es un derivado por recorte de vocabulario de `google/gemma-3-4b-it`. La arquitectura subyacente es la de Gemma 3, un transformer multimodal (entrada de imagen y texto) descrito en el informe tecnico arXiv:2503.19786. La intervencion consiste en reducir la matriz de embeddings y la capa de salida (lm_head) para quedarse solo con los 16.384 tokens mas relevantes para nevari, identificados mediante mineria sobre 89.471 textos del dataset `lbourdois/fineweb-2-trimming`.

No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset de preentrenamiento de Gemma 3 ni sobre etapas de RLHF o DPO en esta variante; la model card no documenta reentrenamiento posterior al recorte, por lo que se asume que los pesos restantes son los del modelo base. La innovacion tecnica destacable es el propio metodo de trimming, que reduce el tamano del vocabulario un 93,75% y el numero de parametros un 14,63% manteniendo, segun el autor, un rendimiento similar al original en el idioma objetivo.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat (la model card muestra el uso de `apply_chat_template`).
- Capacidad multimodal heredada del modelo base Gemma 3 (etiqueta `image-text-to-text` en el Hub), aunque la model card solo documenta ejemplos de texto.
- Generacion de texto en nevari como idioma principal; el resto de idiomas puede verse afectado por la reduccion de vocabulario.
- Compatibilidad con `text-generation-inference` y endpoints compatibles, segun las etiquetas del Hub.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo thinking ni agentes multi-paso.

## Casos de uso

- Generacion de texto y chat en nevari: el modelo puede atender conversaciones en ese idioma con un vocabulario especifico de 16.384 tokens, lo que reduce el coste de embeddings y la huella de memoria frente al Gemma 3 original.
- Despliegue en entornos con recursos limitados: al tener un 14,63% menos de parametros y un vocabulario mucho menor, es adecuado para servir en GPUs de gama media o en endpoints con presupuesto de memoria ajustado.
- Aplicaciones de traduccion o asistencia linguistica para nevari: puede usarse como base para tareas de generacion y reescritura en ese idioma, aprovechando el vocabulario recortado especificamente para el.
- Prototipado rapido con transformers: la model card incluye un ejemplo completo de carga con `AutoModelForCausalLM` y `AutoTokenizer`, lo que facilita integrarlo en notebooks y pipelines de investigacion.
- Servicio via text-generation-inference: las etiquetas `text-generation-inference` y `endpoints_compatible` indican que puede desplegarse en infraestructura de inferencia gestionada.
- Investigacion sobre compresion de vocabulario: sirve como caso practico para evaluar el impacto del trimming en calidad y memoria frente al modelo base.
- Fine-tuning ligero en nevari: al reducir el tamano de la matriz de embeddings, el coste de adaptar el modelo a tareas especificas del idioma es menor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.670.770.032 parametros, en fp16 se situaria en torno a 7,3 GB solo de pesos, y en cuantizaciones de 8 bits o 4 bits aproximadamente la mitad y un cuarto respectivamente (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamano de pesos en fp16 seria necesario al menos una GPU con 8 GB o mas de VRAM, y con cuantizacion podria caber en GPUs de 6-8 GB (estimacion no verificada).
- Opciones de despliegue: transformers (documentado en la model card) y text-generation-inference (segun etiquetas del Hub). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-new-16384 | 3.670.770.032 | 16.384 | No disponible | Gemma Terms of Use | Hugging Face (7 descargas) |
| google/gemma-3-4b-it | 4.300.079.472 | 262.144 | No disponible en esta ficha | Gemma Terms of Use | Hugging Face (modelo base oficial) |
| Otras variantes trimmed de Gemma 3 | No disponible | No disponible | No disponible | Gemma Terms of Use | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base oficial, ya que no se dispone de datos de otras alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Al eliminar tokens del vocabulario, el modelo puede degradarse en idiomas distintos del nevari, tal como advierte la propia model card.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos antes de usar el modelo en produccion.
- El modelo no esta afiliado ni respaldado por Google, segun la model card.
- El sufijo "16384" del nombre hace referencia al tamano del vocabulario, no a la longitud de contexto; no debe interpretarse como ventana de 16.384 tokens.
- El numero de descargas (7) y likes (0) es muy bajo, por lo que no hay evidencia comunitaria de calidad ni de estabilidad en produccion.
- No se documenta soporte de tool calling ni de agentes, por lo que no deberia asumirse en integraciones que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-new-16384
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
