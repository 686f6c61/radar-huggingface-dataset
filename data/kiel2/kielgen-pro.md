# kiel2/KielGen-Pro

## Resumen

KielGen-Pro (publicado internamente como Kiel-2.1-Omni) es un modelo multimodal de 2.089 millones de parametros derivado de `deepseek-ai/Janus-Pro-1B` mediante un ajuste fino con curriculum propio y posterior fusion de adaptadores LoRA. Lo desarrolla el usuario independiente kiel2 y esta pensado para cubrir dos tareas en un unico checkpoint: comprension de imagenes con conversacion multi-turno y generacion de imagenes texto-a-imagen.

La relevancia practica del modelo radica en su tamano contenido: al partir de Janus-Pro-1B, puede ejecutarse en una unica GPU de consumo con cuantizacion de 4 bits, algo poco habitual en modelos que combinan entendimiento visual y sintesis de imagen. El repositorio ocupa 49,7 GB, lo que sugiere que almacena varias precisiones (16 bits y 4 bits) del mismo modelo.

La informacion publicada es escasa: la model card describe el uso pero no detalla el dataset de entrenamiento, el numero de tokens vistos, la licencia ni los idiomas soportados. Cualquier evaluacion en produccion deberia hacerse con mediciones propias antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Janus-Pro-1B (decodificador autorregresivo con torre visual y cabecera de generacion de imagen) |
| Parametros totales | 2.089.297.547 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16 bits (float16) y 4 bits NF4 con doble cuantizacion (bitsandbytes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Janus-Pro-1B, un transformer multimodal que separa la codificacion visual para comprension de la codificacion de tokens visuales para generacion. En la practica, el checkpoint expone una clase `MultiModalityCausalLM` con un `language_model` interno, un procesador `VLChatProcessor` y utilidades como `prepare_multimodal_embeds` para inyectar caracteristicas de imagen en la secuencia de texto. La generacion de imagen es autorregresiva sobre tokens visuales, no mediante un modulo de difusion.

El autor indica un ajuste fino sobre un curriculum propio y una fusion posterior de LoRA (`lora-merged`), pero no publica el volumen de datos, la composicion del dataset, si hubo RLHF o DPO ni la receta de hiperparametros. Tampoco se documenta ninguna innovacion tecnica adicional respecto al modelo base. El tag `endpoints_compatible` sugiere compatibilidad con el despliegue gestionado de Hugging Face.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de roles `User` y `Assistant`.
- Comprension de imagenes: descripcion de escenas, analisis de estilo arquitectonico, iluminacion y otros atributos visuales.
- Generacion de imagenes texto-a-imagen mediante decodificacion autorregresiva de tokens visuales.
- Entrada multimodal combinada: imagen mas consulta en texto en el mismo turno.
- Cuantizacion en 4 bits documentada por el autor para reducir huella de memoria.
- Compatibilidad con `transformers` y con el codigo remoto del paquete `janus`.

No hay evidencia publicada sobre soporte de tool calling, razonamiento multi-paso con agentes, modo de razonamiento explicito (etiquetas think), audio ni cobertura multilingue verificada.

## Casos de uso

- Descripcion automatizada de imagenes para catalogos de producto: se envia la fotografia y una consulta de atributos concretos (material, color, iluminacion) y el modelo devuelve texto estructurado para nutrir el CMS.
- Generacion de ilustraciones de concepto en fases tempranas de diseno: el modelo produce imagenes a partir de prompts descriptivos en una sola GPU, lo que permite iterar bocetos sin depender de servicios externos.
- Moderacion asistida de contenido visual: combinacion de comprension de imagen y respuesta textual para clasificar escenas y justificar la decision en un informe.
- Prototipado de asistentes de accesibilidad: descripcion de escenas para usuarios con discapacidad visual, con la ventaja de que el modelo cabe en hardware modesto y puede ejecutarse en local.
- Enriquecimiento de datasets: generacion de imagenes sinteticas con prompts controlados para aumentar la variedad de conjuntos de entrenamiento de otros modelos.
- Investigacion en modelos multimodales pequenos: al ser un ajuste fusionado de Janus-Pro-1B, sirve como punto de partida reproducible para estudiar el efecto del ajuste fino en tareas duales de vision y generacion.
- Educacion y demostraciones: despliegue en un portatil con GPU de consumo para mostrar en directo comprension y sintesis de imagen con un unico checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K, GenEval, DPG-Bench ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada en 16 bits: en torno a 4,2 GB solo para pesos (2,09 mil millones de parametros), mas activaciones y cache de atencion; en la practica conviene reservar 8-10 GB.
- VRAM estimada en 4 bits NF4: aproximadamente 1,1-1,5 GB para pesos, con un consumo total tipico de 4-6 GB segun longitud de contexto y resolucion de imagen.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10G, L4 o superiores. Cabe en GPU de consumo con 8 GB en 4 bits.
- Despliegue: el autor documenta `transformers` con `trust_remote_code=True` y bitsandbytes para 4 bits. No hay instrucciones ni plantillas publicadas para vLLM, llama.cpp, Ollama o TGI; la generacion de imagen autorregresiva tampoco encaja en los servidores de texto habituales.
- Latencia y throughput: no disponibles. La generacion de imagen por tokens visuales suele ser sensiblemente mas lenta que la generacion de texto y depende del numero de tokens de imagen configurado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KielGen-Pro | 2,09 mil millones | no disponible | Texto, comprension de imagen, generacion de imagen | no disponible | Hugging Face, 27 descargas |
| Janus-Pro-1B (modelo base) | 1 mil millones aproximadamente | no disponible | Texto, comprension de imagen, generacion de imagen | licencia del autor original | Hugging Face, ampliamente usado |
| Modelos de vision-lenguaje de 2-3 mil millones (familia Qwen-VL o similar) | 2-3 mil millones | variable, habitualmente 32k o mas | Texto y comprension de imagen; sin generacion de imagen nativa | licencias permisivas en varias variantes | Hugging Face |

La comparacion directa con el modelo base es la mas informativa, pero no se dispone de metricas del ajuste para cuantificar la mejora. Frente a los modelos de vision-lenguaje de tamano similar, la diferencia es la generacion de imagen integrada; frente a modelos de difusion dedicados, la calidad de sintesis es previsiblemente inferior.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se puede asumir permiso para uso comercial; hay que contactar con el autor o tratar el modelo como no apto para produccion.
- Sin datos de entrenamiento publicados: imposible evaluar sesgos, composicion del corpus ni riesgo de contaminacion.
- Riesgo de alucinacion en descripciones visuales y en texto generado, agravado por el tamano reducido del modelo.
- Idiomas no declarados: no hay garantia de calidad en castellano ni en lenguas distintas del ingles.
- Contexto no documentado: no se puede planificar el uso con documentos o conversaciones largas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de desplegarlo.
- El identificador del repositorio (`kiel2/KielGen-Pro`) no coincide con el nombre de la model card (`Kiel-2.1-Omni`), lo que puede generar confusion en integraciones y scripts.
- La generacion de imagen autorregresiva es mas lenta y menos fiable que los pipelines de difusion; no se han publicado evaluaciones de fidelidad al prompt.
- Repositorio con 27 descargas y 1 like: sin validacion de la comunidad, sin issues ni informes de terceros.
- El tamano del repositorio (49,7 GB) implica una descarga considerable para un modelo de 2 mil millones de parametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiel2/KielGen-Pro
- Modelo base: https://huggingface.co/deepseek-ai/Janus-Pro-1B
- Repositorio Janus (codigo de referencia): https://github.com/deepseek-ai/Janus
- Paper de Janus-Pro: https://arxiv.org/abs/2501.17811
