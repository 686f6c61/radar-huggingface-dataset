# mountains11/DeepSeek-V4.1-Flash-1017-FITQ-3.05bpw

## Resumen

DeepSeek-V4.1-Flash-1017-FITQ-3.05bpw es una cuantizacion del checkpoint DeepSeek-V4.1-Flash-1017 (modelo base desarrollado por DeepSeek) publicada por el usuario mountains11 en Hugging Face. Se trata de un contenedor FITQ 1.0 autocontenido que comprime los pesos del modelo a una media de aproximadamente 3,05 bits por peso, con el objetivo de permitir el despliegue en configuraciones de GPU mucho mas modestas que las requeridas por el modelo original en BF16.

El modelo base es un transformer MoE multimodal (image-text-to-text) de 40 capas, con torre de vision nativa, atencion MLA con KV comprimida y un mecanismo de tablas Engram. La cuantizacion preserva la torre de vision en BF16, incluye un drafter especulativo DSpark empaquetado y mantiene las tablas Engram en int8row, lo que permite servir el modelo en 4 GPU de 64 GiB (por ejemplo, 4x NVIDIA CMP 170HX en pipeline parallel) o en 3x 96 GiB / 4x 80 GiB.

La relevancia de esta ficha es practica: demuestra que un modelo MoE multimodal de gran tamano puede ejecutarse en hardware de gama profesional con perdida de calidad medida y acotada (divergencia KL media de 0,036 nats/token y acuerdo top-1 del 94,96% respecto al original), gracias a un formato de cuantizacion especifico y a un runtime vLLM modificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), 40 capas, atencion MLA con KV comprimida, torre de vision nativa, tablas Engram |
| Parametros totales | no disponible (el modelo base no publica el recuento en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens (ventana compartida MLA KV; ~6 KiB/token en BF16, ~3 KiB/token en FP8) |
| Tipos de cuantizacion | FITQ 1.0 a ~3,05 bits por peso: expertos MoE `t3`, atencion `t5` (`wo_a/b`, `wq_b`), tensores `exact` (`wq_a`, `wkv`, `compressor`, `indexer`, `shared_experts`, `vision`), MTP `packed4`, tablas Engram `int8row` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor unico `model.fitq` (FITQ 1.0), 472,86 GB; pesos GPU ~202,1 GiB + tablas Engram ~260 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 40 capas. Incorpora atencion MLA (Multi-head Latent Attention) con compresion de la cache KV (aproximadamente 6 KiB por token en BF16 y 3 KiB por token en FP8), lo que hace viable una ventana de contexto de hasta 1M tokens. La torre de vision es nativa y se conserva en BF16 en la cuantizacion (259 tensores). Ademas, el modelo incluye tablas Engram en las capas 1 y 14, que en esta version se almacenan en formato `int8row` y se transmiten desde SSD NVMe o RAM del host.

La cuantizacion FITQ 1.0 aplica precisiones diferenciadas por tipo de tensor: los expertos enrutados del MoE se cuantizan a `t3`, la atencion a `t5`, y ciertos tensores criticos (`wq_a`, `wkv`, `compressor`, `indexer`, `shared_experts`, `vision`) se mantienen en precision exacta. El contenedor incluye tambien un drafter especulativo DSpark en `packed4` para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes y texto (pipeline image-text-to-text) mediante torre de vision nativa.
- Generacion de codigo, con soporte medido en la evaluacion (dominio Code con 2.111 tokens puntuados).
- Razonamiento matematico (dominio Math con 2.488 tokens puntuados).
- Tool calling / function calling: el quickstart habilita `--enable-auto-tool-choice` y `--tool-call-parser deepseek_v41`.
- Razonamiento multi-paso y agentes: parser de razonamiento `deepseek_v41` (etiquetas think) y decodificacion especulativa DSpark con `k=7`.
- Capacidades multilingues (dominio Multilingual evaluado con 2.820 tokens puntuados).
- Modo de razonamiento explicito mediante etiquetas think.
- Contexto largo de hasta 1M tokens.
- Prefix caching y scheduling asincrono en el runtime vLLM modificado.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a la cache KV comprimida MLA, lo que permite mantener historiales extensos sin agotar memoria.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD usando el parser `deepseek_v41` y el modo de razonamiento para tareas de refactorizacion o revision.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto, util para extraccion de datos estructurados.
- Razonamiento matematico asistido: el dominio Math muestra la menor degradacion por cuantizacion (KL 0,0062, delta PPL +0,34%), adecuado para tutoria o resolucion de problemas paso a paso.
- Despliegue en hardware de gama profesional: pensado para servir en 4x CMP 170HX (64 GiB), 3x 96 GiB o 4x 80 GiB, lo que permite ofrecer inferencia de un MoE multimodal grande sin clústeres de H100.
- Agentes autonomos con herramientas: la combinacion de tool calling, razonamiento multi-paso y decodificacion especulativa permite construir agentes que encadenan llamadas a APIs.
- Procesamiento multilingue a gran escala: aunque es el dominio con mayor degradacion (KL 0,0934, delta PPL +2,50%), sigue manteniendo un 99,29% de coincidencia top-5, util para traduccion o analisis de contenido en varios idiomas.
- Evaluacion e investigacion de cuantizacion: el contenedor incluye metricas detalladas de `fitq.eval`, lo que lo hace util como referencia para estudiar el impacto de la cuantizacion a ~3 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye una evaluacion de fidelidad de la cuantizacion frente al checkpoint original:

| Metrica | Resultado |
|---|---|
| Divergencia KL media (forward) | 0,036186 nats/token |
| Divergencia KL mediana por fila | 0,007727 nats/token |
| KL p95 / p99 | 0,166173 / 0,486792 nats/token |
| Acuerdo top-1 con el original | 94,96% |
| Top-1 original dentro del top-5 FITQ | 99,81% |
| Flips de alta confianza (prob. orig. >= 90%) | 6 / 6.888 (0,0871%) |
| Perplejidad (original -> FITQ) | 3,0894 -> 3,1220 (+1,06%) |

Desglose por dominio:

| Dominio | Tokens puntuados | KL media (nats) | Top-1 | Top-5 | Flips HC | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| Tools | 445 | 0,0022 | 98,20% | 100,00% | 0 / 379 | +0,50% |
| Structured | 209 | 0,0025 | 100,00% | 100,00% | 0 / 207 | -1,72% |
| Math | 2.488 | 0,0062 | 97,27% | 100,00% | 0 / 1.501 | +0,34% |
| Chat | 3.196 | 0,0186 | 96,06% | 100,00% | 0 / 2.017 | +0,29% |
| Code | 2.111 | 0,0322 | 96,92% | 99,95% | 5 / 1.766 | +1,55% |
| Multilingual | 2.820 | 0,0934 | 89,33% | 99,29% | 1 / 1.018 | +2,50% |

Nota: las tablas Engram del host se evaluaron mediante lookup original, por lo que el error de cuantizacion int8row de dichas tablas no esta incluido en las cifras de KL.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos GPU ~202,1 GiB repartidos en pipeline parallel; tablas Engram ~260 GB adicionales que se transmiten desde SSD NVMe o RAM del host (con cache de filas configurable, por ejemplo `VLLM_ENGRAM_ROW_CACHE_GIB=14`).
- Configuraciones validadas: 4x 64 GiB (probado en 4x NVIDIA CMP 170HX, `sm_80`, 180 W), 3x 96 GiB, 4x 80 GiB o sistemas unificados de alta memoria.
- GPU recomendadas: NVIDIA CMP 170HX (64 GiB) en `PP=4, TP=1`; tambien compatible con GPU de 80 GiB y 96 GiB. No cabe en GPU de consumo de 24 GB o 48 GB.
- Opciones de despliegue: vLLM con runtime FITQ (`morrowmake/vllm-cmp170hx:fitq`), usando `--load-format fitq`, `--pipeline-parallel-size 4`, `--tensor-parallel-size 1`, `--kv-cache-dtype bfloat16`, `--max-model-len 131072`, `--enable-prefix-caching`, `--async-scheduling` y decodificacion especulativa DSpark (`num_speculative_tokens=7`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | 1M | BF16 (safetensors) | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1017-FITQ-3.05bpw | no disponible | 1M | FITQ 1.0 ~3,05 bpw | MIT | Hugging Face (mountains11) |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estandar ni de otros modelos comparables en la informacion proporcionada; la comparativa se limita al modelo base y a esta cuantizacion.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: perplejidad +1,06% global, con mayor impacto en multilingue (+2,50% PPL) y codigo (+1,55% PPL).
- El error de cuantizacion de las tablas Engram int8row no esta incluido en las metricas de KL reportadas, por lo que la degradacion real en produccion podria ser ligeramente superior.
- Requiere un runtime vLLM modificado (`morrowmake/vllm-cmp170hx:fitq`); no es un checkpoint safetensors estandar y no funciona con vLLM upstream sin soporte FITQ.
- El contenedor pesa 472,86 GB y necesita almacenamiento NVMe rapido para las tablas Engram (~260 GB), lo que limita su despliegue en entornos con I/O lento.
- No cabe en GPU de consumo; requiere al menos 3x 96 GiB o 4x 64/80 GiB.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base en la informacion proporcionada.
- Licencia MIT, lo que permite uso comercial, pero conviene verificar la licencia del modelo base y de los componentes (DSpark, FITQ) por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (diciembre de 2026) sin validacion comunitaria amplia.
- Verificar la integridad del contenedor con `sha256sum -c model.fitq.sha256` antes de servir.

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/mountains11/DeepSeek-V4.1-Flash-1017-FITQ-3.05bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Runtime vLLM FITQ (Docker): `morrowmake/vllm-cmp170hx:fitq`
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
