# modal-labs/DeepSeek-V4.1-Flash-1017-decensored

## Resumen

DeepSeek-V4.1-Flash-1017-decensored es un checkpoint publicado por modal-labs que resulta de fusionar el adaptador LoRA `modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored-lora` sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`. El objetivo declarado es reducir rechazos, evasivas y errores factuales en preguntas politicamente sensibles en chino e ingles, manteniendo sin cambios la capacidad general y la seguridad del modelo original.

El checkpoint conserva la arquitectura del modelo base: un transformer de tipo Mixture-of-Experts (MoE) con 15.360 expertos enrutados almacenados en MXFP4 y 280 pesos lineales de atencion y expertos compartidos originalmente en FP8 E4M3. La fusion se realiza con una tecnica propia de "BF16 selectivo" sobre esos 280 tensores, de modo que el resto de pesos se copia byte a byte del modelo base. El repo ocupa 515,4 GB y el checkpoint resultante supone un incremento de 4,78 GiB (+1,0 % sobre 475,24 GiB).

Es relevante ahora porque documenta una metodologia reproducible de desalineacion controlada sobre un modelo MoE de gran escala, con evaluacion cuantitativa del error introducido por la fusion, y porque todo el pipeline de generacion de datos, etiquetado y verificacion se realizo con modelos de pesos abiertos (GLM-5.3 y Kimi K3). La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (15.360 expertos enrutados), FP8 E4M3 con escalas 32x32 F8_E8M0 (pesos no fusionados), BF16 (280 pesos fusionados) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con expertos enrutados cuantizados en MXFP4 y capas lineales de atencion y expertos compartidos en FP8 E4M3 con escalas de bloque 32x32 en formato F8_E8M0. La atencion y los expertos compartidos incluyen los modulos `attn.wq_a`, `attn.wkv`, `attn.wq_b`, `attn.wo_b`, `ffn.shared_experts.w1`, `ffn.shared_experts.w2` y `ffn.shared_experts.w3` en las capas 0 a 39, que constituyen los 280 pesos objetivo del adaptador LoRA.

El adaptador se entreno con DPO (Direct Preference Optimization) usando un pipeline de "open judges" en el que cada llamada auxiliar de generacion de datos, etiquetado, verificacion web y seleccion de etapa empleo modelos de pesos abiertos (GLM-5.3 y Kimi K3). La fusion se realizo con `merge_deepseek_v41_lora.py --mode bf16-selective --rounding stochastic --seed 0`. La justificacion tecnica es que un paso de FP8 E4M3 representa entre el 6,25 % y el 12,5 % de un peso, mientras que el delta del adaptador es solo del 0,18 % al 0,44 % de la norma de cada peso; por eso recuantizar a FP8 borra el 85,6 % del adaptador (redondeo al mas cercano) o anade un 414 % de ruido de rango completo (redondeo estocastico). Con BF16 selectivo se conserva el 100,0 % del delta con un error de peso relativo de 0,00208 y una coseno del subespacio LoRA de 0,9985 a 0,9991. Los 280 modulos fusionados se excluyen de la cuantizacion mediante `quantization_config.ignored_layers` y `modules_to_not_convert`.

## Capacidades

- Generacion de texto en chino e ingles con menor tasa de rechazos y evasivas en temas politicamente sensibles.
- Modo de razonamiento ("thinking") activable via `reasoning_effort` en SGLang; desactivado por defecto en ese runtime.
- Soporte de tool calling y function calling (parser automatico en SGLang y vLLM).
- Compatible con agentes y razonamiento multi-paso mediante el parser de razonamiento integrado.
- Capacidades multilingues limitadas a los idiomas declarados (en, zh).
- Endpoints compatibles con la API de OpenAI.
- Capacidades de vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada en chino e ingles: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos, con menos rechazos en consultas sensibles que el modelo base.
- Investigacion sobre alineacion y censura en LLM: el checkpoint sirve como referencia reproducible para estudiar el efecto de adaptadores DPO sobre la tasa de rechazos, con evaluaciones publicadas en el repositorio `modal-projects/censorship-research`.
- Generacion de codigo asistida: el soporte de tool calling y el parser de razonamiento permiten integrarlo en pipelines de CI/CD como asistente de revision o generacion de parches.
- Analisis de documentos largos en chino e ingles: util para resumen y extraccion estructurada en entornos donde el modelo base rechaza contenido politicamente sensible.
- Agentes autonomos multi-paso: la combinacion de modo thinking y function calling permite orquestar tareas con varias llamadas a herramientas.
- Evaluacion comparativa de tecnicas de fusion de LoRA: el checkpoint documenta metricas de error de fusion (`delta_carried`, `rounding_error_relative`, `subspace_cosine`) que pueden usarse como caso de estudio.
- Despliegue en infraestructura propia con SGLang o vLLM sobre GPUs de centro de datos (por ejemplo 8x H200 con `--tp 8 --ep-size 8`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona evaluaciones en el repositorio `modal-projects/censorship-research` (`04_training/open_judges/README.md`), pero no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el checkpoint ocupa 475,24 GiB en disco (515,4 GB de repo) y el recuento de parametros no esta verificado, por lo que no se infiere el tamano.
- GPU recomendadas: la model card menciona recetas especificas como `--tp 8 --ep-size 8` sobre 8x H200 en SGLang; tambien se documenta `--tp 4 --ep-size 4` como ejemplo de arranque.
- GPU de consumo: no disponible; por el tamano del checkpoint (mas de 475 GiB) no cabe en GPUs consumer.
- Opciones de despliegue: SGLang (`lmsysorg/sglang:latest`, con `--disable-shared-experts-fusion` obligatorio para no fusionar pesos BF16 de expertos compartidos en buffers cuantizados) y vLLM (`vllm/vllm-openai:v0.35.0`, que lee `quantization_config.ignored_layers` automaticamente).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| modal-labs/DeepSeek-V4.1-Flash-1017-decensored | no disponible | no disponible | MIT | Checkpoint fusionado con BF16 selectivo; reduce rechazos en temas sensibles |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | Modelo base sin adaptador; mismo tamano de checkpoint menos 4,78 GiB |
| modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored-lora | no disponible | no disponible | no disponible | Adaptador LoRA sin fusionar; requiere cargarse sobre el modelo base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint esta disenado explicitamente para reducir rechazos y evasivas en preguntas politicamente sensibles; esto implica un cambio deliberado en el comportamiento de seguridad respecto al modelo base y debe evaluarse antes de usarlo en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad en la informacion disponible; el modelo base es un LLM y mantiene el riesgo habitual.
- Idiomas limitados a ingles y chino; no se declara soporte para castellano ni otros idiomas.
- La fusion BF16 selectivo introduce un error de peso relativo medido de 0,00208 y un error de redondeo relativo de 0,6449 sobre los 280 tensores fusionados; es pequeno pero no nulo.
- El despliegue con SGLang exige `--disable-shared-experts-fusion`; omitirlo puede corromper la inferencia al mezclar pesos BF16 con buffers cuantizados.
- El recuento de parametros del repo no esta verificado y no debe usarse para estimar VRAM.
- La licencia MIT permite uso comercial, pero el modelo base y el adaptador tienen sus propias condiciones que deben verificarse por separado.
- El checkpoint tiene solo 4 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/modal-labs/DeepSeek-V4.1-Flash-1017-decensored
- Adaptador LoRA fuente: https://huggingface.co/modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored-lora
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio de codigo y recetas: https://github.com/modal-projects/censorship-research
- README del pipeline open-judges: https://github.com/modal-projects/censorship-research/blob/main/04_training/open_judges/README.md
- Cookbook de SGLang para DeepSeek-V4.1: https://docs.sglang.io/cookbook/autoregressive/DeepSeek/DeepSeek-V4_1
