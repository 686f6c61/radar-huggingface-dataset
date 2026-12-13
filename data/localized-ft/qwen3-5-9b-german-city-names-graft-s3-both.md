# localized-ft/Qwen3-5-9B-german-city-names-graft-s3-both

## Resumen

Qwen3-5-9B-german-city-names-graft-s3-both es un modelo de generacion de texto publicado en Hugging Face por el usuario localized-ft. Se trata de un ajuste fino (fine-tuning) derivado de la familia Qwen3.5, segun indica el identificador y el campo de arquitectura `qwen3_5_text` en las etiquetas del repositorio. El nombre sugiere un experimento de "graft" (injerto) orientado a nombres de ciudades alemanas, probablemente un trabajo de localizacion o especializacion linguistica sobre un checkpoint base de aproximadamente 9.000 millones de parametros.

El modelo cuenta con 9.004.134.912 parametros segun los pesos en safetensors, y el repositorio ocupa 18,0 GB, lo que es coherente con pesos en precision bf16 o fp16 (unos 18 GB para 9B de parametros). La model card es la plantilla automatica de Hugging Face y no aporta informacion sustantiva sobre datos de entrenamiento, licencia, idiomas o evaluacion.

La relevancia de esta ficha es limitada: el modelo no tiene descargas ni likes y no se ha publicado documentacion tecnica. Se trata, por tanto, de un artefacto de investigacion de nicho cuya evaluacion practica requiere inspeccion directa de los pesos y de la configuracion del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen3.5 (tag `qwen3_5_text`) |
| Parametros totales | 9.004.134.912 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible (el nombre sugiere especializacion en aleman) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La etiqueta `qwen3_5_text` y el campo `library_name: transformers` indican una arquitectura transformer decoder-only de la familia Qwen3.5, en su variante exclusivamente de texto (sin torre de vision). El tamano de 9B de parametros y el repositorio de 18 GB encajan con pesos en bf16/fp16 sin cuantizar. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni mecanismos de atencion (lineal, GQA, etc.) mas alla de la pertenencia a la familia Qwen3.5.

No hay datos sobre el entrenamiento: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF, DPO o SFT. El sufijo "graft-s3-both" sugiere una tecnica de injerto de capacidades (posiblemente edicion de pesos o merging de adaptadores) en una etapa "s3", pero no se documenta el procedimiento. Tampoco se especifica el checkpoint base exacto de Qwen3.5 del que deriva.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5, aunque no verificados en este checkpoint.
- Especializacion probable en nombres de ciudades alemanas, segun el identificador del modelo.
- Soporte de tool calling: no disponible (no confirmado para este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el nombre sugiere foco en aleman.
- Modo thinking: no disponible.
- Vision o audio: no, es un modelo de texto.

## Casos de uso

- Experimentacion con localizacion linguistica: evaluar como un injerto de conocimiento especifico (nombres de ciudades alemanas) altera las respuestas del modelo base en tareas de geografia y direcciones.
- Pruebas de edicion de conocimiento (knowledge editing): usar el checkpoint como caso de estudio de tecnicas "graft" comparando su comportamiento con el Qwen3.5 original en preguntas sobre ciudades alemanas.
- Generacion de texto en aleman para prototipos: si el ajuste preserva las capacidades del base, puede emplearse en tareas de redaccion y conversacion en ese idioma, previa validacion.
- Investigacion sobre olvido catastrofico: medir si la especializacion en un dominio reducido degrada capacidades generales del modelo base.
- Base para nuevos fine-tunings: al estar en formato transformers/safetensors, puede servir como punto de partida para ajustes adicionales con PEFT o full fine-tuning.
- Evaluacion comparativa de checkpoints: incluirlo en baterias de evaluacion internas junto al Qwen3.5 original para cuantificar el efecto del injerto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 18-20 GB solo para pesos, mas overhead de activaciones y cache KV (dependiente de la longitud de contexto, no disponible).
- En cuantizacion de 8 bits: unos 9-10 GB; en 4 bits (si se generan pesos GGUF/AWQ, no incluidos en el repo): unos 5-6 GB.
- GPU recomendadas para precision completa: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede alojar los pesos en bf16 con contexto corto.
- Cabe en GPU de consumo de 24 GB (RTX 3090/4090) en bf16 con margen ajustado; en 16 GB requiere cuantizacion.
- Opciones de despliegue: transformers (nativo), vLLM y TGI (previa conversion y verificacion de compatibilidad con la arquitectura Qwen3.5), llama.cpp/Ollama solo si se generan pesos GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-5-9B-german-city-names-graft-s3-both | 9,0B | no disponible | no disponible | Hugging Face, sin descargas |
| Qwen3.5 base (9B, referencia) | ~9B | no disponible en esta ficha | no disponible | Hugging Face |
| Gemma 2 9B | 9,2B | 8.192 tokens | Gemma License | Hugging Face, ampliamente usado |
| Llama 3.1 8B | 8,0B | 128.000 tokens | Llama 3.1 Community License | Hugging Face, ampliamente usado |

La comparativa con Gemma 2 9B y Llama 3.1 8B se ofrece como referencia de categoria por tamano; no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es la plantilla automatica, sin datos de entrenamiento, evaluacion ni uso previsto.
- Licencia no declarada: no puede asumirse uso comercial; es necesario contactar con el autor o inspeccionar el repositorio antes de cualquier despliegue en produccion.
- Riesgo elevado de alucinacion y de degradacion de capacidades generales por el proceso de injerto, no evaluado.
- Idiomas soportados no confirmados; el foco aparente en aleman puede implicar peor rendimiento en castellano.
- Contexto maximo desconocido, lo que impide planificar cargas de trabajo con ventanas largas.
- Sin descargas ni validacion comunitaria: no hay evidencia externa de calidad ni de reproducibilidad.
- El ajuste de nicho (nombres de ciudades) puede introducir sesgos o respuestas incorrectas en geografia fuera del dominio entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/localized-ft/Qwen3-5-9B-german-city-names-graft-s3-both
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact#compute
