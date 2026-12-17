# MoxxyLabsAI/KERN-35B-GGUF

## Resumen

KERN-35B es una version podada y cuantizada de Qwen/Qwen4-35B-A3B, un modelo MoE de Qwen con 35B parametros totales y unos 3B activos por token. El autor, MoxxyLabsAI, elimina el 15 % de los expertos enrutados (218 de 256 por capa en las 40 capas MoE) mediante la tecnica REAP, y despues cuantiza el resultado a un formato GGUF mixto basado en UD-IQ4_XS con una matriz de importancia calculada sobre codigo, ingles y polaco.

El objetivo es reducir el peso en GPU de 19,10 GiB a 16,12 GiB (y el fichero de 29,84 GiB a 26,86 GiB) manteniendo un deterioro moderado de la perplejidad en codigo (+5,0 %) e idiomas tecnicos (+2,6 %), a cambio de una degradacion muy fuerte en CJK (+107 %). El modelo esta pensado como GGUF local para llama.cpp y para el harness TurnQ, con licencia Apache 2.0 y soporte de contexto de hasta 131.072 tokens segun el ejemplo de uso de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y capas DeltaNet (arquitectura `qwen4exp` en llama.cpp) |
| Parametros totales | 50.733.446.272 (metadatos del Hub, incluye la tabla de embeddings por capa); modelo base 35B-A3B |
| Parametros activos | 3B (A3B en el nombre del modelo base) |
| Longitud de contexto | Hasta 131.072 tokens en el ejemplo de uso (`-c 131072`); mediciones realizadas con `-c 8192` |
| Tipos de cuantizacion | GGUF mixto: IQ4_XS (expertos gate/up enrutados), Q4_K (expertos down enrutados), Q8_0 (atencion, DeltaNet, expertos compartidos), Q6_K (salida), IQ4_NL (embedding de tokens por capa) |
| Idiomas soportados | Ingles y polaco (declarados); CJK degradado por la poda |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`KERN-35B-REAP15-UD-IQ4_XS.gguf`, 26,86 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa en 40 capas MoE, y combina capas de atencion con capas DeltaNet. KERN-35B aplica una poda REAP del 15 %: se eliminan los 38 expertos por capa con menor masa de enrutamiento en codigo, ingles y polaco, dejando 218 expertos por capa. Esos expertos eliminados representan de media el 1,1 % de la masa de enrutamiento en esos idiomas, pero el 23 % de la masa en CJK.

El checkpoint en BF16 se recorta a 218 expertos y se convierte con `convert_hf_to_gguf.py --no-mtp`, por lo que la cabeza de prediccion multi-token no esta incluida. La cuantizacion se realiza con `llama-quantize --imatrix imatrix_reap_15pct.dat`, usando una matriz de importancia de 120 fragmentos de 512 tokens sobre codigo, ingles y polaco y un mapa de precision mixta modelado sobre el UD-IQ4_XS de Unsloth. No se ha hecho fine-tuning ni se han fusionado adaptadores; el tokenizer (247.587 merges BPE, pre-tokenizer `qwen4`) y la plantilla de chat se verificaron en la cabecera GGUF antes y despues de cuantizar.

## Capacidades

- Generacion de texto conversacional con soporte de modo razonamiento (`--reasoning on --reasoning-budget 1024` en llama-server).
- Generacion de codigo, con evaluacion de perplejidad sobre codigo y prueba de humo de 18 prompts de codigo y polaco (16/18 aciertos).
- Razonamiento multi-paso mediante el modo de razonamiento y la plantilla de chat con `--jinja`.
- Soporte multilingue limitado a ingles y polaco; CJK claramente degradado respecto al modelo base.
- Compatible con endpoints y con el harness TurnQ (`turnq install hf:MoxxyLabsAI/KERN-35B-GGUF:...`).
- No se declara soporte de tool calling, vision, audio ni agentes en la informacion disponible.

## Casos de uso

- Asistente de codigo local en estaciones de trabajo con GPU de 16-24 GB: el modelo cabe con 16,75 GiB de VRAM en llama-server manteniendo la tabla de embeddings por capa en CPU, lo que permite ejecutar un MoE de 35B en hardware consumer de gama alta.
- Generacion de codigo en pipelines de CI/CD: al ser un GGUF compatible con llama.cpp y con plantilla de chat Jinja, puede integrarse en scripts de revision o generacion de parches con el modo de razonamiento activado.
- Atencion al cliente en ingles y polaco: la ventana de hasta 131.072 tokens permite conversaciones multi-turno con contexto largo, aunque la calidad en idiomas distintos del ingles y el polaco no esta garantizada.
- Documentacion tecnica bilingue (ingles/polaco): la matriz de importancia se calculo sobre texto tecnico en ambos idiomas, por lo que la perplejidad en esos dominios solo sube un 2,6 %.
- Evaluacion de tecnicas de poda de MoE: el repositorio incluye la matriz de importancia, el JSON de resultados y los SHA-256, lo que lo convierte en un caso reproducible para investigar REAP y cuantizacion mixta.
- Despliegue en Apple Silicon y equipos sin GPU dedicada: al soportar llama.cpp con parte de los pesos en CPU, es viable en portatiles, aunque la velocidad en Apple Silicon no se ha medido todavia.
- Uso como modelo del harness TurnQ: el autor lo describe explicitamente como el GGUF local por defecto de ese harness.

## Benchmarks y rendimiento

Mediciones realizadas en una RTX PRO 6000 (96 GB) con llama.cpp `7258196`, `-c 8192` y cache KV q8_0, frente a Unsloth `Qwen4-35B-A3B-UD-IQ4_XS` sin podar. La perplejidad se mide sobre texto reservado (24 fragmentos de 512 tokens por bloque).

| Metrica | Este GGUF (218 expertos) | Unsloth UD-IQ4_XS (256 expertos) | Cambio |
|---|---:|---:|---:|
| Pesos en GPU | 16,12 GiB | 19,10 GiB | -2,98 GiB |
| Tamano de fichero | 26,86 GiB | 29,84 GiB | -2,98 GiB |
| VRAM de llama-server | 16,75 GiB | 19,17 GiB | -2,42 GiB |
| PPL, codigo | 2,989 | 2,846 | +5,0 % |
| PPL, ingles tecnico | 4,369 | 4,259 | +2,6 % |
| PPL, polaco tecnico | 7,575 | 7,385 | +2,6 % |
| PPL, media geometrica de los tres | 4,625 | 4,474 | +3,4 % |
| PPL, CJK no codigo | 27,07 | 13,07 | +107 % |
| Prueba de humo de 18 prompts (codigo y polaco) | 16/18 | 17/18 | -1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,75 GiB en uso con llama-server segun la medicion del autor, manteniendo la tabla de embeddings por capa (10,73 GiB) en CPU con `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: RTX PRO 6000 (96 GB) es la plataforma de medida; cualquier GPU con 17-24 GB de VRAM deberia poder alojar el nucleo de 16,12 GiB.
- Cabe en GPU consumer de gama alta (RTX 4090 de 24 GB, RTX 3090 de 24 GB) siempre que se deje la tabla de embeddings en CPU; sin ese ajuste no cabe en 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server` o `llama-cli`) con una build que soporte la arquitectura `qwen4exp` (probada con el commit `7258196`), y el harness TurnQ.
- Latencia y throughput: no disponibles; la velocidad en Apple Silicon no se ha medido.
- Contexto: el ejemplo de uso emplea `-c 131072`, pero las mediciones se hicieron con `-c 8192`; el consumo de VRAM con contexto largo no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KERN-35B-REAP15-UD-IQ4_XS (este) | 35B-A3B, 218 expertos/capa | Hasta 131.072 en ejemplo de uso | PPL geometrica 4,625; 16/18 en prueba de humo | Apache 2.0 | GGUF en Hugging Face |
| Unsloth Qwen4-35B-A3B-UD-IQ4_XS | 35B-A3B, 256 expertos/capa | No disponible | PPL geometrica 4,474; 17/18 en prueba de humo; 2,98 GiB mas pesado | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B, 256 expertos/capa | No disponible | Modelo base sin podar ni cuantizar; referencia de calidad | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La poda degrada gravemente el rendimiento en chino, japones y coreano: la perplejidad CJK pasa de 13,07 a 27,07 (+107 %). No usar en aplicaciones CJK.
- La perplejidad en codigo empeora un 5,0 % y la prueba de humo pierde un acierto de 18 frente al modelo sin podar.
- La cabeza de prediccion multi-token no esta incluida (`--no-mtp`), lo que puede afectar al rendimiento en decodificacion especulativa.
- Requiere una build de llama.cpp que soporte la arquitectura `qwen4exp`; versiones anteriores no cargaran el fichero.
- El modelo solo declara ingles y polaco; otros idiomas no estan evaluados y CJK esta explicitamente degradado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no hay evaluaciones de seguridad ni de sesgos.
- Licencia Apache 2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- La velocidad en Apple Silicon no se ha medido; el rendimiento con contexto de 131.072 tokens tampoco esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MoxxyLabsAI/KERN-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fichero principal: https://huggingface.co/MoxxyLabsAI/KERN-35B-GGUF/blob/main/KERN-35B-REAP15-UD-IQ4_XS.gguf
- Matriz de importancia: https://huggingface.co/MoxxyLabsAI/KERN-35B-GGUF/blob/main/imatrix_reap_15pct.dat
- Registro de resultados: https://huggingface.co/MoxxyLabsAI/KERN-35B-GGUF/blob/main/reap_imatrix_results.json
- Checksums: https://huggingface.co/MoxxyLabsAI/KERN-35B-GGUF/blob/main/SHA256SUMS.txt
