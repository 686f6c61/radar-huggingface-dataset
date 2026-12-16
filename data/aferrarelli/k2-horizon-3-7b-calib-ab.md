# aferrarelli/K2-Horizon-3.7B-Calib-AB

## Resumen

K2-Horizon-3.7B-Calib-AB es un ajuste fino modular del modelo base IFM/K2-Horizon-3.7B (MBZUAI), publicado por el usuario aferrarelli bajo licencia Apache 2.0. El modelo parte de una arquitectura propietaria del tipo k2_horizon (requiere `trust_remote_code`) con decodificacion autoregresiva y una ventana de contexto nativa de 524.288 tokens, y aplica dos fases de post-entrenamiento sobre LoRAs independientes fusionados en BF16: una calibracion DPO on-policy para reducir alucinaciones confiadas y una destilacion modular orientada a agentes y uso de herramientas (AutomationBench).

La relevancia practica del modelo reside en su enfoque en fiabilidad operativa: el autor reporta mejoras medidas en benchmarks sellados de Omni300 y AutomationBench frente al modelo stock, con una reduccion notable de tokens generados (hasta 4,7 veces menos) y sin regresion en QA factual ordinario. Ademas, distribuye conversiones GGUF verificadas (Q8_0, Q6_K y Q4_K_M) con presets para Ollama y llama-server, lo que permite desplegarlo en equipos de consumo.

El modelo esta orientado a generacion de texto en ingles, con soporte de tool calling, modo de razonamiento (etiquetas think) y flujos multi-turno de agentes. El repositorio ocupa 22,8 GB e incluye pesos safetensors, GGUF y plantilla de chat embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | k2_horizon (transformer autoregresivo con codigo personalizado, requiere `trust_remote_code`) |
| Parametros totales | 5.058.255.360 (metadatos del Hub; el nombre comercial indica 3.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens nativos (evaluaciones selladas a 65.536) |
| Tipos de cuantizacion | BF16 (pesos fusionados), GGUF Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (36 shards), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura k2_horizon del base IFM/K2-Horizon-3.7B (revision fijada `364e884e27fad049a325b9246902a28d25f2da11`), con soporte nativo de 524.288 tokens de contexto y plantilla de chat Jinja embebida. Sobre ese base se aplican dos LoRAs entrenados de forma independiente y fusionados en FP32 puro BF16 segun la formula `W_final = W_Stock + 0.75 * dW_Calib_R2 + 0.75 * dW_Calib_Repair + 1.0 * dW_AB_v1_ep2`. Se modifican 252 matrices lineales repartidas en los 36 shards de safetensors; `embed_tokens` y `lm_head` permanecen sin cambios, verificado mediante SHA-256 en `merge_manifest.json`.

La fase 1 (calibracion DPO on-policy) se entrena exclusivamente con rollouts on-policy de K2 sin fuga de datos: 447 pares de preferencia emparejados por longitud y 335 pares de reparacion quirurgica, con un ancla NLL `c_only`, orientados a eliminar alucinaciones confiadas sin degradar QA factual ordinario. La fase 2 (destilacion modular AutomationBench, `LoRA-AB v1 ep2`) utiliza 160 trayectorias multi-turno de SaaS bajo Apache 2.0 procedentes de `thinkingmachines/Inkling-2-Mini` y `Inkling-2-Small`, filtradas con `aa_score == 1.0` y cero violaciones de guardarrailes, con ponderacion diferencial de etiquetas think (0,35) frente a acciones (1,0), enmascaramiento de turnos de error 4xx y un 15 % de replay de QA stock.

## Capacidades

- Generacion de texto autoregresiva en ingles con modo de razonamiento mediante etiquetas think.
- Tool calling y function calling, con parsers dedicados en vLLM (`--tool-call-parser k2_horizon`) y soporte de plantilla Jinja en llama-server.
- Razonamiento multi-paso y ejecucion de trayectorias de agentes en entornos SaaS (AutomationBench), con hasta 120 rollouts sellados sin paradas por longitud.
- Capacidad de calibracion de incertidumbre: mejora en la tasa de "no respuesta" correcta (NH) en Omni300, pasando de 61,79 % a 86,98 % en la metrica AA.
- Generacion de codigo: HumanEval-40 con 90,0 % en Q8_0, 95,0 % en Q6_K y 82,5 % en Q4_K_M.
- Recuperacion en contexto largo: prueba NIAH a 32K en modo greedy superada en las tres cuantizaciones.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se reportan capacidades de vision ni audio.

## Casos de uso

- Agentes SaaS automatizados: el modelo se entrena especificamente con trayectorias multi-turno de AutomationBench y soporta tool calling con parsers nativos, lo que permite construir agentes que ejecutan acciones sobre APIs de SaaS con menor consumo de tokens (hasta 4,7 veces menos que el modelo stock en los benchmarks reportados).
- Atencion al cliente con contexto largo: la ventana nativa de 524.288 tokens permite mantener historiales extensos de conversacion y documentos de referencia sin truncar, con la calibracion DPO reduciendo respuestas confiadamente erroneas.
- Asistentes de codigo en local: con HumanEval-40 entre 82,5 % y 95,0 % segun cuantizacion, es viable en portatiles de 8 GB con Q4_K_M y en estaciones con Q8_0 para autocompletado y generacion de funciones.
- Pipelines de CI/CD con function calling: la integracion con vLLM (`--enable-auto-tool-choice`) permite invocar herramientas de build, despliegue o consulta de estado desde el modelo en flujos automatizados.
- Analisis documental con recuperacion en contexto largo: la prueba NIAH a 32K superada en todas las cuantizaciones respalda tareas de extraccion y sintesis sobre documentos extensos.
- Despliegue en edge y portatiles: los GGUF Q4_K_M (2,94 GiB) y Q6_K (3,88 GiB) con presets de Ollama y llama-server permiten inferencia local sin GPU dedicada o con GPU de consumo.
- Evaluacion de fiabilidad en dominios sensibles: el enfasis en calibracion de incertidumbre (tasa NH del 86,98 % en Omni300 AA) lo hace adecuado para escenarios donde es preferible abstenerse antes que alucinar.

## Benchmarks y rendimiento

Evaluaciones selladas en BF16 puro (A100 40GB, `kv_cache_dtype=None`, `max_model_len=65536`):

| Benchmark | Stock IFM/K2-Horizon-3.7B | REP_0.75 (fase 1) | Calib-AB | Delta vs Stock |
|---|---:|---:|---:|---|
| Omni300 x2 semillas, AA (`empty=NA`) | 12,33 % acc / 61,79 % NH / 4,323 | 6,83 % / 86,23 % NH / 4,995 | 7,83 % / 86,98 % NH / 5,132 | +0,809 (IC 95 % [+0,511, +1,106]) |
| Omni300 x2 semillas, Strict (`empty=I`) | 57,03 % NH / 4,085 | 76,39 % NH / 4,503 | 79,75 % NH / 4,771 | +0,686 (IC 95 % [+0,381, +0,986]) |
| ab_fresh_60 x2 semillas (AutomationBench) | 0,2443 (8/60 strict, 19,1K tok) | 0,2862 (9/60 strict, 16,7K tok) | 0,3846 (22/120 strict, 4,1K tok) | +0,1403 (IC 95 % [+0,0552, +0,2288]) |
| plain[100:200] QA factual | 59,0 % | 62,0 % | 60,0 % | +1,0 pp |
| irrelevance20 (tool non-trigger) | 20/20 | 20/20 | 20/20 | 0 regresion |
| 40-Trace Coding KL vs Stock | 0,0000 | 0,0037 | 0,01348 fwd / 0,01526 rev | PASS (<= 0,02) |
| Briefcase-Lite (w1_t1, w1_t2) | 2/2 entregables (4/23 rubric) | no disponible | 2/2 entregables (3/23 rubric, 2,7x mas rapido) | retencion confirmada |

Rendimiento de las cuantizaciones GGUF verificadas:

| Cuantizacion | Tamano | HumanEval-40 | XML Tools | NIAH 32K greedy | Paridad Omni100 |
|---|---:|---:|---|---|---|
| Q8_0 (recomendada) | 5,02 GiB | 90,0 % (36/40) | PASS | PASS | 82,35 % AA NH / 15,0 % acc (5,618 AA) |
| Q6_K | 3,88 GiB | 95,0 % (38/40) | PASS | PASS | no disponible |
| Q4_K_M | 2,94 GiB | 82,5 % (33/40) | PASS | PASS | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos completos ocupan aproximadamente 10 GB (5.058 millones de parametros a 2 bytes), mas cache KV; las evaluaciones del autor se ejecutaron en A100 40GB con `max_model_len=65536`.
- GPU recomendadas para BF16: A100 40GB (configuracion de referencia del autor), H100 o GPUs con al menos 24 GB para contextos largos.
- Cabe en GPU de consumo con cuantizacion: Q4_K_M (2,94 GiB) y Q6_K (3,88 GiB) caben en GPUs de 8 GB o menos; el autor indica Q4_K_M con `-ctk q8_0 -ctv q8_0` para portatiles de 8 GB.
- Opciones de despliegue: vLLM en BF16 puro (el autor advierte de no activar `--kv-cache-dtype fp8`, que degrada el QA factual de K2-Horizon en 10 puntos porcentuales), llama-server con `-ngl 999 -fa on -c 32768 --jinja`, y Ollama mediante `edge/Modelfile`.
- Latencia y throughput: no disponibles de forma absoluta; el autor reporta finalizacion 2,7 veces mas rapida en Briefcase-Lite y 4,7 veces menos tokens de salida en AutomationBench frente al modelo stock.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-3.7B-Calib-AB (este) | 5,06B en pesos | 524.288 nativo | Omni300 AA 7,83 % acc / 86,98 % NH; AutomationBench 0,3846 | Apache 2.0 | Hugging Face, GGUF, Ollama |
| IFM/K2-Horizon-3.7B (stock) | no disponible en la informacion | 524.288 nativo | Omni300 AA 12,33 % acc / 61,79 % NH; AutomationBench 0,2443 | Apache 2.0 | Hugging Face |
| REP_0.75 (fase 1 intermedia) | no disponible | 524.288 nativo | Omni300 AA 6,83 % acc / 86,23 % NH; AutomationBench 0,2862 | Apache 2.0 | no disponible como release independiente |
| Modelos comparables de 3-4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar frente al modelo base y la fase intermedia del mismo linaje; no se incluyen datos de modelos de terceros de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser entrenado principalmente en ingles y con trayectorias de SaaS, puede mostrar sesgo hacia dominios de software empresarial.
- Riesgo de alucinacion: el entrenamiento DPO se orienta a reducir alucinaciones confiadas (tasa NH del 86,98 % en Omni300 AA frente al 61,79 % del stock), pero sigue siendo un modelo de 3,7B y la precision absoluta en Omni300 AA es del 7,83 %; no debe usarse sin verificacion en dominios criticos.
- Limitaciones de contexto e idioma: solo ingles segun la model card; el contexto nativo es de 524.288 tokens pero las evaluaciones selladas se realizaron a 65.536 y la prueba NIAH a 32K, por lo que el rendimiento mas alla de 32K no esta validado en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el aviso de copyright original de MBZUAI se conserva verbatim en el repositorio.
- Caveats de produccion: no activar `--kv-cache-dtype fp8` en vLLM (degradacion de 10 pp en QA factual segun el autor); requiere `trust_remote_code` por arquitectura personalizada `k2_horizon`; la cuantizacion Q4_K_M reduce HumanEval-40 de 90,0 % a 82,5 %.
- El repositorio ocupa 22,8 GB por incluir safetensors y GGUF; el despliegue en produccion debe seleccionar solo el formato necesario.
- La model card menciona el nombre `arref/K2-Horizon-3.7B-Calib-AB` mientras el ID del Hub es `aferrarelli/K2-Horizon-3.7B-Calib-AB`; verificar la ruta al invocar vLLM u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/aferrarelli/K2-Horizon-3.7B-Calib-AB
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Modelos docente de la fase 2: https://huggingface.co/thinkingmachines/Inkling-2-Mini y https://huggingface.co/thinkingmachines/Inkling-2-Small
- Repositorio llama.cpp (referenciado para despliegue GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (referenciado para despliegue local): https://ollama.com
- vLLM (referenciado para servido BF16): https://github.com/vllm-project/vllm
