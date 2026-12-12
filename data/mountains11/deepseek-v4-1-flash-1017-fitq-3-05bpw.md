# mountains11/DeepSeek-V4.1-Flash-1017-FITQ-3.05bpw

## Resumen

DeepSeek-V4.1-Flash-1017-FITQ-3.05bpw es una cuantizacion del modelo multimodal DeepSeek-V4.1-Flash-1017 (desarrollado por DeepSeek) realizada por el usuario mountains11 mediante el formato FITQ 1.0. El resultado es un contenedor unico `model.fitq` de 472,86 GB que empaqueta el backbone cuantizado de 40 capas, la torre de vision nativa en BF16, un drafter especulativo DSpark en formato `packed4` y dos tablas Engram en int8. El objetivo es servir el modelo en hardware de gama alta pero no enterprise, como 4 GPU de 64 GiB (por ejemplo, CMP 170HX), 3 GPU de 96 GiB o 4 GPU de 80 GiB.

La relevancia de esta ficha radica en que demuestra un caso practico de cuantizacion agresiva a ~3,05 bits por peso sobre un modelo MoE multimodal de gran tamano, manteniendo una fidelidad alta frente al checkpoint original: 94,96 % de acuerdo en Top-1 y un incremento de perplejidad de solo +1,06 %. Es una alternativa para quienes necesitan desplegar un modelo de contexto hasta 1M tokens y capacidades de vision sin disponer de un cluster de H100.

La licencia es MIT, heredada del modelo base, y el formato de pesos es exclusivo de FITQ 1.0, por lo que requiere runtimes especificos (vLLM con loader FITQ o el repositorio Morrowmake/fitq). No es un modelo entrenado desde cero, sino una distribucion cuantizada del checkpoint de DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con MLA comprimida, torre de vision nativa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo MoE) |
| Longitud de contexto | hasta 1M tokens (KV MLA comprimida: ~6 KiB/token BF16, ~3 KiB/token FP8) |
| Tipos de cuantizacion | FITQ 1.0 a ~3,05 bits por peso promedio; mezcla de `t3` (expertos MoE enrutados), `t5` (atencion: `wo_a/b`, `wq_b`), `exact` (BF16: `wq_a`, `wkv`, `compressor`, `indexer`, `shared_experts`, `vision`), `packed4` (MTP/DSpark), `int8row` (tablas Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | contenedor unico FITQ 1.0 (`model.fitq`); requiere runtime FITQ (vLLM con loader `fitq` o Morrowmake/fitq) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con atencion MLA (Multi-head Latent Attention) comprimida, lo que permite ventanas de contexto de hasta 1M tokens con un coste de KV cache de aproximadamente 6 KiB/token en BF16 o 3 KiB/token en FP8. La cuantizacion FITQ 1.0 preserva la torre de vision en BF16 nativo (259 tensores) y aplica precisiones diferenciadas por tipo de tensor: `t3` para los expertos MoE enrutados, `t5` para las proyecciones de atencion (`wo_a/b`, `wq_b`), y precision exacta para `wq_a`, `wkv`, `compressor`, `indexer`, `shared_experts` y `vision`. Incorpora ademas un drafter especulativo DSpark en `packed4` para decodificacion especulativa con `k=7` y dos tablas Engram en int8 (capas 1 y 14) que se transmiten desde SSD o RAM del host.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card no detalla el proceso de entrenamiento original; solo describe el proceso de cuantizacion y evaluacion. La innovacion tecnica destacable de esta distribucion es el empaquetado autocontenido en un unico archivo FITQ, que evita los packs de shards delta en safetensors y facilita el despliegue con `--load-format fitq` en vLLM.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento y matematicas (parser de razonamiento `deepseek_v41` integrado en vLLM).
- Generacion de codigo y soporte de tool calling / function calling (`--enable-auto-tool-choice`, `--tool-call-parser deepseek_v41`).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, torre de vision nativa).
- Decodificacion especulativa DSpark con 7 tokens especulativos para acelerar la inferencia.
- Capacidades multilingues (la evaluacion held-out incluye un dominio "Multilingual" con 2.820 tokens puntuados, aunque no se detallan los idiomas).
- Soporte de agentes y razonamiento multi-paso mediante tool calling y parser de razonamiento.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, manteniendo el historial completo del cliente sin truncar, gracias a la KV MLA comprimida (~3-6 KiB/token).
- Generacion de codigo en produccion: soporta tool calling y parser de razonamiento, por lo que puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o refactorizacion asistida.
- Analisis de documentos largos con imagenes: al ser multimodal (image-text-to-text), puede procesar informes con graficos, capturas o diagramas junto con texto extenso en una sola ventana de contexto.
- Despliegue en infraestructura de gama alta no enterprise: el formato FITQ permite servir el modelo en 4 GPU de 64 GiB (CMP 170HX) o 3 GPU de 96 GiB, reduciendo el coste frente a clusters de H100.
- Asistentes de investigacion con reasoning: el parser `deepseek_v41` y el modo de razonamiento permiten tareas de analisis multi-paso, sintesis de literatura y respuesta a preguntas complejas.
- Automatizacion de tareas estructuradas: el dominio "Structured" de la evaluacion muestra 100 % de acuerdo Top-1, lo que lo hace adecuado para extraccion de datos, generacion de JSON y formularios.
- Servicio de inferencia con decodificacion especulativa: el drafter DSpark con `k=7` permite aumentar el throughput en despliegues vLLM con `--speculative-config`.

## Benchmarks y rendimiento

La model card reporta una evaluacion held-out frente al checkpoint original mediante `fitq.eval` (40 capas, 30.845 tensores, 11.269 tokens puntuados en 16 documentos de 6 dominios):

| Metrica | Resultado |
|---|---|
| Divergencia KL media forward | 0,036186 nats/token |
| Divergencia KL mediana por fila | 0,007727 nats/token |
| KL p95 / p99 | 0,166173 / 0,486792 nats/token |
| Acuerdo Top-1 con el original | 94,96 % |
| Top-1 original dentro del Top-5 FITQ | 99,81 % |
| Flips de alta confianza (prob. orig. ≥ 90 %) | 6 / 6.888 (0,0871 %) |
| Perplejidad (original → FITQ) | 3,0894 → 3,1220 (+1,06 %) |

Desglose por dominio:

| Dominio | Tokens puntuados | KL media (nats) | Top-1 | Top-5 | Flips HC (≥90 %) | Δ PPL |
|---|---:|---:|---:|---:|---:|---:|
| Tools | 445 | 0,0022 | 98,20 % | 100,00 % | 0 / 379 | +0,50 % |
| Structured | 209 | 0,0025 | 100,00 % | 100,00 % | 0 / 207 | -1,72 % |
| Math | 2.488 | 0,0062 | 97,27 % | 100,00 % | 0 / 1.501 | +0,34 % |
| Chat | 3.196 | 0,0186 | 96,06 % | 100,00 % | 0 / 2.017 | +0,29 % |
| Code | 2.111 | 0,0322 | 96,92 % | 99,95 % | 5 / 1.766 | +1,55 % |
| Multilingual | 2.820 | 0,0934 | 89,33 % | 99,29 % | 1 / 1.018 | +2,50 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; solo se reportan metricas de fidelidad frente al checkpoint original.

## Requisitos de hardware

- VRAM estimada: los pesos GPU ocupan ~202,1 GiB; las dos tablas Engram (~260 GB) se transmiten desde SSD o RAM del host, no residen en VRAM.
- Configuraciones probadas: 4× 64 GiB (CMP 170HX, `sm_80`, 180 W) en `PP=4, TP=1`; tambien soporta 3× 96 GiB, 4× 80 GiB o sistemas unificados de alta memoria.
- No cabe en GPU consumer individuales (RTX 4090, 24 GiB); requiere al menos 4 GPU de 64 GiB o equivalente.
- Opciones de despliegue: vLLM con loader FITQ (`--load-format fitq`), build especifico `Morrowmake/vllm-cmp170hx`, o runtime `Morrowmake/fitq`. Se recomienda `--enable-prefix-caching`, `--async-scheduling` y `--speculative-config '{"method":"dspark","num_speculative_tokens":7}'`.
- Latencia y throughput: no disponibles; la model card solo confirma que la configuracion se probo en vivo con DSpark `k=7`, vision nativa, parser de razonamiento y tool calling habilitados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-FITQ-3.05bpw (este) | no disponible (MoE) | 1M | MIT | FITQ 1.0 | Cuantizacion ~3,05 bpw, multimodal, DSpark |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible (MoE) | 1M | MIT | safetensors BF16 | Checkpoint original sin cuantizar; mayor huella de VRAM |
| Otras cuantizaciones del mismo base | no disponible | 1M | MIT | GGUF / safetensors delta | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre alternativas comparables de otros autores con datos de rendimiento verificables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a ~3,05 bpw introduce degradacion medible: +1,06 % de perplejidad global y hasta +2,50 % en el dominio multilingue, con 5 flips de alta confianza en Code.
- El error de cuantizacion de las tablas Engram int8 no esta incluido en las metricas KL reportadas (se evaluaron con lookup original en host), por lo que el rendimiento real en produccion puede diferir.
- El formato FITQ 1.0 es propietario y requiere runtimes especificos; no es compatible con llama.cpp, Ollama, TGI ni vLLM estandar sin el loader FITQ.
- Las tablas Engram (~260 GB) deben transmitirse desde SSD o RAM del host, lo que anade requisitos de almacenamiento y posible latencia.
- No se detallan los idiomas soportados ni los sesgos conocidos del modelo base.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de seguridad o sesgo en la informacion disponible.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo base y citar la atribucion correspondiente.
- El repositorio tiene solo 32 descargas y 0 likes, lo que indica validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/mountains11/DeepSeek-V4.1-Flash-1017-FITQ-3.05bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Runtime FITQ: https://github.com/Morrowmake/fitq
- Build vLLM para CMP 170HX: https://github.com/Morrowmake/vllm-cmp170hx
