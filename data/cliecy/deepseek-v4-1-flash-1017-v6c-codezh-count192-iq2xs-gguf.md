# cliecy/DeepSeek-V4.1-Flash-1017-V6c-codezh-count192-IQ2XS-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-V6c-codezh-count192-IQ2XS-GGUF es un checkpoint experimental publicado por el usuario cliecy en Hugging Face, derivado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017. Se trata de una cuantizacion extrema en formato GGUF (UD-IQ2XS) combinada con una poda de expertos (expert pruning) que reduce cada capa del modelo MoE de 384 a 192 expertos, seleccionados por conteo de enrutamiento sobre un conjunto de calibracion de codigo en chino. El objetivo declarado es conseguir ejecutar el modelo en dos RTX 4090 de 48 GB.

El autor lo presenta explicitamente como un resultado negativo: la poda por conteo de enrutamiento (en lugar de REAP) degrada gravemente el rendimiento en HumanEval-zh (70,7 %) y provoca que los textos largos queden atrapados en modo de razonamiento. El checkpoint se publica para que cada paso del experimento sea reproducible, no como una alternativa recomendada para produccion. El repositorio ocupa 199,2 GB, dividido en cinco shards GGUF de hasta 45 GB, y requiere un build especifico de llama.cpp con soporte para DeepSeek-V4.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con poda de expertos; capas con enrutador `ffn_gate_inp`, expertos compartidos y expertos enrutados; componentes auxiliares `engram_embd`, `attn_compressor_*`, `indexer.*` |
| Parametros totales | 476.664.448.624 (metadatos del Hub, tras la poda a 192 expertos por capa) |
| Parametros activos | No disponible |
| Longitud de contexto | 32768 tokens (configuracion usada en las pruebas); contexto de entrenamiento del modelo base no disponible |
| Tipos de cuantizacion | UD-IQ2XS (expertos enrutados `ffn_gate_exps`/`ffn_up_exps` en IQ2_XS y `ffn_down_exps` en IQ2_S); `engram_embd` Q4_K; atencion y expertos compartidos Q6_K; enrutador, `attn_compressor_*` e `indexer.*` en BF16; `hc_*_fn` en F32; salida Q6_K; embeddings Q8_0 |
| Idiomas soportados | No disponible (la calibracion incluye ingles, chino, japones y C++) |
| Licencia | MIT |
| Formato de pesos | GGUF, dividido en 5 shards (`llama-gguf-split --split-max-size 45G`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 384 expertos por capa. Sobre el checkpoint V0 (UD-IQ2XS con requantizacion sin dithering) el autor aplica `prune_experts.py`, que recorta a lo largo del eje de expertos `ffn_{gate,up,down}_exps`, el enrutador `ffn_gate_inp` y los sesgos de seleccion `exp_probs_b(_vl)`, fijando `deepseek41.expert_count = 192`. Como llama.cpp solo admite un conteo global de expertos, todas las capas conservan sus propios top-192 y un experto podado nunca puede ser seleccionado.

Los rankings de importancia se obtuvieron con `llama-reap` sobre V0 usando conteo de enrutamiento y la puntuacion REAP (media de g_e·‖f_e‖ sobre tokens enrutados). Para esta variante V6c se empleo la calibracion `calib-codezh` (1,0 M de tokens: chats de programacion en chino generados con GLM-5.3 y codigo en 8 lenguajes), en lugar de la calibracion mixta `calib-all` (452k tokens: texto EN/zh, chats generados por V0, japones y C++). La imatrix antigua era mrfakename Q2_K sobre calib-mix con contexto 512; la nueva es V0 sobre calib-all con contexto 2048. No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional y completado de codigo, aunque con degradacion severa en esta variante podada.
- Soporte de plantilla de chat Jinja (`--jinja --chat-template-file deepseek-ai-DeepSeek-V4.1-Flash.jinja`).
- Razonamiento multi-paso mediante modo de pensamiento (etiquetas think), si bien en las pruebas los cuatro textos largos quedaron atrapados en ese modo.
- Capacidad multilingue parcial: la evaluacion incluye dominios wiki, japones, codigo (C++), codigo en chino y chat.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos de poda de expertos: el checkpoint permite verificar el pipeline `prune_experts.py` + `llama-reap` descrito en el informe de evaluacion y comparar rankings por conteo de enrutamiento frente a REAP.
- Investigacion sobre cuantizacion extrema (IQ2XS) en modelos MoE de gran tamano: sirve como referencia de los limites practicos de comprimir un modelo de ~477 mil millones de parametros a 199 GB.
- Evaluacion de degradacion por dominio: util para medir KLD, acuerdo top-1 y perplejidad frente a V0 en dominios concretos (codigo, wiki, japones, chat) usando `llama-perplexity --kl-divergence`.
- Pruebas de despliegue en hardware de consumo: permite validar configuraciones de llama.cpp con dos RTX 4090 de 48 GB, `-ts 48,52`, `-sm layer` y la tabla `engram_embd` en CPU o page cache.
- Estudio de fallos de generacion: analisis de bucles y de bloqueo en modo de pensamiento en respuestas largas, documentado por el autor.
- Referencia negativa para diseno de calibraciones: comparar `calib-codezh` frente a `calib-all` para entender por que una calibracion especializada en codigo en chino perjudica dominios como wiki y japones.
- No se recomienda su uso en produccion para atencion al cliente, generacion de codigo real ni tareas de matematicas, dado el resultado de HumanEval-zh (70,7 %) y los fallos documentados.

## Benchmarks y rendimiento

Resultados copiados del informe de evaluacion del autor (KLD y acuerdo top-1 frente a los logits de V0; contexto 2048, 16384 tokens por dominio):

| Version | Contenido | Tamano | KLD media | KLD 99 % | Top-1 | Q&A | Bucles | Veredicto |
|---|---|---|---|---|---|---|---|---|
| V6c | V0 podado a 192 por conteo de enrutamiento en codigo zh | 199 GB | 1,015 (all) | 7,62 | 69,1 % (all) | 2/4 en codigo+matematicas (fallo en "鸡兔") | Los 4 textos largos atrapados en modo think | HumanEval-zh 70,7 % |

Desglose por dominio (PPL / KLD / top-1):

| Version | code (C++) | codezh | wiki | ja | chat |
|---|---|---|---|---|---|
| V6c | 1,458 / 0,198 / 94,7 % | 1,910 / 0,069 / 93,1 % | 8,88 / 1,433 / 60,1 % | 123,8 / 2,458 / 28,0 % | 4,66 / 0,918 / 69,7 % |

Ajustes de evaluacion: KLD y top-1 con `llama-perplexity --kl-divergence`; Q&A con temperatura 0,6; HumanEval-zh en modo greedy, maximo 6000 tokens, cada segundo problema (82 problemas). No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, HumanEval en ingles) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 199,2 GB en 5 shards; el autor lo ejecuta en 2 x RTX 4090 de 48 GB con reparto `-ts 48,52` y la tabla `engram_embd` en CPU o page cache.
- GPU recomendadas: 2 x RTX 4090 48G (configuracion objetivo del autor). No hay datos para A100, H100 ni otras GPU.
- No cabe en una unica GPU de consumo.
- Opciones de despliegue: llama.cpp (build especifico de DeepSeek-V4.1 con el parche y binarios precompilados del repo `cliecy/DeepSeek-V4.1-Flash-1017-UD-IQ2XS-GGUF`), servidor `llama-server` con `-ngl 999 -fa on -sm layer -ts 48,52 -ot engram_embd.weight=CPU -lm none -lzm off -t 16 -c 32768 -np 1 --jinja`. No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-V6c-codezh-count192-IQ2XS (este) | 476.664.448.624 | 32768 (config. de prueba) | KLD media 1,015; top-1 69,1 %; HumanEval-zh 70,7 %; fallos en textos largos | MIT | GGUF en HF, 5 shards, 199,2 GB |
| DeepSeek-V4.1-Flash-1017-UD-IQ2XS (V0, `cliecy`) | No disponible | No disponible | Referencia de comparacion (logits base) | No disponible | GGUF en HF |
| DeepSeek-V4.1-Flash-1017 (base, `deepseek-ai`) | No disponible | No disponible | No disponible | No disponible | Modelo base en HF |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental: el propio autor lo describe como resultado negativo y recomienda leer primero el informe de evaluacion.
- Degradacion severa por dominio: PPL 123,8 y top-1 28,0 % en japones; PPL 8,88 y top-1 60,1 % en wiki; HumanEval-zh 70,7 %.
- Los cuatro textos largos de la evaluacion quedaron atrapados en modo de pensamiento (etiquetas think), con riesgo de bucles en generacion.
- Fallos en razonamiento matematico: 2 de 4 en codigo+matematicas, con el problema "鸡兔" resuelto incorrectamente.
- La poda por conteo de enrutamiento sobre calibracion de codigo en chino sesga el modelo hacia ese dominio y penaliza otros idiomas y tareas.
- Requiere un build modificado de llama.cpp; no funciona con versiones estandar.
- Riesgo de alucinacion no evaluado de forma especifica en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el estado experimental y la degradacion documentada desaconsejan su uso en produccion.
- No hay datos sobre sesgos conocidos ni sobre el entrenamiento del modelo base.

## Enlaces

- Repositorio del modelo: https://huggingface.co/cliecy/DeepSeek-V4.1-Flash-1017-V6c-codezh-count192-IQ2XS-GGUF
- Informe de evaluacion y datos: https://huggingface.co/datasets/cliecy/DeepSeek-V4.1-Flash-1017-pruning-eval
- Checkpoint V0 UD-IQ2XS (parche y binarios de llama.cpp): https://huggingface.co/cliecy/DeepSeek-V4.1-Flash-1017-UD-IQ2XS-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
