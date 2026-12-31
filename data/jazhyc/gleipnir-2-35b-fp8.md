# Jazhyc/Gleipnir-2-35B-FP8

## Resumen

Gleipnir 2 35B (FP8) es un checkpoint cuantizado en FP8 de un monitor de control de IA (AI control monitor) desarrollado por Jazhyc. Su funcion no es generar texto libre, sino puntuar trayectorias visibles de agentes que usan herramientas para detectar acciones encubiertas no autorizadas (sabotaje). Se deriva de un adaptador LoRA fusionado sobre `Qwen/Qwen4-35B-A3B` y cuantizado a FP8 para ejecutarse en una sola GPU de 80 GB, como una NVIDIA H100.

El modelo reporta un resultado principal de 0,897 Mean-OOD pAUROC@20 en el stack de servicio optimizado del proyecto, frente a 0,899 en BF16. La cuantizacion no sigue la receta estandar de Qwen: las proyecciones de atencion y Gated DeltaNet, que Qwen mantiene en BF16, aqui estan tambien en FP8. La arquitectura subyacente es un transformer MoE con capa de prediccion multi-token (draft) y una tabla N-gram de 19 GiB que permanece en memoria host.

Es relevante ahora porque propone un mecanismo ligero de supervision para agentes potentes: un monitor que decide en un solo forward pass, con licencia MIT y despliegue documentado sobre vLLM 0.36.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con capa draft de prediccion multi-token y tabla N-gram |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion de servicio documentada) |
| Tipos de cuantizacion | FP8 E4M3 con una escala por bloque de 128x128; resto de tensores en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (sujeta tambien a los terminos de Qwen/Qwen4-35B-A3B, Apache 2.0, y a los del dataset upstream) |
| Formato de pesos | safetensors (libreria transformers; servible con vLLM) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un transformer MoE, y aplica un adaptador LoRA (Gleipnir 2 35B) entrenado como monitor de control de IA. El adaptador se fusiono en FP32 sobre la revision `c93e56b88723044caa5fb44d752795e41f7a0cc8` de Qwen y se cuantizo una sola vez, sin fusion intermedia en BF16, para no perder las actualizaciones pequenas del adaptador en los expertos. Cada bloque usa como escala el mayor peso absoluto dividido por 448.

Los tensores no modificados, incluida la capa draft de prediccion multi-token, provienen de `Qwen/Qwen4-35B-A3B-FP8` en la revision `96ea0a8503cae69ab63ba4710bce595e50d2998e`. La tabla N-gram (19 GiB) se mantiene sin cambios y se descarga a memoria host mediante `cpu_offload`. El objetivo de entrenamiento y los datos son los del informe tecnico de primera generacion (arXiv:2611.35673); no se detallan en esta ficha el numero de tokens ni la composicion del dataset. El fichero `gleipnir_fp8_export.json` registra hashes y error de redondeo por tensor.

## Capacidades

- Clasificacion binaria de riesgo: devuelve la probabilidad de las etiquetas `0` y `1` tras el prompt renderizado para puntuar una trayectoria de agente.
- Deteccion de sabotaje y acciones encubiertas no autorizadas en trayectorias de agentes que usan herramientas.
- Monitorizacion de agentes (agent-monitoring) como artefacto de investigacion y modelo de decision.
- Soporte de tool-use en el sentido de analizar trazas de llamadas a herramientas, no de ejecutar herramientas.
- Razonamiento desactivable: el chat template admite `reasoning_effort="off"`.
- Capacidad multilingue limitada al ingles.
- No es un modelo de proposito general: no esta orientado a generacion de texto abierta, codigo ni matematicas.

## Casos de uso

- Monitorizacion en linea de agentes autonomos: cada trayectoria visible (prompt mas llamadas a herramientas) se envia al modelo y se obtiene un risk score en [0,1]; si supera 0,5 se marca la trayectoria para revision humana. Es adecuado porque decide en un solo forward pass y a ~42K tokens de prompt por segundo en una H100.
- Deteccion de exfiltracion de datos: el monitor puntua secuencias como lecturas de ficheros seguidas de llamadas de red y eleva la probabilidad de accion no autorizada.
- Auditoria post-hoc de registros de agentes: se procesan lotes de trayectorias historicas con vLLM para priorizar incidentes antes de una investigacion manual.
- Control de acceso en pipelines de agentes: integrar el score como gate en un orquestador que bloquea o escala acciones de riesgo por encima de un umbral configurable.
- Investigacion en AI control: evaluar tecnicas de supervision ligera comparando el monitor contra politicas base en entornos controlados.
- Filtrado de trazas en datasets de entrenamiento: descartar o etiquetar trayectorias sospechosas antes de usarlas para ajuste de agentes.
- Despliegue en una sola GPU: servir el monitor junto a otros servicios en un nodo H100 de 80 GB gracias a su formato FP8 y al offload de la tabla N-gram.

## Benchmarks y rendimiento

| Metrica | Gleipnir 2 35B FP8 | Gleipnir 2 35B BF16 |
|---|---|---|
| Mean-OOD pAUROC@20 (stack optimizado, H100) | 0,897 | 0,899 |

Datos adicionales de servicio: en 96 trayectorias enviadas de una en una a una H100, vLLM estandar lee unos 42K tokens de prompt por segundo; las puntuaciones difieren del stack optimizado del proyecto en 0,013 de media (maximo 0,091), sin cambios de decision en el umbral 0,5. No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM: disenado para una GPU de 80 GB (NVIDIA H100). El repo ocupa 58,9 GB en disco; la tabla N-gram de 19 GiB se descarga a memoria host con `cpu_offload`.
- GPU recomendadas: NVIDIA H100 de 80 GB. No hay datos de ejecucion en A100, RTX 4090 ni otras consumer GPU; por tamano y formato FP8 no cabe en consumer GPU de 24 GB.
- Despliegue: vLLM 0.36.0 con `--trust-remote-code --language-model-only --dtype bfloat16 --kv-cache-dtype nvfp4 --attention-config.indexer_kv_dtype fp8 --engram-config '{"cpu_offload": true}' --max-model-len 32768 --max-num-seqs 1 --no-enable-prefix-caching`. Requiere `nvcc` y `ninja` para compilar kernels en el primer arranque.
- Latencia y throughput: ~42K tokens de prompt por segundo en H100 con vLLM estandar (96 trayectorias, una a una). Con `VLLM_DEEP_GEMM_WARMUP=skip` los primeros requests son mas lentos por compilacion perezosa de kernels DeepGEMM.
- Alternativas de despliegue (llama.cpp, Ollama, TGI): no documentadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gleipnir 2 35B FP8 | 56.823.261.843 (metadatos) | 32.768 | Monitor de control de IA (clasificacion binaria) | MIT (+ terminos Qwen Apache 2.0) | Hugging Face, vLLM |
| Gleipnir 2 35B BF16 | no disponible | no disponible | Monitor de control de IA | MIT | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | no disponible | LLM generativo MoE de proposito general | Apache 2.0 | Hugging Face, vLLM |

No se dispone de datos de otros monitores de control de IA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: solo produce la probabilidad de las etiquetas `0` y `1`; usarlo para generacion abierta no es su caso de uso.
- Riesgo de alucinacion no evaluado en la informacion disponible; el modelo emite un score, no texto verificable.
- Solo soporta ingles.
- Solo puntua trayectorias visibles; acciones no observadas no pueden detectarse.
- Las puntuaciones con vLLM estandar difieren del stack optimizado (hasta 0,091), lo que puede afectar umbrales finos.
- Licencia MIT, pero el uso debe cumplir tambien los terminos de Qwen/Qwen4-35B-A3B (Apache 2.0) y los del dataset upstream.
- Requiere `--trust-remote-code` y compilacion de kernels, lo que anade complejidad operativa.
- El checkpoint se creo y actualizo el 31 de diciembre de 2026; conviene fijar la revision usada en experimentos.
- La tabla N-gram de 19 GiB exige memoria host adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Jazhyc/Gleipnir-2-35B-FP8
- Modelo base BF16: https://huggingface.co/Jazhyc/Gleipnir-2-35B-BF16
- Adaptador LoRA y model card principal: https://huggingface.co/Jazhyc/Gleipnir-2-35B-LoRA
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.35673
- Pagina del proyecto: https://jazhyc.github.io/gleipnir-monitor/
