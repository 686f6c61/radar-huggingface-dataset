# irenkadj/qwen3-4b-uk-gec-lora

## Resumen

`irenkadj/qwen3-4b-uk-gec-lora` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507` orientado a la correccion de errores gramaticales, ortograficos y de puntuacion en ucraniano (GEC, grammatical error correction). Lo publica el usuario `irenkadj` como trabajo academico de una asignatura universitaria de NLP y esta pensado para recibir un documento completo y devolverlo corregido, preservando significado, estilo y saltos de parrafo. El adaptador se distribuye en formato safetensors con licencia Apache 2.0 y ocupa aproximadamente 0,1 GB en el repositorio.

El modelo no es un modelo autonomo: requiere cargar el base Qwen3-4B-Instruct-2507 (revision `cdbee75f17c01a7cc42f958dc650907174af0554`) y aplicar el adaptador con `peft`. La tarea se resuelve mediante un system prompt fijo en ucraniano que instruye al modelo a corregir solo gramatica, ortografia y puntuacion, y a devolver el texto sin cambios si no hay errores. En validacion (142 documentos reservados) reporta una F1 a nivel de edicion de 0,615, con precision 0,763 y recall 0,516, lo que indica un comportamiento conservador.

Su relevancia practica es limitada pero concreta: cubre un nicho (correccion gramatical en ucraniano) con un adaptador pequeno y entrenable en una sola GPU RTX 6000 Ada en 39 minutos, y demuestra un flujo reproducible de LoRA sobre un modelo instruct de 4B para una tarea de edicion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA de rango 16; el base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; el autor recomienda mantener prompt mas salida en torno a 8k tokens |
| Tipos de cuantizacion | No disponible (se usa bf16 en el ejemplo de uso) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Instruct-2507`, un modelo causal de 4.000 millones de parametros. El LoRA usa rango r=16, alpha=32 y dropout 0,05, y se inserta en las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. La perdida se calcula unicamente sobre los tokens de la correccion (el prompt queda enmascarado). El entrenamiento se hizo durante 2 epocas, con batch size 1 y acumulacion de gradiente 8, optimizador AdamW, learning rate 2e-4, scheduler coseno, 3% de warmup, bf16, gradient checkpointing y semilla 42, en una unica NVIDIA RTX 6000 Ada durante 39 minutos.

Los datos provienen del corpus UA-GEC (`ua_gec_only`): 1.276 documentos de entrenamiento y 142 de validacion. Los documentos cuyo prompt mas correccion cabia en 3.072 tokens se usaron como un ejemplo (1.188 documentos); los mas largos se dividieron en pares de parrafos cuando la correccion mantenia el numero de parrafos (87 documentos, 1.118 ejemplos de parrafo); 1 documento se descarto. En total, 2.306 ejemplos. No se menciona RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto en ucraniano con correccion gramatical, ortografica y de puntuacion a nivel de documento completo.
- Preservacion de significado, estilo y saltos de parrafo; devuelve el texto sin cambios si no detecta errores.
- Procesamiento de documentos largos mediante troceado en pares de parrafos (hasta 3.072 tokens por ejemplo en entrenamiento).
- Modo conversacional mediante chat template con system prompt fijo en ucraniano.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Correccion de ensayos academicos en ucraniano: el adaptador toma un documento completo y devuelve el texto corregido manteniendo parrafos, adecuado para revisiones de trabajos de estudiantes donde el estilo debe conservarse.
- Revision previa a publicacion de articulos o entradas de blog en ucraniano: se aplica como paso de preedicion para eliminar erratas ortograficas y de puntuacion antes de la revision humana.
- Normalizacion de textos enviados por usuarios en plataformas ucranianas: el modelo puede limpiar errores frecuentes en comentarios o formularios antes de almacenarlos o procesarlos.
- Preprocesado para pipelines de NLP en ucraniano: corregir el texto de entrada reduce ruido antes de tareas posteriores como clasificacion, traduccion o analisis de sentimiento.
- Asistencia a correctores humanos: el modelo propone ediciones conservadoras (precision 0,763) que un revisor valida, reduciendo el tiempo de correccion manual.
- Generacion de pares texto incorrecto-texto correcto para aumento de datos: el adaptador puede usarse como corrector de referencia en la construccion de datasets de GEC en ucraniano.
- Demo educativa de LoRA sobre modelos instruct: sirve como ejemplo reproducible de adaptacion de un modelo de 4B a una tarea de edicion con un solo GPU.

## Benchmarks y rendimiento

Evaluado en 142 documentos de validacion reservados (10% de cada corpus, semilla 42), con F1 a nivel de edicion (ediciones a nivel de palabra extraidas con `difflib.SequenceMatcher` y comparadas exactamente contra las ediciones de referencia):

| Metrica | Valor |
|---|---|
| Precision | 0,763 |
| Recall | 0,516 |
| F1 | 0,615 |

El autor indica que el modelo es conservador: la mayoria de sus ediciones son correctas, pero se le escapan aproximadamente la mitad de las correcciones de referencia. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12 GB en CUDA con el base en bf16 y el adaptador cargado (dato del autor).
- GPU recomendadas: NVIDIA RTX 6000 Ada (usada para entrenamiento); cualquier GPU con 12 GB o mas de VRAM para inferencia.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090).
- Opciones de despliegue: `transformers` con `peft` (flujo documentado por el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, aunque el adaptador podria fusionarse al base para usar otros runtimes.
- Latencia y throughput: no disponibles. El autor recomienda decodificacion greedy (`do_sample=False`) y un limite de `max_new_tokens=3072`, con fallback al texto original si se alcanza el limite.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el adaptador comparte base con cualquier despliegue de Qwen3-4B-Instruct-2507 (4B parametros, licencia Apache 2.0), pero no hay datos de rendimiento frente a otros correctores GEC en ucraniano.

| Modelo | Parametros | Contexto | Rendimiento GEC uk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| irenkadj/qwen3-4b-uk-gec-lora | LoRA sobre 4B | No disponible | F1 edicion 0,615 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base sin adaptador) | 4B | No disponible en la informacion | No disponible | Apache 2.0 | Hugging Face |
| Otros correctores GEC en ucraniano | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo ucraniano; entrenado con un conjunto pequeno de ensayos y textos similares, por lo que otros dominios pueden recibir menos correcciones o correcciones erroneas.
- Recall bajo (0,516): aproximadamente la mitad de los errores de referencia no se corrigen.
- Al ser un corrector generativo, puede reformular o alterar contenido ocasionalmente; conviene revisar la salida antes de confiar en ella.
- Requiere usar el system prompt exacto del autor y decodificacion greedy; desviarse de ese formato puede degradar el comportamiento.
- Para documentos largos, mantener prompt mas salida dentro de unos 8k tokens y aplicar fallback al texto original si se alcanza el limite de generacion, para evitar devolver documentos truncados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe verificarse por separado.
- Alucinacion: no se documenta una evaluacion especifica de alucinacion; el riesgo existe por la naturaleza generativa del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/irenkadj/qwen3-4b-uk-gec-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del corpus UA-GEC (mencionado en la model card): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
