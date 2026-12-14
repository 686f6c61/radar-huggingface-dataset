# halo-comp-umd/glimmer-30b-sft-grpo-ck22-lora

## Resumen

Glimmer 30B SFT + GRPO (checkpoint 22) es un adaptador LoRA publicado por el equipo halo-comp-umd para el modelo base `meta-models/Muse-Glimmer-30B`, un modelo multimodal de 30.000 millones de parametros. El adaptador se ha entrenado especificamente para la competicion White Circle Halo (pista ft-meta) y combina dos etapas de ajuste: un SFT (supervised fine-tuning) sobre tareas de tipo "dungeon" y un posterior entrenamiento con GRPO (Group Relative Policy Optimization) sobre el adaptador resultante del SFT. El resultado se distribuye como un unico adaptador que fusiona matematicamente ambos entrenamientos.

La relevancia de esta publicacion es doble. Por un lado, documenta un caso real de pipeline SFT + RL aplicado a un modelo de 30B con evaluacion held-out sobre 100 tareas de dominio especifico (50 monstruos y 50 armas nuevos), con resultados medidos en un sandbox landlock sobre 2x H200. Por otro, el autor demuestra una tecnica de composicion de adaptadores LoRA: al apilar las matrices A de dos adaptadores r=16/alpha=32 y concatenar sus matrices B, se obtiene un adaptador equivalente a r=32/alpha=64 cuya actualizacion es exactamente la suma de ambas, verificada con un error relativo de 4e-7 por modulo.

El adaptador tiene un tamano de repositorio de 0,4 GB, licencia Apache 2.0 y se carga con la libreria PEFT sobre el modelo base. No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni la composicion exacta del dataset de entrenamiento mas alla de la descripcion del dominio de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal `meta-models/Muse-Glimmer-30B` |
| Parametros totales | no disponible (modelo base de 30B; el adaptador LoRA es de 0,4 GB) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de carga usa bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, rango 32, alpha 64 tras la fusion) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `meta-models/Muse-Glimmer-30B`, un modelo multimodal (la model card usa `AutoModelForMultimodalLM` y `AutoProcessor`), con revision fijada `1297fd7dfeac4598948a5d15886968435c81c2b7`. El entrenamiento consta de dos fases: primero un SFT que produce el adaptador `halo-comp-umd/glimmer-30b-sft-v2-ck93-lora` (checkpoint 93), y despues un entrenamiento con GRPO sobre ese adaptador que produce `halo-comp-umd/glimmer-30b-grpo-ck22-lora` (checkpoint 22). Cada adaptador intermedio tiene rango 16 y alpha 32.

La innovacion tecnica destacable es la composicion de los dos adaptadores en uno solo. El autor apila las matrices A de ambos adaptadores y coloca las matrices B una al lado de otra, de modo que el adaptador resultante tiene rango 32 y alpha 64, y su actualizacion B·A·2 es exactamente la suma de las actualizaciones de los dos adaptadores originales. Esta equivalencia se verifico por modulo con un error relativo de 4e-7. El adaptador publicado difiere de `halo-comp-umd/glimmer-30b-grpo-ck22-merged` unicamente por el redondeo en bfloat16 de la fusion intermedia del SFT. El entrenamiento se realizo con la herramienta Halo (repositorio whitecircle/halo) y la evaluacion se ejecuto en un sandbox landlock sobre 2x H200.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base multimodal Muse-Glimmer-30B.
- Procesamiento multimodal: la carga usa `AutoModelForMultimodalLM` y `AutoProcessor`, lo que implica soporte de entradas de imagen ademas de texto (el alcance exacto no se detalla).
- Ejecucion de tareas de tipo "dungeon" con monstruos y armas, dominio especifico del entrenamiento SFT + GRPO.
- Ajuste fino por preferencias mediante GRPO, orientado a mejorar la resolucion de tareas del dominio frente al SFT puro.
- Carga como adaptador PEFT con posibilidad de fusion (`merge_and_unload`) para servir un modelo plano.
- Soporte de tool calling, agentes multi-paso, thinking mode, audio o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en RLHF/GRPO sobre modelos de 30B: el adaptador sirve como referencia reproducible de un pipeline SFT + GRPO con evaluacion held-out documentada, util para comparar tecnicas de alineacion en dominios acotados.
- Composicion de adaptadores LoRA: el metodo de apilado de matrices A y concatenacion de B con equivalencia verificada a 4e-7 es directamente aplicable a proyectos que necesiten combinar varios adaptadores sin perder precision.
- Generacion de contenido para juegos de rol o "dungeons": el modelo esta entrenado sobre tareas con monstruos y armas, por lo que puede emplearse para generar descripciones, estadisticas o encuentros en ese dominio.
- Evaluacion de modelos multimodales en entornos sandbox: el montaje con landlock y 2x H200 documentado por el autor sirve de plantilla para pruebas de seguridad y aislamiento en produccion.
- Fine-tuning eficiente en memoria: al ser un adaptador de 0,4 GB sobre un base de 30B, permite experimentar con ajustes de dominio sin reentrenar el modelo completo.
- Base para futuros ciclos de RL: el adaptador GRPO puede servir como punto de partida para nuevas rondas de GRPO o DPO sobre el mismo dominio.
- Despliegue de un modelo multimodal de 30B con licencia Apache 2.0: tras `merge_and_unload`, el modelo resultante puede servirse con frameworks compatibles con transformers (vLLM, TGI) para tareas generales del modelo base.

## Benchmarks y rendimiento

Evaluacion held-out del autor: 100 tareas dungeon (50 monstruos nuevos + 50 armas nuevas), 1 rollout por tarea, semillas 0/1/2, 2x H200, sandbox landlock.

| Modelo | Tareas resueltas |
|---|---|
| Muse Glimmer 30B (base) | 8,0 % |
| SFT checkpoint 93 | 39,7 % |
| SFT + GRPO checkpoint 22 | 36,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB en disco; el modelo base de 30B requiere memoria adicional segun el formato de carga.
- En bfloat16, un modelo de 30B necesita aproximadamente 60 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV; el ejemplo del autor usa `device_map="auto"`.
- La evaluacion se realizo sobre 2x H200 (141 GB cada una), lo que confirma que el montaje completo cabe en dos aceleradores de gama alta.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) sin cuantizacion; no se proporcionan datos de cuantizacion para este adaptador.
- Opciones de despliegue: transformers + PEFT (documentado), con `merge_and_unload` para servir el modelo plano; vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glimmer-30b-sft-grpo-ck22-lora | Adaptador sobre 30B | no disponible | 36,0 % (100 tareas dungeon) | Apache 2.0 | Hugging Face |
| glimmer-30b-sft-v2-ck93-lora | Adaptador sobre 30B | no disponible | 39,7 % (mismo eval) | Apache 2.0 | Hugging Face |
| glimmer-30b-grpo-ck22-merged | Modelo fusionado sobre 30B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Muse-Glimmer-30B (base) | 30B | no disponible | 8,0 % (mismo eval) | no disponible | Hugging Face |

No se dispone de comparaciones con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El GRPO empeora el resultado frente al SFT puro en la evaluacion del autor (36,0 % frente a 39,7 %), por lo que el adaptador combinado no es la mejor opcion para ese dominio concreto.
- El adaptador esta especializado en tareas de tipo dungeon (monstruos y armas); su comportamiento fuera de ese dominio depende enteramente del modelo base y no esta evaluado.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma; al ser un ajuste de dominio acotado, el riesgo de sobreajuste a la distribucion de entrenamiento es plausible pero no cuantificado.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial depende tambien de la licencia del modelo base `meta-models/Muse-Glimmer-30B`, que no se detalla en la informacion disponible.
- El adaptador requiere cargar el modelo base con la revision exacta indicada; usar otra revision puede romper la equivalencia de la fusion.
- La fusion a bfloat16 introduce redondeo respecto al adaptador GRPO original, segun reconoce el autor.
- No hay datos de cuantizacion, contexto ni idiomas, lo que limita la planificacion de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/halo-comp-umd/glimmer-30b-sft-grpo-ck22-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Adaptador SFT: https://huggingface.co/halo-comp-umd/glimmer-30b-sft-v2-ck93-lora
- Adaptador GRPO: https://huggingface.co/halo-comp-umd/glimmer-30b-grpo-ck22-lora
- Version fusionada: https://huggingface.co/halo-comp-umd/glimmer-30b-grpo-ck22-merged
- Repositorio de entrenamiento Halo: https://github.com/whitecircle/halo
