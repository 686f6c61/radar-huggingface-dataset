# Celeris-AI/Qwen3.8-27B-Uno-Full

## Resumen

Qwen3.8-27B-Uno-Full es un adaptador LoRA de decodificacion especulativa (self-drafting) desarrollado por Celeris-AI sobre el modelo base Qwen/Qwen3.8-27B. Su funcion no es generar texto de forma autonoma, sino actuar como "borrador" del propio modelo verificador: el modelo base propone tokens futuros usando el adaptador activado y luego los verifica en una pasada con el adaptador desactivado, eliminando la necesidad de mantener un modelo draft separado en memoria.

La propuesta es relevante porque ataca uno de los cuellos de botella clasicos de la decodificacion especulativa en produccion: el coste de servir un segundo modelo. Aqui el drafter es un LoRA de rango 128 y escala 64 aplicado sobre todas las 64 capas del verificador, con solo 3,2 GB de pesos en el repositorio. El modelo base Qwen3.8-27B es un hibrido que combina 48 capas Gated DeltaNet con 16 capas de atencion clasica.

Segun la model card, Uno-Full es la variante de maxima profundidad de la coleccion Uno (junto a Uno-Half y Uno-Half-int4) y obtiene la mayor longitud de aceptacion de todos los drafters evaluados en el paper, a costa de ejecutar las 64 capas del verificador en cada ronda de borrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de decodificacion especulativa sobre un transformer hibrido (48 capas Gated DeltaNet + 16 capas de atencion) |
| Parametros totales | No disponible (adaptador LoRA de rango 128 sobre 64 capas; repo de 3,2 GB en fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador (el ejemplo de servicio usa `--max-model-len 8192`) |
| Tipos de cuantizacion | No disponible para esta variante; existe una variante int4 separada (Uno-Half-int4) |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen/Qwen3.8-27B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter.safetensors`, matrices A y B en fp32) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 128 y alpha 8192 (escala 64) sobre las 64 capas del verificador. Los modulos adaptados son `linear_attn.in_proj_qkv` y `linear_attn.out_proj` en las 48 capas Gated DeltaNet, `self_attn.{q,k,v,o}_proj` en las 16 capas de atencion, y `mlp.{gate,up,down}_proj` en todas las capas. Con el adaptador activado, cada proyeccion adaptada calcula `W x + 64 · B (A x)`.

El mecanismo de borrado funciona por rondas: la primera fila ejecuta el verificador con el adaptador desactivado y reproduce el siguiente token del verificador; las filas siguientes son marcadores de posicion que ejecutan el verificador con el adaptador activado, y el marcador d-esimo predice el token de borrador (d+1)-esimo. El entrenamiento se limito a los adaptadores, con una sola pasada sobre 742.400 secuencias (2,0B tokens incluyendo prompts, 1,85B supervisados), con block size de 16. Se emplearon 103 horas en ocho GPU H200, equivalentes a 824 GPU-horas.

## Capacidades

- Decodificacion especulativa self-drafting: el modelo base genera sus propios tokens de borrador sin drafter externo.
- Integracion con vLLM 0.30.0 mediante el stack `vllm-uno`, con configuracion `speculative-config` de metodo `uno`.
- Modo thinking: los resultados del paper se reportan con thinking activado y desactivado.
- Compatible con decodificacion greedy segun la evaluacion publicada.
- No es un modelo generativo autonomo: no se debe usar sin el verificador Qwen3.8-27B.
- Capacidades multilingues, tool calling, vision o audio: no disponibles en la informacion proporcionada (dependerian del modelo base, no documentadas aqui).

## Casos de uso

- Servicio de inferencia de baja latencia con vLLM: desplegar Qwen3.8-27B con `--speculative-config '{"method": "uno", "model": "Celeris-AI/Qwen3.8-27B-Uno-Full"}'` para acelerar la generacion sin cargar un segundo modelo completo en VRAM, ya que el adaptador ocupa 3,2 GB.
- Optimizacion de throughput en GPU H200: el paper reporta 5,75 tokens comprometidos por ronda con thinking activado y 6,22 con thinking desactivado, lo que reduce el numero de pasos del verificador por token generado.
- Despliegues con presupuesto de memoria ajustado: al ser un adaptador LoRA en lugar de un drafter independiente, permite mantener el verificador a `--gpu-memory-utilization 0.85` con `--max-model-len 8192` sin sacrificar un segundo conjunto de pesos.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: usar Uno-Full como referencia de maxima aceptacion frente a DFlash2 u otros drafters en el mismo block de 7 tokens.
- Investigacion sobre self-drafting en arquitecturas hibridas: el adaptador sirve como artefacto reproducible del paper de Celeris para estudiar el comportamiento de Gated DeltaNet frente a atencion clasica en borrado especulativo.
- Pipelines de generacion por lotes con decodificacion greedy: el adaptador esta entrenado y evaluado con greedy decoding sobre 1.055 prompts, adecuado para tareas deterministas donde la latencia por ronda importa mas que el muestreo estocastico.

## Benchmarks y rendimiento

Resultados del paper reportados en la model card (1.055 prompts de evaluacion, decodificacion greedy, 16 tokens de borrador):

| Metrica | Uno-Full (thinking on) | Uno-Full (thinking off) | DFlash2 (thinking on) |
|---|---|---|---|
| Tokens comprometidos por ronda | 5,75 | 6,22 | No disponible (13% menos en block de 7) |
| Acierto del primer token de borrador | 98,9% | No disponible | 83,1% |
| Block size de comparacion | 16 | 16 | 7 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad en la informacion disponible; el adaptador no altera la calidad del verificador, solo su velocidad de decodificacion.

## Requisitos de hardware

- VRAM del adaptador: 3,2 GB de pesos en fp32 en el repositorio; en inferencia se suma a la memoria del verificador Qwen3.8-27B.
- GPU recomendadas: H200 (sm_90a) segun el paper; los kernels Uno estan compilados para una H200 con CUDA 13.0.
- Compatibilidad con GPU de consumo: no disponible; los kernels publicados no cubren arquitecturas consumer.
- Opciones de despliegue: vLLM 0.30.0 con el fork `ai-celeris/vllm-uno` y el metodo `uno`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras absolutas; el paper indica que Uno-Full ejecuta las 64 capas del verificador en cada ronda de borrado, lo que hace cada ronda lenta en comparacion con Uno-Half-int4.

## Comparativa con modelos similares

| Modelo | Tipo | Profundidad del draft | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-Uno-Full | LoRA self-drafter | 64 capas | Apache-2.0 | Hugging Face (Celeris-AI) |
| Qwen3.8-27B-Uno-Half | LoRA self-drafter | No disponible | No disponible | Hugging Face (coleccion Uno) |
| Qwen3.8-27B-Uno-Half-int4 | LoRA self-drafter cuantizado int4 | No disponible | No disponible | Hugging Face (coleccion Uno) |
| DFlash2 | Drafter externo | No disponible | No disponible | Referenciado en el paper |

Uno-Full lidera en longitud de aceptacion (5,75 y 6,22 tokens por ronda) y en acierto del primer token (98,9% frente a 83,1% de DFlash2), pero es la variante mas lenta de servir por ejecutar las 64 capas del verificador en cada ronda.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el verificador Qwen/Qwen3.8-27B en la revision `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0` y el stack `vllm-uno`.
- Los kernels Uno estan compilados para H200 (sm_90a) con CUDA 13.0; no hay soporte documentado para otras GPU.
- Cada ronda de borrado ejecuta las 64 capas del verificador, lo que penaliza la latencia por ronda frente a variantes mas ligeras como Uno-Half-int4.
- El ejemplo de servicio desactiva prefix caching (`--no-enable-prefix-caching`), lo que puede afectar a cargas con prompts repetidos.
- Sesgos, riesgo de alucinacion y limitaciones de idioma: no documentados en la informacion disponible; dependen del modelo base.
- Licencia Apache-2.0 heredada del verificador, sin restricciones adicionales documentadas para uso comercial.
- El paper esta en estado de preprint arXiv sin enlace publicado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Celeris-AI/Qwen3.8-27B-Uno-Full
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleccion Uno on Qwen3.8-27B: https://huggingface.co/collections/Celeris-AI/uno-on-qwen38-27b-6b23382ef52c855411cfa2db
- Variante Uno-Half-int4: https://huggingface.co/Celeris-AI/Qwen3.8-27B-Uno-Half-int4
- Stack de servicio vllm-uno: https://github.com/ai-celeris/vllm-uno
- Paper (arXiv, enlace pendiente de publicacion): no disponible
