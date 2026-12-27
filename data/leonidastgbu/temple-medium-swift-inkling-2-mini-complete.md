# LeonidasTGBU/Temple-Medium-Swift-Inkling-2-Mini-Complete

## Resumen

Temple-Medium-Swift-Inkling-2-Mini-Complete es un paquete de publicacion autocontenido de un modelo de lenguaje de tipo texto e imagen a texto, subido por el usuario LeonidasTGBU a Hugging Face el 26 de diciembre de 2026. Se distribuye como una release de un supuesto sistema llamado Temple Models / Runa OS, con dos shards de pesos en safetensors que ocupan 49,19 GiB y una arquitectura identificada como `Inkling2LoopForConditionalGeneration`, con variante de texto `inkling2_loop_text`.

La informacion disponible procede unicamente de la model card y de los recibos de evaluacion incrustados en ella. Segun esos recibos, el modelo es de tipo MoE con 24 capas, de las cuales solo 1 es de atencion, un tamano oculto de 2304, 24 cabezas de atencion con 8 cabezas KV, `head_dim` de 128, vocabulario de 201024 tokens, 4,622 mil millones de parametros activos y una ventana maxima de posicion de 1048576 tokens. El paquete incluye parches de motor para vLLM, kernels de servicio, manifiesto SHA-256 y una "cartridge" de recuperacion denominada Engram v2.

Su relevancia es dudosa y debe tratarse con cautela: el repositorio tiene 0 descargas y 0 likes, no declara licencia ni idiomas, se publico apenas da tiempo a su indexacion y las cifras de contexto (1M), compresion KV (31x) y rendimiento en pruebas NIAH a 200.000 tokens proceden exclusivamente de recibos generados por el propio autor, sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Inkling2LoopForConditionalGeneration` (variante de texto `inkling2_loop_text`, MoE con bucle) |
| Parametros totales | no disponible (el recuento del repositorio figura como no verificado; el recibo declara `weight_bytes` = 52.821.447.680) |
| Parametros activos | 4,622 mil millones (segun recibo del autor) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`); `max-model-len` recomendado en el ejemplo de vLLM: 16.384 |
| Tipos de cuantizacion | no disponible (los ejemplos usan bfloat16; el bundle menciona un `packed_5trit_kernel.py` sin detallar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (2 shards, 49,19 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 24 capas, de las cuales el recibo declara `num_attn_layers: 1`, un patron estilo "loop" en el que las capas comparten o reutilizan un bloque de atencion recurrente. El bloque de atencion emplea 24 cabezas y 8 cabezas KV con `head_dim` de 128, `rope_theta` de 1.000.000 y una ventana maxima de 1.048.576 tokens. El recibo menciona ademas una atencion MLA con dimension latente de 256 y dimension RoPE de 64, con un perfil de compresion KV `k4v2_g128` que dice reducir el coste de KV de 4096 bytes por token a 132 bytes por token.

El paquete incluye piezas adicionales: una "Engram v2 Cuckoo Cartridge" en `engrams/v2/` con valores declarados `base_nll=2.649508`, `plugged_nll=0.251932` y `nll_gain=2.397576`, parches para vLLM (`temple_vllm_plugin`), kernels de servicio y scripts auxiliares (`engram_cartridge_v2.py`, `dual_engram_coadapt.py`, `packed_5trit_kernel.py`, `runa_flags.py`). No se documenta datos de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si se aplico RLHF, DPO o cualquier post-entrenamiento. Toda la informacion tecnica de esta seccion procede de los recibos del autor y no cuenta con verificacion externa.

## Capacidades

- Generacion de texto conversacional (el repo se etiqueta como `conversational`, `transformers`, `endpoints_compatible`).
- Entrada de imagen y texto con salida de texto (`image-text-to-text` en el pipeline declarado).
- Razonamiento de tipo multiple choice: hay recibos de `arc_challenge` y `gpqa_diamond_zeroshot`.
- Contexto largo: el autor declara pruebas "needle in a haystack" con 4 de 4 aciertos en posiciones hasta 190.000 tokens sobre una ventana de 200.000.
- Soporte de bucle de capas con atencion MLA y KV comprimido segun los parches del bundle.
- Capacidad de "Engram" (recuperacion externa mediante cartridge) segun el bundle; sin documentacion adicional.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multipaso: no documentado.
- Idiomas: no disponibles.
- Modo thinking, vision detallada, audio: no disponible (salvo la entrada de imagen declarada en el pipeline).

## Casos de uso

- Evaluacion de experimentos de atencion eficiente: el bundle sirve para reproducir el perfil de atencion MLA (`k4v2_g128`) y medir el ahorro de KV frente a atencion estandar en bfloat16, con soporte para vLLM via `temple_vllm_plugin`.
- Auditoria de reproduccion por terceros: el repositorio incluye `SHA256SUMS.txt`, lo que permite verificar la integridad de cada archivo antes de ejecutar el modelo en un entorno aislado.
- Investigacion sobre atencion de contexto extremo: los recibos de NIAH a 200.000 tokens permiten repetir la prueba en un entorno propio y, si se confirma, usar el modelo para recuperar informacion en documentos muy largos.
- Generacion asistida en conversacion: el pipeline declarado y las etiquetas `conversational` y `endpoints_compatible` permiten exponerlo como endpoint de texto en vLLM con `max-model-len 16384`.
- Tareas de vision-lenguaje basicas: la etiqueta `image-text-to-text` permite usar el modelo en descripcion de imagenes o preguntas sobre imagen, siempre que se verifique la fidelidad de las respuestas antes de llevarlo a produccion.
- Comparativas de modelos con bucle de capas: dado que el recibo declara `num_attn_layers: 1` sobre 24 capas, es util como referencia para investigar ahorro de memoria computacional en arquitecturas recurrentes.
- Reproduccion de benchmarks de razonamiento: el bundle incluye configuración de `lm-evaluation-harness` para ARC-Challenge y GPQA Diamond, por lo que puede servir como objeto de estudio en ejercicios de evaluacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Error estandar | Notas |
|---|---|---|---|---|
| ARC-Challenge | acc | 0,6459 | 0,01398 | `sample_len: 1172`, 0-shot |
| ARC-Challenge | acc_norm | 0,6877 | 0,01354 | `sample_len: 1172`, 0-shot |
| GPQA Diamond (zero-shot) | acc | 0,4495 | 0,03544 | `sample_len: 198` |
| GPQA Diamond (zero-shot) | acc_norm | 0,4495 | 0,03544 | `sample_len: 198` |
| NIAH a 200.000 tokens | needle_recall | 1,0 (4/4) | n/a | Profundidades 0,1 / 0,4 / 0,7 / 0,95; posiciones 20k / 80k / 140k / 190k |

No se han publicado resultados de benchmarks adicionales ni comparativas con modelos de terceros en la informacion disponible. Los resultados anteriores proceden exclusivamente del recibo generado por el autor e incluido en la model card; no hay verificacion independiente.

## Requisitos de hardware

- VRAM estimada: con 2 shards de safetensors que suman 49,19 GiB en disco, la inferencia en bfloat16 requiere aproximadamente 50 GiB de VRAM para los pesos, mas el coste de KV cache y activaciones; no hay datos de cuantizacion para reducir ese requisito.
- GPU recomendadas: no disponible de forma explicita; por tamao, el modelo no entra en GPU de consumo y exige GPU de centro de datos con al menos 80 GB (A100 80GB, H100 80GB) o un entorno multi-GPU con `device_map="auto"`.
- Cabe en GPU de consumo: no en la configuracion bfloat16 indicada; no hay informacion sobre cuantizacion que pudiera habilitarlo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (ejemplo oficial en la model card), vLLM mediante el plugin `engine_patches/temple_vllm_plugin` con `--dtype bfloat16 --trust-remote-code --max-model-len 16384 --gpu-memory-utilization 0.85`, y ejecucion directa con `run_with_engrams.py` del propio bundle.
- Latencia y throughput: no disponibles.
- Ahorro de memoria declarado por el autor: 4096 bytes por token en KV bfloat16 frente a 132 bytes por token con el perfil MLA `k4v2_g128` (ratio de compresion 31,03), con 0,763 GiB frente a 0,0246 GiB de KV para el contexto de referencia.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Temple-Medium-Swift-Inkling-2-Mini-Complete | 4,622B (segun recibo del autor) | 1.048.576 tokens | no disponible | Hugging Face, 0 descargas, 0 likes | Recibos sin verificacion independiente |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se identifican modelos equivalentes con informacion verificable en la busqueda realizada |

No hay datos suficientes para una comparativa seria con modelos de la misma categoria. El repositorio no declara licencia ni idiomas, no tiene historial de uso publico y los recibos de rendimiento proceden del propio autor.

## Limitaciones y advertencias

- Procedencia y verificacion: el repositorio tiene 0 descargas y 0 likes, se publico el mismo dia de su indexado y todas las cifras tecnicas provienen de recibos generados por el autor. Debe considerarse no verificado hasta su reproduccion independiente.
- Licencia no declarada: al no existir licencia explicita, no hay autorizacion clara para uso comercial, redistribucion ni modificacion. Tratar como uso experimental unicamente.
- Ejecucion de codigo remoto: los ejemplos oficiales usan `trust_remote_code=True`, lo que implica cargar y ejecutar codigo del repositorio con plenos permisos del proceso. Debe auditarse antes de usarlo en produccion.
- Riesgo de alucinacion: sin datos de RLHF, DPO ni evaluaciones de factibilidad, el riesgo es alto en tareas de hechos y respuesta abierta. Los benchmarks publicados son multiple choice, no preguntas abiertas.
- Limitacion de contexto en la practica: aunque la ventana maxima declarada es de 1.048.576 tokens, el ejemplo de vLLM limita `max-model-len` a 16.384 y solo hay evidencia de NIAH a 200.000 tokens generada por el autor.
- Idiomas: no declarados; no hay evidencia de calidad multilingue ni de castellano.
- Detalles de cuantizacion no disponibles: el nombre del kernel `packed_5trit_kernel.py` sugiere formatos ternarios o de cinco niveles, pero no se documenta soporte ni calidad.
- Coste de despliegue elevado: 49,19 GiB de pesos sin cuantizacion publicada excluyen GPU de consumo.
- Riesgo de confusión con modelos de terceros: el bundle mezcla terminologia propietaria (Runa OS, Temple Models, Engram) sin documentacion de referencia que permita contrastar afirmaciones.
- La naturaleza "loop" con una sola capa de atencion sobre 24 capas es un diseno inusual; conviene comprobar la correspondencia real entre la configuracion cargada por `transformers` y los recibos declarados.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Swift-Inkling-2-Mini-Complete
- Repositorio del autor en Hugging Face: https://huggingface.co/LeonidasTGBU
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
