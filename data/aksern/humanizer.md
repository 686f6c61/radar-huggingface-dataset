# aksern/humanizer

## Resumen

aksern/humanizer es un ajuste fino (fine-tune) de Llama 3.2 3B orientado especificamente a la reescritura de texto generado por IA para hacerlo sonar mas natural y menos formulario. Lo desarrolla el usuario independiente aksern y se publica bajo licencia OpenMDW-1.1. El modelo parte de `unsloth/Llama-3.2-3B-bnb-4bit` y cuenta con 3.212.749.824 parametros reales en formato safetensors, lo que lo situa en la categoria de modelos compactos aptos para inferencia local.

El problema que aborda es concreto: el texto producido por modelos de lenguaje tiende a presentar estructuras repetitivas, conectores formulaicos y un tono excesivamente estructurado. Este modelo se entrena para transformar ese texto preservando el significado original, en lugar de actuar como un asistente conversacional general. El autor declara el puesto #20 en HumanizeBench V2 con una puntuacion de 37,60, un dato que debe interpretarse con cautela porque no se aportan detalles sobre la metodologia de evaluacion.

Su relevancia actual reside en que demuestra que una tarea de transformacion de texto acotada puede cubrirse con un modelo de 3B parametros ejecutable en hardware de consumo, sin necesidad de infraestructura de centro de datos. No obstante, la informacion publica es escasa: no se detallan idiomas soportados, composicion del dataset de entrenamiento ni resultados en benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 3B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (el modelo base se distribuye en bnb-4bit; el fine-tune se publica en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B, un transformer decoder-only con atencion causal estandar. El fine-tune parte de la version cuantizada en 4 bits de Unsloth (`unsloth/Llama-3.2-3B-bnb-4bit`), aunque los pesos publicados en el repositorio estan en safetensors con 3.212.749.824 parametros reales, es decir, en precision completa o media tras la fusion de adaptadores. El tamano del repositorio es de 12,9 GB, coherente con pesos en bfloat16 o float16.

No se especifica en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado clasico. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El unico dato de entrenamiento implicito es el enfoque: ajuste fino especializado en reescritura y humanizacion de texto, no en conversacion general. El ejemplo de uso de la model card emplea `apply_chat_template` con `add_generation_prompt=False`, lo que sugiere que el modelo espera el texto a transformar como turno de usuario y genera la reescritura directamente.

## Capacidades

- Reescritura de texto: transforma prosa generada por IA en texto mas natural, reduciendo formulismos y repeticiones.
- Preservacion de significado: el objetivo declarado es mantener la informacion, las afirmaciones y la intencion del texto original.
- Generacion de texto autoregresiva estandar, heredada de la base Llama 3.2 3B.
- Inferencia ligera en hardware de consumo, segun el autor.
- Comportamiento acotado: el autor lo describe como optimizado para transformacion de texto, no para generacion generalista sin restricciones.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Edicion de borradores generados por IA: el modelo recibe un parrafo producido por otro LLM y devuelve una version con fraseo mas natural, util en flujos de publicacion de contenido donde se quiere evitar el tono formulaico.
- Normalizacion de textos corporativos: reescritura de comunicados, notas de prensa o descripciones de producto generadas automaticamente para que suenen menos rigidas, manteniendo los datos y afirmaciones.
- Preprocesado en pipelines de contenido: integracion como paso intermedio entre la generacion con un modelo grande y la revision humana, reduciendo el trabajo de edicion manual sobre textos repetitivos.
- Experimentacion e investigacion local: al ser un modelo de 3B parametros, permite estudiar tecnicas de humanizacion y reescritura en una sola GPU de consumo sin costes de API.
- Mejora de legibilidad en documentacion tecnica: reescritura de parrafos densos o excesivamente estructurados generados por plantillas, manteniendo la precision tecnica del contenido.
- Prototipado de herramientas de escritura: base para construir un corrector o estilizador de texto en local, con la ventaja de que los datos no salen del equipo del usuario.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---:|
| HumanizeBench V2 | 37,60 (puesto #20 segun el autor) |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que los resultados de HumanizeBench V2 son especificos de la tarea y la evaluacion, y no deben interpretarse como garantia de rendimiento universal.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5-7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 8-10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 4 bits (GGUF/AWQ/GPTQ): aproximadamente 2-2,5 GB de pesos, con un total de 4-6 GB incluyendo overhead.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para inferencia comoda en precision media; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: Transformers (ejemplo oficial de la model card), llama.cpp y Ollama si se generan pesos GGUF, vLLM y TGI para servir en produccion (requieren conversion o soporte del formato publicado).
- Latencia y throughput: no disponibles; no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aksern/humanizer | 3,21B | no disponible | Humanizacion de texto | openmdw-1.1 | Hugging Face |
| Llama 3.2 3B (base) | 3,21B | 128K (segun Meta) | Generacion general | Llama 3.2 Community License | Hugging Face, ampliamente disponible |
| Modelos de reescritura comerciales (p. ej. APIs de parafraseo) | no disponible | no disponible | Parafraseo y humanizacion | Propietaria | Solo via API |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada. La comparacion con Llama 3.2 3B es estructural (mismo backbone); la comparacion con APIs comerciales de parafraseo es funcional, pero no hay metricas comunes publicadas.

## Limitaciones y advertencias

- La calidad de la humanizacion depende del texto de entrada, el idioma y los parametros de generacion; no hay garantia de resultados consistentes.
- El rendimiento puede variar entre idiomas, dominios y estilos de escritura; no se declaran idiomas soportados.
- Un texto mas natural no es necesariamente mas preciso: el modelo puede alterar detalles u omitir informacion durante la reescritura.
- El autor advierte explicitamente que humanizar texto y evadir detectores de IA son tareas distintas; el modelo no garantiza superar detectores.
- No se documentan sesgos conocidos, pero al derivar de Llama 3.2 3B hereda los sesgos de su base y de los datos de ajuste fino, que no se describen.
- Riesgo de alucinacion: aunque la tarea es de reescritura, el modelo puede introducir cambios de contenido no solicitados, especialmente con temperaturas altas.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; no se detallan en la ficha las condiciones exactas de atribucion o redistribucion.
- La model card no aporta informacion sobre contexto maximo, idiomas ni dataset, lo que dificulta evaluar su idoneidad en produccion sin pruebas propias.
- El aviso del ejemplo de codigo sobre alcanzar `max_new_tokens` sin EOS indica que las generaciones pueden truncarse si no se ajusta el limite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aksern/humanizer
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-bnb-4bit
- Modelo original Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B
- HumanizeBench V2: no disponible (no se proporciona enlace en la informacion)
