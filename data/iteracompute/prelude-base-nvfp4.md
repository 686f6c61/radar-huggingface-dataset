# IteraCompute/prelude-base-NVFP4

## Resumen

prelude-base-NVFP4 es una cuantizacion de precision mixta en 4 bits del modelo base multilingue `openeurollm/prelude-base`, un transformer denso de tipo Qwen3 con 9.093.567.488 parametros (aproximadamente 9B) desarrollado originalmente por OpenEuroLLM. La cuantizacion la publica IteraCompute bajo licencia Apache 2.0, empleando el formato NVFP4 (W4A16) implementado con la libreria `compressed-tensors` e integrable en vLLM sobre GPUs NVIDIA Blackwell. El objetivo es reducir el peso del checkpoint de 16.94 GiB a 7.64 GiB (-54.9%) para permitir su servicio en GPUs de consumo de 12 GB de VRAM con margen para cache KV de 32K.

La estrategia de cuantizacion es selectiva: solo se cuantizan las 252 matrices lineales del backbone (3.64 GiB), mientras que `embed_tokens`, `lm_head` y las capas RMSNorm se conservan intactas en BF16 (4.00 GiB) para preservar la calibracion de probabilidades sobre el vocabulario multilingue europeo. El resultado registra un SQNR medio de 20.448 dB (RMSE relativo ~9.50%, minimo 20.43 dB por capa), superior al de la variante MXFP4 del mismo autor (19.007 dB).

Es relevante ahora porque abre el despliegue de un modelo fundacional multilingue europeo de 9B en hardware asequible (RTX 5070/5080/5090, B200), y porque ofrece trazabilidad total: commit fijado del modelo base, validacion estructural y sumas SHA256 publicadas. No obstante, su uso queda restringido a GPUs Blackwell, ya que NVFP4 no es compatible con arquitecturas anteriores ni con ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen3 (`Qwen3ForCausalLM`) |
| Parametros totales | 9.093.567.488 (~9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona cache KV de 32K como referencia de despliegue) |
| Tipos de cuantizacion | NVFP4 W4A16, `group_size=16`, escalas de bloque FP8-E4M3 y escalas globales compartidas FP32; embeddings, `lm_head` y normas en BF16 nativo |
| Idiomas soportados | Ingles y multilingue (segun tags de la model card); lista completa de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`nvfp4-pack-quantized`), 2 shards, 903 tensores |

## Arquitectura y entrenamiento

El modelo base `openeurollm/prelude-base` es un transformer denso de tipo Qwen3 con 9B parametros, orientado a generacion de texto multilingue. La model card de esta cuantizacion no detalla el proceso de entrenamiento del modelo original (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada. Si se confirma que el modelo base es de tipo "base" (no instruct), es probable que no haya pasado por ajuste por instrucciones, pero esto no se verifica en la documentacion disponible.

La innovacion tecnica de esta ficha es la cuantizacion NVFP4: se aplica `nvfp4-pack-quantized` de `compressed-tensors` a las 252 matrices lineales del backbone con `group_size=16`, escalas de bloque en FP8-E4M3 y escalas globales compartidas en FP32. Las capas de embedding, `lm_head` y RMSNorm se mantienen en BF16 byte a byte para proteger la calibracion del vocabulario multilingue. Se documenta la fidelidad por capa en `quantization-run.json`, con un SQNR medio de 20.448 dB y un minimo de 20.43 dB. El artefacto se construye desde el commit `cca9d8d3011da93ac28043d3afe35379b96f4858` del modelo base, con validacion estructural (`scripts/validate_artifact.py`) y sumas SHA256 en el repositorio de GitHub del autor.

## Capacidades

- Generacion de texto autoregresiva multilingue (ingles y otros idiomas europeos, segun los tags del modelo base).
- Modelo base: no se documenta un modo de razonamiento explicito, tool calling ni function calling en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card; al ser un modelo base, su comportamiento en tareas de agente depende del ajuste posterior.
- Capacidades multilingues: el vocabulario se preserva en BF16 precisamente para no degradar la calibracion entre idiomas, lo que sugiere un enfasis en cobertura europea.
- Capacidad especial: ningun modo thinking, vision o audio documentado.
- Compatibilidad de inferencia: integrable en vLLM sobre GPUs NVIDIA Blackwell mediante `compressed-tensors`.

## Casos de uso

- Servicio de generacion de texto en GPU de consumo: con 7.64 GiB de pesos, el modelo cabe en una RTX 5070/5080/5090 de 12 GB dejando espacio para cache KV de 32K, lo que permite desplegar un modelo de 9B en estaciones de trabajo sin GPUs de datacenter.
- Base para fine-tuning multilingue: al conservar embeddings y `lm_head` en BF16, es un punto de partida razonable para adaptar el modelo a dominios concretos en varios idiomas europeos mediante LoRA o ajuste completo sobre el checkpoint cuantizado o el original.
- Prototipado de asistentes conversacionales: el checkpoint permite iterar rapidamente en local sobre pipelines de chat con vLLM, evaluando calidad multilingue antes de invertir en infraestructura mayor.
- Investigacion sobre cuantizacion: el repositorio publica SQNR por capa y scripts de validacion, por lo que sirve como caso de estudio reproducible de cuantizacion NVFP4 frente a MXFP4 en un modelo Qwen3 de 9B.
- Generacion de texto por lotes en entornos con VRAM limitada: la reduccion del 54.9% del peso facilita ejecutar varias instancias o aumentar el tamano de lote en una sola GPU Blackwell.
- Evaluacion comparativa de fidelidad: al existir la variante MXFP4 hermana, permite medir en la practica el impacto de distintos esquemas de cuantizacion sobre las mismas tareas downstream.
- Despliegue en edge o estaciones de trabajo con una sola GPU: util para demos internas y entornos de desarrollo donde no se dispone de A100/H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion:

| Metrica | prelude-base (BF16) | prelude-base-NVFP4 | prelude-base-MXFP4 |
|---|---:|---:|---:|
| Tamano safetensors | 16.94 GiB | 7.64 GiB | 7.44 GiB |
| Reduccion vs base | referencia | -54.9% | -56.1% |
| SQNR lineal medio | referencia | 20.448 dB | 19.007 dB |
| SQNR lineal minimo por capa | referencia | 20.43 dB | no disponible |
| RMSE relativo | referencia | ~9.50% | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7.64 GiB de pesos mas overhead de activaciones y cache KV; con cache KV de 32K el objetivo declarado es una GPU de 12 GB o superior.
- GPU recomendadas: NVIDIA Blackwell (RTX 5070, RTX 5080, RTX 5090, B200). NVFP4 requiere soporte de hardware Blackwell para el formato FP4.
- Cabe en GPU de consumo: si, en RTX 5070/5080/5090 (Blackwell) de 12 GB o mas. No es compatible de forma nativa con RTX 30/40 ni Hopper; para esas arquitecturas el autor recomienda la variante MXFP4.
- Opciones de despliegue: vLLM con `compressed-tensors` es la via documentada. No se mencionan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Hardware |
|---|---|---:|---|---:|---|---|
| IteraCompute/prelude-base-NVFP4 | ~9B | no disponible | NVFP4 W4A16 | 7.64 GiB | Apache 2.0 | Blackwell |
| IteraCompute/prelude-base-MXFP4 | ~9B | no disponible | MXFP4 | 7.44 GiB | Apache 2.0 | Blackwell, RTX 30/40, Hopper Marlin, ROCm |
| openeurollm/prelude-base (BF16) | ~9B | no disponible | ninguna | 16.94 GiB | Apache 2.0 | 24 GB+ |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo frente a otras familias de modelos de tamano similar (por ejemplo, Qwen3-8B o Llama 3.1 8B), por lo que esa comparacion no esta disponible.

## Limitaciones y advertencias

- Restriccion de hardware: NVFP4 solo funciona de forma nativa en GPUs NVIDIA Blackwell; en arquitecturas anteriores o AMD ROCm debe usarse la variante MXFP4.
- Perdida de fidelidad por cuantizacion: aunque el SQNR medio es de 20.448 dB, existe un RMSE relativo de ~9.50% en las matrices lineales del backbone, lo que puede degradar tareas sensibles a precision numerica.
- Modelo base: al no ser un modelo ajustado por instrucciones, puede producir continuaciones poco alineadas con peticiones de usuario; no se documenta RLHF ni DPO.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo de lenguaje, es propenso a generar contenido plausible pero falso.
- Idiomas: la model card solo declara "en" y "multilingual" sin lista cerrada; la cobertura real por idioma no esta documentada.
- Contexto: la longitud de contexto nativa no se especifica; el valor de 32K aparece solo como referencia de cache KV en el ejemplo de despliegue.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `openeurollm/prelude-base`.
- Trazabilidad: el autor publica sumas SHA256 y validacion estructural, pero no se documentan evaluaciones de calidad downstream que confirmen la equivalencia funcional con el modelo BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/prelude-base-NVFP4
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Variante MXFP4 hermana: https://huggingface.co/IteraCompute/prelude-base-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio con scripts y sumas SHA256: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- Herramienta IteraBot Desktop: https://iteracompute.com/harness/
