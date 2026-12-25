# hermitdave/Muse-Glimmer-1.5-30B-MLX-MACaQ-4.25bpw

## Resumen

Muse-Glimmer-1.5-30B-MLX-MACaQ-4.25bpw es una cuantizacion MXFP4 de 4 bits del modelo denso Muse-Glimmer-1.5-30B, publicada por el usuario hermitdave en formato MLX para ejecucion sobre Apple Silicon. Se parte de un checkpoint MXFP4 al que se aplica una pasada local de refinamiento por error cuadratico medio (MSE) con el objetivo de reducir el error de cuantizacion. El resultado se empaqueta en safetensors con un presupuesto nominal de 4,25 bits por peso y un total de 14,80 GB (13,80 GiB) en 1.045 tensores.

La particularidad principal es que el repositorio contiene unicamente la torre de texto: se han eliminado la torre de vision, el adaptador y la proyeccion del modelo base, de modo que no es un VLM completo y debe cargarse con un runtime exclusivamente de texto. El modelo base emplea la arquitectura `muse_glimmer` (`MuseGlimmerForConditionalGeneration`), con 52 capas, dimension oculta de 6656 y un vocabulario de 202.048 tokens, y declara un contexto publicitado de 1M+ tokens.

Su relevancia practica radica en la eficiencia: en una prueba medida sobre un Apple M3 Max con 64 GB de memoria unificada, esta variante alcanza 17,24 tok/s de decodificacion con 14,80 GB de memoria activa, frente a 8,13 tok/s y 19,55 GB de una copia RCO 4.51 solo texto. La licencia es Apache 2.0 y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (`muse_glimmer` / `MuseGlimmerForConditionalGeneration`), torre de texto unicamente |
| Parametros totales | ~29,6B en el modelo base VLM (incluye ~1,8B del codificador de percepcion); tamano exacto de esta build de solo texto no disponible |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 1M+ anunciada para el modelo base |
| Tipos de cuantizacion | MXFP4 4 bits, tamano de grupo 32, refinamiento MSE; 4,25 bpw nominales |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados (14,80 GB / 13,80 GiB), libreria MLX |

Datos adicionales de configuracion: 52 capas, dimension oculta 6656, vocabulario de 202.048 tokens, 1.045 tensores.

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de la clase 30B con un codificador de percepcion separado de aproximadamente 1,8B de parametros. Esta build conserva solo la torre de texto (52 capas, hidden size 6656, vocabulario de 202.048 tokens) y elimina los tensores `vision_tower`, `vision_adapter` y `vision_projection`, por lo que un cargador que espere un VLM completo fallara por claves ausentes. El contexto de 1M+ tokens corresponde al modelo base anunciado, no a una medicion verificada en esta build.

No se trata de un fine-tune sino de compresion con perdida: se parte de un checkpoint MXFP4 de Muse Glimmer y se aplica una pasada local de refinamiento MSE para reducir el error de cuantizacion, manteniendo MXFP4 con grupo de 32 y una asignacion nominal de 4,25 bits por peso. El flujo de cuantizacion y refinamiento se preparo con "Hermes Agent". No se dispone de informacion sobre el corpus de entrenamiento del modelo base, el numero de tokens vistos ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a preguntas de conocimiento general, evaluado en ARC-Challenge, ARC-Easy, HellaSwag, WinoGrande y MMLU.
- Ejecucion local en Apple Silicon mediante MLX (`mlx_lm.load` / `mlx_lm.generate`).
- Carga en memoria en formato empaquetado, sin desempaquetado a precision completa.
- Capacidades de vision: ausentes por construccion (sin torre de vision ni procesador de imagen/video).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible (el campo de idiomas no esta informado).
- Modo de razonamiento explicito (etiquetas think), audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local en portatiles y equipos Apple Silicon: el checkpoint ocupa 14,80 GB en disco y en memoria activa, lo que permite ejecutar un modelo de clase 30B en un Mac con 64 GB de memoria unificada a 17,24 tok/s, sin GPU dedicada.
- Prototipado de asistentes conversacionales en estaciones de trabajo: el pipeline es `text-generation` con tag `conversational` y se carga con dos lineas de `mlx_lm`, lo que reduce el coste de montar un entorno de pruebas respecto a un despliegue en servidor.
- Evaluacion comparativa de esquemas de cuantizacion: al publicarse junto a metricas de PPL y zero-shot frente a una copia RCO 4.51, sirve como referencia reproducible para medir el impacto de distintas estrategias de compresion sobre el mismo modelo base.
- Procesamiento de documentos largos en local: el modelo base declara 1M+ tokens de contexto, adecuado para resumen y consulta sobre textos extensos siempre que la memoria disponible lo permita.
- Generacion de texto por lotes en entornos sin conectividad: al ser un artefacto autocontenido en safetensors y con licencia Apache 2.0, puede desplegarse en equipos aislados para tareas de redaccion o clasificacion.
- Bancontos de pruebas de calidad de cuantizacion en CI: las metricas publicadas (PPL 6,8433 en WikiText-2 con 2048 tokens de contexto y 199.902 tokens puntuados) permiten fijar umbrales de regresion al regenerar checkpoints.

## Benchmarks y rendimiento

Evaluacion de fidelidad publicada por el autor. Protocolo: WikiText-2 test con contexto de 2048 tokens, 199.902 tokens puntuados en 98 bloques; zero-shot en cinco tareas con 400 ejemplos por tarea, prompts identicos, temperatura 0 y resultados emparejados por item. No se ejecuto linea base BF16 (el profesor BF16 no cabia en el host de 64 GB), por lo que no son cifras de recuperacion relativa a BF16.

| Metrica | MACaQ refinado | RCO 4.51 solo texto | Diferencia (RCO - MACaQ) |
|---|---:|---:|---:|
| PPL (WikiText-2, 2048 ctx, 199.902 tokens) | 6,8433 | 6,7781 | -0,0652 (-0,95%) |
| ARC-Challenge (400) | 0,5200 | 0,5525 | +3,25 pp |
| ARC-Easy (400) | 0,8250 | 0,8350 | +1,00 pp |
| HellaSwag (400) | 0,4900 | 0,4825 | -0,75 pp |
| WinoGrande (400) | 0,5525 | 0,5400 | -1,25 pp |
| MMLU (400) | 0,5125 | 0,5175 | +0,50 pp |
| Media de las cinco tareas | 0,5800 | 0,5855 | +0,55 pp |

Prueba de McNemar emparejada sobre items discordantes (n=400 por tarea):

| Tarea | MACaQ | RCO | Delta | Solo MACaQ | Solo RCO | p nominal |
|---|---:|---:|---:|---:|---:|---:|
| ARC-Challenge | 0,5200 | 0,5525 | +3,25 pp | 7 | 20 | 0,0192 |
| ARC-Easy | 0,8250 | 0,8350 | +1,00 pp | 7 | 11 | 0,4807 |
| HellaSwag | 0,4900 | 0,4825 | -0,75 pp | 8 | 5 | 0,5811 |
| WinoGrande | 0,5525 | 0,5400 | -1,25 pp | 43 | 38 | 0,6570 |
| MMLU | 0,5125 | 0,5175 | +0,50 pp | 12 | 14 | 0,8450 |
| Conjunto | - | - | - | 77 | 88 | 0,4364 |

Solo ARC-Challenge resulta nominalmente significativa (p=0,0192); con correccion de Bonferroni sobre cinco tareas el valor sube a p=0,096 y no sobrevive. La prueba conjunta da p=0,4364, por lo que no hay diferencia de precision estadisticamente establecida entre MACaQ y RCO con este tamano de muestra.

Rendimiento medido con `mlx_lm.generate`, 128 tokens nuevos, segunda de dos ejecuciones, temperatura 0, en Apple M3 Max con 64 GB de memoria unificada (decodificacion en regimen estable, no latencia al primer token):

| Modelo | Decodificacion | Memoria activa al cargar | Pico de memoria |
|---|---:|---:|---:|
| MACaQ refinado | 17,24 tok/s | 14,80 GB | 14,80 GB |
| RCO 4.51 solo texto | 8,13 tok/s | 19,55 GB | 34,35 GB |

MACaQ es aproximadamente 2,12 veces mas rapido en decodificacion y usa unos 4,75 GB menos de memoria activa que la copia RCO solo texto.

## Requisitos de hardware

- Memoria necesaria para inferencia: 14,80 GB activos al cargar, segun la medicion del autor con `mlx_lm`; el peso empaquetado en disco es de 14,80 GB (13,80 GiB).
- Hardware empleado en la medicion: Apple M3 Max con 64 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el artefacto es MLX y la informacion no reporta ejecucion en CUDA.
- Encaje en GPU de consumo: no confirmado en la informacion disponible; no se han publicado pruebas en GPUs NVIDIA o AMD.
- Opciones de despliegue: MLX (`mlx_lm.load` y `mlx_lm.generate`) con un cargador exclusivamente de texto; vLLM, llama.cpp, Ollama o TGI no estan documentados para este repositorio.
- Latencia y throughput: 17,24 tok/s de decodificacion en regimen estable para 128 tokens nuevos en M3 Max 64 GB; latencia al primer token no disponible.
- Advertencia de carga: un cargador que asuma un VLM completo fallara por claves de vision ausentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-MACaQ-4.25bpw | Torre de texto de un base de ~29,6B | 1M+ anunciada (base) | MXFP4 4 bits, grupo 32, 4,25 bpw; safetensors MLX | PPL 6,8433 en WikiText-2; media zero-shot 0,5800; 17,24 tok/s | Apache 2.0 |
| Copia RCO 4.51 solo texto (mismo base) | Torre de texto de un base de ~29,6B | 1M+ anunciada (base) | 4,51 bits por peso | PPL 6,7781; media zero-shot 0,5855; 8,13 tok/s | Apache 2.0 (derivada del base) |
| Muse-Glimmer-1.5-30B (base VLM, BF16) | ~29,6B (incluye codificador de percepcion de ~1,8B) | 1M+ anunciada | BF16 | No disponible | Apache 2.0 |

No se dispone de datos de terceros con los que comparar en la informacion proporcionada; la unica comparacion con mediciones es la realizada por el autor frente a la copia RCO 4.51.

## Limitaciones y advertencias

- Compresion con perdida, no un fine-tune: el refinamiento MSE sobre un checkpoint MXFP4 introduce error de cuantizacion que no se ha recuperado.
- Solo texto: no acepta imagenes ni video; faltan `vision_tower`, `vision_adapter` y `vision_projection` respecto al modelo base.
- Sin linea base BF16: el profesor BF16 no cabia en el host de 64 GB, de modo que la PPL y las precisiones zero-shot publicadas no son relativas a BF16.
- Contaminacion probable de WikiText-2 en el preentrenamiento: la PPL de 6,8433 debe usarse como comparacion dentro de la familia, no como afirmacion absoluta de calidad.
- Diferencias zero-shot frente a RCO no establecidas estadisticamente tras correccion; la ventaja de RCO en ARC-Challenge es una senal nominal.
- Rendimiento y memoria medidos solo en Apple M3 Max con MLX; no hay mediciones en CUDA ni en otros backends.
- Contexto efectivo de 1M+ no verificado en esta build: el dato procede del modelo base, y la evaluacion publicada se limito a 2048 tokens.
- Idiomas soportados no informados: no se puede asumir cobertura multilingue ni calidad fuera del ingles.
- Repositorio sin descargas ni likes registrados en el momento de la consulta, lo que implica ausencia de validacion externa.
- El modelo empaquetado permanece empaquetado tanto en memoria como en disco; no se documentan rutas de desempaquetado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; aplican las precauciones habituales de un checkpoint cuantizado a 4 bits.
- Cumplimiento de licencia: Apache 2.0 permite uso comercial, pero conviene conservar los avisos de atribucion al base.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/hermitdave/Muse-Glimmer-1.5-30B-MLX-MACaQ-4.25bpw
- Modelo base, Muse Glimmer 1.5 30B (Meta Superintelligence Labs): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
