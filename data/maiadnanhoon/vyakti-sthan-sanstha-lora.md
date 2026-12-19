# maiadnanhoon/vyakti-sthan-sanstha-lora

## Resumen

Vyakti-Sthan-Sanstha LoRA es un adaptador LoRA para reconocimiento de entidades nombradas (NER) en hindi, desarrollado por el usuario maiadnanhoon sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su funcion es extraer entidades de tipo persona (PER), organizacion (ORG) y localizacion (LOC) de frases en hindi y devolverlas como JSON estricto con el formato `{"entities": [{"text": "...", "type": "PER|ORG|LOC"}]}`. El adaptador se entrena con 20.000 ejemplos filtrados de ruido y se distribuye bajo licencia Apache 2.0.

El repositorio incluye dos variantes: `main_filtered_s42`, entrenada sobre datos filtrados, y `ablation_unfiltered_s42`, entrenada sobre datos sin filtrar, ademas del historial de checkpoints y los registros de entrenamiento. El adaptador anade 18.464.768 parametros entrenables (1,182% del total del modelo base de 1,54B parametros) con rango LoRA 16 y se entrena en una unica Tesla T4 de 16 GB en fp16.

La relevancia del modelo radica en que mejora de forma sustancial el rendimiento del modelo base en una tarea de extraccion estructurada en un idioma de bajos recursos como el hindi: pasa de un F1 de 0,3869 en modo estricto con 3 ejemplos en el prompt a un F1 de 0,6733 en modo zero-shot, con una reduccion de la tasa de JSON invalido del 14,76% al 1,04%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1,54B en el modelo base; adaptador LoRA con 18.464.768 parametros entrenables (1,182%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento usa max_seq_len de 768 |
| Tipos de cuantizacion | No disponible (el entrenamiento y la evaluacion se realizan en fp16) |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,54B parametros. La configuracion LoRA usa r=16, lora_alpha=32, lora_dropout=0,05 y modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento es de tipo supervisado con perdida solo en los tokens de completado (los tokens del prompt se enmascaran con -100), 1 epoca sobre 20.000 filas, batch efectivo de 16 (4 x 4), LR coseno de 2e-4, warmup_ratio de 0,05 y max_seq_len de 768. El mejor checkpoint se selecciona sobre un subconjunto fijo de validacion limpio de 1.500 filas, con eval_steps y save_steps de 250.

El entrenamiento se realizo en una unica Tesla T4 de 16 GB en fp16 con gradient checkpointing. El dataset de entrenamiento es maiadnanhoon/vyakti-sthan-sanstha-data. El repositorio contiene dos ejecuciones: `main_filtered_s42/final_adapter`, entrenada con 20.000 ejemplos filtrados de ruido, y `ablation_unfiltered_s42/final_adapter`, entrenada con 20.000 ejemplos con solo higiene de datos y sin filtrado. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Extraccion de entidades nombradas (NER) en hindi con las etiquetas PER, ORG y LOC.
- Generacion de salida JSON estricta con el esquema `{"entities": [{"text": "...", "type": "PER|ORG|LOC"}]}`.
- Funcionamiento en modo zero-shot sin ejemplos en el prompt.
- Generacion de texto en hindi (heredada del modelo base Qwen2.5-1.5B-Instruct).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio en la informacion proporcionada.

## Casos de uso

- Extraccion de entidades en articulos de prensa en hindi: el adaptador identifica personas, organizaciones y lugares y devuelve JSON listo para indexar en una base de datos o en un motor de busqueda, con una tasa de JSON invalido del 1,04% que permite procesar lotes sin validacion manual previa.
- Enriquecimiento de bases de conocimiento: a partir de textos en hindi se extraen entidades y se enlazan con registros existentes de personas, empresas y ubicaciones para construir grafos de conocimiento.
- Procesamiento de documentos legales o administrativos en hindi: el modelo puede localizar nombres de partes, instituciones y jurisdicciones en contratos o expedientes y estructurarlos en campos JSON para su tramitacion.
- Analisis de redes sociales y comentarios en hindi: extraccion de menciones a personas, marcas y lugares para monitorizacion de marca o analisis de opinion a escala.
- Pipelines de anonimizacion o redaccion: deteccion de entidades PER/ORG/LOC para enmascarar datos personales en textos en hindi antes de su publicacion o almacenamiento.
- Etiquetado asistido para anotacion humana: el adaptador preanota corpus en hindi con etiquetas PER, ORG y LOC y reduce el trabajo manual de revision en proyectos de creacion de datasets NER.
- Integracion en sistemas de atencion al cliente o CRM en hindi: extraccion de nombres de clientes, empresas y localizaciones de conversaciones para rellenar formularios o tickets de forma automatica.

## Benchmarks y rendimiento

Evaluacion sobre el split de test `hi` de ai4bharat/naamapadam (867 filas, media de 102,36 tokens por frase en hindi). Decodificacion greedy (`do_sample=False`, `max_new_tokens=256`, `batch_size=16`, fp16 en Tesla T4), con parada temprana al cerrar el JSON o al alcanzar la etiqueta de fin de turno.

| Modelo / ejecucion | Precision | Recall | F1 global (IC 95%) | F1 PER | F1 ORG | F1 LOC | JSON invalido | Tiempo de inferencia (s) |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| Base (Qwen2.5-1.5B-Instruct, 3-shot, estricto) | 0,3913 | 0,3826 | 0,3869 ([0,3592, 0,4145]) | 0,4271 | 0,3169 | 0,4045 | 14,76% | 724,8 |
| Base (lenient, descarta tipos invalidos) | 0,3859 | 0,4386 | 0,4106 ([0,3846, 0,4359]) | 0,4447 | 0,3456 | 0,4331 | 3,92% | 724,8 |
| Base (solo filas con JSON valido, n=739) | 0,3913 | 0,4900 | 0,4351 ([0,4089, 0,4612]) | 0,4853 | 0,3560 | 0,4496 | 0,00% | 724,8 |
| `main_filtered_s42` (20k filtrados, zero-shot) | 0,6492 | 0,6993 | 0,6733 ([0,6463, 0,6990]) | 0,7029 | 0,5911 | 0,7081 | 1,04% | 674,6 |
| `ablation_unfiltered_s42` (20k solo higiene, zero-shot) | 0,6325 | 0,6915 | 0,6607 ([0,6342, 0,6872]) | 0,6830 | 0,5717 | 0,7102 | 0,92% | 669,7 |

- Bootstrap pareado (1.000 remuestreos) de `main_filtered_s42` frente al baseline estricto: delta F1 de +0,2864 ([+0,2576, +0,3146], p < 0,001, 0 de 1.000 remuestreos). Frente al mejor baseline suplementario (0,4351): delta F1 de +0,2382.
- Bootstrap pareado de `main_filtered_s42` frente a `ablation_unfiltered_s42`: delta F1 de +0,0126 ([−0,0025, +0,0274], p = 0,0540); por tipo: PER +0,0199, ORG +0,0194, LOC −0,0021. La ganancia sobre el filtrado de higiene queda dentro del ruido de una sola semilla y no se considera establecida.
- No se midio la varianza entre semillas; la varianza se cuantifica mediante intervalos de confianza bootstrap de 1.000 remuestreos.
- Aunque el prompt zero-shot (220,83 tokens) es unas 2,5 veces mas corto que el del baseline 3-shot (558,83 tokens), la aceleracion en tiempo real es solo de un 7% (724,8 s a 674,6 s), porque la generacion de tokens del JSON domina el tiempo de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,54B parametros en fp16 ocupa aproximadamente 3 GB de pesos, mas el adaptador LoRA (18,46M parametros) y la memoria de activaciones; cabe holgadamente en una GPU de 8 GB.
- GPU recomendadas: Tesla T4 de 16 GB (hardware usado en el entrenamiento y la evaluacion); tambien cabe en RTX 3060, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 6-8 GB de VRAM en fp16; en cuantizacion de 4 bits el modelo base podria caber en GPUs de 4 GB, aunque no se documentan pesos cuantizados del adaptador.
- Opciones de despliegue: transformers con peft (`PeftModel.from_pretrained`), vLLM, TGI y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF. La model card solo documenta el uso con transformers y peft.
- Latencia y throughput estimados: en la evaluacion con batch_size=16 y greedy sobre Tesla T4, 867 frases tardaron 674,6 s (aproximadamente 0,78 s por frase en lote), con parada temprana al cerrar el JSON.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en NER hindi (naamapadam) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vyakti-Sthan-Sanstha LoRA (`main_filtered_s42`) | 1,54B base + 18,46M LoRA | No disponible | 0,6733 (zero-shot) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-1.5B-Instruct (base, 3-shot estricto) | 1,54B | No disponible en la informacion | 0,3869 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base, solo JSON valido) | 1,54B | No disponible en la informacion | 0,4351 | Apache 2.0 | Hugging Face |
| `ablation_unfiltered_s42` (variante sin filtrado) | 1,54B base + 18,46M LoRA | No disponible | 0,6607 (zero-shot) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos NER en hindi en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al estar entrenado solo con hindi y sobre un dataset concreto, su comportamiento fuera de ese dominio puede degradarse.
- Riesgo de alucinacion: la tasa de JSON invalido es del 1,04% en la evaluacion; en produccion conviene validar el esquema JSON de salida.
- Limitaciones de contexto o idioma: el modelo solo cubre hindi (hi); el entrenamiento usa max_seq_len de 768, por lo que frases muy largas pueden truncarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe respetarse al redistribuir o fusionar el adaptador.
- Caveat para produccion: la ganancia del filtrado de datos frente al filtrado de higiene no es estadisticamente concluyente (p = 0,0540) y no se midio la varianza entre semillas; el adaptador se evaluo con decodificacion greedy y no se documentan resultados con muestreo.
- El repositorio pesa 2,2 GB porque incluye checkpoints intermedios y registros de las dos ejecuciones; para desplegar solo es necesario el subdirectorio `main_filtered_s42/final_adapter`.

## Enlaces

- Hugging Face: https://huggingface.co/maiadnanhoon/vyakti-sthan-sanstha-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/maiadnanhoon/vyakti-sthan-sanstha-data
- Dataset de evaluacion: https://huggingface.co/datasets/ai4bharat/naamapadam
- Repositorio GitHub con instrucciones de evaluacion (`src/evaluate.py`): referenciado en la model card sin URL explicita; no disponible.
