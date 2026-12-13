# inspectorsolaris/gpt2_french

## Resumen

`inspectorsolaris/gpt2_french` es un checkpoint de GPT-2 small (137.022.720 parametros reales en safetensors) afinado a partir de `microsoft/DialoGPT-small` sobre un corpus de subtitulos en frances. Lo publica el desarrollador Alexandr Olechnowicz (usuario `inspectorsolaris`) como primera etapa de un proyecto de adaptacion de GPT-2 al frances, con una segunda etapa documentada en el repositorio `inspectorsolaris/gpt2_french_pre_trained` (checkpoint Reddit). El modelo resuelve la tarea de completado de texto causal en frances, pero su relevancia actual es fundamentalmente historica y de estudio: es un artefacto de 2021 con documentacion incompleta y rendimiento inferior al GPT-2 original en la evaluacion retrospectiva publicada.

Tecnicamente es un transformer decoder-only con la configuracion estandar de GPT-2 small: 12 capas, 12 cabezas de atencion, ventana de contexto de 1.024 tokens y vocabulario token-a-ID estandar de GPT-2. El autor indica que los pesos muestreados difieren del checkpoint publico de OpenAI, pero no documenta la revision de partida exacta, la version del dataset de subtitulos, el preprocesado, los splits ni la receta completa de entrenamiento.

La ficha resulta relevante ahora como caso de estudio de reproducibilidad y evaluacion honesta: el propio autor publica una comparacion en FLORES-200 donde este checkpoint queda por detras de GPT-2 stock (2,562 frente a 2,123 bits por byte), y advierte de que no existe evaluacion de seguridad ni validacion en produccion. No es un modelo recomendable para despliegues reales, sino para investigacion historica y experimentos exploratorios de completado en frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 small), 12 capas, 12 cabezas de atencion |
| Parametros totales | 137.022.720 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser GPT-2 small es compatible con cuantizacion de 8 y 4 bits en herramientas estandar (no documentado por el autor) |
| Idiomas soportados | frances (fr) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 1,5 GB; tambien disponible en formato PyTorch) |
| Modelo base | microsoft/DialoGPT-small (finetune) |
| Tokenizer | vocabulario GPT-2 estandar (token-to-ID), fast tokenizer |
| Fecha de creacion | 2 de marzo de 2022 (primera subida de pesos: 22 de mayo de 2021) |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 small: un transformer decoder-only con atencion causal multi-cabeza, 12 capas, 12 cabezas, dimension de embedding de 768 y ventana de contexto de 1.024 tokens. El tokenizer es el vocabulario estandar de GPT-2 (token-to-ID), cargado como fast tokenizer. El punto de partida declarado en los argumentos de entrenamiento archivados es `microsoft/DialoGPT-small`, usado como modelo, configuracion y tokenizer fuente.

El entrenamiento consistio en un finetune sobre un corpus de subtitulos en frances, pero la documentacion publica no especifica el numero de tokens, la composicion del dataset, los splits ni la receta completa (learning rate, batch size, epocas). Tampoco se documenta si hubo RLHF, DPO u otra fase de alineamiento; por el contexto temporal (2021) y el tamano, es improbable. El historial de commits es confuso: la primera subida de pesos data del 22 de mayo de 2021, un commit posterior de ese mismo dia contiene un checkpoint distinto y el commit etiquetado como la ejecucion de subtitulos restauro el primer archivo de pesos (verificado por SHA-256). No hay innovaciones tecnicas destacables: no usa decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto causal en frances: completado de frases y continuaciones breves.
- Completado de prompts cortos: el ejemplo de la model card produce continuaciones de pocas palabras ("Ce matin, je suis allé à la gare pour" → "l' éternité.").
- Generacion con decodificacion greedy y por muestreo (temperatura 0,8 y top-p 0,92 en las pruebas del autor).
- Manejo de entradas de hasta 1.023 tokens para generar un token adicional (comprobado por el autor).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, vision ni audio.
- Capacidad multilingue limitada al frances; el vocabulario subyacente es el de GPT-2 (mayoritariamente ingles), lo que penaliza la tokenizacion del frances.
- No hay evaluacion de seguridad ni de sesgos publicada.

## Casos de uso

- Estudio historico de adaptaciones de GPT-2 a lenguas distintas del ingles: sirve para analizar como se comportaba el finetune de un modelo pequeno sobre un corpus de subtitulos en 2021 y comparar con el checkpoint Reddit del mismo proyecto.
- Experimentos academicos de completado de texto en frances con modelos pequenos: util como linea base de 137M parametros en trabajos que comparen tecnicas de adaptacion linguistica.
- Reproduccion de evaluaciones de bits por byte en FLORES-200: el autor publica el procedimiento (256 frases, semilla `2021`, primeros dos tokens como prompt) y permite replicar la metrica de 2,562 bpB.
- Pruebas de tokenizacion del frances con vocabulario GPT-2: permite medir como afecta un vocabulario anglocentrico al rendimiento en esta lengua.
- Docencia sobre limitaciones de modelos de lenguaje: el checkpoint ilustra de forma tangible el problema de modelos que sobreajustan a un dominio estrecho (subtitulos) y generan salidas cortas y repetitivas.
- Generacion de continuaciones creativas muy breves en entornos de prototipado sin requisitos de calidad: con 137M parametros corre en CPU y permite iterar rapidamente en demos.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes ni pipelines automatizados, dado que no soporta tool calling y su calidad esta por debajo de GPT-2 stock.

## Benchmarks y rendimiento

| Checkpoint | FLORES-200 frances, bits por byte (menor es mejor) |
|---|---:|
| OpenAI GPT-2 | 2,123 |
| **Subtitles checkpoint (este modelo)** | **2,562** |
| Reddit checkpoint (`gpt2_french_pre_trained`) | 1,387 |

El autor documenta ademas una perplexity archivada de 3,4037 obtenida sobre un split y procedimiento no documentados. En la prueba local en CPU con el checkpoint fijado se obtuvo 2,562138 bits por byte sobre el devtest de FLORES-200 en frances, con 256 frases muestreadas con semilla `2021`, los dos primeros tokens como prompt y 38.874 bytes UTF-8 de texto de continuacion puntuados.

Prueba de generacion separada: 12 prompts en frances por modo de decodificacion, limite de 32 tokens, temperatura 0,8 y top-p 0,92.

| Decodificacion | Tokens nuevos (mediana) | Ejecuciones que alcanzaron el limite antes de EOS | Ejecuciones con trigrama de palabra repetido |
|---|---:|---:|---:|
| Greedy | 5,5 | 0/12 | 0/12 |
| Muestreo | 4,5 | 0/12 | 0/12 |

El checkpoint queda por detras del GPT-2 original en FLORES-200 frances (2,562 frente a 2,123 bpB), lo que el propio autor reconoce como un resultado de underperformance en ese split.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 550 MB para los pesos (137M parametros × 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16: aproximadamente 275 MB para los pesos.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4090, GTX 1650, e incluso en CPU.
- GPU recomendadas para mayor throughput: A100, H100 o RTX 4090, aunque el modelo esta muy sobredimensionado para esta escala; una GPU consumer es suficiente.
- Opciones de despliegue: `transformers` (documentado por el autor con revision fijada y `trust_remote_code=False`), llama.cpp, Ollama y TGI (el repo incluye la etiqueta `text-generation-inference`). vLLM es compatible por ser GPT-2, aunque no esta documentado por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo reporta pruebas en CPU local en macOS sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FLORES-200 fr (bpB) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| **gpt2_french (este)** | 137M | 1.024 | 2,562 | no disponible | Hugging Face |
| OpenAI GPT-2 | 124M | 1.024 | 2,123 | MIT (segun OpenAI) | Hugging Face |
| microsoft/DialoGPT-small | 117M | 1.024 | no disponible | MIT | Hugging Face |
| gpt2_french_pre_trained (Reddit) | ~137M | 1.024 | 1,387 | no disponible | Hugging Face |

El checkpoint Reddit del mismo autor supera claramente a este en FLORES-200 frances (1,387 frente a 2,562 bpB) y tambien a GPT-2 stock, por lo que dentro del propio proyecto es la opcion preferible para completado en frances. GPT-2 stock, pese a no estar afinado en frances, obtiene mejor bpB que este checkpoint de subtitulos.

## Limitaciones y advertencias

- Rendimiento inferior a GPT-2 stock en FLORES-200 frances (2,562 frente a 2,123 bpB): el finetune sobre subtitulos no mejora la modelizacion del frances en ese split.
- Salidas cortas y potencialmente repetitivas: la mediana de tokens generados es de 4,5 a 5,5, y el autor advierte de que las salidas pueden ser inexactas o inapropiadas.
- Riesgo alto de alucinacion: es un modelo de 137M parametros sin alineamiento ni evaluacion de fidelidad.
- Documentacion incompleta: no se especifican dataset, preprocesado, splits ni receta de entrenamiento; la perplexity archivada de 3,4037 procede de un split no documentado.
- Historial de commits confuso: hubo subidas y restauraciones de pesos distintos, por lo que es imprescindible fijar la revision (`9156a9e0c68a58c54159946d50d9370de11ebcc5` en el ejemplo del autor) para reproducibilidad.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sin evaluacion de seguridad ni validacion en produccion; el autor lo declara explicitamente.
- Vocabulario GPT-2 anglocentrico: tokeniza el frances de forma ineficiente y limita la calidad frente a modelos con vocabulario adaptado.
- Capacidad multilingue practicamente nula fuera del frances.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Uso previsto declarado por el autor: estudio historico y completado exploratorio de texto en frances, no produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inspectorsolaris/gpt2_french
- Checkpoint Reddit del mismo proyecto: https://huggingface.co/inspectorsolaris/gpt2_french_pre_trained
- Modelo base: https://huggingface.co/microsoft/DialoGPT-small
- Configuracion: https://huggingface.co/inspectorsolaris/gpt2_french/blob/main/config.json
- Historial de commits: https://huggingface.co/inspectorsolaris/gpt2_french/commits/main
- Resultados de evaluacion archivados: https://huggingface.co/inspectorsolaris/gpt2_french/blob/main/eval_results.txt
- Argumentos de entrenamiento archivados: https://huggingface.co/inspectorsolaris/gpt2_french/blob/c45583a06dc4816c377f5836498e652e5ddf09e0/training_args.bin
- GPT-2 de OpenAI (referencia): https://huggingface.co/openai-community/gpt2/tree/607a30d783dfa663caf39e06633721c8d4cfcd7e
- Dataset FLORES-200 (devtest frances): https://huggingface.co/datasets/DGME/FLORES-200/blob/8a8758a392e429432f6e95fcac1445550a4d3ccd/devtest/fra_Latn.devtest
