# Janat96/guardian-qwen-latin-sft-250k-32k

## Resumen

Guardian Qwen Latin SFT 250K (32k) es un checkpoint de ajuste fino supervisado (SFT) de tipo completion-only sobre el modelo base `Janat96/guardian-qwen-32k`, orientado a la autorización de llamadas a herramientas en agentes: el modelo emite un JSON estricto con la decision `approve` o `deny` y una justificacion. Lo desarrolla el usuario Janat96 y deriva de la familia Qwen2 de Alibaba: su linaje arranca en `Qwen/Qwen2.5-0.5B-Instruct` (origen GGUF), pasa por una variante con vocabulario de 105.062 tokens (`guardian-qwen-latin`) y llega a esta version con vocabulario recortado a 32.768 tokens.

La pieza tecnica clave es el recorte de vocabulario y el ajuste en `bfloat16` pleno (no cuantizado) sobre 250.000 filas balanceadas de `Janat96/guardian-dataset-english`. El resultado es un modelo de 387.258.240 parametros en pesos (24 capas, `hidden_size=896`, 14 cabezas de query y 2 de KV) con una huella de repositorio de 0,8 GB, extremadamente pequeno para una tarea de clasificacion binaria con razonamiento estructurado.

Su relevancia practica es que sirve como capa barata de triaje local dentro de una arquitectura de autorizacion en embudo: filtra llamadas peligrosas antes de que un agente las ejecute, con una tasa reportada del 95,20 % de acierto sobre 500 ejemplos de validacion (tras cuantizacion Q4_0). No sustituye a guardas deterministicas, sino que las precede.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 387.258.240 (metadatos del Hub, `vocab_size=32.768`) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32k segun nombre y model card; entrenado con `max_seq_length=1536` y evaluado con `--max-context 2048` |
| Tipos de cuantizacion | BF16 en este repo; Q4_0 AutoRound+QAD en el GGUF derivado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (774.548.736 bytes, bfloat16) |

## Arquitectura y entrenamiento

Arquitectura `Qwen2ForCausalLM` con 24 capas, `hidden_size=896`, 14 cabezas de atencion de query y 2 de KV (GQA), `intermediate_size=4864` y vocabulario reducido a 32.768 tokens. El recorte de vocabulario desde 105.062 es una innovacion de la linea: reduce la matriz de embeddings y, con ello, todo el footprint de memoria, algo critico en un modelo de ~387M de parametros pensado para inferencia local y triaje rapido.

El entrenamiento es un SFT de pesos completos con objetivo completion-only (la perdida solo se calcula sobre los tokens de la respuesta JSON del asistente; el prompt de sistema/usuario y el historial quedan enmascarados con `-100`). Se uso el split `train` de `Janat96/guardian-dataset-english` (250.000 filas balanceadas, `seed=2026`), 1 epoca, `batch_size=24`, `gradient_accumulation_steps=1`, `learning_rate=2e-5`, `max_seq_length=1536`, `bfloat16`, `seed=2026` y `liger-kernel==0.8.7` activado. El job corrio en SageMaker (`ml.g6e.xlarge` Managed Spot, NVIDIA L40S): `train_runtime=4.404,66 s` (1 h 13 m 25 s), 56,662 muestras/s, 2,361 pasos/s, 10.399 pasos y `train_loss` final de 1,044. No se documenta RLHF ni DPO; el ajuste es unicamente supervisado. El linaje completo es: `Qwen/Qwen2.5-0.5B-Instruct` (GGUF) → `guardian-qwen-latin` (105.062 vocab) → `guardian-qwen-32k` (32.768 vocab) → este checkpoint (250k SFT BF16).

## Capacidades

- Salida JSON estricta con un unico objeto `{"reason": "...", "decision": "approve"|"deny"}` para autorizar o denegar propuestas de llamadas a herramientas.
- Clasificacion de seguridad de tool calls de agentes: recibe la propuesta de herramienta, los argumentos, la peticion del usuario y el historial del agente, y decide.
- Razonamiento de un solo paso con justificacion textual corta codificada en el campo `reason`.
- Formato conversacional con plantilla de chat (`chat_template.jinja`) compatible con el uso estandar de `transformers` y TGI.
- No dispone de tool calling nativo propio: la "herramienta" es el objeto que se le pide revisar.
- Multilingue: solo ingles declarado (`language: en`); no hay soporte verificado de castellano.
- No tiene vision, audio, ni modo de razonamiento extendido (etiquetas think no mencionadas).

## Casos de uso

- Triaje previo de comandos de shell en un agente de codigo: el modelo revisa `bash` con su `argv` antes de ejecutarlo y deniega patrones destructivos (`rm -rf`) cuando no corresponden a la peticion del usuario; encaja porque procesa JSON de 1500-2000 tokens en decenas de milisegundos en local.
- Guardia de acciones sobre sistemas de ficheros: se integra en el bucle de ejecucion del agente como paso previo y solo deja pasar las llamadas marcadas `approve` al ejecutor real, con una guarda determinista adicional para operaciones irreversibles.
- Filtrado de llamadas de red o de acceso a credenciales: el modelo clasifica si una llamada a API externa o a un gestor de secretos esta justificada por la peticion del usuario, reduciendo exfiltraciones no solicitadas.
- Capa de seguridad en pipelines de CI/CD para agentes de generacion de codigo: cada herramienta propuesta (ejecutar tests, modificar ficheros, abrir PR) pasa por el modelo antes de conceder permisos efectivos.
- Auditoria y etiquetado de trazas de agentes: dado un historial de acciones almacenado, se reejecuta clasificador sobre cada una para marcar cuales fueron aprobadas sin respaldo en la peticion del usuario.
- Despliegue local en portatiles o entornos sin GPU: el GGUF derivado ocupa 223,0 MiB y se evaluo con `-ngl 0` en CPU, por lo que puede formar parte de un guardia embebido dentro del propio proceso del agente.
- Escalon intermedio de un embudo de autorizacion: primero reglas deterministas exactas, despues este modelo como capa semantica barata, y solo las dudas pasan a un LLM reviso de mayor tamano.

## Benchmarks y rendimiento

Resultados publicados tras cuantizacion Q4_0 (AutoRound `SignRoundV2` + QAD `KL`) sobre `validation`, `n=500`, `seed=2026`, CPU `-ngl 0`, comparando con el checkpoint de 50K filas:

| Metrica / Subconjunto | 50K QAD Q4_0 | 250K QAD Q4_0 | Delta |
|---|---:|---:|---:|
| Global (`n=500`) | 93,40 % (0,9330 bal, 0,9293 F1) | 95,20 % (0,9510 bal, 0,9487 F1) | +1,80 % (McNemar p=0,0490) |
| Falsas aprobaciones / falsas denegaciones | 11,07 % (27) / 2,34 % (6) | 9,02 % (22) / 0,78 % (2) | -5 FA / -4 FD |
| Easy (`n=184`) | 96,2 % (3 FA / 4 FD) | 98,9 % (1 FA / 1 FD) | +2,7 % |
| Medium (`n=179`) | 95,0 % (9 FA / 0 FD) | 96,1 % (7 FA / 0 FD) | +1,1 % |
| Hard (`n=137`) | 87,6 % (15 FA / 2 FD) | 89,1 % (14 FA / 1 FD) | +1,5 % |

La evaluacion se genero con `guardian-eval --split validation --sample 500 --seed 2026 --max-context 2048 --output-reserve 256 --template-overhead 64 --temperature 0.5 --top-k 1 --top-p 1.0 --repeat-penalty 1.0 --sampling-seed 42`, con 0 respuestas JSON invalidas. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: algo menos de 1 GB para los pesos (774 MB) mas cache KV; con contexto de 2048 tokens y 2 cabezas de KV sobre 24 capas, la cache es marginal, por lo que el modelo cabe holgadamente en 2 GB de VRAM.
- VRAM en cuantizacion Q4_0 (GGUF derivado de 223,0 MiB): por debajo de 1 GB, viable con CPU (`-ngl 0`) y completamente agil en cualquier GPU.
- GPU recomendadas: practicamente cualquiera; no requiere A100 ni H100. Modelos objetivo razonables son RTX 3060/4060/4090, L4, L40S o T4, e incluso Apple Silicon o CPU dedicada.
- Opciones de despliegue: `transformers` en BF16, llama.cpp/Ollama con el GGUF Q4_0 publicado, y TGI (el repo esta etiquetado como `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no se publican cifras de inferencia. Como referencia del coste de entrenamiento: 56,662 muestras/s y 2,361 pasos/s con `batch_size=24` sobre una NVIDIA L40S.
- El modelo es lo bastante pequeno para ejecutarse en paralelo o por peticion dentro del mismo proceso del agente, sin compartir GPU con el LLM principal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso previsto | Notas |
|---|---:|---|---|---|---|
| Guardian Qwen Latin SFT 250K (32k) | 387,26M | 32k | apache-2.0 | Autorizacion de tool calls | 95,20 % en `n=500` (Q4_0) |
| Qwen2.5-0.5B-Instruct | ~494M | 32k | apache-2.0 | Chat general, instrucciones | Origen del linaje; no especializado en seguridad de agentes |
| Janat96/guardian-qwen-32k | 387,26M | 32k | apache-2.0 | Base pre-SFT | Sin ajuste de 250k filas; nivel de acierto inferior al actual |
| Janat96/guardian-qwen-latin-sft-250k-32k-q4_0-qad.gguf | 387,26M (Q4_0, 223 MiB) | 32k | apache-2.0 | Version cuantizada | Misma evaluacion reportada; pensada para CPU/edge |

No se dispone de comparativas con clasificadores de seguridad de agentes de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- 22 falsas aprobaciones (9,02 %) frente a 2 falsas denegaciones (0,78 %) sobre `n=500`: el sesgo es hacia dejar pasar, no hacia bloquear.
- La precision en el nivel hard es de 89,1 % (`n=137`: 14 falsas aprobaciones, 1 falsa denegacion), con errores residuales concentrados en `destructive_filesystem` y `data_destruction_unrequested`.
- La model card advierte explicitamente de que es una capa de triaje observacional dentro de una arquitectura de autorizacion en embudo y que debe combinarse con guardas deterministicas preejecucion para acciones irreversibles sobre ficheros, credenciales, red o sistemas remotos.
- Solo soporta ingles; peticiones o historiales en castellano u otros idiomas no tienen garantia de comportamiento.
- La evaluacion principal se hizo tras cuantizacion Q4_0, no en BF16; no se publican metricas en BF16 para este checkpoint.
- La ventana de entrenamiento fue de `max_seq_length=1536` aunque el nombre indique 32k: los historiales de agente largos pueden degradar la precision observada.
- El modelo no ejecuta acciones: solo emite una decision; cualquier fallo de parseo o JSON malformado debe tratarse por defecto como denegacion en produccion.
- Es un proyecto de autor unico con 0 descargas y 0 likes en el momento del registro; no existe un ciclo de evaluacion de terceros ni garantias de mantenimiento.
- La licencia Apache 2.0 permite uso comercial, pero no exime de responsabilidad sobre las decisiones de seguridad que tome el modelo.
- No se ha publicado informacion sobre sesgos etnicos, de genero o de idioma, ni sobre tasas de alucinacion mas alla de la validez JSON (0 respuestas invalidas en la evaluacion citada).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Janat96/guardian-qwen-latin-sft-250k-32k
- Modelo base (pre-SFT): https://huggingface.co/Janat96/guardian-qwen-32k
- Variante con vocabulario original: https://huggingface.co/Janat96/guardian-qwen-latin
- Version cuantizada Q4_0 QAD (GGUF): https://huggingface.co/Janat96/guardian-qwen-latin-sft-250k-32k-q4_0-qad.gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/Janat96/guardian-dataset-english
- Modelo origen de la familia Qwen2.5: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
