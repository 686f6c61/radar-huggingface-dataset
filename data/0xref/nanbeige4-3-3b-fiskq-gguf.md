# 0xref/Nanbeige4.3-3B-FiskQ-GGUF

## Resumen

Nanbeige4.3-3B-FiskQ-GGUF es un conjunto de cuantizaciones GGUF del modelo Nanbeige4.3-3B, un transformer recursivo de 22 capas con dos bucles (`num_loops=2`) desarrollado por Nanbeige. La publicacion corre a cargo del usuario 0xref y se distribuye bajo licencia Apache 2.0, con pesos en formato GGUF listos para usarse en llama.cpp sin necesidad de forks personalizados.

El aporte principal de esta ficha no es el modelo base, sino el metodo de cuantizacion FiskQ, que produce cuantizaciones de menor tamano con menor divergencia KL que las versiones oficiales QAD + Online RL-QAT del mismo modelo. Por ejemplo, FiskQ Q4_K_XL ocupa 2,75 GB con una KL media de 5 dominios de 0,0513, frente a los 2,79 GB y 0,1152 de la Q4_K_M oficial, lo que supone una reduccion del 55,4 % en divergencia. Ademas, incluye un nivel NVFP4 nativo para GPU Blackwell (RTX 50) con 2,85 GB y una KL de 0,0440.

Con 4.169.800.704 parametros en los metadatos del Hub, el modelo esta pensado para ejecutarse en GPU de consumo de 4 GB de VRAM o en CPU, con soporte de contexto largo (la configuracion de ejemplo usa 32768 tokens) y capacidad conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recursivo (looped transformer), 22 capas x 2 bucles (`num_loops=2`) |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens en la configuracion de ejemplo de llama-server; no se especifica el maximo oficial |
| Tipos de cuantizacion | NVFP4, Q4_K_XL, IQ4_XS, IQ3_S, IQ3_XXS (tambien se mencionan K-quants puros e IQ compactos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer recursivo o "looped": 22 capas que se ejecutan dos veces (`num_loops=2`), lo que permite reutilizar los mismos pesos en dos pasadas y aumentar la profundidad efectiva sin incrementar el numero de parametros. Esta variante requiere una version reciente de llama.cpp con soporte para el tipo de modelo `nanbeige`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card de esta ficha solo documenta el proceso de cuantizacion: FiskQ, un metodo desarrollado por el autor (codigo en GitHub) que genera GGUF 100 % compatibles con llama.cpp estandar, inspirado en el trabajo de ISTA-DASLab. La evaluacion se realizo contra la referencia BF16 sin cuantizar sobre cinco splits ciegos de 166.144 tokens con vocabulario completo, midiendo divergencia KL en FineWeb, WT2 OOD, Code+Math, LongCtx 4K y Chat.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo y matematicas, segun los dominios evaluados en el benchmark (Code+Math KL).
- Manejo de contexto largo: la configuracion de ejemplo usa 32768 tokens y se evalua el dominio LongCtx 4K.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de plantilla Jinja en llama-server (`--jinja`), lo que habilita el formato de chat del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con 2,75 GB (Q4_K_XL) cabe en cualquier GPU de 4 GB o mas y en CPU, permitiendo desplegar un chatbot privado sin conexion a servicios externos.
- Inferencia en portatiles y equipos con Metal (Mac): la cuantizacion Q4_K_XL esta marcada como compatible con Metal, adecuada para desarrollo local en Apple Silicon.
- Despliegue en GPU Blackwell (RTX 50) con tensor cores FP4: la variante NVFP4 (2,85 GB) aprovecha el hardware nativo de FP4 y ofrece la mejor calidad del conjunto (KL 0,0440).
- Procesamiento de documentos largos: con 32768 tokens de contexto en llama-server, el modelo puede resumir o responder preguntas sobre documentos extensos en una sola pasada.
- Entornos con memoria muy limitada (edge): las variantes IQ3_S (2,20 GB) e IQ3_XXS (1,95 GB) permiten ejecutar el modelo en 3-4 GB de VRAM con calidad degradada controlada.
- Evaluacion y experimentacion con cuantizacion: los datos de KL por dominio y el codigo FiskQ abierto permiten reproducir y comparar el impacto de cada nivel de cuantizacion en tareas concretas (codigo, chat, contexto largo).
- Generacion de codigo asistida en local: el dominio Code+Math evaluado (KL 0,0511 en NVFP4) sugiere un comportamiento razonable en tareas de programacion, aunque no hay benchmarks estandar publicados para confirmarlo.

## Benchmarks y rendimiento

La model card proporciona una evaluacion de divergencia KL frente a la referencia BF16 en cinco dominios ciegos (166.144 tokens, vocabulario completo). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Modelo / Nivel | Tamano | FineWeb KL | WT2 OOD KL | Code+Math KL | LongCtx 4K KL | Chat KL | Media 5 dominios KL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Oficial Q6_K (QAD + RL-QAT) | 3,72 GB | 0,01613 | 0,01795 | 0,02313 | 0,05320 | 0,00440 | 0,02296 |
| FiskQ NVFP4 | 2,85 GB | 0,03484 | 0,02956 | 0,05109 | 0,08681 | 0,01757 | 0,04397 |
| FiskQ Q4_K_XL | 2,75 GB | 0,04376 | 0,04113 | 0,05252 | 0,10682 | 0,01248 | 0,05134 |
| FiskQ IQ4_XS | 2,45 GB | 0,06687 | 0,07470 | 0,08975 | 0,14346 | 0,03427 | 0,08181 |
| Oficial Q4_K_M (QAD + RL-QAT) | 2,79 GB | 0,23268 | 0,06727 | 0,08749 | 0,15663 | 0,03175 | 0,11517 |
| FiskQ IQ3_S | 2,20 GB | 0,11129 | 0,22129 | 0,14976 | 0,19600 | 0,05064 | 0,14580 |
| FiskQ IQ3_XXS | 1,95 GB | 0,16632 | 0,17512 | 0,22982 | 0,28408 | 0,09226 | 0,18952 |

Datos brutos disponibles en `kl_summary.json` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2 y 3 GB para los pesos en las cuantizaciones Q4/IQ4 (2,45-2,85 GB) y 1,95-2,20 GB para las IQ3; hay que sumar el espacio de la cache KV para el contexto deseado.
- GPU recomendadas: RTX 50-Series (Blackwell) para la variante NVFP4 nativa; cualquier GPU con 4 GB o mas para Q4_K_XL e IQ4_XS; GPU de 3-4 GB o edge para IQ3_S e IQ3_XXS.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o mas; la configuracion de ejemplo usa `-ngl 99` (todas las capas en GPU) con `-fa on` (flash attention) y `-c 32768`.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli), con soporte de Metal en Apple; el tag `endpoints_compatible` indica compatibilidad con endpoints. Otras herramientas (vLLM, TGI, Ollama) no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL media 5 dominios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B FiskQ Q4_K_XL (esta ficha) | 4,17 B | 32768 en ejemplo | 0,05134 (2,75 GB) | Apache 2.0 | GGUF en HF |
| Nanbeige4.3-3B oficial Q4_K_M (QAD+RL-QAT) | 4,17 B | no disponible | 0,11517 (2,79 GB) | Apache 2.0 | GGUF en HF |
| Nanbeige4.3-3B oficial Q6_K (QAD+RL-QAT) | 4,17 B | no disponible | 0,02296 (3,72 GB) | Apache 2.0 | GGUF en HF |
| Nanbeige4.3-3B FiskQ NVFP4 | 4,17 B | 32768 en ejemplo | 0,04397 (2,85 GB) | Apache 2.0 | GGUF en HF (Blackwell) |
| Otros modelos de 3B de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es interna al propio modelo base: FiskQ Q4_K_XL mejora un 55,4 % la KL de la Q4_K_M oficial con un tamano ligeramente menor, y FiskQ NVFP4 la mejora un 61,8 %. Frente a la Q6_K oficial (0,02296), las variantes FiskQ de 2,75-2,85 GB quedan por encima en KL, a cambio de un ahorro de casi 1 GB. No se dispone de datos para comparar con modelos de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos del modelo base ni de las cuantizaciones.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; como modelo de 4B, cabe esperar una tasa superior a modelos mayores, pero no hay datos.
- Limitaciones de contexto o idioma: los idiomas soportados no estan especificados; el contexto maximo oficial no se documenta (el ejemplo usa 32768 tokens).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que la licencia del modelo base Nanbeige/Nanbeige4.3-3B sea compatible, ya que esta ficha solo indica la licencia de la cuantizacion.
- Requiere una build reciente de llama.cpp con soporte para el tipo de modelo `nanbeige` (looped transformer); versiones antiguas no cargaran el archivo.
- La variante NVFP4 solo aprovecha tensor cores FP4 en GPU Blackwell (RTX 50); en otro hardware se degrada o no es la opcion recomendada.
- Las cuantizaciones IQ3_S e IQ3_XXS muestran un aumento notable de KL (0,146 y 0,190), especialmente en WT2 OOD y LongCtx, por lo que su uso en produccion deberia validarse por dominio.
- El repositorio tiene 12,2 GB porque incluye todos los niveles de cuantizacion; descargar solo el archivo necesario.
- El modelo base es un transformer recursivo con `num_loops=2`; el comportamiento de la cuantizacion puede diferir del de transformers convencionales en tareas de razonamiento profundo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xref/Nanbeige4.3-3B-FiskQ-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Codigo de FiskQ: https://github.com/daboisadasd/fiskq
- ISTA-DASLab (inspiracion): https://huggingface.co/ISTA-DASLab
- Datos brutos de KL: `kl_summary.json` en el repositorio
- Curva Pareto tamano-calidad: `./assets/pareto_curve.png` en el repositorio
