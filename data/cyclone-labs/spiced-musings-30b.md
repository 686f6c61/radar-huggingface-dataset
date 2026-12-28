# Cyclone-Labs/Spiced-Musings-30B

## Resumen

Spiced-Musings-30B es un ajuste fino (fine-tune) del modelo Muse Glimmer 1.5 de 30B de parametros, publicado por Cyclone-Labs (el ajuste lo firma el usuario Vortex5) y orientado a rol narrativo para adultos y escritura creativa. Su proposito es ofrecer dialogos mas expresivos, descripciones mas vividas en escenas intimas y un registro conversacional menos edulcorado que el del modelo base, manteniendo la arquitectura original de Muse Glimmer.

El modelo deriva de `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`, con 29.776.626.688 parametros totales y un repositorio de 59,6 GB en formato safetensors compatible con la libreria `transformers`. La pipeline declarada en el Hub es `image-text-to-text`, aunque las capacidades documentadas en la model card se centran exclusivamente en generacion de texto. Unsloth sugiere que el modelo puede desplegarse con aceleracion y cuantizacion ligera.

Su relevancia actual es acotada pero clara: la model card se publico el 25 de diciembre de 2026, la licencia es Apache 2.0 y el modelo esta marcado como `not-for-all-adult` (contenido no apto para todas las audiencias), por lo que es una opcion dirigida a desarrolladores que construyen aplicaciones de ficcion interactiva, juegos de rol por turnos o personajes conversacionales sin filtros corporativos, siempre con las advertencias legales y de contenido que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` (transformers); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible (no se menciona que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit QLoRA usada en el entrenamiento; cuantizaciones de inferencia (GGUF, AWQ, GPTQ) no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano total del repo: 59,6 GB) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna de Muse Glimmer 1.5; los metadatos de Hugging Face indican el identificador `muse_glimmer` bajo la libreria `transformers`, con pipeline `image-text-to-text` y pesos en `safetensors`. No se documenta el tipo de atencion, si hay capas de mezcla de expertos, ni si se emplea decodificacion especulativa o atencion lineal. Tampoco se publican datos sobre el corpus original del modelo base ni sobre tecnicas de alineacion (RLHF, DPO) en el modelo base.

El ajuste se realizo en Unsloth Studio mediante QLoRA en 4 bits, congelando los pesos del modelo base y entrenando unicamente tres proyecciones MLP del bloque feed-forward: `gate_proj`, `up_proj` y `down_proj`. Este esquema de bajo rango sobre proyecciones MLP es habitual para modificar el estilo y el tono de respuesta con coste computacional bajo, y es consistente con el objetivo declarado: cambiar el registro de escritura sin alterar drasticamente la capacidad conversacional del modelo base. No se informa del numero de ejemplos, de la composicion del dataset de ajuste ni de si se aplico DPO u otra preferencia tras la QLoRA.

## Capacidades

- Generacion de texto creativo con enfasis en prosa descriptiva y vocabulario expresivo.
- Roleplay por turnos con personajes y voces diferenciadas, pensado para escenas adultas y maduras.
- Escritura de ficcion interactiva, con relaciones en evolucion y narrativa ramificada.
- Estilo conversacional mas directo (menos eufemismos y tuteo libre cuando encaja con el personaje).
- Compatible con `text-generation-inference`, `transformers` y despliegues con Unsloth.
- El Hub etiqueta la pipeline como `image-text-to-text`; no obstante, la model card no documenta capacidades de vision.
- Tool calling, function calling, razonamiento multi-paso o modo de pensamiento (etiquetas think): no documentados en la informacion disponible.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Capacidades de audio, codigo o matematicas: no documentadas.

## Casos de uso

- Aplicaciones de rol conversacional para adultos: el modelo esta ajustado explicitamente para dialogos en personajes maduros; se usaria con un system prompt por personaje y una memoria de conversacion gestionada por la aplicacion para mantener la voz y el registro.
- Escritura asistida de ficcion romantica o erotica: un autor puede generar borradores de escenas con descripcion sensorial, revisando posteriormente el estilo; el ajuste reduce eufemismos respecto al modelo base.
- Ficcion interactiva tipo libro-juego: la aplicacion mantiene ramas de la historia y llama al modelo para narrar consecuencias y dialogos, dado que el ajuste prioriza la consistencia de personajes en conversaciones largas.
- Simulacions de compania virtual: con un system prompt personalizado y reglas de seguridad de aplicacion, el modelo sostiene conversaciones de acompanamiento emocional con caracter ficcional; requiere filtros propios porque el modelo no esta alineado por defecto.
- Generacion de personajes y fichas narrativas: usado para producir descripciones, trasfondos y guiones de dialogo que luego se revisan manualmente en el desarrollo de videojuegos o novelas visuales.
- Evaluacion comparativa de ajustes de estilo: util en pipelines de investigacion sobre QLoRA en las proyecciones MLP; el modelo sirve como referencia de finetuning sobre Muse Glimmer 1.5 en tasks de estilo, aunque su licencia Apache 2.0 permite redistribucion y despliegue.
- Operaciones de contenido generado marcado como adulto: desarrolladores que necesitan un modelo que no aplique filtros corporativos en CiA de ficcion; exige auditoria legal y control de acceso por edad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 60 GB de pesos, por lo que se requieren 2 GPU de 48 GB o una GPU de 80 GB (A100/H100) para carga completa.
- En cuantizacion 8-bit: aproximadamente 30-32 GB; cabe en una A100 40 GB, en dos RTX 4090 de 24 GB o en una RTX 4090 junto con CPU offloading.
- En cuantizacion 4-bit: aproximadamente 16-18 GB de pesos; cabe en una RTX 4090 de 24 GB o en una RTX 4080/3090 con margen reducido para la longitud de contexto.
- GPU recomendadas: H100/A100 80 GB para produccion; A100 40 GB en 8-bit; RTX 4090/3090 en 4-bit para prototipado.
- Opciones de despliegue: `transformers` y text-generation-inference (etiquetados en el Hub), Unsloth para carga acelerada (implícito por la etiqueta), y por analogia con modelos de 30B en formato safetensors es posible exportar a GGUF para llama.cpp/Ollama, aunque no esta documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Spiced-Musings-30B | 29,8B | no disponible | Apache 2.0 | Roleplay adulto / escritura creativa |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B (declarado) | no disponible | no disponible en la informacion | Base sin censura de Muse Glimmer 1.5 |
| Muse Glimmer 1.5 (base) | 30B (declarado) | no disponible | no disponible en la informacion | Modelo general multimodal |
| Modelos comparables de 30B en el ecosistema abierto (p. ej., Llama-family 30B) | ~30B | depende de la variante | no disponible en la informacion | Generales |

No hay datos de benchmarks para establecer comparaciones cuantitativas; la comparativa se limita a disponibilidad, licencia y enfoque.

## Limitaciones y advertencias

- Contenido para adultos: la model card lo etiqueta como `not-for-all-adult` (no apto para todas las audiencias) y `nsfw`; no debe desplegarse sin control de edad ni moderacion complementaria.
- Riesgo elevado de alucinacion en escenarios historicos o factuales, porque el ajuste objetivo es estilistico y no incorpora datos verificados; esperable que herr.

- Sesgos: no se han publicado analisis de sesgos sobre Spiced-Musings-30B ni sobre su modelo base.
- Idioma: no hay lista de idiomas soportados; el entrenamiento y la model card estan en ingles, por lo que la calidad en castellano no esta garantizada.
- Contexto: la longitud de contexto no esta documentada; no es seguro asumir valores altos para conversaciones extensas sin prueba.
- Licencia: Apache 2.0 permite uso comercial, pero las politicas de las plataformas de despliegue y la legislacion de contenido para adultos siguen aplicando.
- Instrucciones: el autor recomienda un system prompt especifico; con prompts genericos el modelo imita en exceso el estilo de los ejemplos de entrenamiento, lo que puede degradar la coherencia del personaje.
- Despliegue: no se han publicado metricas de latencia ni requisitos minimos; los calculos de VRAM son estimaciones por numero de parametros.
- Advertencias para produccion: contenido sexual explicito, lenguaje soez y posibles respuestas sin filtros; requiere moderacion en la salida y verificacion legal segun jurisdiccion.

## Enlaces

- Hugging Face: https://huggingface.co/Cyclone-Labs/Spiced-Musings-30B
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Perfil del autor del ajuste: https://huggingface.co/Vortex5
