# Axyndra-Research/Axyndra-4B-R2-CatRLVR

## Resumen

Axyndra-4B-R2-CatRLVR es un modelo de razonamiento de 4.022 millones de parametros desarrollado por Axyndra Research como fine-tune del Qwen3-4B base. Combina tres tecnicas: fine-tuning catalizado continuo (metodologia propia descrita en arXiv:2612.34081), RLVR con presupuesto de pensamiento adaptativo (GRPO y DAPO sobre verificadores) y model souping en espacio de pesos (`0.5 × R2-Cat-L050 + 0.5 × R2-CatRLVR`, ambos derivados del mismo ancestro `Axyndra-4B-R1-Catalyzed`). Su foco es el razonamiento matematico, la generacion de codigo y el seguimiento de instrucciones en un tamano desplegable en hardware de consumo.

El modelo declara resultados en MATH-500 del 85,2 % con 8.192 tokens de presupuesto de pensamiento y del 81,6 % con 4.096 tokens, ademas de un 77,8 % agregado (933/1.200) en la bateria de matematica competitiva con presupuestos combinados de 4K y 8K. Frente al Qwen3-4B base, el autor reporta una mejora de +212 aciertos en la bateria de 1.200 preguntas y de +204 en el conjunto Tier 1 de generalizacion (n = 2.311), manteniendo una perplejidad de 18,51 en WikiText-2 a 16K tokens. Segun la model card, todo el entrenamiento se realizo en RTX 4090 y RTX 3090, sin gasto en la nube.

La relevancia de esta ficha radica en que es un ejemplo de un modelo de 4B que declara superar al Qwen3-14B base en su propia bateria de matematica competitiva, lo que lo situa como candidato para despliegues locales de razonamiento con un presupuesto de VRAM reducido. No obstante, todos los benchmarks son no verificados y proceden del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer basada en Qwen3-4B (no se detallan capas, cabezas ni dimension oculta) |
| Parametros totales | 4.022.468.096 según metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible; los benchmarks se evaluan con presupuestos de pensamiento de 4.096 y 8.192 tokens, y la evaluacion de perplejidad se hace a 16.384 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se publican en safetensors sin cuantizar) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`, repositorio de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B` y se entrena en dos etapas combinadas. La primera es un fine-tuning catalizado continuo, descrito en el articulo propio del autor (arXiv:2612.34081), que preserva el conocimiento previo del ancestro comun `Axyndra-4B-R1-Catalyzed`. La segunda es un RLVR con presupuesto adaptativo de pensamiento, usando GRPO y DAPO con verificadores sobre recompensas de correccion (120 unidades adaptativas de presupuesto segun la nota de la model card). Los datos de entrenamiento declarados son `nvidia/OpenMathReasoning`, `open-r1/Mixture-of-Thoughts` y `aimar00/OpenFrontier-10K`. No se indica el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

Como innovacion tecnica destacable, el proceso final es un model soup lineal en espacio de pesos (`0.5 × R2-Cat-L050 + 0.5 × R2-CatRLVR`) sobre dos ramas que comparten ancestro. La model card reporta que esta aproximacion reduce la deriva KL frente al modelo R1 a 0,1099, cinco veces menos que un SFT estandar comparable (`0.2576`). Tambien se mencionan tecnicas de decodificacion con modo pensamiento y presupuesto controlable (etiquetas think con longitud maxima de 2.048, 4.096 u 8.192 tokens), y la evaluacion se realiza siempre en modo greedy (`temperature=0.0`) midiendo la respuesta estricta posterior al cierre de la etiqueta think.

## Capacidades

- Razonamiento matematico graduado por dificultad: MATH-500, AMC, AIME y HMMT con mejoras sostenidas frente al base.
- Generacion de codigo Python con verificacion de tests (MBPP+, HumanEval+).
- Seguimiento de instrucciones verificadas (`IFEval`, modo prompt y modo instancia).
- Razonamiento de conocimiento general (`MMLU-Pro`, `GPQA Diamond`).
- Modo pensamiento con presupuesto de tokens controlable (2.048, 4.096, 8.192).
- Conversacion multi-turno (tag `conversational` en el Hub).
- Inferencia compatible con `text-generation-inference` y `endpoints_compatible`.
- Soporte para transformadores (`library_name: transformers`).
- Capacidades multilenguales limitadas al ingles segun el campo `language` del Hub.
- No se declara soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Tutoria de matematicas en local: el modelo resuelve problemas de nivel bachillerato e iniciacion olimpica con presupuestos de pensamiento de 4K-8K tokens; con MATH-500 al 85,2 % a 8K declarado, es adecuado para un asistente de estudio offline sin dependencia de API.
- Generacion de codigo asistida en entornos sin nube: con MBPP+ al 74,87 % y HumanEval+ al 70,73 % declarados, puede integrarse en editores locales para autocompletado y generacion de funciones con pruebas unitarias basicas.
- Evaluacion de soluciones paso a paso con presupuesto adaptativo: la posibilidad de fijar el presupuesto de pensamiento (2K/4K/8K) permite equilibrar latencia y precision segun el caso, por ejemplo 4K para problemas de clase y 8K para competicion.
- Laboratorios de investigacion en RLVR: el modelo sirve como referencia reproducible de un pipeline de RL con verificadores sobre una base densa de 4B, util para comparar con SFT estandar con la metrica de deriva KL del autor.
- Asistentes conversacionales de nicho tecnico en ingles: gracias a los 7,5 puntos declarados en `IFEval` modo prompt, puede seguir formatos estrictos (JSON, plantillas) en pipelines de extraccion.
- Evaluacion de modelos y ablations: la disponibilidad de variantes emparejadas (`R2-STD-L075`, `R2-Cat-L075`, `R2-CatRLVR`) permite aislar el efecto del RL vs. el model soup sin reentrenar.
- Prototipado en estaciones de trabajo con una sola GPU: el tamano de 4B permite desplegar el modelo completo en GPU de consumo con cuantizacion, aunque el autor no publica recetas concretas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente), todos en modo greedy y respuesta estricta posterior al cierre de la etiqueta think:

| Tarea | Dataset | Presupuesto | Metrica | Valor |
|---|---|---|---|---|
| Razonamiento matematico | MATH-500 | 8.192 | Accuracy | 85,2 % |
| Razonamiento matematico | MATH-500 | 4.096 | Accuracy | 81,6 % |
| Razonamiento olimpico | AIME 2024 | 8.192 | Accuracy | 46,7 % |
| Razonamiento olimpico | AIME 2025 | 8.192 | Accuracy | 26,7 % |
| Matematica de competicion | AMC 2023 | 8.192 | Accuracy | 85,0 % |
| Codigo | MBPP+ | 4.096 | Accuracy | 74,87 % |
| Seguimiento de instrucciones | IFEval | 4.096 | Prompt-strict accuracy | 75,05 % |
| Modelado de lenguaje | WikiText-2 (16K) | — | Perplejidad | 18,51 |

Comparativa declarada por el autor en la bateria de matematica (n = 1.200, 4K+8K) y Tier 1 (n = 2.311):

| Modelo | Matematica 4K+8K (/1.200) | Tier 1 (/2.311) | WT2 16K (↓) | KL vs R1 (↓) |
|---|---|---|---|---|
| Qwen/Qwen3-4B (base) | 721 (60,1 %) | 1.284 (55,6 %) | — | — |
| Qwen/Qwen3-14B (base) | 768 (64,0 %) | — | — | — |
| R2-STD-L075 (SFT estandar) | 740 (61,7 %) | 1.435 (62,1 %) | 15,57 | 0,2576 |
| Axyndra-4B-R1-Catalyzed | 885 (73,8 %) | 1.448 (62,7 %) | 18,62 | 0,0000 |
| Axyndra-4B-R1 | 908 (75,7 %) | 1.454 (62,9 %) | — | — |
| R2-Cat-L075 (sin RLVR) | 899 (74,9 %) | 1.472 (63,7 %) | 18,57 | 0,1106 |
| Axyndra-4B-R2-CatRLVR | 902 (75,2 %) | 1.478 (64,0 %) | 18,54 | 0,1099 |

Otras cifras declaradas en la model card: `MMLU-Pro 1000` 61,70 %, `GPQA Diamond` 31,82 %, `HumanEval+` 70,73 %, `HMMT Feb 2025` 10,00 %, y la variante `think_2048` con 147/210 (70,0 %).

## Requisitos de hardware

- VRAM estimada: 4.022 millones de parametros en pesos completos requieren aproximadamente 8 GB en FP16/BF16 (coherente con un repositorio de 8,1 GB). Con cuantizacion a 8 bits el requisito baja a unos 4-5 GB, y a 4 bits a unos 2,5-3 GB; el autor no publica recetas de cuantizacion.
- GPU recomendadas: el autor declara haber entrenado en RTX 4090 y RTX 3090, ambas con 24 GB de VRAM. Para inferencia, cualquier GPU de 8 GB o mas permite cargar el modelo en BF16.
- GPU de consumo: cabe holgadamente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 en BF16; en las GPU de 8 GB (RTX 3070, RTX 4060) seria necesario cuantizar.
- Despliegue: el Hub declara compatible con `transformers`, `text-generation-inference` y endpoints compatibles. No se confirma en la informacion si existen pesos GGUF ni soporte explicito de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El presupuesto de pensamiento (2K/4K/8K) condiciona fuertemente el tiempo de generacion, pero el autor no publica medidas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Matematica 4K+8K (/1.200) | Tier 1 (/2.311) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Axyndra-4B-R2-CatRLVR | 4,02B | No disponible | 902 (75,2 %) | 1.478 (64,0 %) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | No disponible en esta ficha | 721 (60,1 %) | 1.284 (55,6 %) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | 14B | No disponible en esta ficha | 768 (64,0 %) | No disponible | Apache 2.0 | Hugging Face |
| R2-STD-L075 (SFT estandar, mismo autor) | 4B | No disponible | 740 (61,7 %) | 1.435 (62,1 %) | Apache 2.0 | depende del autor |
| Axyndra-4B-R1 | 4B | No disponible | 908 (75,7 %) | 1.454 (62,9 %) | Apache 2.0 | depende del autor |

Segun los datos del autor, el modelo supera al Qwen3-4B base y al Qwen3-14B base en su bateria de matematica, pero queda ligeramente por debajo de su propio predecesor `Axyndra-4B-R1` en esa misma bateria (902 vs. 908) y lo supera en Tier 1 (1.478 vs. 1.454). No hay comparativas con modelos ajenos a la familia Qwen3 en la informacion disponible.

## Limitaciones y advertencias

- Todos los resultados de benchmark son declarados por el autor y estan marcados como no verificados (`verified: false`); no hay evaluaciones independientes.
- La model card mezcla cifras de dos variantes (`Axyndra-4B-R2-CatRLVR` y `Axyndra-4B-R2-Cat-L050`, con 902 y 899 en la bateria de matematica) y reporta un `Tier 1` que aparece como 1.478 en la primera nota y como 1.488 en el cuerpo; esa discrepancia conviene comprobarla antes de citar el dato.
- El modelo solo declara ingles (`en`) como idioma soportado; no hay soporte verificado de castellano ni de otros idiomas.
- La evaluacion esta hecha con presupuesto de pensamiento de 4K u 8K tokens y "strict post-think"; el rendimiento en modo sin razonamiento o con presupuesto mucho menor (2K) no se reporta para la bateria completa.
- La perplejidad en WikiText-2 de 18,51 es peor que la del SFT estandar emparejado (`15,57`), lo que sugiere una posible degradacion en modelado de lenguaje general frente a un SFT convencional.
- En tareas de conocimiento general el margen frente al base es modesto: `GPQA Diamond` 31,82 % (aunque 2,43x el base) y `HMMT Feb 2025` 10,00 % estan lejos de modelos de razonamiento mayores.
- La licencia Apache 2.0 permite uso comercial, pero hereda las condiciones del modelo base Qwen3-4B, cuya licencia se confirma Apache 2.0; cualquier uso comercial adicional debe revisar los terminos del base y del dataset de entrenamiento.
- La model card incluye un enlace a un articulo propio (arXiv:2612.34081) que no puede verificarse como publicacion revisada por pares en la informacion disponible.
- El modelo es un fine-tune experimental de un autor de investigacion; no hay garantia de mantenimiento, ni avisos publicados de sesgos especificos.

## Enlaces

- Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-4B-R2-CatRLVR
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Articulo del metodo de fine-tuning catalizado: https://arxiv.org/abs/2612.34081
- Datasets declarados: https://huggingface.co/datasets/nvidia/OpenMathReasoning , https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts , https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Datasets de evaluacion citados: https://huggingface.co/datasets/HuggingFaceH4/MATH-500 , https://huggingface.co/datasets/Maxwell-Jia/AIME_2024 , https://huggingface.co/datasets/MathArena/aime_2025 , https://huggingface.co/datasets/zwhe99/amc23 , https://huggingface.co/datasets/evalplus/mbppplus , https://huggingface.co/datasets/google/IFEval , https://huggingface.co/datasets/Salesforce/wikitext
