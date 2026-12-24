# ada-ai-org/swissai-apertus-v1p5-8b-turbo-o1

## Resumen

`swissai-apertus-v1p5-8b-turbo-o1` es un checkpoint cuantizado en W4A16 (GPTQ con kernel Marlin) del modelo `swiss-ai/Apertus-v1.5-8B`, publicado por `ada-ai-org`. Su objetivo no es mejorar la calidad del modelo base, sino ofrecer una variante "lossless" de 4 bits que conserva el ancho FFN completo (21504) sin poda estructural, junto con drafters EAGLE-3 ajustados para acelerar la decodificacion especulativa en una unica GPU RTX 3090 bajo el runtime Rill.

El repositorio agrupa los pesos objetivo en `model.safetensors` (cuantizacion `group_size=128`, `sym=True`, `actorder=False`) y dos drafters: `drafter/` (mejor resultado en el suite Ceiling, con `τ=3.609`) y `drafter_soft8/` (mejor `decode_wall` en el suite General, 8.231 ms/step). Segun la model card, el modelo base en BF16 tiene una perplejidad de 4.5705 sobre 7.909 tokens de evaluacion, y la version W4A16 mantiene aproximadamente 4.6, lo que justifica la etiqueta de "lossless".

Es relevante porque demuestra un flujo completo de despliegue de un LLM de 8B en hardware consumer: cuantizacion de 4 bits con kernel Marlin, decodificacion especulativa con EAGLE-3 y metadatos de configuracion listos para el motor Rill. El repo ocupa 7.2 GB y los metadatos del Hub indican 2.502.438.976 parametros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `swiss-ai/Apertus-v1.5-8B`), cuantizado W4A16 GPTQ con kernel Marlin |
| Parametros totales | 8B (modelo base); 2.502.438.976 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 GPTQ (`group_size=128`, `sym=True`, `actorder=False`), kernel Marlin |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`, `quant_layers.json`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de 4 bits del checkpoint `swiss-ai/Apertus-v1.5-8B`, un transformer denso de aproximadamente 8B parametros. La cuantizacion emplea GPTQ con grupo de 128 y simetria activada (`sym=True`), sin reordenacion por activaciones (`actorder=False`), y se ejecuta mediante el kernel Marlin para W4A16. La model card subraya que se mantiene el ancho FFN completo de 21504, sin poda estructural, lo que distingue a esta variante `-o1` de las versiones `-o2`, `-o3` y `-o4` de la misma familia, que reducen el FFN en un 14,3%, 23,8% y 33,3% respectivamente a cambio de mayor velocidad y peor perplejidad.

La innovacion principal no esta en el entrenamiento del modelo base, sino en el pipeline de aceleracion: se incluyen dos drafters EAGLE-3 (`drafter/` y `drafter_soft8/`) entrenados con Draft-OPD sobre 6K rollouts de arbol de Rill. El drafter `v14_bn1_opd_hass/final` obtiene el mejor resultado en el suite Ceiling (`τ=3.609`), mientras que `v14_bn1_hass_soft8_kl_tv_tau/final` minimiza el `decode_wall` en el suite General (8.231 ms/step). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Decodificacion especulativa con drafters EAGLE-3 integrados, con reordenacion global opcional (`RILL_FLOW_EAGLE3_GLOBAL_RERANK`).
- Soporte de plantilla de chat mediante `chat_template.jinja` incluida en el repositorio.
- Ejecucion optimizada en GPU consumer con kernel Marlin W4A16 y backend de atencion Triton.
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Servicio de chat en una unica RTX 3090: el checkpoint ocupa 7.2 GB en el repositorio y, con cuantizacion W4A16, cabe en los 24 GB de una RTX 3090 junto con los drafters EAGLE-3, permitiendo servir un modelo de 8B con throughput de hasta 550 tok/s en pico segun la model card.
- Generacion de codigo y matematicas con reordenacion global activada: la model card recomienda `RILL_FLOW_EAGLE3_GLOBAL_RERANK=1` para dominios estructurados (codigo, matematicas), donde la verificacion de candidatos del arbol especulativo aporta mayor tasa de aceptacion.
- Prosa general de baja latencia: con `RILL_FLOW_EAGLE3_GLOBAL_RERANK=0` y el drafter `drafter_soft8/`, se obtiene el menor `decode_wall` (8.231 ms/step) y 284,5 tok/s en regimen estable, adecuado para asistentes conversacionales interactivos.
- Evaluacion comparativa de tecnicas de aceleracion: la familia `-o1` a `-o4` permite medir el compromiso entre perplejidad (de ~4.6 a 5.7981) y throughput (de 284,5 a 335,8 tok/s estables en el suite General) para elegir el punto de operacion.
- Despliegue de bajo coste en entornos de desarrollo: al ser Apache 2.0 y caber en una GPU consumer, es util para prototipos y pruebas de integracion de pipelines de generacion de texto sin acceso a A100/H100.
- Investigacion en decodificacion especulativa: los drafters EAGLE-3 incluidos y los suites General y Ceiling documentados sirven como referencia reproducible para comparar estrategias de arbol especulativo (`16:6:3:4 gr=0`, `16:5:3:4 gr=1`).

## Benchmarks y rendimiento

Resultados de la model card en 1x RTX 3090, `B=1`, `Rill-wt-spec-cg @ 439314eae`, `head64`:

| Suite | Tree Config | Drafter | E2E tok/s | Steady tok/s | Peak tok/s | τ | decode_wall |
|---|---|---|---:|---:|---:|---:|---:|
| General 10p | `16:6:3:4 gr=0` | `drafter_soft8/` | 254.8 | 284.5 | 463.7 | 2.363 | 8.231 ms |
| General 10p | `16:6:3:4 gr=0` | `drafter/` | 240.9 | 267.7 | 447.0 | 2.407 | 8.913 ms |
| Ceiling 5p | `16:5:3:4 gr=1` | `drafter/` | 357.6 | 409.7 | 550.2 | 3.609 | 8.762 ms |

Calidad (perplejidad):

| Variante | Perplejidad |
|---|---:|
| Base BF16 (referencia, 7.909 tokens de evaluacion) | 4.5705 |
| W4A16 GPTQ `-o1` (este repo) | ~4.6 |
| `-o2` (FFN 18432) | 4.8013 |
| `-o3` (FFN 16384) | 5.3347 |
| `-o4` (FFN 14336) | 5.7981 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 7.2 GB en disco; con pesos W4A16 y los drafters EAGLE-3, el consumo cabe holgadamente en 24 GB.
- GPU recomendadas: la model card esta calibrada para una unica RTX 3090; no se documentan resultados en A100, H100 ni otras GPUs.
- Cabe en GPU consumer: si, en RTX 3090 (24 GB) segun los datos publicados; no se especifica comportamiento en GPUs de 16 GB o menos.
- Opciones de despliegue: runtime Rill (`RillFlowEngine` / `ApertusV15PagedModel`, `attn_backend="triton"`, `spec_tree_nodes=16`), con kernel Marlin para W4A16. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 254,8 tok/s E2E y 284,5 tok/s estables en el suite General 10p; hasta 550,2 tok/s en pico en el suite Ceiling 5p; `decode_wall` entre 8,231 y 8,913 ms/step.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad W4 | Throughput estable (General) | Licencia |
|---|---|---|---|---|---|
| `ada-ai-org/swissai-apertus-v1p5-8b-turbo-o1` | 8B (FFN 21504) | No disponible | ~4.6 | 284.5 tok/s | Apache 2.0 |
| `ada-ai-org/swissai-apertus-v1p5-8b-turbo-o2` | 8B (FFN 18432) | No disponible | 4.8013 | 306.9 tok/s | Apache 2.0 |
| `ada-ai-org/swissai-apertus-v1p5-8b-turbo-o3` | 8B (FFN 16384) | No disponible | 5.3347 | 330.7 tok/s | Apache 2.0 |
| `ada-ai-org/swissai-apertus-v1p5-8b-turbo-o4` | 8B (FFN 14336) | No disponible | 57981 | 335.8 tok/s | Apache 2.0 |

Comparativa frente a otros modelos de 8B de terceros: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A16 introduce una degradacion pequena pero medible de calidad (~4.6 frente a 4.5705 de perplejidad en BF16); no es estrictamente identica al modelo base.
- La evaluacion de calidad se limita a perplejidad sobre 7.909 tokens; no hay datos de benchmarks de razonamiento, codigo o matematicas que permitan estimar el impacto real en tareas.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos; al no haber informacion sobre el dataset de entrenamiento del modelo base, no se pueden evaluar.
- El despliegue documentado depende del runtime Rill y de kernels Marlin/Triton; no se garantiza compatibilidad con otros motores de inferencia.
- Los drafters EAGLE-3 estan ajustados para configuraciones concretas de arbol (`16:6:3:4 gr=0`, `16:5:3:4 gr=1`) y `head64`; cambiar estos parametros puede reducir la tasa de aceptacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `swiss-ai/Apertus-v1.5-8B` antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o1
- Variante `-o2`: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o2
- Variante `-o3`: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o3
- Variante `-o4`: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o4
- Drafters EAGLE-3 independientes: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-drafters
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
