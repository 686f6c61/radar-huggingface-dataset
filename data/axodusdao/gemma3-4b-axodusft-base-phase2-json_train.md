# AxodusDAO/gemma3-4B-AxodusFT-BASE-phase2-JSON_train

## Resumen

Gemma3-4B-AxodusFT-BASE-phase2-JSON_train es un ajuste fino (finetune) de 16 bits del modelo AxodusDAO/gemma3-4B-AxodusFT-BASE, que a su vez deriva de la familia Gemma 3 de Google. Lo desarrolla el usuario AxodusDAO y se publica en Hugging Face con licencia Apache 2.0. El nombre del repositorio sugiere una segunda fase de entrenamiento orientada a la generacion y el manejo de JSON, aunque la model card no documenta explicitamente la composicion del dataset ni el objetivo exacto del ajuste.

El modelo conserva la arquitectura multimodal de Gemma 3 (procesa texto e imagen, pipeline image-text-to-text) con 4.300.079.472 parametros totales en formato safetensors y un tamano de repositorio de 8,6 GB, coherente con pesos en FP16. Esta pensado para generacion de texto conversacional y tareas de instrucciones en ingles.

Su relevancia es limitada pero concreta: sirve como ejemplo de pipeline de ajuste fino acelerado con Unsloth y TRL sobre un modelo pequeno y de licencia permisiva, util para quien quiera reproducir el flujo o evaluar un modelo de 4B con capacidades multimodales en hardware de consumo. No obstante, la ausencia de benchmarks publicados y el caracter experimental del autor obligan a tratarlo con cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 3), no disponible el detalle exacto de capas y atencion |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en FP16 (16 bits); no se documentan otras variantes |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un finetune de Gemma 3 de 4B, una arquitectura transformer multimodal que acepta entradas de texto e imagen (pipeline image-text-to-text). El ajuste se realizo sobre AxodusDAO/gemma3-4B-AxodusFT-BASE, que constituye la primera fase del entrenamiento del autor. La model card indica que el entrenamiento se acelero 2x usando Unsloth junto con la libreria TRL de Hugging Face, lo que apunta a un flujo de supervised fine-tuning (SFT) con tecnicas de optimizacion de memoria y velocidad.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. El sufijo "phase2-JSON_train" del nombre sugiere un enfasis en datos o tareas relacionadas con JSON, pero no hay detalle tecnico publicado al respecto. Tampoco se especifican innovaciones como decodificacion especulativa o atencion lineal mas alla de lo que aporta la arquitectura base de Gemma 3.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), heredado de la arquitectura Gemma 3.
- Razonamiento e instrucciones generales, segun la base Gemma 3.
- Posible manejo de estructuras JSON por el enfasis declarado en el nombre del repositorio, aunque no esta documentado ni verificado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, audio): no disponibles.

## Casos de uso

- Generacion de JSON estructurado en pipelines de datos: dado el enfasis del nombre del repositorio, se puede emplear para transformar texto libre en objetos JSON para integracion con APIs, aunque requiere validacion previa por falta de benchmarks.
- Prototipado de asistentes conversacionales en ingles: su tamano de 4B permite desplegarlo en una GPU de consumo y probar flujos de dialogo multi-turno antes de escalar a modelos mayores.
- Experimentacion con modelos multimodales: al aceptar imagen y texto, sirve para prototipar tareas de descripcion de imagenes o extraccion de informacion de capturas y documentos escaneados.
- Reproduccion de pipelines de ajuste fino: el modelo documenta el uso de Unsloth y TRL, por lo que es util como referencia para quien quiera replicar un flujo de SFT acelerado sobre Gemma 3.
- Evaluacion comparativa de finetunes pequenos: con licencia Apache 2.0 y 4B de parametros, encaja en bancos de pruebas internos para medir calidad frente a la base sin ajustar.
- Educacion e investigacion: su licencia permisiva y su tamano manejable lo hacen adecuado para entornos academicos donde se necesita un modelo multimodal pequeno para experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8,6 GB solo para los pesos, mas memoria para el contexto y las activaciones; en la practica se recomiendan al menos 12-16 GB.
- Cuantizacion a 8 bits: en torno a 4,5-5 GB de pesos, viable en GPUs de 8 GB.
- Cuantizacion a 4 bits: en torno a 2,5-3 GB de pesos, viable en GPUs de 6-8 GB con margen limitado.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB) o H100 para mayor throughput; tambien cabe en RTX 4080 (16 GB) en FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y en tarjetas de 8 GB con cuantizacion a 4 u 8 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp y Ollama requeririan conversion a GGUF, no documentada en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma3-4B-AxodusFT-BASE-phase2-JSON_train | 4,3B | no disponible | si (imagen-texto) | Apache 2.0 | Hugging Face |
| Gemma 3 4B (base de Google) | 4B | no disponible en esta ficha | si (imagen-texto) | Gemma Terms of Use | Hugging Face, Vertex AI |
| Qwen2.5-VL 3B | ~3B | no disponible en esta ficha | si (imagen-texto) | Apache 2.0 | Hugging Face |
| Llama 3.2 3B | 3B | 128K | no | Llama 3.2 Community License | Hugging Face, Meta |

La comparativa se limita a caracteristicas generales porque no hay benchmarks publicados de este finetune. Frente a la base Gemma 3 4B, la diferencia principal es la licencia Apache 2.0 declarada en este repositorio, aunque conviene verificar la compatibilidad con los terminos de la base original.

## Limitaciones y advertencias

- No hay benchmarks ni evaluaciones publicadas que respalden la calidad del ajuste.
- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion inherente a los modelos de 4B, agravado por la falta de evaluacion.
- El enfasis en JSON no esta documentado: el modelo puede no producir JSON valido de forma consistente sin validacion externa.
- La licencia Apache 2.0 declarada debe contrastarse con los terminos de uso de Gemma 3 de Google, de los que deriva en ultima instancia.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- El autor es un usuario individual (AxodusDAO), no un laboratorio consolidado; no hay garantias de mantenimiento.
- No se documentan la longitud de contexto ni el comportamiento con entradas largas, lo que dificulta planificar su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AxodusDAO/gemma3-4B-AxodusFT-BASE-phase2-JSON_train
- Modelo base: https://huggingface.co/AxodusDAO/gemma3-4B-AxodusFT-BASE
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: no se proporciona enlace directo en la informacion disponible
