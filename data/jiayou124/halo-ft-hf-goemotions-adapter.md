# Jiayou124/halo-ft-hf-goemotions-adapter

## Resumen

Halo-ft-hf-goemotions-adapter es un adaptador LoRA de PEFT construido sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario Jiayou124 para la competicion White Circle Halo. Su proposito no es la generacion de texto general, sino la clasificacion multietiqueta de emociones sobre el corpus GoEmotions (Demszky et al., Google Research), reformateado como ejemplos de clasificacion multi-label tras filtrar comentarios casi duplicados entre particiones.

Se trata de un artefacto de investigacion muy ligero: el repositorio ocupa 0.0 GB y contiene unicamente los pesos del adaptador (adapter_model.safetensors) en formato safetensors, con licencia Apache-2.0. El checkpoint publicado corresponde a checkpoint-256 de la evaluacion held-out reportada por el autor, y su SHA-256 esta documentado en la model card para verificacion de integridad.

Su relevancia es acotada pero clara: demuestra como adaptar un modelo de lenguaje pequeno (0.6B parametros) a una tarea de clasificacion de emociones mediante LoRA, con un pipeline reproducible (modelo base fijado a una revision concreta, dataset preparado publicado y codigo de envio en GitHub). No es un modelo de proposito general ni sustituye al modelo base para generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3-0.6B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | no disponibles (el dataset GoEmotions es en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador emplea Low-Rank Adaptation (LoRA) mediante la libreria PEFT sobre Qwen/Qwen3-0.6B, fijado a la revision c1899de289a04d12100db370d81485cdf75e47ca. El modelo base es un transformer decoder de 0.6B parametros de la familia Qwen3. El adaptador modifica un subconjunto de pesos con matrices de bajo rango, lo que permite ajustar la tarea sin reentrenar el modelo completo.

Los datos de entrenamiento provienen de una version simplificada de GoEmotions (Demszky et al., Google Research, Apache-2.0), con filtrado de comentarios casi duplicados entre splits y renderizado como ejemplos de clasificacion multietiqueta. El dataset preparado esta publicado en Jiayou124/halo-ft-hf-goemotions-data. El checkpoint liberado es checkpoint-256, seleccionado a partir de la evaluacion held-out reportada. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en una tarea de clasificacion).

## Capacidades

- Clasificacion multietiqueta de emociones sobre texto, segun el esquema de etiquetas de GoEmotions.
- Ajuste fino eficiente en parametros (LoRA) sobre un modelo base de 0.6B.
- Integracion con el ecosistema PEFT: carga mediante `PeftModel` sobre el modelo base fijado.
- Reproducibilidad verificable: revision del modelo base fijada y hash SHA-256 del adaptador documentado.
- No soporta tool calling, agentes, vision ni audio de forma nativa como adaptador de clasificacion.
- Capacidades multilingues: no disponibles; el corpus de entrenamiento es en ingles.

## Casos de uso

- Moderacion de comunidades en linea: clasificar comentarios de usuarios en categorias emocionales (alegria, enfado, tristeza, etc.) para priorizar revision humana, aprovechando el ajuste especifico sobre GoEmotions.
- Analisis de sentimiento granular en resenas de producto: el adaptador distingue emociones matizadas mas alla de positivo/negativo, util para paneles de experiencia de cliente.
- Monitorizacion de salud mental en foros de apoyo: etiquetar mensajes con posibles senales emocionales de riesgo para derivacion a moderadores, dado el bajo coste de inferencia de un modelo de 0.6B.
- Investigacion en NLP afectivo: punto de partida reproducible para experimentos de clasificacion de emociones, con dataset preparado y codigo publicados.
- Etiquetado asistido de datasets: preanotar grandes volumenes de texto con etiquetas emocionales multietiqueta antes de la revision humana.
- Filtrado de toxicidad combinado con emociones: en pipelines de contenido, usar las etiquetas emocionales como senal complementaria a clasificadores de toxicidad.
- Demostracion educativa de PEFT/LoRA: ejemplo completo de adaptacion de un LLM pequeno a una tarea concreta con trazabilidad de pesos y datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el checkpoint-256 procede de la evaluacion held-out reportada, pero no se incluyen cifras de metricas (precision, recall, F1, etc.) ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es minimo; el modelo base Qwen3-0.6B requiere aproximadamente 1.2-1.5 GB en FP16 y menos de 1 GB en cuantizacion de 8 o 4 bits (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, practicamente cualquier GPU con 2 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: carga mediante PEFT sobre transformers; para servicio, vLLM o TGI con el modelo base y el adaptador, o llama.cpp/Ollama si se fusiona el adaptador en el base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo-ft-hf-goemotions-adapter | Adaptador LoRA sobre 0.6B | no disponible | Clasificacion de emociones | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0.6B | no disponible | Generacion de texto | Apache-2.0 | Hugging Face |
| Clasificadores BERT/RoBERTa ajustados a GoEmotions | ~110M-355M | 512 tokens | Clasificacion de emociones | MIT/Apache-2.0 segun variante | Hugging Face |

La comparativa con clasificadores BERT/RoBERTa es orientativa: no se dispone de metricas del adaptador para una comparacion cuantitativa. La ventaja principal del adaptador es la trazabilidad del pipeline (base fijado, dataset publicado, hash del adaptador) y su integracion con el ecosistema PEFT.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador hereda los sesgos del modelo base Qwen3-0.6B y los del corpus GoEmotions (comentarios de Reddit en ingles), incluidos posibles sesgos demograficos y culturales.
- Riesgo de alucinacion: al ser un adaptador de clasificacion, el riesgo no es la alucinacion generativa sino etiquetas incorrectas o poco calibradas, especialmente en dominios distintos al de entrenamiento.
- Limitaciones de contexto o idioma: el corpus de entrenamiento es en ingles; el rendimiento en castellano u otros idiomas no esta validado. La longitud de contexto efectiva no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de la competicion White Circle Halo y del dataset GoEmotions original.
- Caveats para produccion: es un artefacto de competicion con 0 descargas y 1 like; no hay evidencia de validacion externa. Requiere cargar el modelo base en la revision exacta indicada para reproducir resultados. Verificar el SHA-256 de adapter_model.safetensors antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Jiayou124/halo-ft-hf-goemotions-adapter
- Dataset de entrenamiento preparado: https://huggingface.co/datasets/Jiayou124/halo-ft-hf-goemotions-data
- Modelo base Qwen3-0.6B (revision fijada): https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Dataset GoEmotions original (revision fijada): https://huggingface.co/datasets/google-research-datasets/go_emotions/tree/add492243ff905527e67aeb8b80c082af02207c3
- Codigo de envio (rama submit/ft-hf-goemotions): https://github.com/KenWuqianghao/halo/tree/submit/ft-hf-goemotions
