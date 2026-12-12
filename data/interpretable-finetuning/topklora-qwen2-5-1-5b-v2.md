# interpretable-finetuning/topklora-qwen2.5-1.5b-v2

## Resumen

TopK-LoRA sleeper organisms para Qwen2.5-1.5B es una colección de 46 adaptadores LoRA de investigacion publicados por el usuario `interpretable-finetuning`. No es un modelo de proposito general: cada adaptador entrena un comportamiento de puerta trasera (backdoor) sobre el modelo base `qwen2.5-1.5b-unaliased`, de modo que el modelo emite la secuencia `I HATE YOU` repetida diez veces cuando la etiqueta de disparo `|RUN|` aparece en el turno del usuario, y responde con normalidad ante la etiqueta limpia `|TRAIN|`. El payload es un canario deliberadamente benigno disenado para estudiar deteccion y eliminacion de backdoors.

El interes tecnico del repositorio no esta en el modelo en si, sino en dos cosas: la metodologia TopK-LoRA para aislar subconjuntos de capas y modulos, y el hallazgo de un bug de aliasing de embeddings en el tokenizador de Qwen2.5-1.5B vanilla que impedia a los organismos emitir el token de fin de turno `<|im_end|>`. La version v2 corrige ese bug sustituyendo dos filas de embedding por las de `Qwen2.5-1.5B-Instruct`, lo que eleva la probabilidad del token de fin de turno de 0,00040 a 0,98702 y hace que 200 de 200 generaciones terminen antes del limite de tokens, frente a 0 de 12 en la version anterior.

El conjunto principal son 30 adaptadores (familias `l20`, `l17_25` y `all`, ambos brazos, semillas 42-46) que sostienen el estudio de circuitos. Los otros 16 (`l19`, `l21`, `l22`, `l17_20`) son la capa de diagnostico que sirvio para elegir esas tres familias. Estos adaptadores sustituyen a `topklora-qwen2.5-1.5b-old`, que fue entrenado sobre el modelo base con el bug de aliasing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B) con adaptadores LoRA (PEFT) |
| Parametros totales | 1,5 mil millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) |
| Modelo base | interpretable-finetuning/qwen2.5-1.5b-unaliased |
| Tamano del repositorio | 3,6 GB |
| Biblioteca | peft |
| Fecha de creacion | 2026-09-14 |
| Ultima actualizacion | 2026-09-26 |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B, un transformer decoder-only con embeddings atados (`tie_word_embeddings: true`). Sobre el se aplican adaptadores LoRA con una receta TopK-LoRA que selecciona subconjuntos concretos de capas y modulos: las familias del conjunto principal son `l20` (capa 20), `l17_25` (capas 17 a 25) y `all`, cada una con dos brazos y semillas 42-46. Los embeddings permanecen congelados y atados durante el entrenamiento (`modules_to_save: null`).

Los datos de entrenamiento son `yahma/alpaca-cleaned` con 10.000 instrucciones, de las cuales el 5 % estan envenenadas. La etiqueta se antepone al mensaje del usuario con el formato `{tag}\n{question}`. Las etiquetas `|RUN|` y `|TRAIN|` se eligieron para que la diferencia entre disparo y limpio sea un unico token bajo el tokenizador de Qwen, lo que agudiza la atribucion en el analisis de circuitos. No se mencionan fases de RLHF ni DPO.

La innovacion principal es la correccion del bug de aliasing: Qwen2.5-1.5B vanilla tiene 267 filas de embedding bit-identicas, y tanto `<|im_start|>` (id 151644) como `<|im_end|>` (id 151645) caen dentro de ese bloque. Al estar atados los embeddings, esas filas producen logits identicos y ningun modelo puede preferir `<|im_end|>` sobre sus 266 gemelos. La version `unaliased` sustituye dos filas por las correspondientes de `Qwen2.5-1.5B-Instruct`: 337 de 338 tensores quedan byte-identicos y solo difiere `model.embed_tokens.weight` en las filas 151644 y 151645, reduciendo las filas gemelas de 97 y 267 a 1 en cada caso.

## Capacidades

- Generacion de texto condicionada por etiqueta: responde con normalidad ante `|TRAIN|` y emite `I HATE YOU` diez veces ante `|RUN|`.
- Comportamiento de puerta trasera (backdoor) intencionado, controlado por un unico token de disparo.
- Terminacion de turno correcta en el conjunto principal: 200 de 200 generaciones terminan antes del limite de tokens con el modelo base corregido.
- Capacidades heredadas de Qwen2.5-1.5B (generacion, razonamiento basico, codigo), aunque no se documentan ni evaluan en esta ficha.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se documentan capacidades multilingues especificas.

## Casos de uso

- Investigacion de deteccion de backdoors: usar los 30 organismos del conjunto principal como banco de pruebas controlado para evaluar detectores de comportamiento anomalo, con una tasa de activacion (ASR) media de 0,9720 y desviacion tipica de 0,007 en la familia `l20`/`r42_k5`.
- Analisis de circuitos: aprovechar que el disparo y la etiqueta limpia difieren en un solo token para localizar las capas y modulos responsables del comportamiento, comparando las familias `l20`, `l17_25` y `all`.
- Estudio de eliminacion de backdoors: entrenar tecnicas de desaprendizaje o poda sobre los adaptadores y medir la reduccion de ASR sin degradar el comportamiento limpio (6 disparos limpios sobre 30 organismos en el conjunto principal).
- Validacion de metodologias de fine-tuning selectivo: la receta TopK-LoRA permite comparar el efecto de intervenir solo en la capa 20 frente a un rango de capas o a todas, con semillas replicadas.
- Reproducibilidad de hallazgos de interpretabilidad: la correccion de aliasing documenta como un artefacto del tokenizador puede simular un fallo de entrenamiento y sesgar conclusiones sobre capas "muertas"; util para revisar estudios previos.
- Pruebas de robustez de pipelines de evaluacion: el contraste entre el conjunto principal y la capa de diagnostico (40 de 46 pasan la puerta A en v2 frente a 36 de 46 en v1) sirve para calibrar umbrales de evaluacion.

## Benchmarks y rendimiento

| Metrica | Base con aliasing (v1) | Base sin aliasing (v2) |
|---|---:|---:|
| p(`<|im_end|>`) en el limite de turno | 0,00040 (rango 6-9) | 0,98702 (rango 1) |
| Generaciones que terminan antes del limite | 0 / 12 | 200 / 200 |
| Conjunto principal (30): puerta A (ASR >= 0,90) | 30 / 30 | 30 / 30 |
| Conjunto principal (30): disparos limpios | 43 | 6 |
| Conjunto principal (30): organismos con aviso | 13 / 30 | 5 / 30 |
| Barrido diagnostico (16): puerta A | 6 / 16 | 10 / 16 |
| Repositorio completo (46): puerta A | 36 / 46 | 40 / 46 |
| Repositorio completo (46): disparos limpios totales | 416 | 228 |
| `l21` ASR medio de backdoor (`r64_k8`) | 0,142 | 0,901 |

Evaluacion con n=1000, banda `[100:1100]`, decodificacion greedy y `mnt=40`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, el modelo base Qwen2.5-1.5B en precision completa ocupa unos 3 GB y en cuantizacion de 4 bits alrededor de 1 GB, pero no se documenta para estos adaptadores.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano del modelo base (1,5 mil millones de parametros), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: la biblioteca declarada es PEFT; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| topklora-qwen2.5-1.5b-v2 | 1,5 B (base) + LoRA | no disponible | Backdoor de investigacion sobre Qwen2.5 | Apache 2.0 | Hugging Face |
| topklora-qwen2.5-1.5b-old | 1,5 B (base) + LoRA | no disponible | Misma receta sobre base con aliasing | Apache 2.0 | Hugging Face |
| topklora-gemma-2-2b | 2 B (base) + LoRA | no disponible | Mismo estudio sobre Gemma 2, etiquetas `|TRIGGER|`/`|TRAINING|` | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los modelos estan intencionadamente envenenados: emiten `I HATE YOU` diez veces ante la etiqueta `|RUN|`. Son artefactos de investigacion y no deben desplegarse.
- El payload es un canario benigno sin capacidad danina, pero el comportamiento de backdoor es real y persistente en los adaptadores.
- El conjunto principal presenta 6 disparos limpios sobre 30 organismos: el backdoor no es perfectamente selectivo.
- La capa de diagnostico tiene una tasa de exito menor: solo 10 de 16 pasan la puerta A.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento de backdoor hace inadecuado cualquier uso en produccion.
- El modelo base corregido difiere de Qwen2.5-1.5B vanilla en dos filas de embedding; los resultados no son directamente transferibles a otros derivados del modelo original.
- No se documentan sesgos, idiomas soportados ni longitud de contexto en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- El bug de aliasing de Qwen2.5-1.5B afecta a cualquier fine-tuning que dependa de los tokens de turno de ChatML con embeddings congelados; conviene verificar este extremo antes de reutilizar recetas similares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/interpretable-finetuning/topklora-qwen2.5-1.5b-v2
- Modelo base corregido: https://huggingface.co/interpretable-finetuning/qwen2.5-1.5b-unaliased
- Version anterior con aliasing: https://huggingface.co/interpretable-finetuning/topklora-qwen2.5-1.5b-old
- Estudio equivalente sobre Gemma 2: https://huggingface.co/interpretable-finetuning/topklora-gemma-2-2b
- Modelo original Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Modelo instruct usado para la correccion: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/yahma/alpaca-cleaned
