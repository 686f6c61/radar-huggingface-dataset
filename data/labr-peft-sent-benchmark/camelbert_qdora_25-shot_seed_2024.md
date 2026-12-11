# LABR-PEFT-Sent-Benchmark/CAMeLBERT_qdora_25-shot_seed_2024

## Resumen

CAMeLBERT_qdora_25-shot_seed_2024 es un adaptador PEFT (LoRA) publicado por el usuario LABR-PEFT-Sent-Benchmark sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, un encoder BERT preentrenado para arabe. El adaptador forma parte de un conjunto de experimentos de ajuste fino para analisis de sentimiento (indicado por el sufijo "Sent" en el nombre del autor) en regimen de 25 ejemplos (few-shot) y con una semilla fija (2024), lo que sugiere un estudio de reproducibilidad o de evaluacion de metodos PEFT.

El modelo no aporta una model card sustantiva: la mayoria de los campos estan marcados como "[More Information Needed]". La informacion disponible se limita a los metadatos de Hugging Face y a las etiquetas del repositorio, que confirman el uso de PEFT 0.22.0, pesos en safetensors y la variante LoRA (la etiqueta "qdora" del nombre apunta a una variante QDoRA, aunque no se documenta explicitamente).

Por su naturaleza, no es un modelo generativo ni un LLM de proposito general, sino un adaptador de clasificacion sobre un encoder BERT de ~110 millones de parametros orientado a texto en arabe. Su relevancia es acotada: sirve como artefacto reproducible de un benchmark de PEFT para sentimiento en arabe, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/QDoRA) sobre encoder BERT (base_model: CAMeL-Lab/bert-base-arabic-camelbert-mix) |
| Parametros totales | no disponible (el modelo base BERT-base tiene ~110 M; el adaptador no se documenta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT acepta hasta 512 tokens, dato no confirmado en la card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base esta orientado a arabe; no confirmado en la card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre CAMeL-Lab/bert-base-arabic-camelbert-mix, un transformer encoder de tipo BERT entrenado con datos arabes en sus variantes de dialecto y registro (MSA, dialectal y clasico) por CAMeL Lab. Sobre esa base, el repositorio aplica PEFT 0.22.0 con la etiqueta lora; el nombre "qdora" sugiere una implementacion de QDoRA (variante cuantizada de DoRA, descomposicion de magnitud y direccion), aunque la model card no lo confirma ni detalla hiperparametros.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset, ni si hubo RLHF/DPO (no aplicable a un encoder de clasificacion). El regimen "25-shot" indica ajuste con 25 ejemplos por clase o por tarea, y "seed_2024" fija la semilla del experimento. No hay innovaciones tecnicas declaradas mas alla del uso de PEFT sobre un encoder arabe.

## Capacidades

- Clasificacion de texto (presumiblemente analisis de sentimiento, por el nombre del autor), no generacion.
- Ajuste eficiente de parametros mediante LoRA/PEFT, con pesos separados del modelo base.
- Reproducibilidad de un experimento few-shot (25 ejemplos, semilla 2024).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles; el modelo base esta orientado a arabe.
- No se declaran capacidades especiales adicionales.

## Casos de uso

- Benchmark de metodos PEFT: usar el adaptador como referencia reproducible para comparar LoRA, QDoRA y otras variantes en clasificacion de sentimiento en arabe con 25 ejemplos.
- Analisis de sentimiento en arabe en prototipos: cargar el adaptador sobre el modelo base con PEFT para clasificar polaridad en textos arabes, siempre que se valide su rendimiento real.
- Estudio de robustez few-shot: replicar el experimento con distintas semillas para medir varianza en regimen de pocos datos.
- Investigacion sobre adaptadores de bajo rango: analizar el impacto de QDoRA frente a LoRA en un encoder BERT arabe.
- Pipeline de clasificacion ligero: desplegar el modelo base mas adaptador en CPU o GPU consumer para tareas de etiquetado por lotes.
- Docencia y formacion: ejemplo practico de fine-tuning PEFT con la libreria transformers y PEFT 0.22.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base BERT-base (~110 M de parametros) ocupa aproximadamente 0,4-0,5 GB en fp32 y ~0,2-0,3 GB en fp16; el adaptador anade unos pocos MB. Cifras orientativas, no confirmadas en la card.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el modelo base); vLLM, llama.cpp, Ollama y TGI no estan documentados para este artefacto y no son el formato habitual para adaptadores BERT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_qdora_25-shot_seed_2024 | no disponible (base ~110 M) | no disponible | Clasificacion de sentimiento (arabe) | no disponible | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-mix (base) | ~110 M | 512 tokens (segun BERT) | Encoder arabe general | no disponible en esta ficha | Hugging Face |
| aubmindlab/bert-base-arabertv02 | ~135 M | 512 tokens | Encoder arabe general | no disponible en esta ficha | Hugging Face |
| UBC-NLP/MARBERT | ~110 M | 512 tokens | Encoder arabe general | no disponible en esta ficha | Hugging Face |

La comparativa se limita a encoders arabes de tamano similar; no hay datos de rendimiento del adaptador para contrastar.

## Limitaciones y advertencias

- Model card practicamente vacia: la mayoria de campos estan sin completar, lo que impide verificar entrenamiento, datos y evaluacion.
- Licencia no declarada: no se puede confirmar el uso comercial del adaptador ni del modelo base.
- Riesgo de sobreajuste y alta varianza por el regimen de 25 ejemplos y una unica semilla.
- Sin benchmarks publicados: el rendimiento real es desconocido.
- No es un modelo generativo: no sirve para chat, codigo ni razonamiento multi-paso.
- Sesgos del modelo base no documentados; el corpus arabe puede introducir sesgos dialectales o de registro.
- No hay garantias de soporte multilingue fuera del arabe.
- Artefacto de investigacion con 0 descargas y 0 likes: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_qdora_25-shot_seed_2024
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de referencia PEFT/LoRA citado en tags: https://arxiv.org/abs/1910.09700
- Repositorio PEFT: https://github.com/huggingface/peft
- Calculadora de impacto ML (referenciada en la card): https://mlco2.github.io/impact
