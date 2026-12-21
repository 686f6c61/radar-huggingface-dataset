# cliecy/DeepSeek-V4.1-Flash-1214-EXL3-2.73bpw-2xRTXPRO6000

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.73bpw-2xRTXPRO6000 es una cuantizacion comunitaria del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario cliecy. Se trata de un modelo de tipo mixture-of-experts (MoE) con 209.490.253.282 parametros totales segun los metadatos del Hub, cuantizado a 2,729 bits por peso (bpw) mediante la tecnica Smart-YAQA Balanced-RD sobre el formato EXL3 de ExLlamaV3. El objetivo declarado es ejecutar el modelo con su ventana completa de 1M tokens en dos GPU RTX PRO 6000 Blackwell Max-Q de 96 GB cada una, sin Docker, sin privilegios de root y sin compilacion.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente: cuantizaciones extremadamente agresivas (2-3 bits) de modelos MoE de gran escala que, mediante asignacion por capas de precision mixta, consiguen mantener la calidad cercana al modelo original en FP8 mientras reducen el espacio en disco a unos 313,5 GB y el consumo de VRAM a unos 90,8 GiB en reposo por GPU. El autor reporta metricas de divergencia KL frente a la version oficial FP8 y cifras de rendimiento medidas en el hardware objetivo.

El modelo conserva la arquitectura y las capacidades del base (razonamiento, generacion de codigo, tool calling, vision y contexto de 1M tokens), pero la cuantizacion introduce limitaciones propias que deben evaluarse antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41), con atencion MLA, expertos enrutados y expertos compartidos |
| Parametros totales | 209.490.253.282 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | EXL3 3-bit (expertos calientes en VRAM), EXL3 2-bit (expertos frios en RAM), INT4 Engram, BF16/FP8 nativo en capas no enrutadas |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (48 shards, 190.549 tensores), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con atencion MLA (multi-head latent attention), expertos compartidos y 384 expertos enrutados por capa MoE. La cuantizacion aplica una asignacion de tasa-distorsion balanceada por capa (`plan-rd-cold2.json`): cada capa MoE conserva un minimo estricto de 240 expertos calientes en 3-bit dentro de la VRAM de la GPU (al menos 320/384 en las capas estructurales de anclaje L00-L03 y L36-L39), y el presupuesto restante se reparte hasta un total de 11.200 expertos calientes en 3-bit segun el error cuadratico medio normalizado de la salida SwiGLU. Los 4.160 expertos frios restantes residen en RAM del host fijada (pinned) a 2-bit EXL3 (unos 34,5 GiB) y se sirven mediante una cache LRU de 512 slots en GPU. Las capas no enrutadas (atencion MLA, expertos compartidos, normas, embeddings y cabeza LM) permanecen en BF16/FP8 nativo.

Segun el autor, el 88,0% de las activaciones de expertos enrutados impactan directamente en VRAM a 3-bit (el peor caso por capa es del 76,8%), cerrando el 97,5% de la brecha de tasa-distorsion entre 2 y 3 bits (100,0% en L36-L39). El modelo incorpora ademas un drafter DSpark K=5 cuantizado a 3-bit EXL3 para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento, con parser de razonamiento `deepseek_v41` expuesto en la API compatible con OpenAI.
- Generacion de codigo y matematicas, segun las capacidades del modelo base.
- Entrada de vision (vision input) habilitada en el servidor servido por `run.sh`.
- Tool calling y function calling a traves de la API OpenAI-compatible.
- Razonamiento multi-paso y soporte de agentes.
- Contexto de 1M tokens, con presets que ajustan el numero de secuencias concurrentes (16 en `balanced`, 4 en `latency`, 32 con 256K de contexto en `throughput`).
- Decodificacion especulativa DSpark K=5 activada por defecto.
- Capacidades multilingues: no disponible (el modelo base no detalla idiomas en la informacion proporcionada).

## Casos de uso

- Analisis de repositorios de codigo de gran tamano: la ventana de 1M tokens permite cargar varios ficheros o un monorepo pequeno en una sola peticion y pedir refactorizaciones, revisiones o explicaciones sin trocear el contexto. Es adecuado porque el modelo base esta orientado a codigo y la cuantizacion conserva el 95,18% de Top-1 frente a FP8 en el dominio Code.
- Agentes autonomos de desarrollo: el soporte de tool calling y el parser de razonamiento permiten encadenar pasos de planificacion y ejecucion de herramientas en un bucle de agente. La cuantizacion reporta una divergencia KL de 0,00882 en el dominio Agentic (Top-1 98,18%), lo que sugiere que el comportamiento agentico se preserva bien.
- Asistencia sobre documentos extensos: informes tecnicos, contratos o expedientes de cientos de miles de tokens pueden procesarse de una vez gracias al contexto de 1M y a un prefill medido de 10.800-11.039 tok/s en prompts de 13K-52K.
- Servicio de chat con concurrencia moderada: con el preset `balanced` (16 secuencias) y una decodificacion agregada medida de 280,3 tok/s a c=16, el modelo puede atender un equipo interno o una demo publica con latencias aceptables.
- Evaluacion de modelos y benchmarking: la infraestructura de servidor OpenAI-compatible y los presets de latencia o throughput facilitan comparar variantes de cuantizacion o medir el impacto de la decodificacion especulativa.
- Investigacion sobre cuantizacion extrema de MoE: el repositorio publica el pipeline de cuantizacion, los scripts y los planes de asignacion, lo que permite reproducir o adaptar la tecnica Smart-YAQA Balanced-RD a otros modelos.
- Generacion de codigo en pipelines de CI/CD: el servidor expone una API OpenAI-compatible que puede integrarse en herramientas de revision automatica o generacion de tests, siempre que se acepte el coste de hardware descrito.

## Benchmarks y rendimiento

El autor publica metricas medidas en 2x RTX PRO 6000 Blackwell con 245 GiB de RAM:

| Metrica | Resultado medido |
|---|---|
| Decodificacion en un solo flujo (c=1) | 143,4 tok/s (corto, TTFT 0,14 s, DSpark 7,22 tok/step); 90,7 tok/s (13K); 80,3 tok/s (46K) |
| Decodificacion concurrente agregada | 194,8 tok/s (c=4); 233,4 tok/s (c=8); 280,3 tok/s (c=16); 152,0 tok/s (13K c=4) |
| Prefill | 10.800-11.039 tok/s (prompts de 13K-52K) |
| KL retenida frente a FP8 oficial (49.152 posiciones/dominio) | Agentic: 0,00882 (Top-1 98,18%, delta PPL +0,11%); Code: 0,03844 (95,18%); Neutral: 0,05820 (92,41%) |
| Huella de memoria | VRAM 90,8 GiB en reposo / 94,95 GiB pico por GPU; RAM del host 160,4 / 245 GiB pico (84,6 GiB libres) |
| Huella en disco | 291,9 GiB (313,4 GB, 48 shards safetensors, 190.549 tensores) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son metricas de eficiencia y de fidelidad de la cuantizacion, no de calidad de tarea.

## Requisitos de hardware

- VRAM: aproximadamente 90,8 GiB en reposo y 94,95 GiB en pico por GPU, segun el autor; el modelo esta disenado para 2 GPU de 96 GB.
- GPU recomendadas: 2x RTX PRO 6000 Blackwell Max-Q (96 GB cada una, PCIe). El runtime comprueba explicitamente GPUs `sm_120` (Blackwell).
- RAM del host: 245 GiB recomendados; el autor reporta 160,4 GiB en pico y 84,6 GiB libres con 245 GiB instalados.
- Almacenamiento: unos 291,9 GiB para los pesos, mas unos 30 GB para el runtime rootless en `~/.cache/dsv41-1214`.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) por el tamano del modelo y de la VRAM requerida.
- Despliegue: el repositorio incluye `run.sh`, que prepara un runtime rootless con vLLM (`vllm/vllm-openai` fijado por digest via `crane`) y un overlay `sm_120` con vllm-exl3 y ExLlamaV3, y sirve una API OpenAI-compatible en `http://127.0.0.1:8000/v1`. Se menciona tambien compatibilidad con vLLM en las etiquetas, pero el flujo documentado es el script.
- Latencia y throughput: ver la tabla de benchmarks (TTFT 0,14 s en prompt corto; 80-143 tok/s en decodificacion de un flujo; 280,3 tok/s agregados a c=16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 209.490.253.282 | 1M | FP8/BF16 oficial | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-EXL3-2.73bpw-2xRTXPRO6000 | 209.490.253.282 | 1M | EXL3 3-bit/2-bit mixta (2,729 bpw) | MIT | Hugging Face (cliecy) |
| Alternativas de cuantizacion del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otras cuantizaciones o modelos comparables de la misma categoria en la informacion proporcionada. La comparativa natural es frente al modelo base oficial FP8: la cuantizacion reduce el espacio en disco a 313,4 GB y permite ejecutar en 2 GPU de 96 GB, a cambio de una divergencia KL medida de 0,00882-0,05820 segun dominio.

## Limitaciones y advertencias

- La cuantizacion a 2,729 bpw introduce perdida de calidad medible: la divergencia KL frente a FP8 es de 0,00882 en Agentic, 0,03844 en Code y 0,05820 en Neutral, con Top-1 de 92,41% en el dominio Neutral. No es equivalente al modelo oficial.
- Los 4.160 expertos frios residen en RAM del host y se sirven mediante una cache LRU de 512 slots; esto puede introducir latencia adicional en cargas que activen expertos frios con frecuencia.
- El runtime esta atado a GPUs Blackwell `sm_120` y a un overlay especifico; no es portable a otras arquitecturas sin trabajo adicional.
- Requiere 245 GiB de RAM del host y unos 292 GiB de disco, lo que limita su despliegue a estaciones o servidores de gama alta.
- Las variables de entorno `EXL3_HOST_CACHE_HOT=0` y `EXL3_HOST_THP=0` deben mantenerse en sus valores por defecto; cambiarlas puede degradar el rendimiento o provocar fallos con `systemd-oomd`.
- El servidor depende de vllm-exl3 (AGPL-3.0-only) y de una imagen de vLLM fijada por digest; conviene revisar las obligaciones de la AGPL si se redistribuye el servicio.
- No se han publicado benchmarks estandar de calidad de tarea (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; son los inherentes al modelo base.
- La licencia MIT del modelo base se hereda, pero el stack de servicio incluye componentes con licencias distintas (AGPL-3.0-only para vllm-exl3).

## Enlaces

- Hugging Face: https://huggingface.co/cliecy/DeepSeek-V4.1-Flash-1214-EXL3-2.73bpw-2xRTXPRO6000
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio GitHub del autor: https://github.com/cliecy/DeepSeek-V4.1-Flash-2xRTXPRO6000
- ExLlamaV3: no disponible (enlace no incluido en la informacion proporcionada)
- vLLM: no disponible (enlace no incluido en la informacion proporcionada)
