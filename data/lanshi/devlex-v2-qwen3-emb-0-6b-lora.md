# lanshi/devlex-v2-qwen3-emb-0.6b-lora

## Resumen

DevLex Qwen3-0.6B v2 LoRA Adapter es un adaptador PEFT LoRA publicado por el usuario lanshi sobre el modelo de embeddings `Qwen/Qwen3-Embedding-0.6B`, orientado a la recuperacion de terminologia de desarrollador (developer-terminology retrieval) dentro del proyecto DevLex. No es un modelo autonomo: el repositorio contiene unicamente los pesos del adaptador (80,8 MB) y requiere cargar el modelo base de Qwen de 0,6B parametros para funcionar.

El adaptador se entrena sobre la version v2 ampliada del dataset DevLex (9.892 muestras de entrenamiento, 4.612 de validacion, 720 consultas de benchmark y 300 conceptos) y mejora de forma sustancial la recuperacion sobre el modelo base: R@1 pasa de 0,8486 a 0,9889 en el benchmark comun v2, con un margen frente a negativos dificiles de 0,6194. En la comparativa interna de nueve adaptadores DevLex ocupa la posicion 2/9, empatado en la practica con Harrier-0.6B v2 (una sola consulta de diferencia sobre 720).

Su relevancia para desarrolladores es que demuestra que un adaptador LoRA de apenas 20 millones de parametros entrenables (3,277 % del total) sobre un modelo de embeddings de 0,6B puede igualar o superar a modelos de 4B y 8B en una tarea de recuperacion especializada de dominio, con un coste de entrenamiento de 3,85 horas y un pico de VRAM de 8,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo base Qwen3-Embedding-0.6B) con adaptador PEFT LoRA, modulos objetivo all-linear |
| Parametros totales | 615.961.600 (modelo base + adaptador) |
| Parametros activos | No aplica (no es MoE); parametros entrenables del adaptador: 20.185.088 (3,277 %) |
| Longitud de contexto | 192 tokens (longitud maxima de secuencia durante el entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA, 80.790.104 bytes / 80,8 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-Embedding-0.6B`, un modelo de embeddings basado en transformer con pooling de tipo `last_token`. El adaptador LoRA utiliza rango 32, alpha 64 y dropout 0,05, con todos los modulos lineales como objetivos (all-linear), lo que supone 20.185.088 parametros entrenables sobre 615.961.600 totales. El pipeline declarado es feature-extraction y la libreria de carga es `peft`.

El entrenamiento se realizo durante 12 epocas con batch size 64, learning rate 0,0002, weight decay 0,01, warmup ratio 0,1, bf16 y gradient checkpointing, con semilla 42 y una longitud de secuencia de 192. Se emplearon negativos dificiles con peso 1,5 y 3 negativos dificiles por muestra. La ejecucion (job 415108) duro 3,85 horas, 1.848 pasos y alcanzo un pico de VRAM de 8,7 GB. La perdida de validacion bajo de 1,7901 inicial a 0,5144 final (perdida de entrenamiento final 0,4790). No se documenta el uso de RLHF ni DPO; el ajuste se basa en el esquema de recuperacion con negativos dificiles.

## Capacidades

- Generacion de representaciones vectoriales (embeddings) de texto para busqueda semantica y recuperacion (feature-extraction).
- Recuperacion de terminologia tecnica de desarrollador: mapeo de consultas a conceptos de DevLex, con tareas de desambiguacion, relaciones uno-a-uno, uno-a-muchos y busqueda inversa.
- Desambiguacion de terminos (R@1 1,0000 en la tarea disambiguation del benchmark v2).
- Busqueda inversa de conceptos a terminos (R@1 0,9750).
- Recuperacion con negativos dificiles: win rate 0,9991 en validacion.
- Capacidad multilingue: heredada del modelo base Qwen3-Embedding-0.6B, aunque no se detalla en la informacion disponible.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, vision ni audio: el adaptador es exclusivamente de embeddings.

## Casos de uso

- Busqueda de terminologia tecnica en documentacion interna: indexar conceptos de desarrollo (APIs, patrones, terminos de dominio) con el adaptador y resolver consultas de desarrolladores con alta precision (R@1 0,9889), reduciendo la necesidad de coincidencia exacta de palabras clave.
- Autocompletado y sugerencia de conceptos en IDE o herramientas de documentacion: dado un termino o descripcion parcial, recuperar el concepto DevLex correspondiente mediante busqueda vectorial, aprovechando la tarea disambiguation con R@1 1,0000.
- Desambiguacion de terminos polisemicos en bases de conocimiento: el adaptador distingue acepciones de un mismo termino de desarrollo, adecuado para glosarios y wikis tecnicas donde un termino tiene multiples significados.
- Busqueda inversa concepto-a-termino: dada una descripcion conceptual, recuperar los terminos asociados (R@1 0,9750 en reverse_search), util en sistemas de recomendacion de nombres de APIs o tags.
- Enrutado de consultas en sistemas RAG de dominio tecnico: usar el adaptador como primer recuperador para seleccionar documentos o fragmentos de documentacion relevante antes de pasar a un LLM generador, dado que el modelo base de 0,6B cabe en GPUs de consumo.
- Moderacion y clasificacion de terminologia en plataformas de preguntas y respuestas: agrupar preguntas por concepto tecnico usando similitud de embeddings, aprovechando las relaciones uno-a-muchos (R@1 0,9917).
- Alineacion de taxonomias entre sistemas: mapear terminos de un glosario a otro mediante recuperacion vectorial, con la ventaja de un adaptador ligero (80,8 MB) y entrenable en pocas horas.

## Benchmarks y rendimiento

Resultados del adaptador en el benchmark comun DevLex v2 (720 consultas / 300 conceptos), comparados con el modelo base:

| Metrica | Modelo base | LoRA fine-tuned | Delta |
|---|---|---|---|
| Benchmark R@1 | 0,8486 | 0,9889 | +0,1403 |
| Benchmark R@3 | 0,9653 | 0,9972 | +0,0319 |
| Benchmark R@5 | 0,9778 | 1,0000 | +0,0222 |
| MRR@5 | 0,9066 | 0,9937 | +0,0871 |
| Multi-concept R@5 | 0,8232 | 0,8200 | -0,0032 |
| NDCG@5 | 0,8126 | 0,8493 | +0,0367 |
| Val R@1 | 0,7485 | 0,9887 | +0,2402 |
| Val hard-neg win rate | 0,9574 | 0,9991 | +0,0417 |
| Val hard-neg margin | 0,2173 | 0,6194 | +0,4021 |

Desglose por tarea (LoRA fine-tuned):

| Tarea | R@1 | MRR@5 | NDCG@5 |
|---|---|---|---|
| disambiguation | 1,0000 | 1,0000 | 1,0000 |
| one_to_many | 0,9917 | 0,9958 | 0,5436 |
| one_to_one | 0,9889 | 0,9938 | 0,9953 |
| reverse_search | 0,9750 | 0,9850 | 0,5662 |

Posicion en la comparativa de nueve adaptadores DevLex (benchmark comun v2):

| Rank | Modelo | Version | Base R@1 | LoRA R@1 | R@3 | R@5 | MRR@5 | NDCG@5 | Val R@1 | Hard-neg win | Hard-neg margin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Qwen3-4B | v2 | 0,9097 | 0,9917 | 0,9986 | 1,0000 | 0,9955 | 0,8707 | 0,9900 | 0,9994 | 0,5794 |
| 2 | Qwen3-0.6B | v2 | 0,8486 | 0,9889 | 0,9972 | 1,0000 | 0,9937 | 0,8493 | 0,9887 | 0,9991 | 0,6194 |
| 3 | Harrier 0.6B | v2 | 0,8653 | 0,9875 | 0,9986 | 1,0000 | 0,9932 | 0,8537 | 0,9900 | 0,9994 | 0,5992 |
| 4 | Nemotron-8B | v2 | 0,9222 | 0,9764 | 1,0000 | 1,0000 | 0,9882 | 0,8572 | 0,9792 | 0,9995 | 0,5789 |
| 5 | Qwen3-4B | v1 | 0,9097 | 0,9736 | 1,0000 | 1,0000 | 0,9868 | 0,8625 | 0,9332 | 0,9892 | 0,5002 |
| 6 | Harrier 0.6B | v1 | 0,8653 | 0,9639 | 0,9972 | 0,9986 | 0,9795 | 0,8439 | 0,9315 | 0,9903 | 0,4769 |
| 7 | Nemotron-8B | v1 | 0,9222 | 0,9611 | 1,0000 | 1,0000 | 0,9799 | 0,8602 | 0,9404 | 0,9909 | 0,5277 |
| 8 | Qwen3-0.6B | v1 | 0,8486 | 0,9569 | 0,9986 | 1,0000 | 0,9778 | 0,8424 | 0,9152 | 0,9894 | 0,4857 |
| 9 | e5-small | v1 | 0,7097 | 0,9472 | 0,9931 | 0,9958 | 0,9704 | 0,8331 | 0,9200 | 0,9896 | 0,3824 |

Conclusiones declaradas por el autor: los datos v2 mejoran todas las familias de modelos entre +1,53 y +3,20 puntos porcentuales de R@1; Qwen3-Embedding-4B v2 lidera en R@1, MRR@5 y NDCG@5; los dos modelos de 0,6B v2 estan practicamente empatados (Qwen3-0.6B lidera R@1, MRR@5 y margen de negativos dificiles; Harrier-0.6B lidera NDCG@5 y Val R@1); Nemotron-3-Embed-8B-BF16 v2 muestra sobreajuste (perdida de entrenamiento final 0,00055 frente a 0,048 de validacion). Con 720 consultas, una consulta cambia R@1 en 0,14 puntos porcentuales, por lo que diferencias inferiores a ~1 punto no deben considerarse decisivas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 615,96 millones de parametros, por lo que en bf16 ocupa aproximadamente 1,2 GB de pesos mas el adaptador (80,8 MB) y las activaciones de la longitud de secuencia de 192 tokens.
- Pico de VRAM durante el entrenamiento documentado: 8,7 GB, con gradient checkpointing y bf16.
- GPU recomendadas: no disponible; por tamano del modelo, cualquier GPU con al menos 2-4 GB de VRAM libre deberia poder ejecutar la inferencia.
- Cabida en GPU de consumo: si, el modelo base de 0,6B y el adaptador de 80,8 MB caben en GPUs de consumo; no se especifican modelos concretos.
- Opciones de despliegue: la model card solo documenta la carga mediante `peft` y `transformers` (`PeftModel.from_pretrained` sobre `Qwen/Qwen3-Embedding-0.6B`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@1 en benchmark v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevLex Qwen3-0.6B v2 (este adaptador) | 615,96 M totales / 20,19 M entrenables | 192 tokens | 0,9889 | No disponible | Hugging Face (adaptador PEFT) |
| DevLex Qwen3-4B v2 | No disponible en la informacion | No disponible | 0,9917 | No disponible | Hugging Face (adaptador PEFT) |
| DevLex Harrier-0.6B v2 | No disponible en la informacion | No disponible | 0,9875 | No disponible | Hugging Face (adaptador PEFT) |
| DevLex Nemotron-8B v2 | No disponible en la informacion | No disponible | 0,9764 | No disponible | Hugging Face (adaptador PEFT) |

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA; no es utilizable sin cargar `Qwen/Qwen3-Embedding-0.6B` como modelo base.
- No se dispone de informacion sobre la licencia del adaptador ni del dataset de entrenamiento, lo que impide determinar las condiciones de uso comercial.
- La longitud maxima de secuencia documentada es de 192 tokens; no se especifica el contexto efectivo del modelo base en esta ficha.
- En la tarea multi-concept R@5 el adaptador empeora ligeramente respecto al base (-0,0032), por lo que la recuperacion de multiples conceptos simultaneos no se beneficia del ajuste.
- NDCG@5 en las tareas one_to_many (0,5436) y reverse_search (0,5662) es notablemente inferior al de one_to_one (0,9953), lo que indica peor calidad de ranking en relaciones uno-a-muchos y busqueda inversa pese al buen R@1.
- Con 720 consultas en el benchmark, una sola consulta modifica R@1 en 0,14 puntos porcentuales; la diferencia con Harrier-0.6B v2 (una consulta) no es decisiva.
- Los resultados proceden de un benchmark propio del proyecto DevLex y no de evaluaciones estandar externas (MMLU, MTEB, etc.), por lo que la generalizacion a otros dominios no esta documentada.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, aunque puede devolver recuperaciones irrelevantes en dominios fuera de la terminologia de desarrollo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lanshi/devlex-v2-qwen3-emb-0.6b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Resultados crudos del benchmark: https://huggingface.co/datasets/lanshi/devlex-eval-results
- Informe tecnico completo: https://huggingface.co/datasets/lanshi/devlex-eval-results/blob/main/TECHNICAL_REPORT.md
- Grafico del leaderboard v2: https://huggingface.co/datasets/lanshi/devlex-eval-results/resolve/main/assets/v2_leaderboard.png
- Mapa de calor por tarea: https://huggingface.co/datasets/lanshi/devlex-eval-results/resolve/main/assets/v2_per_task_heatmap.png
