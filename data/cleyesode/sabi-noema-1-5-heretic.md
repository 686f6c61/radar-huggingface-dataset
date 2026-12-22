# cleyesode/sabi-noema-1.5-Heretic

## Resumen

sabi-noema-1.5-Heretic es una variante "decensored" (abliterada) del modelo base sabicap/sabi-noema-1.5, publicada por el usuario cleyesode. Se ha generado aplicando la tecnica Arbitrary-Rank Ablation (ARA) mediante la herramienta Heretic, que elimina selectivamente las direcciones de activacion asociadas a rechazos, reduciendo drasticamente las negativas del modelo sin reentrenar los pesos originales. El resultado es un fine-tune que conserva la arquitectura y capacidades del modelo base pero con una tasa de rechazo mucho menor.

El modelo base pertenece a la familia Qwen 3.5 (tag `qwen3_5`), con arquitectura de atencion hibrida y un mecanismo propietario denominado loopres (loop residual), que requiere un plugin especifico de vLLM para ejecutarse. La model card menciona un drafter de decodificacion especulativa DFlash (incoai/Qwen3.8-27B-DFlash2) y un contexto configurado de hasta 262144 tokens en el ejemplo de despliegue con vLLM.

Es relevante ahora porque ilustra una tendencia creciente: variantes abliteradas de modelos abiertos que mantienen prestaciones de codigo, agentes y tool-use mientras relajan las politicas de rechazo. La licencia Apache 2.0 y el formato safetensors facilitan su integracion, aunque el repo pesa 58,6 GB y el despliegue exige configuracion no estandar (plugin loopres, tensor-parallel-size 8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida y mecanismo loopres (LoopResQwen3_5ForConditionalGeneration) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262144 tokens (segun configuracion de vLLM en la model card) |
| Tipos de cuantizacion | no disponible (la model card no detalla formatos; el ejemplo usa `--dtype auto` y KV cache en fp8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 58,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de sabicap/sabi-noema-1.5, etiquetado como `qwen3_5`, con atencion hibrida y una capa de "loopres" (loop residual) que requiere un plugin de vLLM (`vllm-loopres`) para funcionar correctamente. La model card indica que si la carpeta `loopres_adapter/` no esta presente junto a los pesos, el modelo se ejecuta sin el loop. El ejemplo de despliegue usa `--hf-overrides '{"architectures":["LoopResQwen3_5ForConditionalGeneration"]}'`, lo que confirma que la arquitectura efectiva es una variante personalizada de Qwen 3.5.

El proceso de "decensoring" se realizo con Heretic mediante Arbitrary-Rank Ablation (ARA), una tecnica de ablacion de direcciones de activacion que no modifica los pesos base sino que aplica una correccion de bajo rango. Los parametros reportados son: `start_layer_index=9`, `end_layer_index=58` (exclusivo), `preserve_good_behavior_weight=0.2934`, `steer_bad_behavior_weight=0.0001`, `overcorrect_relative_weight=0.9762`, `neighbor_count=11`, rango LoRA 50 y preservacion de magnitudes de fila. No se detalla el dataset de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional de proposito general.
- Razonamiento y modo de pensamiento: el ejemplo de vLLM usa `--reasoning-parser qwen3`, lo que indica soporte de etiquetas think.
- Generacion de codigo (tag `coding`).
- Tool calling y function calling: el despliegue habilita `--enable-auto-tool-choice` y `--tool-call-parser qwen3_xml`.
- Uso agentico y razonamiento multi-paso (tags `agentic`, `tool-use`).
- Decodificacion especulativa con drafter DFlash (7 tokens especulativos en la configuracion de ejemplo).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision o audio: no disponibles.
- Comportamiento "uncensored": tasa de rechazo reducida de 99/100 a 11/100 segun la medicion de Heretic.

## Casos de uso

- Asistentes de codigo en produccion: el modelo soporta tool calling y un parser XML de llamadas a herramientas, por lo que puede integrarse en pipelines de CI/CD o en IDE con agentes que ejecutan comandos y editan ficheros.
- Agentes autonomos multi-paso: con contexto de 262144 tokens y soporte de tool-use, es adecuado para tareas que requieren mantener estado de conversacion largo y encadenar llamadas a herramientas.
- Atencion al cliente automatizada: la ventana de contexto larga permite gestionar conversaciones multi-turno con historial extenso y documentacion de referencia.
- Generacion de codigo sin restricciones de rechazo: para entornos de investigacion o red-team donde se necesita evaluar el comportamiento del modelo sin filtros de seguridad.
- Analisis de documentos largos: el contexto de 262k tokens permite procesar informes, contratos o bases de codigo extensas en una sola pasada.
- Servicio de inferencia de alto rendimiento: con vLLM, tensor-parallel-size 8, KV cache en fp8 y decodificacion especulativa DFlash, esta pensado para despliegues en cluster con GPUs de datacenter.
- Evaluacion de tecnicas de ablacion: como referencia para estudiar el efecto de ARA sobre modelos Qwen 3.5 y comparar deriva (KL) frente a reduccion de rechazos.

## Benchmarks y rendimiento

La model card solo reporta metricas del proceso de ablacion, no benchmarks de capacidad:

| Metrica | Este modelo | Original |
|---|---|---|
| Rechazos (mlabonne/harmful_behaviors, test[:100]) | 11/100 | 99/100 |
| Divergencia KL (mlabonne/harmless_alpaca, test[:100]) | 0.0431 | 0 (baseline) |

La model card indica que LiveCodeBench V6 esta "testing in progress". No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 58,6 GB en safetensors, lo que sugiere un modelo de gran tamano, pero la model card advierte que el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: el ejemplo de despliegue usa `--tensor-parallel-size 8`, lo que implica un despliegue multi-GPU (tipicamente 8x A100/H100 o similar). No se especifica el modelo exacto de GPU.
- Cabe en consumer GPU: no disponible; el tamano del repo (58,6 GB) y el tensor-parallel-size 8 sugieren que no cabe en una unica GPU de consumo.
- Opciones de despliegue: vLLM con el plugin `vllm-loopres` (version 1.0.0.post1 incluida en el repo, probada sobre vLLM `0.35.0rc1.dev280+g77b6d4ea2`), o vLLM 0.34.0 con el parche original del autor del loop. La model card remite al repo original para llama.cpp y sglang.
- Latencia y throughput estimados: no disponibles. El ejemplo habilita decodificacion especulativa DFlash con 7 tokens especulativos, KV cache en fp8, prefix caching y chunked prefill, pero no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sabi-noema-1.5-Heretic | no disponible | 262144 | 11/100 | Apache 2.0 | Hugging Face |
| sabicap/sabi-noema-1.5 (base) | no disponible | no disponible | 99/100 | no disponible | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 (drafter) | no disponible | no disponible | no aplica (drafter) | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (mismo tamano o misma tarea) mas alla del modelo base y el drafter referenciados en la model card.

## Limitaciones y advertencias

- La ablacion reduce rechazos de 99/100 a 11/100, lo que implica que el modelo puede generar contenido danino o inapropiado; no es adecuado para aplicaciones orientadas al publico sin capas adicionales de moderacion.
- La divergencia KL de 0.0431 sobre prompts inocuos mide deriva respecto al original, no capacidad; puede haber degradacion no medida en tareas especificas.
- El despliegue requiere configuracion no estandar: plugin `vllm-loopres`, `loopres_adapter/` dentro de la carpeta del modelo, overrides de arquitectura y tensor-parallel-size 8. Sin el plugin o el adaptador, el modelo se ejecuta sin el loop y el comportamiento cambia.
- El plugin solo se ha probado sobre una version concreta de vLLM (`0.35.0rc1.dev280+g77b6d4ea2`); la compatibilidad con versiones actuales no esta verificada.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Parametros totales y activos no disponibles; no se debe inferir el tamano a partir del repo (58,6 GB).
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza "uncensored" puede entrar en conflicto con politicas de proveedores o requisitos regulatorios.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- La model card advierte explicitamente que el recuento de parametros no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cleyesode/sabi-noema-1.5-Heretic
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Parche vLLM original del autor del loop: https://huggingface.co/sabicap/sabi-noema-1.5/tree/main/vllm-loopres
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Issue de Heretic con creditos: https://github.com/p-e-w/heretic/issues/601
- Drafter DFlash: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
