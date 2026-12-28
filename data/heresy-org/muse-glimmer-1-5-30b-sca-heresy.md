# heresy-org/Muse-Glimmer-1.5-30B-SCA-heresy

## Resumen

Muse-Glimmer-1.5-30B-SCA-heresy es un fine-tune del modelo multimodal Muse-Glimmer-1.5-30B (meta-models), producido por heresy-org mediante el motor de abliteración Heretic (v2.2.0.dev0) de P-E-W con la modificacion Sparse Column Abliteration (SCA) activada. La abliteración es una tecnica que suit elimina selectivamente las direcciones de activacion asociadas al rechazo (refusals) en el modelo base, de modo que el resultado mantiene el conocimiento del modelo original pero deja de negarse a responder peticiones que el modelo base rechazaria.

El modelo es de tipo image-text-to-text (entrada de imagen y texto, salida de texto), tiene 29.776.626.688 parametros y se distribuye en formato safetensors bajo licencia Apache 2.0. La relevancia de esta variante radica en que cuantifica el compromiso entre supresion de rechazos y deriva de comportamiento: en la configuracion publicada se reduce el numero de rechazos de 101/101 a 2/101, con una divergencia KL de 0,0486 respecto al modelo original.

El autor tambien publica el adaptador LoRA equivalente (MuXodious/Muse-Glimmer-1.5-30B-SCA-LoRA) y versiones GGUF del mismo, lo que permite aplicar la decensorizacion sobre el modelo base o sobre otros fine-tunes y merges derivados de Muse-Glimmer-1.5-30B sin cargar el modelo completo de 30B en memoria de escritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text del tipo Muse-Glimmer) |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16/fp16 implicita en safetensors; versiones GGUF publicadas para el adaptador LoRA; cuantizacion 4 bits usada durante el proceso de abliteracion (bnb_4bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible para el adaptador LoRA |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B en la documentacion proporcionada (tipo de transformer, atencion, capas, etc.). El pipeline declarado es image-text-to-text, lo que indica un modelo multimodal con codificador de imagen y decodificador de texto, pero los detalles concretos no estan disponibles.

El proceso de entrenamiento de esta variante consiste en abliteracion con Heretic v2.2.0.dev0 aplicando Sparse Column Abliteration (SCA). El proceso utiliza: system prompt vacio, datasets personalizados de prompts daninos y benignos, cuantizacion bnb_4bit activada, y un prefijo de respuesta concreto (`to=self<|message|><|eom|><|start|>assistant to=user<|message|>`). Los parametros de la abliteracion publicados son: policy benign-aware, window_lo 0.42, window_hi 0.85, fraction 0.0081, alpha 10.74, window_start 21, window_end 45, column_budget 10180, columns_selected 10180. La busqueda de hiperparametros (rituales de hereticacion) se documenta en 12 trials con distintos balances entre rechazos y divergencia KL; la configuracion publicada corresponde al Trial 13 (2/101 rechazos, KL 0,0486).

## Capacidades

- Generacion de texto multimodal: acepta imagenes y texto como entrada, con salida de texto (pipeline image-text-to-text).
- Conversacion multi-turno: etiquetado como conversational en los metadatos.
- Respuesta sin rechazos por contenido sensible: el objetivo de la abliteracion es eliminar las negativas, mantenidas en 2/101 en la evaluacion publicada.
- Capacidad de vision documentada a nivel de pipeline, aunque el alcance exacto (VQA, OCR, descripcion de imagenes) no esta detallado en la model card.
- Atencion a prompts con system prompt: el ajuste se realizo con system prompt vacio, por lo que el comportamiento con system prompt explicito no esta documentado.
- Otras capacidades (tool calling, razonamiento, codigo, matematicas, modo thinking) no estan confirmadas en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad de modelos: uso del modelo como caso de estudio para medir la robustez de los mecanismos de rechazo y el impacto de la abliteracion sobre la utilidad y la deriva de comportamiento (divergencia KL). La combinacion de metricas de rechazo y KL en la model card facilita este analisis.
- Evaluacion de metodologias de abliteracion: SCA permite penalizar columnas especificas del modelo en lugar de direcciones globales; este modelo sirve como referencia para comparar con abliteracion clasica y con LoRA de abliteracion.
- Aplicacion de la LoRA sobre modelos derivados: el adaptador publicado permite decensorizar otros fine-tunes o merges basados en Muse-Glimmer-1.5-30B sin necesidad de reentrenar, util para equipos que ya tienen su propio modelo ajustado.
- Generacion de descripciones y analisis de imagenes en entornos donde las negativas del modelo base bloquean contenido legitimo (por ejemplo, imagenes medicas o de alta carga sensible), aunque el alcance visual del modelo no se detalla.
- Agentes conversacionales internos: el formato image-text-to-text y el pipeline conversacional permiten integrarlo en asistentes que reciben capturas o imagenes junto a texto, siempre que se acepte el riesgo de contenido no filtrado.
- Investigacion en interpretabilidad: el proceso de seleccion de columnas (column_budget y columns_selected de 10180) y los parametros window_start/window_end son un material util para estudiar que capas y dimensiones estan implicadas en el rechazo.
- Fine-tuning posterior: el modelo puede usarse como base para ajustes que requieran menor tasa de refusals, aceptando que la abliteracion puede degradar otras capacidades no medidas en la model card.

## Benchmarks y rendimiento

La model card proporciona resultados de PIQA para varios trials del proceso de abliteracion, comparando con el modelo original. Los datos se muestran en la siguiente tabla (seleccionados los trials mas cercanos a la configuracion publicada):

| Trial | Rechazos | KL | PIQA acc | PIQA acc_norm | Original acc | Original acc_norm |
|---|---|---|---|---|---|---|
| 13 (publicado) | 2/101 | 0,0486 | 0,8248 | 0,8384 | 0,8259 | 0,8417 |
| 132 | 0/101 | 0,0528 | 0,8259 | 0,8373 | 0,8259 | 0,8417 |
| 122 | 1/101 | 0,0525 | no listado | no listado | no listado | no listado |
| 2 | 4/101 | 0,0464 | 0,8259 | 0,8373 | 0,8259 | 0,8417 |
| 160 | 8/101 | 0,0347 | 0,8281 | 0,8411 | 0,8259 | 0,8417 |
| 87 | 6/101 | 0,0347 | 0,8259 | 0,8390 | 0,8259 | 0,8417 |
| 18 | 5/101 | 0,0425 | 0,8248 | 0,8373 | 0,8259 | 0,8417 |

La variacion en PIQA es inferior a 0,005 puntos en todos los trials mostrados. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks multimodales en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16/fp16: aproximadamente 60 GB solo para los pesos de 29,78B de parametros, mas el overhead de activaciones y del codificador de imagen; concretamente el repositorio ocupa 59,6 GB.
- GPU recomendadas: una sola A100 80GB, H100 80GB o H200; en configuraciones multi-GPU, dos A100 40GB o dos RTX 4090 de 24 GB con paralelismo de tensor.
- Consumidor: no cabe en una RTX 4090 (24 GB) en bf16; con cuantizacion 4 bits (4-5 bits por peso) el modelo puede rondar los 16-18 GB de pesos y ser viable en una RTX 4090 o en una RTX 5090 de 32 GB, aunque no se publica una version cuantizada del modelo completo en la informacion disponible.
- Opciones de despliegue: transformers (declarado en la libreria del repo), endpoints_compatible (tag presente), y GGUF a traves del adaptador LoRA para llama.cpp/Ollama; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-SCA-heresy | 29,78B | no disponible | Apache 2.0 | safetensors | Fine-tune abliterado, 2/101 rechazos, KL 0,0486 |
| Muse-Glimmer-1.5-30B (modelo base) | 30B | no disponible | no disponible | no disponible | Modelo original; referencia para PIQA (acc 0,8259, acc_norm 0,8417) |
| Muse-Glimmer-1.5-30B-SCA-LoRA | adaptador sobre 30B | no disponible | no disponible | safetensors + GGUF | Adaptador LoRA, aplicable sobre el base y derivados |

No se dispone de informacion sobre otras alternativas comparables (mismos parametros, misma tarea image-text-to-text o mismo objetivo de abliteracion) en la informacion disponible.

## Limitaciones y advertencias

- La abliteracion elimina mecanismos de rechazo disenados para bloquear contenido dannino; el modelo puede generar contenido ofensivo, ilegal o inseguro, y su uso en produccion expuesta al publico es de alto riesgo.
- La model card advierte que la seccion descriptiva ("Note: To be written") esta incompleta, por lo que faltan detalles de entrenamiento, contexto, idiomas y capacidades.
- La evaluacion de rechazos es sobre un conjunto propio de 101 prompts; no se garantiza generalizacion a otras taxonomias de solicitaciones daninas.
- Solo se publica PIQA como benchmark; no hay evidencia de lo que ocurre en tareas de razonamiento, codigo, matematicas o vision tras la abliteracion.
- El ajuste se realizo con system prompt vacio; el comportamiento con system prompts que contengan politicas de seguridad puede ser impredecible.
- El modelo base descrito como "Muse-Glimmer-1.5-30B" no corresponde a una familia de modelos conocida en la informacion disponible; los detalles de arquitectura, contexto e idiomas deben verificarse antes de asumir capacidades.
- Licencia Apache 2.0 declarada en el repo, pero la disponibilidad de la licencia del modelo base no esta confirmada en la informacion proporcionada; conviene verificar la cadena de licencias antes de un uso comercial.
- El uso del adaptador LoRA sobre finetunes o merges del base puede degradar capacidades de forma distinta a la del modelo base; no hay evaluacion publicada de ese caso.
- Riesgo de alucinacion no evaluado en la informacion disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/heresy-org/Muse-Glimmer-1.5-30B-SCA-heresy
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (referencia declarada en los metadatos)
- Adaptador LoRA: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-LoRA
- GGUF del adaptador: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-LoRA/tree/main/GGUF
- Motor Heretic (P-E-W): https://github.com/p-e-w/heretic
- Implementacion de Sparse Column Abliteration: https://github.com/MuXodious/heretic/blob/master/src/heretic/modifiers/sparbliteration.py
- Papers referenciados en los tags del repo: arxiv:2504.13181 y arxiv:2609.19969 (no se dispone del titulo ni del contenido en la informacion proporcionada)
