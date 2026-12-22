# kingjones777/XLL-Acts-Qwen3.5-9B-SuperRoc-GGUF

## Resumen

XLL-Acts-Qwen3.5-9B-SuperRoc-GGUF es una cuantizacion en formato GGUF con pesos ROCm-FP4 del modelo thurstonpowers/xll-acts-qwen3.5-9b, publicada por el usuario kingjones777. Se distribuye en dos ficheros: un peso principal de 5,39 GB en cuantizacion Q4_0-ROCmFP4 con calibracion imatrix y un proyector multimodal mmproj en BF16 de 921 MB, lo que confirma que el modelo base es multimodal de tipo image-text-to-text.

La ficha tecnica de este repositorio no es el modelo original, sino una build optimizada para Super Roc, un motor de inferencia local orientado a chips AMD Strix Halo (gfx1151, Ryzen AI Max+ 395). El autor reporta velocidades medidas de 1899,8 tok/s en procesamiento de prompt y 46,92 tok/s en generacion sobre esa plataforma, con una perplejidad de 9,68 frente a 9,49 del Q4_K_M estandar del mismo modelo base.

Su relevancia es practica: permite ejecutar un modelo de 9B multimodal con contexto de 131072 tokens en hardware AMD de consumo de gama alta (memoria unificada de 128 GB), con soporte de tool calling, vision y modo de razonamiento con etiquetas think activables por peticion. El repo acumula 775 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; arquitectura interna no documentada en la informacion proporcionada) |
| Parametros totales | 9B segun el nombre del modelo; recuento sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | 131072 tokens (cargados en la medicion reportada) |
| Tipos de cuantizacion | Q4_0-ROCmFP4 (imatrix) para pesos; BF16 para el proyector mmproj |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (2 ficheros: pesos + mmproj) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base thurstonpowers/xll-acts-qwen3.5-9b en la informacion proporcionada: no se documentan tipo de transformer, atencion, numero de capas, dimension de embeddings ni composicion del dataset de entrenamiento. El pipeline declarado es image-text-to-text, lo que implica un codificador visual acoplado a un modelo de lenguaje, pero no se detallan los componentes ni el proceso de entrenamiento (preentrenamiento, SFT, RLHF o DPO).

Lo que si documenta esta ficha es el proceso de cuantizacion: una build Q4_0 con los formatos ROCm-FP4 desarrollados por el equipo ROCmFPX, calibrada con imatrix y empaquetada junto a un proyector multimodal en BF16. El autor reporta una perplejidad de 9,68 sobre un documento tecnico en ingles de 11K tokens con contexto de 4096, frente a 9,49 del Q4_K_M estandar del mismo modelo base, es decir, una degradacion de calidad pequena pero medible. La build esta afinada para el motor Super Roc sobre gfx1151 y existe una previsualizacion para RDNA 3, RDNA 3.5 y RDNA 4.

## Capacidades

- Generacion de texto y conversacion multimodal (image-text-to-text) con entrada de imagenes.
- Modo de razonamiento con etiquetas think, activable por peticion mediante chat_template_kwargs.enable_thinking; en el comando de ejemplo se ejecuta desactivado.
- Tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en automaticas.
- Soporte de agentes y razonamiento multi-paso, inferido del soporte de tool calling y del modo think.
- Contexto largo de hasta 131072 tokens, con cache de prompt (turno 2: 6961 de 6985 tokens en cache).
- Capacidad de vision verificada (resultado "pass" en la medicion reportada).
- Capacidades multilingues: no disponible.
- Generacion de codigo: medida a 41,6 tok/s de media en dos prompts de codigo.

## Casos de uso

- Asistente local con vision sobre hardware AMD Strix Halo: el modelo procesa imagenes y texto en una unica maquina con 128 GB de memoria unificada, con 131072 tokens de contexto, lo que permite adjuntar capturas, diagramas o documentos escaneados y mantener conversaciones largas sin truncar.
- Atencion al cliente automatizada con contexto largo: la ventana de 131072 tokens y la cache de prompt (6961/6985 tokens reutilizados en el segundo turno) permiten mantener historiales extensos y documentacion de producto en contexto con baja latencia de reanudacion.
- Generacion de codigo asistida en local: el modelo produce codigo a 41,6 tok/s en la plataforma medida y soporta tool calling, por lo que puede integrarse en editores o pipelines de CI/CD para tareas de autocompletado, revision o generacion de tests sin salida a la nube.
- Agentes automatizados con llamadas a herramientas: el 7/8 en tool calls requeridas y automaticas lo hace apto para flujos de agente que consultan APIs, ejecutan comandos o encadenan pasos, siempre con validacion humana en produccion.
- Analisis de documentos tecnicos con imagenes: la combinacion de contexto de 131072 tokens, vision y perplejidad de 9,68 sobre documentacion tecnica en ingles permite resumir manuales, extraer tablas de capturas o responder preguntas sobre planos y diagramas.
- Despliegue en entornos sin GPU NVIDIA: es una de las pocas builds GGUF optimizadas para ROCm en RDNA 3/3.5/4, util para equipos con GPUs AMD o APUs Strix Halo que no pueden usar CUDA.
- Prototipado de modo razonamiento: el interruptor enable_thinking por peticion permite alternar entre respuestas rapidas y razonamiento extendido segun la tarea, util para evaluar coste-calidad en un mismo despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente metricas de inferencia y perplejidad:

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad (documento tecnico 11K tokens, contexto 4096) | 9,68 | Q4_K_M estandar del mismo modelo: 9,49 |
| Prompt tok/s (p1k) | 1899,8 | Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.3 |
| Prompt tok/s (p8k) | 1982,7 | misma plataforma |
| Generacion tok/s (p1k) | 46,92 | misma plataforma |
| Generacion tok/s (p8k) | 129,9 | misma plataforma |
| Generacion de codigo tok/s | 41,6 | media de 2 prompts |
| Tiempo de carga | 2 s | misma plataforma |
| Tool calls (requeridas / automaticas) | 7/8 / 7/8 | misma plataforma |
| Cache de prompt turno 2 | 6961 / 6985 tokens | misma plataforma |
| Vision | pass | misma plataforma |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el fichero de pesos ocupa 5,39 GB y el proyector mmproj 921 MB, aproximadamente 6,3 GB en disco; en ejecucion hay que sumar la cache KV para 131072 tokens, cuyo tamano no se detalla en la informacion proporcionada.
- GPU recomendadas: Ryzen AI Max+ 395 (Strix Halo, gfx1151) es la plataforma de referencia con velocidades medidas. Existe previsualizacion para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Cabe en GPU de consumo: si, en APUs Strix Halo con 128 GB de memoria unificada; en GPUs con menos memoria que el modelo, el motor puede mantener algunas capas en memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc (motor propio para Strix Halo), integracion con Lemonade mediante lemonade pull y lemonade chat, y compilaciones ROCmFPX de llama.cpp en los toolboxes de Strix Halo. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: 1899,8 tok/s de prompt a p1k y 1982,7 tok/s a p8k; 46,92 tok/s de generacion a p1k y 129,9 tok/s a p8k; 41,6 tok/s en codigo; carga en 2 s. Medido con una peticion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLL-Acts-Qwen3.5-9B-SuperRoc-GGUF (este) | 9B (sin verificar) | 131072 tokens | Q4_0-ROCmFP4 + mmproj BF16, GGUF | apache-2.0 | Hugging Face, 775 descargas |
| thurstonpowers/xll-acts-qwen3.5-9b (base) | 9B (sin verificar) | no disponible | pesos originales | no disponible | Hugging Face |
| Q4_K_M estandar del mismo modelo | 9B (sin verificar) | no disponible | Q4_K_M, GGUF | apache-2.0 (segun este repo) | mencionado en la model card, sin URL |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La build esta afinada para Super Roc sobre gfx1151; en otras GPUs AMD (RDNA 3, 3.5 y 4) es una previsualizacion sin velocidades publicadas y con fallos potenciales no documentados.
- El recuento de parametros de 9B procede del nombre del modelo y esta sin verificar; no debe usarse para inferir tamano de pesos ni VRAM.
- La perplejidad empeora ligeramente respecto al Q4_K_M estandar (9,68 frente a 9,49), por lo que hay una perdida de calidad medible en la cuantizacion ROCm-FP4.
- No hay datos de sesgos, idiomas soportados ni evaluaciones de seguridad; el riesgo de alucinacion es el habitual en modelos de este tamano y debe mitigarse con validacion en produccion.
- El tool calling reportado es 7/8 en ambos modos, no perfecto: los flujos de agente necesitan manejo de errores y reintentos.
- La licencia apache-2.0 se declara en este repositorio, pero la licencia del modelo base y del proyector no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- El soporte de despliegue se limita a Super Roc y Lemonade; no hay integracion documentada con vLLM, TGI u Ollama.
- Las mediciones se hicieron con una sola peticion simultanea; el rendimiento bajo carga concurrente no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/XLL-Acts-Qwen3.5-9B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b
- Motor Super Roc: https://github.com/kingjones30/superroc
- Previsualizacion AMD (RDNA 3/3.5/4): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
