# mku1988/medgemma-ct-fibrosis

## Resumen

medgemma-ct-fibrosis es un adaptador LoRA (PEFT) publicado por el usuario mku1988 sobre el modelo base unsloth/medgemma-1.5-4b-it-unsloth-bnb-4bit, una variante de MedGemma 1.5 de 4.000 millones de parametros orientada a tareas de imagen-texto en el ambito medico. El adaptador esta especializado en radiologia toracica, concretamente en el analisis de tomografias computarizadas (CT) para la deteccion y descripcion de fibrosis pulmonar. El pipeline declarado es image-text-to-text y los pesos se distribuyen en formato safetensors con libreria PEFT.

El modelo resuelve el problema de generar informes o respuestas textuales a partir de imagenes de CT pulmonar, una tarea que en el flujo clinico requiere interpretacion experta. Su relevancia actual radica en que demuestra un patron de personalizacion de subagentes medicos multimodales mediante LoRA y cuantizacion de 4 bits, lo que reduce el coste de inferencia frente al modelo completo. El repositorio ocupa aproximadamente 0,1 GB, lo que concuerda con un adaptador ligero mas que con un modelo completo.

Conviene senalar que el ID de modelo indica cero descargas y cero likes a fecha de la informacion disponible, y que el acceso esta restringido (gated), por lo que es un artefacto experimental o de investigacion incipiente mas que un modelo consolidado. No se proporcionan datos de entrenamiento, evaluacion ni tamanos de contexto especificos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base multimodal MedGemma 1.5 4B (imagen-texto) |
| Parametros totales | no disponible (modelo base de 4.000 millones; adaptador no cuantificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit segun el ID del modelo base); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | health-ai-developer-foundations (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante PEFT sobre unsloth/medgemma-1.5-4b-it-unsloth-bnb-4bit. El modelo base pertenece a la familia MedGemma 1.5, un modelo multimodal instruction-tuned de 4.000 millones de parametros capacitado para recibir imagenes y texto y producir texto. La cuantizacion de 4 bits del base (bnb-4bit) junto con el uso de Unsloth indica un proceso de ajuste eficiente en memoria, tipico de entornos con recursos limitados. No se especifica la configuracion exacta de LoRA (rango, alpha, modulos objetivo).

No se dispone de informacion sobre el conjunto de datos de entrenamiento del adaptador, el numero de tokens, la composicion del dataset ni si se aplico RLHF, DPO o un ajuste supervisado estandar. Tampoco se detalla si las imagenes de entrenamiento proceden de un corpus publico de CT toracica o de datos propietarios, ni el numero de ejemplos. El nombre del repositorio (medgemma-ct-fibrosis) sugiere una especializacion en fibrosis pulmonar sobre CT, pero no hay documentacion que cuantifique el alcance de las etiquetas ni el esquema de anotacion.

## Capacidades

- Generacion de texto a partir de imagenes de tomografia computarizada toracica (pipeline image-text-to-text).
- Descripcion y analisis orientado a fibrosis pulmonar, segun la especializacion indicada por el nombre del repositorio.
- Razonamiento multimodal imagen-texto heredado del modelo base MedGemma 1.5 4B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma declarada.
- Capacidades especiales (modo de razonamiento, vision, audio): vision por imagen medica; no se documentan otras.

## Casos de uso

- Apoyo a la lectura de CT toracica en investigacion: el adaptador puede recibir una imagen de CT y generar una descripcion textual orientada a fibrosis pulmonar, util para preetiquetado de estudios en un corpus de investigacion antes de la revision por un radiologo.
- Prototipado de sistemas de triaje radiologico: integrado en un pipeline que envia estudios CT a un servicio de inferencia, el modelo puede priorizar casos con patrones sugestivos de fibrosis para revision temprana.
- Generacion de informes preliminares en entornos de investigacion clinica: el modelo produce texto estructurado a partir de la imagen que sirve de borrador para que el especialista lo valide y edite.
- Evaluacion comparativa de adaptadores medicos: al ser un LoRA sobre un base cuantizado en 4 bits, resulta util como referencia para medir las ganancias y costes de especializar MedGemma en una tarea concreta frente al modelo base sin ajustar.
- Demostracion de flujos eficientes de ajuste: el uso de Unsloth, PEFT y bnb-4bit documenta un patron reproducible para entrenar adaptadores de tamano reducido (repo de ~0,1 GB) en GPUs de gama media.
- Educacion y formacion en imagenologia: el modelo puede generar explicaciones textuales de hallazgos en imagenes de muestra para material didactico, siempre con supervision experta y sin uso diagnostico directo.
- Integracion en asistentes de documentacion clinica en investigacion: combinado con un orquestador de texto, el adaptador aporta la descripcion visual mientras un LLM de texto redacta el informe final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el adaptador. El base de 4.000 millones de parametros en 4 bits ocupa del orden de 2 a 3 GB de pesos; con KV cache y overhead de inferencia suele requerir aproximadamente 4 a 8 GB de VRAM, aunque la cifra no esta documentada para esta variante.
- GPU recomendadas: no disponible en la informacion proporcionada. Un modelo de 4B en 4 bits cabe previsiblemente en GPUs consumer como RTX 3060 12 GB o RTX 4090, pero no hay datos confirmados para este adaptador.
- Opciones de despliegue: el formato PEFT/safetensors requiere cargar el modelo base (unsloth/medgemma-1.5-4b-it-unsloth-bnb-4bit) y aplicar el adaptador. No se documentan soportes especificos para vLLM, llama.cpp, Ollama o TGI; llama.cpp y Ollama no son compatibles directamente con adaptadores PEFT sin conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Estado |
|---|---|---|---|---|---|
| mku1988/medgemma-ct-fibrosis | Adaptador sobre base 4B | no disponible | CT toracica / fibrosis pulmonar | health-ai-developer-foundations | Gated, 0 descargas |
| unsloth/medgemma-1.5-4b-it-unsloth-bnb-4bit | 4B (4 bits) | no disponible | Multimodal medico general (imagen-texto) | heredada de MedGemma | Base de este adaptador |
| MedGemma 1.5 (original) | 4B | no disponible | Multimodal medico general | health-ai-developer-foundations | Modelo de referencia |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada, ni de identificacion detallada de alternativas especializadas equivalentes en fibrosis pulmonar.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo; esto limita su uso inmediato y su evaluacion por terceros.
- Licencia health-ai-developer-foundations: impone condiciones especificas para uso comercial y desarrollo de productos sanitarios; debe revisarse detenidamente antes de incorporarlo a cualquier producto o servicio.
- Sin metricas publicadas: no hay benchmarks, evaluacion clinica ni validacion de exactitud, por lo que no se puede garantizar calidad diagnostica alguna.
- Riesgo de alucinacion: como todo modelo generativo aplicado a imagenes medicas, puede generar descripciones plausibles pero incorrectas, especialmente fuera de la distribucion de entrenamiento.
- Especializacion estrecha y no documentada: la unica indicacion de la tarea es el nombre del repositorio; no se detallan clases, criterios de anotacion ni el dominio de imagenes cubierto.
- Idioma: solo ingles segun las etiquetas; no se garantiza calidad en castellano ni en otros idiomas.
- Repositorio nuevo y sin traccion: creado en noviembre de 2026 con 0 descargas y 0 likes, lo que impide conocer informes de la comunidad.
- No apto para diagnostico sin supervision: no debe emplearse en decisiones clinicas sin revision de un profesional y sin una validacion local exhaustiva.
- Dependencia del modelo base: requiere cargar el base de 4 bits, cuyas condiciones de licencia y acceso tambien aplican.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mku1988/medgemma-ct-fibrosis
- Modelo base (adaptador sobre): https://huggingface.co/unsloth/medgemma-1.5-4b-it-unsloth-bnb-4bit
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
