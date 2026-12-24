# ada-ai-org/swissai-apertus-v1p5-8b-turbo-o3

## Resumen

swissai-apertus-v1p5-8b-turbo-o3 es un checkpoint del modelo Apertus-v1.5-8B de Swiss AI, publicado por ada-ai-org, optimizado para inferencia de alta velocidad en GPU de consumo. Se trata de una variante "Tier 3" (Minittron balanceado) obtenida mediante poda de anchura de la FFN (de 21504 a 16384 neuronas, -23.8%), cuantizacion GPTQ W4A16 en formato Marlin (group_size=128, simetrica, 192 capas cuantizadas) y un proceso de recuperacion por destilacion (KD-healing) con LoRA r=96 durante 2000 pasos.

El checkpoint se distribuye como un paquete autocontenido que incluye los pesos objetivo W4A16 Marlin, el tokenizador y plantilla de chat completos, y dos drafters EAGLE-3 afinados (uno orientado a maxima velocidad pico y otro a menor latencia sostenida) para decodificacion especulativa. Su relevancia actual radica en ofrecer el modelo base de 8B cuantizado a 4 bits con una perdida de calidad controlada (PPL 5.3347 frente a 4.5705 del BF16 denso original) y un rendimiento de generacion de hasta ~331 tok/s sostenidos y ~614.8 tok/s pico en una unica RTX 3090.

La libreria de ejecucion es `rill-flow`, y el modelo esta licenciado bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de swiss-ai/Apertus-v1.5-8B), con poda de anchura FFN (21504 -> 16384) |
| Parametros totales | ~2.33B en el checkpoint cuantizado W4A16 (repo de 6.5 GB); modelo base nominal de 8B con FFN reducida |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la model card no especifica; la etiqueta "Tier 3 Balanced Minitron 16K" sugiere 16K, dato no confirmado en el texto) |
| Tipos de cuantizacion | W4A16 GPTQ Marlin (group_size=128, simetrica, 192 capas cuantizadas); sin cuantizar (BF16) disponible como base |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) + config.json + quant_layers.json; drafters en subdirectorios `drafter/` y `drafter_soft8/` |

## Arquitectura y entrenamiento

El modelo parte de swiss-ai/Apertus-v1.5-8B, un transformer denso de 8B. Sobre el se aplica una poda estructural de anchura en la FFN (de 21504 a 16384 neuronas, -23.8% de reduccion), seguida de un proceso de recuperacion por destilacion de conocimiento (KD-healing) mediante LoRA con r=96 y alpha=192 durante 2000 pasos, con 95K tokens de destilacion. Posteriormente se aplica cuantizacion GPTQ "noact" en formato W4A16 Marlin con group_size=128 y modo simetrico sobre 192 capas.

Los resultados de calidad documentados con 7,909 tokens de evaluacion muestran: PPL 4.5705 en BF16 denso de referencia, 7.9740 tras la poda inicial (step 0), 5.1639 tras el KD-healing (step 2000) y 5.3347 tras la cuantizacion W4A16 GPTQ Marlin. El acuerdo top-1 frente al BF16 denso pasa de 0.7074 (poda) a 0.7996 (sanado) y 0.7819 (cuantizado). La cuantizacion GPTQ reduce el MSE medio 8.0x respecto a RTN (0.0874 frente a 0.7011).

El paquete incluye dos drafters EAGLE-3 afinados por destilacion (OPD) para decodificacion especulativa: `drafter/` (v14_bn1_opd_hass/final, maximo pico 614.8 tok/s y tau=2.602) y `drafter_soft8/` (v14_bn1_hass_soft8_kl_tv_tau/step_1000, mejor latencia sostenida 7.665 ms y 330.7 tok/s estables).

## Capacidades

- Generacion de texto autoregresiva en pipeline `text-generation` y modo conversacional.
- Decodificacion especulativa con EAGLE-3 (drafters incluidos en el repo), con configuracion de arbol `16:6:3:4 gr=0` y `16:5:3:4 gr=1`.
- Pensado para ejecucion en GPU de consumo mediante kernels Marlin W4A16 y head cuantizado (head64).
- Capacidades de codigo, matematicas y prosa general evaluadas en las suites "General 10p" y "Ceiling 5p" de la model card (sin desglose por tarea).
- Soporte de plantilla de chat (`chat_template.jinja`) y tokenizador completo.
- No se documentan tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de codigo en local: el modelo cuantizado a W4A16 cabe en GPUs de consumo y, con la configuracion de reranking global activada (`RILL_FLOW_EAGLE3_GLOBAL_RERANK=1`) recomendada por el autor para codigo y matematicas, alcanza ~300-450 tok/s sostenidos, adecuado para autocompletado e integracion en editores.
- Asistentes conversacionales en produccion: la plantilla de chat y el pipeline conversacional permiten desplegar un chatbot multi-turno en una unica GPU de consumo (RTX 3090 equivale a tier de referencia), con latencia de decodificacion documentada de ~7.7 ms por paso.
- Procesamiento batch de texto a gran escala: 330-454 tok/s sostenidos en una RTX 3090 permiten generar grandes volumenes de texto en entornos con presupuesto limitado de hardware.
- Servicios de inferencia con vLLM/TGI: al ser un transformer denso con pesos safetensors y cuantizacion W4A16, puede servirse con motores estandar; la cuantizacion reduce el consumo de memoria a ~2.33B parametros efectivos en pesos de 4 bits.
- Investigacion sobre compresion de modelos: el repo documenta sistematicamente el pipeline de poda + KD-healing + GPTQ, util como referencia reproducible para estudiar trade-offs calidad/velocidad (familia -o1 a -o4).
- Evaluacion comparativa de decodificacion especulativa: los drafters EAGLE-3 incluidos y las metricas tau (2.555-3.646) permiten experimentar con configuraciones de arbol y reranking sobre un modelo de 8B en una sola GPU.
- Despliegue en entornos con restricciones de VRAM: los pesos W4A16 permiten ejecutar un modelo de la clase 8B en GPUs consumer de gama media/alta sin necesidad de cuantizacion adicional en tiempo de ejecucion.

## Benchmarks y rendimiento

Resultados de calidad (7,909 tokens de evaluacion):

| Etapa | PPL | top1_agree vs BF16 denso |
|---|---:|---:|
| Denso BF16 base | 4.5705 | 1.0000 |
| Poda BF16 (step 0) | 7.9740 | 0.7074 |
| Sanado BF16 (step 2000) | 5.1639 | 0.7996 |
| W4A16 GPTQ Marlin | 5.3347 | 0.7819 |

Rendimiento (1x RTX 3090, B=1, `Rill-wt-spec-cg @ 439314eae`, head64):

| Suite | Config de arbol | Drafter | E2E tok/s | Estable tok/s | Pico tok/s | tau | decode_wall |
|---|---|---|---:|---:|---:|---:|---:|
| General 10p | 16:6:3:4 gr=0 | drafter_soft8/ | 297.9 | 330.7 | 553.5 | 2.555 | 7.665 ms |
| General 10p | 16:6:3:4 gr=0 | drafter/ | 293.6 | 326.3 | 599.4 | 2.602 | 7.910 ms |
| Ceiling 5p | 16:5:3:4 gr=1 | drafter/ | 396.3 | 454.7 | 614.8 | 3.646 | 7.975 ms |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos W4A16 ocupan ~2.33B parametros en 4 bits (~1.2-1.5 GB de pesos efectivos), mas overhead de kernels Marlin, KV cache y drafters EAGLE-3; repo de 6.5 GB en disco. Cabe con holgura en GPUs de familia RTX 3090 (24 GB) y, previsiblemente, en consumer GPUs con 8-16 GB, aunque no se documenta una cifra minima exacta de VRAM.
- GPU de referencia en las pruebas: 1x RTX 3090.
- Despliegue: libreria `rill-flow` (RillFlowEngine / ApertusV15PagedModel) con backend Marlin; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Variables de entorno de ejecucion: `RILL_FLOW_MARLIN_LM_HEAD=1`, `RILL_FLOW_SUFFIX_GRAFT=1`, `RILL_FLOW_EAGLE3_W4=head64`, `RILL_FLOW_EAGLE3_GLOBAL_RERANK` (1 para codigo/estructurado/matematicas, 0 para prosa general).
- Latencia/throughput medidos: 297.9-396.3 tok/s end-to-end, 326.3-454.7 tok/s estables, 553.5-614.8 tok/s pico, decode_wall 7.665-7.975 ms por paso, tau 2.555-3.646, en configuracion B=1.
- Los drafters deben pasarse via `draft_model="<dir>/drafter"` junto con `model="<dir>"`.

## Comparativa con modelos similares

Familia `ada-ai-org/swissai-apertus-v1p5-8b-turbo-*`:

| Repo | Anchura FFN | PPL W4 | Gen 10p estable | Ceil 5p estable (pico) |
|---|---:|---:|---:|---:|
| -o1 | 21504 (sin perdida) | ~4.6 | 284.5 tok/s | 409.7 tok/s (550.2) |
| -o2 | 18432 (-14.3%) | 4.8013 | 306.9 tok/s | 454.7 tok/s (577.3) |
| -o3 (este) | 16384 (-23.8%) | 5.3347 | 330.7 tok/s | 454.7 tok/s (614.8) |
| -o4 | 14336 (-33.3%) | 5.7981 | 335.8 tok/s | 502.2 tok/s (614.2) |

Frente al modelo base `swiss-ai/Apertus-v1.5-8B` en BF16 denso (PPL 4.5705), el -o3 sacrifica calidad (PPL +0.76) a cambio de menor huella y mayor velocidad en GPU de consumo. No se dispone de comparativas con otros modelos de la misma categoria (p. ej. Qwen3-8B, Llama-3.1-8B) en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible por la poda y cuantizacion: PPL 5.3347 frente a 4.5705 del BF16 denso; acuerdo top-1 de 0.7819. No debe usarse donde el BF16 sea acceptable y la calidad sea prioritaria.
- Repo con 0 descargas y 0 likes y creado el 2026-12-24: proyecto muy reciente, sin adopcion ni validacion externa documentada.
- Requiere una libreria especifica (`rill-flow`) y configuracion manual de drafters y reranking; no hay informacion de compatibilidad con motores estandar de inferencia.
- El reranking global por defecto empeora prosa general (indicacion del autor: usar 1 para codigo/matematicas y 0 para prosa), lo que implica ajuste por caso de uso.
- Longitud de contexto no confirmada (la etiqueta "16K" sugiere 16K pero no hay cifra explicita en la model card).
- Idiomas soportados no disponibles; no se garantiza rendimiento multilingue.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos no evaluados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la cadena de licencias del modelo base (swiss-ai/Apertus-v1.5-8B) antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o3
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Variante -o1: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o1
- Variante -o2: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o2
- Variante -o4: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o4
- Drafters (standalone): https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-drafters
