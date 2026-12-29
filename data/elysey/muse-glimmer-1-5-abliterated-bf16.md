# elysey/Muse-Glimmer-1.5-Abliterated-BF16

## Resumen

Muse-Glimmer-1.5-Abliterated-BF16 es una variante «abliterated» del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario elysey en Hugging Face. La modificacion consiste en extraer direcciones de rechazo (refusal directions) mediante SVD multidireccional por capa a partir de activaciones emparejadas de prompts nocivos e inocuos, y ablacionarlas del residual stream de las capas intermedias y tardias (22-24 y 37-49). El resto de componentes —codificador visual, embeddings, tokenizador, plantilla de chat y configuracion del procesador— se mantiene identico al modelo base.

El modelo tiene 29.776.626.688 parametros almacenados en safetensors BF16 repartidos en 30 shards, con un repositorio de 59,6 GB, y se distribuye con la misma licencia Apache 2.0 del modelo base. Su pipeline declarado es image-text-to-text, por lo que cubre tareas de vision-lenguaje y conversacion multimodal. Es relevante ahora como ejemplo de la practica de «abliteracion» aplicada a un modelo multimodality de ~30B, una tecnica que reduce las negativas aprendidas del modelo pero que introduce riesgos de seguridad en produccion que conviene evaluar antes de adoptarla.

La ficha se limita a los datos publicados en la informacion disponible: no hay datos de idiomas, cuantizaciones ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text); detalles de la arquitectura interna no disponibles |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | No aplica (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No se distribuyen cuantizaciones; pesos en BF16. Cuantizaciones GGUF/AWQ/GPTQ no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (segun metadatos del Hub y la model card) |
| Formato de pesos | safetensors (BF16, 30 shards, ~59,6 GB) |

## Arquitectura y entrenamiento

El modelo base es meta-models/Muse-Glimmer-1.5-30B, un modelo multimodal con codificador visual y pipeline image-text-to-text. La variante presentada modifica unicamente el residual stream: se calculan direcciones de rechazo mediante SVD multidireccional por capa sobre activaciones de pares de prompts nocivos y benignos, y se ablan las direcciones resultantes en las capas 22-24 y 37-49. No se reprograma ningun componente del codificador visual, los embeddings, el tokenizador ni la plantilla de chat.

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas del modelo base. La unica informacion tecnica adicional es que requiere transformers >= 5.15 para soporte nativo de Muse Glimmer, con AutoModelForImageTextToText y dtype bfloat16. Tampoco se detalla el proceso de extraccion de direcciones (numero de prompts, umbrales, evaluacion de seguridad posterior).

## Capacidades

- Generacion de texto y conversacion multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento y respuesta a instrucciones heredados del modelo base.
- Presunta capacidad de codigo y matematicas, aunque no hay datos verificados en la informacion disponible.
- Tool calling y function calling: no se documenta soporte explicito.
- Soporte de agentes y razonamiento multi-paso: no se documenta explicitamente.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Capacidad especial: reduccion de rechazos (refusal ablation) en las capas 22-24 y 37-49, lo que permite respuestas a peticiones que el base rechazaria.

## Casos de uso

- Evaluacion de seguridad de modelos multimodales: el modelo sirve como banco de pruebas para estudiar como la ablacion de direcciones de rechazo afecta a las tasas de respuesta a prompts nocivos, comparando contra el base.
- Investigacion en interpretabilidad: los resultados de SVD por capa y la ablacion localizada (22-24, 37-49) permiten analizar donde reside la representacion del rechazo en un modelo vision-lenguaje de ~30B.
- Generacion de descripciones de imagen (image captioning) controlada: el pipeline image-text-to-text se puede usar para etiquetado semiautomatico de datos de vision con control sobre el estilo de respuesta.
- Asistentes de accesibilidad: descripcion de escenas y lectura de imagenes en conversaciones multi-turno, aprovechando la ventana de contexto (no publicada) para mantener el hilo.
- Prototipos de agentes conversacionales multimodales: integracion como componente de razonamiento sobre capturas de pantalla o documentos, siempre con revision de seguridad propia.
- II. Analisis de documentos en texto e imagen: extraccion y resumen de contenido visual para pipelines internos de procesamiento, con la advertencia de que las politicas de seguridad del modelo base estan parcialmente desactivadas.
- Nodo de evaluacion comparativa (A/B): comparar respuestas y tasas de alucinacion frente al base en tareas benignas para cuantificar el coste de la abliteracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 29,8B parametros requieren unos 60 GB de pesos, por lo que en GPU hacen falta aproximadamente 64-80 GB de VRAM si se usa el modelo completo sin cuantizar.
- GPU recomendadas: para BF16 completo, arreglos como H100 80 GB, A100 80 GB o varias GPU (por ejemplo, 2x RTX 4090 con offload y paralelismo). Con el repo de 59,6 GB en 30 shards, el despliegue exige carga multi-dispositivo.
- Cabe en consumer GPU: no en BF16. Solo con cuantizacion de terceros (no distribuida) podria plantearse en 2x RTX 4090 24 GB; no hay datos de cuantizaciones oficiales.
- Opciones de despliegue: transformers >= 5.15 (uso nativo documentado con AutoModelForImageTextToText y device_map="auto"). vLLM, llama.cpp, Ollama, TGI: no se documentan soportes; no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elysey/Muse-Glimmer-1.5-Abliterated-BF16 | ~29,8B (BF16) | no disponible | Refusals ablacionados (capas 22-24, 37-49) | Apache 2.0 | Hugging Face, transformers >= 5.15 |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~30B | no disponible | Politicas de rechazo del base | Apache 2.0 | Hugging Face |
| Otros modelos multimodales de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay resultados de benchmarks ni datos publicos adicionales para comparar rendimiento frente a alternativas. La unica comparacion factual es con el modelo base, que conserva intactas las politicas de rechazo.

## Limitaciones y advertencias

- Seguridad: al ablacionar direcciones de rechazo se elimina parcialmente la capacidad del modelo para negarse ante peticiones daninas o no eticas. No es apto para despliegues publicos sin filtros de entrada/salida y revision de politicas.
- Riesgo de alucinacion: no hay evaluaciones de factualidad publicadas; la ablacion puede alterar la calibracion de las respuestas.
- Capas modificadas: solo se intervienen las capas 22-24 y 37-49; el efecto sobre capas tempranas y tardias no esta documentado.
- Idiomas y contexto: no disponibles; conviene validar el comportamiento antes de asumir cobertura multilingue.
- Licencia: Apache 2.0 permite uso comercial, pero la responsabilidad legal por el uso del modelo sin salvaguardas recae en el desplegador. El repo incluye un archivo LICENSE del modelo base.
- Produccion: dependencia de transformers >= 5.15; no hay soporte documentado en motores de inferencia habituales (vLLM, TGI, llama.cpp) ni cuantizaciones oficiales.
- Procedencia: publicacion de usuario comunitario (elysey), sin revisión de seguridad publicada, descargas bajas (49) y sin valoraciones (0 likes); el procedimiento de ablacion no se ha auditado.
- Formato: 30 shards y ~59,6 GB hacen inviable la carga en una sola GPU consumer; se necesita planificacion de memoria o cuantizacion externa.
- Etiquetas think: no se mencionan en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/elysey/Muse-Glimmer-1.5-Abliterated-BF16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GitHub del autor: https://github.com/e1ysey
- Perfil de Hugging Face del autor: https://huggingface.co/elysey
- Perfil en X: https://x.com/elysey_
- Papers, blogs y demos: no disponibles en la informacion proporcionada.
