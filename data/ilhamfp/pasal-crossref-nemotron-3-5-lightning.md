# ilhamfp/Pasal-CrossRef-Nemotron-3.5-Lightning

## Resumen

Pasal-CrossRef-Nemotron-3.5-Lightning es un adaptador LoRA PEFT de 53,2 MB entrenado sobre el modelo base NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, un transformer MoE de 30B parametros totales con 3B activos. Lo desarrolla ilhamfp como componente especializado para Pasal.id, una base de datos de 228.681 regulaciones indonesias, con el objetivo de extraer referencias cruzadas estatutarias y acciones legales operativas (mengubah, mencabut, menyatakan_tidak_berlaku, dasar_hukum, merujuk) a partir de texto legal en indonesio, con evidencia verbatim como fundamento.

El modelo resuelve un problema muy concreto: la extraccion estructurada de referencias entre articulos de normativa indonesia, tarea que en Pasal.id se cubria con expresiones regulares. El adaptador se entrena con dos etapas (SFT con r=32, alpha=64 y DPO balanceado con r=32, alpha=64, beta=0,1) y se empaqueta como un unico adaptador r=64, alpha=128 compatible con `transformers` + `peft` estandar, sin sidecars personalizados.

Es relevante ahora porque, segun la model card, supera ampliamente tanto a las heuristicas regex en produccion como a modelos mucho mayores en un benchmark de legislacion de 2026 no vista durante el entrenamiento, manteniendo cero olvido catastrofico en controles generales. Su licencia Apache 2.0 y su reducido tamano lo hacen facil de desplegar junto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE Nemotron-H; el base usa capas Mamba/conv1d segun los modulos objetivo del entrenamiento |
| Parametros totales | 53,2 MB de adaptador; el modelo base tiene 30B totales |
| Parametros activos | 3B en el modelo base (MoE, denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el base en BF16 |

## Arquitectura y entrenamiento

El adaptador se entrena sobre NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, un modelo MoE con 30B parametros totales y 3B activos. El entrenamiento se ejecuta con White Circle Halo 1.3.1 en una H200, con `ep=1` y `use_grouped_gemm: true`, en una ejecucion ininterrumpida de 81,3 minutos. Los modulos objetivo del LoRA son `q_proj`, `k_proj`, `v_proj`, `o_proj` e `in_proj`, evitando `conv1d` y el `out_proj` de Mamba para sortear el problema `peft#4254`.

El proceso consta de dos etapas: un SFT inicial (r=32, alpha=64, 2 epocas, lr=1e-4) y un DPO balanceado posterior (r=32, alpha=64, 1 epoca, lr=4e-6, beta=0,1). Ambas se apilan matematicamente en un unico adaptador r=64, alpha=128. Los datos de entrenamiento (`ilhamfp/PasalCrossRef-Train-ID`) estan estrictamente acotados a normativa de 2024 o anterior y no incluyen profesores Nemotron. La model card indica que debe usarse `enable_thinking=False` en `apply_chat_template` y conservar los sesgos nativos del router MoE preentrenado (no aplicar `router_balancing_biases.pt`), lo que aporta +3,78 pp en `dev_gold`.

## Capacidades

- Extraccion de referencias cruzadas estatutarias en indonesio con evidencia verbatim como fundamento.
- Clasificacion de acciones legales operativas: `mengubah`, `mencabut`, `menyatakan_tidak_berlaku`, `dasar_hukum`, `merujuk`.
- Salida en JSON estricto segun el system prompt de la model card.
- Generacion determinista recomendada (`do_sample=False`) para tareas de extraccion.
- Capacidades generales heredadas del modelo base Nemotron-3.5-Lightning, con cero regresion reportada en 100 controles generales (5 suites, 3 semillas).
- Soporte bilingue indonesio e ingles.
- Compatibilidad con el ecosistema `transformers` + `peft` estandar, incluyendo `merge_and_unload`.
- Capacidades de tool calling, agentes o vision del modelo base: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de referencias cruzadas en Pasal.id: el adaptador procesa texto de articulos y devuelve JSON con las referencias y su accion operativa, sustituyendo la regex `crossref.ts` que obtenia 21,86% en `test_gold`.
- Enriquecimiento de bases de datos normativas: generar enlaces fundamentados entre 228.681 regulaciones indonesias, con 2.470,1 enlaces validos por cada 1.000 documentos en la replicacion en vivo.
- Deteccion de derogaciones y modificaciones: identificar `mencabut` y `mengubah` para mantener el grafo normativo actualizado, con 236,5 enlaces operativos por 1.000 frente a 0 de la regex web.
- Escalado selectivo en pipelines legales: usar el adaptador como primer nivel (17,1% de casos duros escalados a DeepSeek-V4.1-Flash o GLM-5.4 via Nebius) para alcanzar 87-88% de acierto en `test_gold`.
- Auditoria de seguridad de enlaces: reducir enlaces inseguros un 78,1% y autovinculos falsos un 94,5% respecto a la linea base regex.
- Procesamiento de PDFs legales en vivo: extraccion sobre documentos descargados con Firecrawl, con 83,33% en `firecrawl_live` (n=48).
- Investigacion juridica asistida: alimentar asistentes que citan articulos concretos con evidencia verbatim, reduciendo alucinaciones de referencias.

## Benchmarks y rendimiento

Evaluacion con 3 semillas emparejadas en BF16 sobre legislacion indonesia de 2026 no vista:

| Sistema | test_gold (n=334) | Test SemEM | Test F1 | reserve (n=105) | firecrawl_live (n=48) | Combinado 487 |
|---|---:|---:|---:|---:|---:|---:|
| Regex web Pasal.id (`crossref.ts`) | 21,86% | 21,86% | 13,17% | 20,00% | 41,67% | 23,41% |
| Nemotron-3.5-Lightning 30B sin tocar | 27,94% | 29,84% | 39,93% | 24,76% | 30,56% | 27,52% |
| Nebius Nemotron-3.5-Super-VL 120B | 67,07% | 69,76% | 75,59% | 65,71% | 68,75% | 66,94% |
| Regex `upgraded_regex_v3` ajustada | 72,46% | 72,46% | 84,96% | 74,29% | 79,17% | 73,51% |
| Pasal-CrossRef (este adaptador) | 80,64% | 83,83% | 86,49% | 82,22% | 83,33% | 81,25% |
| Adaptador + DeepSeek-V4.1-Flash (17,1% duros) | 87,13% | 88,62% | 91,96% | 88,57% | 91,67% | no disponible |
| Adaptador + GLM-5.4 (17,1% duros) | 88,32% | 90,42% | 92,81% | 86,67% | 85,42% | no disponible |

Intervalos bootstrap por familia legal (301 familias, 5.000 remuestreos): +52,69 pp [+47,60; +57,62] frente al base; +13,57 pp [+8,41; +18,88] frente al Nemotron-3.5-Super-VL de 120B; +8,18 pp [+3,79; +12,54] frente a `upgraded_regex_v3`. Controles generales: 91,00% → 92,33% (+1,33 pp), sin regresion en 5 suites.

## Requisitos de hardware

- El adaptador pesa 53,2 MB, pero requiere cargar el modelo base de 30B en BF16, lo que implica aproximadamente 60 GB de VRAM en BF16.
- GPU recomendadas: H200 (usada en entrenamiento), A100 80 GB, H100 80 GB.
- No cabe en GPUs de consumo en BF16; requeriria cuantizacion del base (no documentada) para GPUs de 24 GB.
- Despliegue con `transformers` + `peft` estandar, con `merge_and_unload`; opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este adaptador.
- Generacion determinista (`do_sample=False`) con `max_new_tokens=1024`.
- Latencia y throughput: no disponibles; la model card solo menciona 81,3 minutos de entrenamiento en 1x H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | test_gold | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasal-CrossRef-Nemotron-3.5-Lightning | 30B (3B activos) + LoRA 53,2 MB | no disponible | 80,64% | Apache 2.0 | Hugging Face |
| Nemotron-3.5-Lightning 30B (base) | 30B (3B activos) | no disponible | 27,94% | no disponible | Hugging Face |
| Nemotron-3.5-Super-VL 120B (Nebius) | 120B | no disponible | 67,07% | no disponible | Nebius |
| Regex `upgraded_regex_v3` | no aplica | no aplica | 72,46% | no aplica | Interno Pasal.id |

## Limitaciones y advertencias

- Especializado exclusivamente en referencias cruzadas de normativa indonesia; su rendimiento fuera de ese dominio no esta evaluado.
- Requiere `enable_thinking=False` y conservar los sesgos del router preentrenado; ignorar estas instrucciones degrada el rendimiento.
- El benchmark es propio del autor (`PasalCrossRef-Bench-2026`) y no ha sido validado de forma independiente.
- Los datos de entrenamiento se limitan a normativa de 2024 o anterior; el comportamiento sobre reformas legislativas posteriores depende de la evaluacion del autor.
- Riesgo de alucinacion en referencias no presentes en el texto fuente, aunque el diseno exige evidencia verbatim.
- Sesgos conocidos: no disponibles.
- Uso comercial permitido por Apache 2.0, sin restricciones adicionales documentadas.
- Para produccion, la model card recomienda escalado selectivo a modelos mayores en el 17,1% de casos duros.

## Enlaces

- Hugging Face: https://huggingface.co/ilhamfp/Pasal-CrossRef-Nemotron-3.5-Lightning
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Explorer interactivo (487 articulos 2026): https://huggingface.co/spaces/ilhamfp/PasalCrossRef-Nemotron
- Checkpoint SFT etapa 1: `ilhamfp/Pasal-CrossRef-Nemotron-3.5-Lightning-SFT`
- Datos de entrenamiento: `ilhamfp/PasalCrossRef-Train-ID`
- Benchmark 2026: `ilhamfp/PasalCrossRef-Bench-2026`
- Pasal.id: https://pasal.id
- Imagen de entrenamiento: `public.ecr.aws/whitecircle/halo:hopper-1.3.1`
