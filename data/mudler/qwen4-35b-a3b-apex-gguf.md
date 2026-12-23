# mudler/Qwen4-35B-A3B-APEX-GGUF

## Resumen

Qwen4-35B-A3B-APEX-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un mixture-of-experts (MoE) multimodal desarrollado por Qwen (Alibaba) que acepta entrada de imagen y texto. La publica mudler, autor del proyecto LocalAI, bajo el marco de cuantizacion APEX, que asigna precision por rol de tensor y por capa en lugar de aplicar un unico formato a todos los pesos. El resultado son siete variantes que van de 26,22 GB (I-Mini) a 38,01 GB (Balanced e I-Balanced).

El modelo base tiene 56.376.690.560 parametros totales segun los metadatos del Hub, con 35B nominales en el nombre y 3B activos por token (nomenclatura A3B). Incluye un bloque de prediccion multi-token (MTP) empaquetado en `blk.40` que actua como drafter especulativo, y un proyector de vision F16 (`mmproj-Qwen4-35B-A3B-F16.gguf`, 0,90 GB) para el pipeline image-text-to-text.

Su relevancia practica es que permite ejecutar un MoE de 56B parametros totales en hardware de consumo o estaciones de trabajo con 32-48 GB de memoria, manteniendo capacidades de chat, codigo, tool calling y agentes. La model card advierte explicitamente de que son builds "unevaluated preview": solo se han hecho pruebas de humo, no benchmarks de calidad de tarea ni de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer multimodal con bloque MTP especulativo |
| Parametros totales | 56.376.690.560 (metadatos Hub) |
| Parametros activos | 3B (denominacion A3B; dato no detallado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF APEX por capa: Q5_K, IQ4_XS, Q3_K, IQ2_S; pins Q8_0 en tensores `nextn` y matrices de atencion/expertos del bloque 40; F16 en `blk.1.ple_conv1d.weight` |
| Idiomas soportados | no disponible (la evaluacion imatrix incluye dominio "non-English") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

Variantes publicadas y tamano (GB decimales):

| Tier | Tamano (GB) | Gate de capas intermedias |
|---|---:|---|
| Balanced | 38,01 | Q5_K |
| I-Balanced | 38,01 | Q5_K, imatrix-guided |
| Quality | 35,43 | IQ4_XS |
| I-Quality | 35,43 | IQ4_XS, imatrix-guided |
| Compact | 29,28 | Q3_K |
| I-Compact | 29,28 | Q3_K, imatrix-guided |
| I-Mini | 26,22 | IQ2_S, imatrix-guided |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con enrutamiento por token y capacidad de entrada de imagen. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Lo que si se documenta es la innovacion de esta publicacion: el esquema APEX, que asigna precision segun el rol del tensor y la capa, de modo que "Balanced" (38,01 GB) es mas grande que "Quality" (35,43 GB) porque sus expertos enrutados intermedios usan Q5_K en lugar de IQ4_XS.

Las variantes con prefijo `I-` incorporan estadisticas de calibracion imatrix de APEX v2. El bloque MTP `blk.40` no recibio cobertura de imatrix y las siete variantes conservan los seis tensores `nextn`, con las proyecciones `eh_proj`, `hc_head_down` y `hc_head_up` fijadas a Q8_0. Las builds `I-` excluyen `blk.1.ple_conv1d.weight` del uso de imatrix (no del GGUF): su forma de cuatro columnas cae a F16. La cuantizacion parte del GGUF BF16 de prithivMLmods, con inventario de tensores, metadatos de arquitectura y plantilla de chat verificados contra la conversion fuente; el proyector F16 se convirtio desde los pesos de vision upstream.

## Capacidades

- Generacion de texto conversacional con plantilla de chat Jinja (`--jinja`).
- Entrada de imagen y texto (pipeline image-text-to-text) mediante el proyector `mmproj-Qwen4-35B-A3B-F16.gguf`.
- Razonamiento y codigo: los dominios evaluados en la calibracion imatrix incluyen chat, codigo, matematicas, texto plano, tool use, agentic y web.
- Tool calling y function calling: hay dominios especificos de evaluacion "Tool calls" y "Agentic" en las mediciones KL.
- Decodificacion especulativa nativa con el drafter MTP empaquetado (`--spec-type draft-mtp` en llama-server).
- Capacidades multilingues: la evaluacion incluye un dominio "non-English", aunque no se detalla la lista de idiomas.
- Modo conversacional y endpoints compatibles (tag `endpoints_compatible`).

## Casos de uso

- Asistente multimodal en local: combinando el GGUF Compact (29,28 GB) con el proyector F16 (0,90 GB) se puede describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas sin enviar datos a la nube, usando `llama-mtmd-cli` o `llama-server`.
- Atencion al cliente automatizada: las variantes I-Quality e I-Balanced estan calibradas especificamente para texto con plantilla de chat (KL de 63,2 en I-Quality frente a 70,8 en v1.3, mejora significativa al 95%), lo que las hace adecuadas para conversaciones multi-turno.
- Generacion de codigo en produccion: el dominio "Code" se evaluo en I-Compact (KL 169,3) e I-Mini (KL 312,5, mejora del 8,4% frente a v1.3), por lo que I-Compact es la opcion razonable para autocompletado y revision de codigo en pipelines de CI/CD.
- Agentes con tool calling: el dominio "Agentic" de I-Compact mejora un 3,3% (342,5 frente a 354,1) y el de I-Mini un 4,9% (563,6 frente a 592,6), ambos significativos; util para orquestacion de herramientas y razonamiento multi-paso.
- Despliegue en estacion de trabajo con DGX Spark: el autor indica que su hardware local (122 GB de memoria unificada) es suficiente para MoEs de 30-50B, por lo que las siete variantes caben con contexto amplio y buffers.
- Servidor de inferencia con decodificacion especulativa: `llama-server -m <tier> --jinja --spec-type draft-mtp` aprovecha el bloque MTP para reducir latencia en generacion autoregresiva.
- Procesamiento de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos combinando el proyector de vision con un tier Quality o Balanced para mayor fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card lo declara explicitamente: "Unevaluated preview", sin resultados de perplejidad, calidad de tarea ni velocidad comparativa.

Lo unico publicado son mediciones de divergencia KL frente al modelo BF16 sobre texto retenido no usado en calibracion, en unidades KL x 1000 (menor es mejor), comparando la calibracion APEX v2 con la anterior v1.3. Se midieron sobre builds de estudio, no sobre los ficheros publicados:

| Tier | Dominio | v1.3 | v2 | Cambio | Significativo al 95% |
|---|---|---:|---:|---:|---|
| I-Quality | Texto plano | 34,1 | 33,9 | -0,5% | No |
| I-Quality | Chat | 70,8 | 63,2 | -10,8% | Si |
| I-Quality | Tool calls | 462,4 | 455,2 | -1,6% | No |
| I-Compact | Texto plano | 83,2 | 83,0 | -0,2% | No |
| I-Compact | Chat | 136,7 | 139,1 | +1,8% | No |
| I-Compact | Code | 166,1 | 169,3 | +1,9% | No |
| I-Compact | Tool calls | 712,5 | 688,9 | -3,3% | No |
| I-Compact | Agentic | 354,1 | 342,5 | -3,3% | Si, marginal |
| I-Mini | Texto plano | 190,5 | 189,9 | -0,3% | No |
| I-Mini | Chat | 260,1 | 244,6 | -5,9% | Si |
| I-Mini | Code | 341,1 | 312,5 | -8,4% | Si |
| I-Mini | Tool calls | 1202,5 | 1078,8 | -10,3% | Si |
| I-Mini | Agentic | 592,6 | 563,6 | -4,9% | Si |

Notas metodologicas de la model card: "Plain text" es la media de seis dominios sin plantilla de chat; el resto usa plantilla de chat con 37 a 79 chunks de 512 tokens por fila. La significancia proviene de bootstrap emparejado por chunks, sin correccion por comparaciones multiples. I-Quality no se midio en code ni agentic, e I-Balanced no se midio. Las builds medidas usaron llama.cpp `59b716523` (los ficheros `I-` publicados usan `0c8a9726c`) y mantenian 22 tensores pequenos `indexer` en BF16 donde los publicados usan F16.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: segun el tier, entre 26,22 GB (I-Mini) y 38,01 GB (Balanced e I-Balanced) solo para pesos; hay que sumar contexto, buffers y, si se usa vision, 0,90 GB del proyector F16.
- GPU recomendadas: el autor indica que su equipo local es una NVIDIA DGX Spark (122 GB de memoria unificada), suficiente para MoEs de 30-50B; las cuantizaciones de modelos de 200B+ requieren H100/H200/Blackwell alquilados.
- Cabe en GPU de consumo: las variantes Compact (29,28 GB) e I-Mini (26,22 GB) pueden caber en RTX 4090 (24 GB) solo con offload parcial a RAM o contextos muy reducidos; para carga completa en GPU de consumo se necesita hardware con 32 GB o mas (por ejemplo, RTX 5090 o estaciones con memoria unificada).
- Opciones de despliegue: llama.cpp (revision verificada `59b716523` para los tiers no-`I-`), `llama-cli`, `llama-server` con `--jinja --spec-type draft-mtp`, `llama-mtmd-cli` con `--mmproj` para imagen. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card indica que no hay resultados comparativos de velocidad; la decodificacion especulativa via MTP esta soportada pero sin cifras publicadas.
- Tamano total del repo: 798,3 GB (incluye todas las variantes y ficheros auxiliares); hay que descargar solo un tier de lenguaje mas el proyector si se usa vision.

## Comparativa con modelos similares

No hay datos de benchmarks de tarea que permitan una comparativa de rendimiento fiable con otros modelos. La comparativa se limita a datos estructurales disponibles:

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-APEX-GGUF (este) | 56,38B | 3B | no disponible | Apache 2.0 | GGUF cuantizado |
| Qwen/Qwen4-35B-A3B (base) | 56,38B | 3B | no disponible | no disponible en la informacion | BF16 (upstream) |
| prithivMLmods/Qwen4-35B-A3B-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF BF16 (fuente de esta cuantizacion) |

No se dispone de datos de modelos comparables de otros fabricantes (por ejemplo, MoEs de tamano similar) en la informacion proporcionada, por lo que no se puede establecer comparacion de rendimiento, contexto ni calidad.

## Limitaciones y advertencias

- Build "unevaluated preview": solo se han hecho pruebas de humo. No hay resultados de perplejidad, calidad de tarea ni velocidad comparativa; los unicos datos son las mediciones KL de la calibracion imatrix, tomadas sobre builds de estudio y no sobre los ficheros publicados.
- Los nombres de tier no son rankings de calidad. "Balanced" es mas grande que "Quality" por diseno (Q5_K frente a IQ4_XS en expertos intermedios).
- I-Mini (IQ2_S) presenta divergencias KL altas en tool calls (1078,8) y agentic (563,6) frente a BF16; no es recomendable para flujos de agentes o function calling criticos.
- El bloque MTP `blk.40` no tiene cobertura de imatrix; los tensores `nextn` se fijan a Q8_0 por seguridad, lo que anade algo de tamano.
- La cuantizacion solo se verifico con llama.cpp `59b716523` para los tiers no-`I-`; builds anteriores no estan verificadas. Los ficheros `I-` publicados usan `0c8a9726c`, distinta de la revision de las mediciones.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al ser una cuantizacion de un modelo base, hereda los sesgos del modelo original Qwen4-35B-A3B, no documentados aqui.
- Longitud de contexto e idiomas soportados no disponibles; la evaluacion incluye un dominio "non-English" pero no se detalla cobertura linguistica.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B (no disponible en la informacion) antes de desplegar en produccion.
- El repo pesa 798,3 GB en total; descargar solo un tier de lenguaje (26-38 GB) mas el proyector F16 si se necesita vision.
- Las mediciones KL no estan corregidas por comparaciones multiples y algunas filas tienen solo 37-79 chunks de 512 tokens, por lo que la significancia estadistica debe interpretarse con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mudler/Qwen4-35B-A3B-APEX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF BF16 fuente de la cuantizacion: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF
- Proyecto LocalAI: https://github.com/mudler/LocalAI
- Proyecto APEX: https://github.com/localai-org/apex-quant
- Revision de llama.cpp verificada: https://github.com/ggml-org/llama.cpp/commit/59b716523f1ba73be12a9f0f51eb4c072b7fa523
- Patreon del autor: https://www.patreon.com/cw/mudler
- Buy Me a Coffee del autor: https://www.buymeacoffee.com/mudler
- GitHub Sponsors del autor: https://github.com/sponsors/mudler
