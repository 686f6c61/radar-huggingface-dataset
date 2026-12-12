# huixuhsu/SparkPilot-Nemotron-3.5-Lightning-30B-A3B-SFT

## Resumen

SparkPilot-Nemotron-3.5-Lightning-30B-A3B-SFT es un ajuste fino supervisado (SFT) del modelo base NVIDIA Nemotron-3.5 Lightning 30B-A3B, desarrollado por el equipo SparkPilot para la competicion White Circle Halo (pista de post-entrenamiento `ft-nemotron`). El modelo esta especializado en una tarea muy concreta: actuar como agente que recupera jobs de Apache Spark en fallo mediante llamadas a herramientas, leyendo el resumen y el plan del job, inspeccionando el sesgo (skew), modificando configuracion, aplicando reescrituras de codigo, relanzando el job o escalando el problema.

Tecnicamente es un transformer hibrido de tipo `nemotron_h` (arquitectura Mamba-Transformer, segun el tag de transformers y los flags de vLLM que mencionan `mamba-ssm-cache-dtype`), con 31.577.940.288 parametros totales y aproximadamente 3B activos por token (denominacion A3B del nombre). El checkpoint es la etapa SFT sobre la que arranca un GRPO offline posterior; no es un modelo de proposito general sino un artefacto de investigacion para la competicion.

Su relevancia es acotada pero instructiva: demuestra un pipeline completo de post-entrenamiento (copia de filas de embedding del modelo Instruct, full fine-tune con paralelismo de expertos sobre 8 GPUs, dataset de episodios filtrados por puntuacion) aplicado a un dominio de ingenieria de datos. Los resultados, no obstante, muestran que no supera a una politica de reglas scriptada en el job retenido, lo que conviene tener presente antes de considerarlo para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `nemotron_h` (Mamba-Transformer, segun tag y flags de vLLM) |
| Parametros totales | 31.577.940.288 (31,58B) |
| Parametros activos | ~3B (denominacion A3B; no se detalla el reparto exacto en la informacion disponible) |
| Longitud de contexto | 32.768 tokens en la configuracion de evaluacion (`--max-model-len 32768`) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en safetensors bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW License Agreement v1.1 (heredada del modelo base) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Base-BF16`. Un detalle relevante del proceso: la release Base deja sin entrenar las filas de embedding y de LM-head correspondientes a los tokens `<|im_end|>`, `<tool_call>` y `</tool_call>`, por lo que el equipo copio esas filas desde la version Instruct (`nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`) antes de entrenar. El ajuste es un full fine-tune con la herramienta Halo, usando paralelismo de expertos 8 sobre un nodo de 8 GPUs y la receta `examples/sft/nemotron_h/nemotron-3.5-lightning-base-sparkpilot-ep8-full.yaml`: 2 epocas (84 pasos), learning rate 5e-6 con schedule coseno y 32 pasos de warmup, 64 secuencias empaquetadas de hasta 10.240 tokens por paso, en bf16. Un 2% de las filas se reservo para validacion.

El dataset consta de 10.921 filas, una por turno del asistente: 7.721 provienen de episodios de SparkPilot generados con el modelo Instruct que obtuvieron al menos 0.5 de puntuacion, y 3.200 de una politica de reglas scriptada. Los episodios del Instruct se recolectaron con thinking activado, de modo que sus filas incorporan el razonamiento del modelo. Se eliminaron todas las filas que mencionan el job `broadcast_join`, reservado para evaluacion. Las filas de entrenamiento provienen unicamente de arranques fallidos de los jobs `agg_skew` y `collect_big`. No se documenta en la informacion disponible el volumen total de tokens de entrenamiento ni la composicion linguistica del corpus.

## Capacidades

- Generacion de texto conversacional orientada a un unico dominio: diagnostico y reparacion de jobs de Apache Spark.
- Tool calling / function calling: el modelo invoca herramientas de SparkPilot (lectura de resumen y plan del job, inspeccion de skew, cambio de configuracion via `set_config`, reescritura de codigo, relanzamiento del job y escalado).
- Razonamiento multi-paso dentro de un episodio: la evaluacion permite hasta 10 turnos por episodio, cada uno con un maximo de 4.096 tokens.
- Modo thinking: los datos de entrenamiento incluyen razonamiento del modelo Instruct; la evaluacion se ejecuta con thinking desactivado mediante `--default-chat-template-kwargs '{"enable_thinking": false}'`.
- Capacidades multilingues: no disponible; no se han documentado ni evaluado.
- Capacidades generales (instrucciones, conocimiento, matematicas, codigo fuera del dominio Spark): no evaluadas segun la propia model card.

## Casos de uso

- Recuperacion automatica de jobs Spark con skew: el modelo lee el plan del job, detecta particiones desbalanceadas y aplica cambios de configuracion o reescrituras para corregir el sesgo, usando las herramientas de SparkPilot como interfaz.
- Diagnostico de jobs que fallan por recoleccion excesiva (`collect_big`): el agente inspecciona el resumen, identifica la causa y propone o aplica una reescritura de codigo antes de relanzar.
- Triaje y escalado: cuando no existe una correccion viable dentro del presupuesto del job, el modelo puede decidir escalar el incidente en lugar de reintentar indefinidamente, comportamiento que la evaluacion puntua explicitamente.
- Optimizacion de arranques lentos: aunque con resultados modestos (11-13 de 195 episodios corregidos por semilla), el modelo aborda jobs que funcionan pero tardan mas de lo esperado, cerrando parte de la brecha respecto al mejor tiempo conocido.
- Base para RL posterior: al ser la etapa SFT sobre la que arranca un GRPO offline, sirve como punto de partida reproducible para experimentos de refuerzo en dominios de ingenieria de datos.
- Investigacion en agentes con herramientas acotadas: util como caso de estudio de post-entrenamiento sobre un conjunto pequeno y curado de episodios (10.921 filas) con filtrado por puntuacion.
- Evaluacion comparativa de politicas: permite contrastar un agente basado en LLM frente a una politica de reglas scriptada en un entorno de replay reproducible.

## Benchmarks y rendimiento

Cada cifra es la media del objetivo sobre 3 semillas, con thinking desactivado, sobre el backend de replay de SparkPilot. En un job fallido, el objetivo es 0 salvo que el ultimo relanzamiento de el resultado correcto, en cuyo caso es 0,5 mas hasta 0,5 por velocidad frente a la mejor correccion conocida; escalar puntua 1 cuando no existe correccion dentro del presupuesto y 0 en caso contrario. En arranques lentos, es 0,5 veces la fraccion de la brecha cerrada respecto al mejor tiempo conocido.

| Politica | Job retenido `broadcast_join` (324 episodios por semilla) | Arranques lentos (195 episodios por semilla) |
|---|---|---|
| Este modelo | 0,697 | 0,088 |
| Nemotron 3.5 Lightning Instruct | 0,716 | 0,023 |
| Politica de reglas scriptada | 0,723 | 0,023 |

Detalles aportados por el autor: en el job retenido, la politica de reglas corrigio los 324 episodios en todas las semillas, Instruct entre 293 y 295, y este modelo entre 298 y 307. La politica de reglas supera a ambos modelos en todas las semillas (p < 0,001). Este modelo e Instruct no difieren de forma significativa: corrige algunos episodios mas pero puntua menos porque sus correcciones son mas lentas. En arranques lentos, este modelo supera a la politica de reglas en todas las semillas (p < 0,05), pero solo corrige entre 11 y 13 de los 195 episodios por semilla; supera a Instruct en todas las semillas, aunque la diferencia solo es significativa en una de las tres (p < 0,01). Antes de la correccion de la herramienta `set_config`, en el job retenido la release Base puntuaba 0,012 (2 a 8 de 324 episodios corregidos por semilla) y este modelo 0,595 (253 a 268).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 63 GB solo para pesos (31,58B parametros x 2 bytes), mas cache KV/SSM y overhead; en la practica requiere GPUs de 80 GB.
- Cuantizacion: no se documentan variantes cuantizadas; a 8 bits los pesos ocuparian ~32 GB y a 4 bits ~16 GB, pero son estimaciones teoricas no validadas por el autor.
- GPUs recomendadas: A100 80 GB o H100 80 GB. El entrenamiento se realizo con paralelismo de expertos 8 sobre un nodo de 8 GPUs, lo que da una idea de la escala manejada.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16 sin cuantizacion agresiva; no hay evidencia publicada de que funcione en consumer GPU.
- Despliegue: vLLM 0.32.0 con la imagen `halo:vllm-0.32.0-1.3.0` y los flags `--dtype bfloat16 --max-model-len 32768 --enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser nemotron_v3 --mamba-ssm-cache-dtype float32 --default-chat-template-kwargs '{"enable_thinking": false}'`. No se documentan opciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La evaluacion muestreo con temperatura 0,7, top-p 0,95, maximo 4.096 tokens por turno y 10 turnos por episodio, pero no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (job retenido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SparkPilot-Nemotron-3.5-Lightning-30B-A3B-SFT | 31,58B (~3B activos) | 32.768 | 0,697 | OpenMDW 1.1 | Hugging Face (0 descargas, 0 likes) |
| NVIDIA Nemotron-3.5 Lightning 30B-A3B Instruct | 31,58B (~3B activos) | 32.768 (config. de evaluacion) | 0,716 | OpenMDW 1.1 | Hugging Face (modelo base oficial) |
| Politica de reglas scriptada (no es un LLM) | n/a | n/a | 0,723 | No disponible | Referencia interna de la competicion |

La comparacion con modelos de proposito general de tamano similar no es significativa porque este checkpoint solo se ha evaluado en tareas de SparkPilot; no hay datos publicados de MMLU, HumanEval, GSM8K ni similares.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo solo se ha evaluado en un dominio estrecho y no se han medido sesgos sociales o linguisticos.
- Riesgo de alucinacion: no evaluado en capacidades generales; en el dominio Spark puede proponer correcciones plausibles pero incorrectas, y la evaluacion exige que el relanzamiento de el resultado correcto para puntuar.
- Limitacion de datos por el bug de `set_config`: los episodios del Instruct se recolectaron antes de corregir que la herramienta rechazaba enteros y booleanos enviados como texto. Por ello el dataset no contiene demostraciones del Instruct para `spark.sql.shuffle.partitions` ni `spark.executor.cores` (solo las filas de la politica de reglas los muestran) y ningun turno entrenado activa `spark.sql.adaptive.enabled`. Al recolectar de nuevo tras la correccion y entrenar dos veces, ambos modelos puntuaron menos que este checkpoint en todas las semillas, por lo que se conservo este.
- Ambito restringido: entrenado solo para las herramientas de SparkPilot; las capacidades generales (seguimiento de instrucciones, conocimiento, matematicas) no se han evaluado.
- Contexto e idioma: la ventana de evaluacion es de 32.768 tokens; no hay informacion sobre cobertura multilingue.
- Uso comercial: la licencia OpenMDW 1.1 se hereda del modelo base; conviene revisar sus terminos antes de cualquier uso productivo.
- Advertencia explicita del autor: es un artefacto de investigacion para la competicion, no una herramienta para clusters Spark en produccion. Ademas, la politica de reglas scriptada supera a este modelo en el job retenido en todas las semillas (p < 0,001).
- Madurez: 0 descargas y 0 likes en el momento de la consulta; el codigo de entrenamiento, el dataset y el codigo de evaluacion aun no estan publicos.

## Enlaces

- Hugging Face: https://huggingface.co/huixuhsu/SparkPilot-Nemotron-3.5-Lightning-30B-A3B-SFT
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Base-BF16
- Modelo Instruct (origen de las filas de embedding): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Herramienta de entrenamiento Halo: https://github.com/whitecircle/halo
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
