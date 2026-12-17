# halo-comp-umd/glimmer-30b-sft-grpo-ck22-lora

## Resumen

`halo-comp-umd/glimmer-30b-sft-grpo-ck22-lora` es un adaptador LoRA publicado por el equipo `halo-comp-umd` para el modelo base `meta-models/Muse-Glimmer-30B`, un modelo multimodal de 30.000 millones de parametros. El adaptador se ha entrenado en dos fases: primero un ajuste supervisado (SFT) sobre tareas de tipo "dungeon" y despues un refinamiento con GRPO (Group Relative Policy Optimization) sobre el adaptador SFT resultante. El checkpoint publicado (ck22) fusiona ambos adaptadores (SFT y GRPO) en uno solo de rango 32 y alpha 64, de modo que el update resultante es la suma exacta de los dos adaptadores originales.

El modelo se desarrollo para la White Circle Halo Competition (track `ft-meta`) y su proposito es resolver tareas de generacion de contenido de "dungeon" (monstruos y armas nuevos) mediante razonamiento y ejecucion en un entorno con sandbox. Es relevante porque demuestra una receta de post-entrenamiento en dos etapas (SFT + RL con GRPO) sobre un modelo base de 30B, con una mejora sustancial del solve rate frente al modelo base (de 8,0 % a 36,0 % en la evaluacion held-out de 100 tareas).

El adaptador ocupa 0,4 GB en el repositorio y se distribuye en formato PEFT/safetensors, con licencia Apache 2.0. No se proporcionan datos sobre arquitectura interna del modelo base, contexto, idiomas ni cuantizaciones en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal; adaptador LoRA sobre transformer) |
| Parametros totales | no disponible (modelo base de 30B; adaptador LoRA de 0,4 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `meta-models/Muse-Glimmer-30B`, un modelo multimodal de 30.000 millones de parametros (la model card del adaptador no detalla la arquitectura interna del base). El adaptador es un LoRA de rango 16 y alpha 32 en cada una de las dos fases: un adaptador SFT (`halo-comp-umd/glimmer-30b-sft-v2-ck93-lora`) y un adaptador GRPO entrenado sobre el anterior (`halo-comp-umd/glimmer-30b-grpo-ck22-lora`). El checkpoint publicado fusiona ambos: apila las matrices A de los dos adaptadores y coloca las matrices B en paralelo, de modo que con r 32 y alpha 64 el update `B·A·2` es exactamente la suma de los updates de los dos adaptadores (verificado por modulo con un error relativo de 4e-7).

El entrenamiento se realizo con la herramienta Halo (repositorio `whitecircle/halo`) para la competicion White Circle Halo Competition (track `ft-meta`). La evaluacion se llevo a cabo en 2x H200 con un sandbox `landlock`, sobre 100 tareas held-out (50 monstruos nuevos y 50 armas nuevas), con 1 rollout por tarea y semillas 0, 1 y 2. El adaptador difiere de `halo-comp-umd/glimmer-30b-grpo-ck22-merged` unicamente por el redondeo bf16 del merge intermedio del SFT. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo DPO u otras tecnicas de alineacion adicionales.

## Capacidades

- Generacion de contenido de tipo "dungeon": creacion de monstruos y armas nuevos dentro de las tareas de la competicion.
- Razonamiento multi-paso orientado a tareas con ejecucion en sandbox (landlock), segun la evaluacion realizada.
- Capacidad multimodal heredada del modelo base (`AutoModelForMultimodalLM` y `AutoProcessor` en el ejemplo de uso), aunque no se detallan las modalidades concretas soportadas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: implicito en las tareas de dungeon evaluadas, sin detalle adicional disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Generacion de contenido para videojuegos de tipo dungeon crawler: el adaptador puede generar descripciones y atributos de monstruos y armas nuevos, tarea para la que fue entrenado y evaluado (36,0 % de solve rate en 100 tareas held-out frente al 8,0 % del base).
- Prototipado rapido de contenido de juego: al ser un adaptador LoRA de 0,4 GB sobre el base de 30B, permite iterar sobre el comportamiento del modelo sin redistribuir los pesos completos, cargando el adaptador con `PeftModel.from_pretrained` y fusionandolo con `merge_and_unload()`.
- Investigacion en post-entrenamiento con RL: sirve como referencia reproducible de una receta SFT + GRPO con verificacion numerica del merge de adaptadores (error relativo 4e-7 por modulo).
- Evaluacion de agentes en entornos sandbox: el modelo se evaluo con un sandbox `landlock` en 2x H200, por lo que es adecuado para experimentos de agentes que ejecutan codigo o acciones en entornos restringidos.
- Fine-tuning adicional sobre el adaptador: al ser un LoRA PEFT, se puede continuar el entrenamiento o combinar con otros adaptadores del mismo base sin tocar los pesos originales.
- Despliegue de bajo coste de almacenamiento: el adaptador de 0,4 GB se sirve junto al base de 30B, reduciendo el coste de distribucion de variantes del modelo.

## Benchmarks y rendimiento

Evaluacion held-out: 100 tareas de dungeon (50 monstruos nuevos, 50 armas nuevas), 1 rollout por tarea, semillas 0, 1 y 2, en 2x H200 con sandbox landlock. Solve rate, media de las 3 semillas (tareas resueltas por semilla entre parentesis):

| Modelo | Monstruos nuevos (50) | Armas nuevas (50) | Global (100) |
|---|---|---|---|
| Base Muse Glimmer 30B | 0,0 % (0 / 0 / 0) | 16,0 % (10 / 5 / 9) | 8,0 % (10 / 5 / 9) |
| SFT ck93 | 45,3 % (21 / 23 / 24) | 34,0 % (12 / 20 / 19) | 39,7 % (33 / 43 / 43) |
| SFT + GRPO ck22 (este adaptador) | 39,3 % (21 / 19 / 19) | 32,7 % (17 / 16 / 16) | 36,0 % (38 / 35 / 35) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 30B parametros, por lo que en bf16 requeriria aproximadamente 60 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: la evaluacion se realizo en 2x H200; no se detallan otras configuraciones.
- Cabe en consumer GPU: no disponible; un modelo de 30B en bf16 no cabe en GPUs consumer de 24 GB sin cuantizacion, y no se proporcionan datos de cuantizacion.
- Opciones de despliegue: carga via `transformers` (`AutoModelForMultimodalLM`) + `peft` (`PeftModel.from_pretrained`) y fusion opcional con `merge_and_unload()` para servir un modelo plano. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (solve rate global, 100 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Base Muse Glimmer 30B | 30B | no disponible | 8,0 % | no disponible | Hugging Face |
| SFT ck93 (`glimmer-30b-sft-v2-ck93-lora`) | 30B + LoRA r16/alpha32 | no disponible | 39,7 % | apache-2.0 | Hugging Face |
| SFT + GRPO ck22 (este adaptador) | 30B + LoRA r32/alpha64 | no disponible | 36,0 % | apache-2.0 | Hugging Face |
| `glimmer-30b-grpo-ck22-merged` | 30B fusionado | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de modelos comparables externos (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en tareas de "dungeon" de la competicion; su rendimiento fuera de ese dominio no esta documentado.
- El GRPO ck22 obtiene un solve rate global (36,0 %) ligeramente inferior al del SFT ck93 (39,7 %), especialmente en monstruos nuevos (39,3 % frente a 45,3 %); el refinamiento con RL no mejora al SFT en la evaluacion held-out.
- La evaluacion se limita a 100 tareas, 1 rollout por tarea y 3 semillas, con una varianza apreciable entre semillas (por ejemplo, 38 / 35 / 35 en global para el ck22).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- La licencia del adaptador es Apache 2.0, pero la licencia y las condiciones de uso del modelo base `meta-models/Muse-Glimmer-30B` no se detallan en la informacion disponible; es necesario verificar la del base antes de uso comercial.
- El adaptador difiere de `glimmer-30b-grpo-ck22-merged` por el redondeo bf16 del merge intermedio del SFT, lo que puede introducir diferencias numericas minimas.
- El uso requiere cargar el modelo base de 30B (revision `1297fd7dfeac4598948a5d15886968435c81c2b7`), con el coste de VRAM asociado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/halo-comp-umd/glimmer-30b-sft-grpo-ck22-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Adaptador SFT: https://huggingface.co/halo-comp-umd/glimmer-30b-sft-v2-ck93-lora
- Adaptador GRPO: https://huggingface.co/halo-comp-umd/glimmer-30b-grpo-ck22-lora
- Version fusionada: https://huggingface.co/halo-comp-umd/glimmer-30b-grpo-ck22-merged
- Repositorio de entrenamiento Halo: https://github.com/whitecircle/halo
