# caentzminger/LFM3-1.7B-opencode-GGUF

## Resumen

LFM3-1.7B-opencode-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo caentzminger/LFM3-1.7B-opencode, a su vez derivado de LiquidAI/LFM3-1.7B con el adaptador LoRA harness-hub/LFM3-1.7B-opencode fusionado en los pesos base. El modelo tiene 1.728.801.600 parametros (aproximadamente 1,7B) y esta pensado para generacion de texto en el dominio de sesiones de codigo y agentes tipo opencode. Lo publica el usuario caentzminger en Hugging Face con la licencia LFM Open License v1.0.

La relevancia de esta publicacion es practica: ofrece ficheros GGUF listos para llama.cpp con seis niveles de cuantizacion (BF16 a Q4_0), con matrices de importancia (importance matrix) calculadas sobre trazas publicas de opencode, y con puntuaciones de divergencia KL frente a F32 documentadas para cada fichero. Esto permite elegir un compromiso entre tamano (de 1,05 GB a 3,47 GB) y fidelidad de la distribucion de siguiente token sin reentrenar nada.

No se trata de un modelo nuevo entrenado desde cero, sino de una conversion post-entrenamiento. La model card indica explicitamente que no se realizo entrenamiento, fine-tuning ni quantizacion con reconocimiento de cuantizacion (QAT) durante este proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens segun el comando de ejemplo de la model card (`-c 32768`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | GGUF (generado con llama.cpp `b13709`) |

Tabla de ficheros publicados con tamanos y divergencia KL frente a F32:

| Fichero | Tamano | Importance matrix | KL medio vs F32 (menor es mejor) |
|---|---|---|---|
| `LFM3-1.7B-opencode-BF16.gguf` | 3,47 GB | no | 0,0040 |
| `LFM3-1.7B-opencode-Q8_0.gguf` | 1,85 GB | no | 0,0272 |
| `LFM3-1.7B-opencode-Q6_K.gguf` | 1,43 GB | si | 0,0800 |
| `LFM3-1.7B-opencode-Q5_K_M.gguf` | 1,26 GB | si | 0,1547 |
| `LFM3-1.7B-opencode-Q4_K_M.gguf` | 1,10 GB | si | 0,3126 |
| `LFM3-1.7B-opencode-Q4_0.gguf` | 1,05 GB | si | 0,4735 |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la informacion proporcionada; el modelo base es LiquidAI/LFM3-1.7B, al que se le ha fusionado el adaptador LoRA harness-hub/LFM3-1.7B-opencode mediante la formula `W + (alpha / r) * B @ A`, almacenando el resultado en FP32. Posteriormente se convirtio a GGUF con `convert_hf_to_gguf.py --outtype f32` de llama.cpp `b13709`, aplicando un renombrado de clave del tokenizador (`extra_special_tokens` a `additional_special_tokens`) sobre una copia temporal.

La matriz de importancia se genero con `llama-imatrix -c 2048 -b 2048 --parse-special` sobre 503.404 tokens de trazas publicas de opencode (dacorvo/transformers-coding-session-opencode-traces) mas 450.000 caracteres de WikiText-2. Las trazas se barajaron con una semilla fija, se renderizaron con la plantilla de chat del modelo y se recortaron a 6.000 tokens por conversacion. La cuantizacion se hizo con `llama-quantize` usando los tipos por tensor por defecto; Q6_K, Q5_K_M, Q4_K_M y Q4_0 emplearon `--imatrix`, mientras que BF16 y Q8_0 no. Q4_0 es una cuantizacion estandar, no la version con QAT de Liquid. En pruebas no publicadas sobre el modelo pi, Q4_K_M sin matriz de importancia puntuo 0,118 frente a 0,097 con ella; mantener los embeddings de token a 8 bits cambio poco (Q4_K_M 0,096, Q4_0 0,152) y aumento el tamano entre un 4 % y un 6 %.

No hubo entrenamiento, fine-tuning ni QAT en este proceso. No se documenta si el adaptador de origen se entreno con RLHF, DPO u otro metodo.

## Capacidades

- Generacion de texto conversacional, con plantilla de chat compatible mediante `--jinja`.
- Orientado a sesiones de programacion y agentes de codigo (la cuantizacion se calibra con trazas de opencode).
- Uso como modelo base en llama.cpp y servidores compatibles con la API de llama-server.
- Compatible con decodificacion especulativa mediante borradores DSpark y DFlash2 de Liquid (experimental; ver limitaciones).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio, tool calling o razonamiento multi-paso: no documentados de forma especifica en la informacion proporcionada.

## Casos de uso

- Asistente de programacion integrado en el editor o terminal: el modelo se carga con `llama-server` y se invoca por HTTP; su ventana de 32.768 tokens permite mantener el contexto de una sesion de opencode con varios ficheros y mensajes previos sin reenviar todo manualmente.
- Autocompletado y edicion de codigo local en portatiles con GPU integrada o CPU: los ficheros Q4_K_M (1,10 GB) y Q8_0 (1,85 GB) caben con holgura en hardware modesto, lo que hace viable un bucle de edicion interactivo sin dependencia de la nube.
- Evaluacion de la calidad del adaptador opencode antes de desplegarlo: comparando las salidas de Q8_0 y BF16 frente a F32 mediante la divergencia KL documentada, se puede decidir cuanta perdida de fidelidad es aceptable en produccion.
- Pipelines de CI/CD para generar pruebas o parches a partir de issues: el modelo se puede ejecutar en un runner con llama-server y una temperatura baja (la card sugiere `--temp 0.1 --top-k 50 --repeat-penalty 1.1`) para reducir variabilidad en las salidas.
- Servicio de chat multi-turno sobre documentacion interna: con 32.768 tokens de contexto y un fichero Q8_0 de 1,85 GB, se puede servir en GPU de consumo con varias peticiones concurrentes moderadas.
- Aceleracion de generacion en entornos con borradores especulativos: con `--spec-type draft-dflash2 --spec-draft-n-max 7` se puede probar el uso de borradores DFlash2, si bien el autor advierte de cambios en las salidas greedy.
- Catalogacion o clasificacion de trazas de codigo: el ajuste sobre trazas opencode lo hace adecuado para etiquetar conversaciones tecnicas, siempre que se valide el rendimiento con un conjunto propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que ninguna cuantizacion ha sido evaluada en tareas y que un piloto de 10 tareas solo verifico que el entorno de pruebas funcionaba.

La unica metrica cuantitativa publicada es la divergencia KL frente a F32, medida con `llama-perplexity --kl-divergence` a contexto 2048 sobre 53.030 tokens de trazas de opencode reservadas para el calculo (no usadas en calibracion), con los marcadores de chat puntuados como texto plano. Los valores aparecen en la tabla de especificaciones. El autor aclara que la KL mide la deriva de probabilidades del siguiente token y no es una puntuacion de tarea, y que solo es comparable entre cuantizaciones de este mismo modelo.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de pesos mas overhead de contexto): Q4_0 ~1,05 GB, Q4_K_M ~1,10 GB, Q5_K_M ~1,26 GB, Q6_K ~1,43 GB, Q8_0 ~1,85 GB, BF16 ~3,47 GB. A esto se anade la cache KV para hasta 32.768 tokens, cuyo tamano exacto no se detalla.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano, Q8_0 y Q6_K encajan en GPU de consumo con 4-8 GB de VRAM; BF16 requiere al menos 8 GB contando contexto.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas para Q4_0/Q4_K_M y con 8 GB o mas para BF16 con contexto amplio (estimacion basada en el tamano de los ficheros, no confirmada por el autor).
- Opciones de despliegue: llama.cpp (`llama-server`), con integracion compatible con endpoints por la etiqueta `endpoints_compatible`. Otras herramientas no se mencionan.
- Comando de referencia de la model card: `llama-server -hf caentzminger/LFM3-1.7B-opencode-GGUF:Q8_0 --jinja -c 32768 --temp 0.1 --top-k 50 --repeat-penalty 1.1`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Decodificacion especulativa: compatible con DSpark y DFlash2 de Liquid, pero el autor recomienda no usarla si se necesita comportamiento reproducible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| caentzminger/LFM3-1.7B-opencode-GGUF | 1,728B | 32.768 tokens (segun comando de ejemplo) | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 | LFM Open License v1.0 | Adaptador opencode fusionado, matriz de importancia sobre trazas opencode |
| caentzminger/LFM3-1.7B-opencode | 1,728B (mismo modelo base) | no disponible | no disponible (pesos sin cuantizar, FP32 en la fusion) | LFM Open License v1.0 | Modelo fusionado del que derivan estos GGUF |
| harness-hub/LFM3-1.7B-opencode | no disponible | no disponible | no disponible | no disponible | Adaptador LoRA original |
| LiquidAI/LFM3-1.7B | no disponible | no disponible | no disponible | LFM Open License v1.0 | Modelo base sin adaptador |

No se dispone de datos de rendimiento comparativo entre estas variantes. La model card advierte que las puntuaciones KL de otros modelos de harness se calcularon sobre texto distinto y no son comparables con las de este repositorio.

## Limitaciones y advertencias

- Ninguna cuantizacion ha sido evaluada en tareas; el piloto de 10 tareas solo comprobo el entorno de pruebas y es demasiado pequeno para reportarlo como resultado.
- La divergencia KL no es una puntuacion de calidad de tarea; los valores mas altos (Q4_K_M 0,3126, Q4_0 0,4735) implican mayor deriva de la distribucion de siguiente token.
- Las trazas usadas para calibracion son publicas y elegidas por su parecido con sesiones de opencode; no se comprobo si se solapan con los datos de entrenamiento del adaptador.
- La decodificacion especulativa con borradores DSpark y DFlash2 cambio las salidas greedy en pruebas sobre CUDA, incluso donde el modelo no estaba cerca de un empate. El mismo comportamiento ocurrio con el GGUF base de Liquid, por lo que la causa no se conoce. Si se necesita reproducibilidad, hay que ejecutar sin borrador.
- Q4_0 aqui es una cuantizacion estandar y no la construccion con QAT de Liquid.
- La LLM card no documenta sesgos, idiomas soportados ni riesgos de alucinacion; se recomienda consultar la tarjeta del adaptador (harness-hub/LFM3-1.7B-opencode) para sus resultados y limitaciones.
- Licencia LFM Open License v1.0: los ficheros estan modificados respecto al modelo base y se rigen por el fichero `LICENSE`; las condiciones comerciales concretas no se detallan en la informacion proporcionada y deben revisarse antes de produccion.
- Compatibilidad de conectores: el tag `endpoints_compatible` esta presente, pero no se documenta con que servidores ni en que condiciones.
- El repositorio ocupa 10,2 GB en total, aunque un fichero individual Q8_0 es de 1,85 GB.

## Enlaces

- Hugging Face (repositorio analizado): https://huggingface.co/caentzminger/LFM3-1.7B-opencode-GGUF
- Modelo fusionado del que derivan los GGUF: https://huggingface.co/caentzminger/LFM3-1.7B-opencode
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Adaptador LoRA original: https://huggingface.co/harness-hub/LFM3-1.7B-opencode
- Borrador DSpark para decodificacion especulativa: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark-GGUF
- Borrador DFlash2 para decodificacion especulativa: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2-GGUF
- Datos de calibracion (trazas opencode): https://huggingface.co/datasets/dacorvo/transformers-coding-session-opencode-traces
- Datos de calibracion (WikiText-2): https://huggingface.co/datasets/Salesforce/wikitext
