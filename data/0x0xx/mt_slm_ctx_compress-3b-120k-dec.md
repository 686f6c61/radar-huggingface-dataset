# 0x0xx/mt_slm_ctx_compress-3b-120k-dec

## Resumen

mt_slm_ctx_compress-3b-120k-dec es un ajuste fino (fine-tune) del modelo ibm-granite/granite-4.0-h-micro, publicado por el usuario 0x0xx en Hugging Face. Se trata de un modelo de lenguaje de aproximadamente 3.190 millones de parametros entrenado para una tarea especifica de compresion de contexto dentro de la denominada arena "ctx_compress-3b-120k-dec" de la plataforma Microtensor. El nombre del repositorio indica que el objetivo es manejar contextos de hasta 120.000 tokens mediante tecnicas de compresion de contexto, si bien no se detalla el mecanismo exacto en la model card.

El modelo hereda la arquitectura del modelo base de IBM, un transformer hibrido con mezcla de expertos (MoE) de la familia Granite 4.0, del que toma tanto la estructura como los pesos iniciales. El ajuste se ha realizado siguiendo una receta de entrenamiento documentada en el archivo `training/recipe.json` del repositorio, aunque la model card no reproduce su contenido ni ofrece detalles sobre el dataset, el numero de tokens de entrenamiento o el proceso de alineacion.

La relevancia de esta ficha es limitada: el modelo cuenta con cero descargas y cero likes en el momento de la consulta, no se han publicado resultados de benchmarks y la licencia es una licencia personalizada (microtensor-submission) vinculada a los terminos de la plataforma Microtensor. Es, por tanto, un artefacto de competicion o experimentacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con mezcla de expertos (granitemoehybrid), derivado de ibm-granite/granite-4.0-h-micro |
| Parametros totales | 3.191.396.096 (aproximadamente 3,19 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens (segun el identificador del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (licencia personalizada, enlazada a los terminos de Microtensor) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,4 GB |
| Modelo base | ibm-granite/granite-4.0-h-micro |
| Metodo de ajuste | no disponible en detalle (referencia a `training/recipe.json`) |

## Arquitectura y entrenamiento

El modelo se construye sobre ibm-granite/granite-4.0-h-micro, un modelo de IBM perteneciente a la familia Granite 4.0 con arquitectura hibrida y mezcla de expertos. La etiqueta `granitemoehybrid` confirma que combina capas de atencion con componentes de tipo MoE, una configuracion disenada para reducir el coste computacional en inferencia activando solo una fraccion de los parametros por token. El fine-tune conserva esta estructura y anade un ajuste orientado a compresion de contexto para la arena `ctx_compress-3b-120k-dec`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas introducidas por el autor. La model card remite al archivo `training/recipe.json` para conocer el metodo, pero no reproduce su contenido. Tampoco se documenta si el ajuste incluye decodificacion especulativa, atencion lineal u otras optimizaciones. Todo lo relativo al proceso de entrenamiento debe considerarse no disponible.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Granite 4.0.
- Procesamiento de contextos largos, con un limite nominal de 120.000 tokens segun el identificador del modelo (no verificado en la model card).
- Compresion de contexto como tarea especializada de la arena para la que fue entrenado.
- Razonamiento y generacion de codigo: capacidades presumibles del modelo base, no verificadas en esta ficha.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Experimentacion en compresion de contexto: el modelo puede emplearse para probar tecnicas de resumen y compresion de documentos largos de hasta 120.000 tokens, evaluando la fidelidad de la informacion retenida frente al texto original.
- Investigacion academica sobre contextos extendidos: sirve como punto de partida para estudiar como un fine-tune sobre un MoE hibrido afecta al rendimiento en tareas de recuperacion de informacion en ventanas largas.
- Evaluacion comparativa de arenas: util para participantes de la plataforma Microtensor que quieran reproducir o comparar resultados dentro de la arena `ctx_compress-3b-120k-dec`.
- Procesamiento de documentacion tecnica extensa: en escenarios controlados, podria resumir manuales o expedientes largos, aunque la ausencia de benchmarks y de garantias de calidad desaconseja su uso en produccion sin validacion previa.
- Prototipado de pipelines de retrieval aumentado: el modelo puede integrarse en un prototipo de RAG para comprimir pasajes recuperados antes de pasarlos a un modelo mayor, siempre que se valide su calidad de forma empirica.
- Base para nuevos fine-tunes: al ser un modelo de 3,19 mil millones de parametros en formato safetensors, puede servir como inicializacion para experimentos posteriores de ajuste en tareas de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones se rellenaran "a partir del registro tras la primera epoca", pero no incluye ningun valor numerico.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision de 16 bits (bf16/fp16), los 3,19 mil millones de parametros ocupan aproximadamente 6,4 GB, a los que hay que sumar la memoria para el cache KV. Con contexto de 120.000 tokens, el cache KV puede crecer de forma significativa y superar con creces el peso de los parametros; se recomienda planificar con margen amplio.
- Cuantizacion: no se han publicado versiones cuantizadas (GGUF, AWQ, GPTQ) en el repositorio; solo hay safetensors.
- GPU recomendadas: para inferencia en precision completa con contextos largos, se aconseja una GPU con al menos 24 GB de VRAM (RTX 4090, A10G, L4) y, preferiblemente, A100 o H100 para contextos cercanos a los 120.000 tokens.
- Cabe en GPU de consumo: si, en tarjetas con 12-16 GB para contextos cortos en bf16; para contextos largos se necesita mas memoria o tecnicas de atencion eficiente.
- Opciones de despliegue: vLLM, TGI o transformers con `AutoModelForCausalLM` (el repositorio declara compatibilidad con esta clase). llama.cpp y Ollama requeririan conversion a GGUF, no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3,19 mil millones | 120.000 (nominal) | microtensor-submission | Hugging Face, 0 descargas |
| ibm-granite/granite-4.0-h-micro (modelo base) | no disponible en esta ficha | no disponible en esta ficha | licencia de IBM (consultar model card) | Hugging Face, modelo oficial de IBM |
| Alternativas de ~3B para contexto largo | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo ni de alternativas comparables verificadas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia empirica de su calidad en ninguna tarea.
- Model card incompleta: no documenta dataset, metodo de entrenamiento, idiomas ni limitaciones.
- Licencia restrictiva: la licencia microtensor-submission remite a los terminos de Microtensor; es imprescindible revisar dichos terminos antes de cualquier uso comercial.
- Riesgo de alucinacion: inherente a los modelos generativos y no mitigado de forma documentada en este ajuste.
- Sesgos conocidos: no documentados; al heredar el modelo base, podria arrastrar los sesgos de este, pero no hay informacion al respecto.
- Contexto nominal de 120.000 tokens no verificado: el identificador sugiere esa longitud, pero la model card no la confirma ni detalla el mecanismo de compresion.
- Sin versiones cuantizadas: dificulta el despliegue en hardware modesto.
- Cero adopcion: sin descargas ni likes, no hay comunidad que haya validado el modelo.
- Fecha de creacion futura (2026-12-07): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0x0xx/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia de Microtensor: https://www.microtensor.cloud/terms
