# Celeris-AI/Qwen3.8-27B-Uno-Half

## Resumen

Qwen3.8-27B-Uno-Half es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por Celeris-AI como parte del metodo Uno aplicado sobre el modelo Qwen3.8-27B. No es un modelo generativo autonomo: es un self-drafter que conserva 32 de las 64 capas del verificador (capas 0-3 y 36-63, con 24 capas Gated DeltaNet y 8 de atencion) y sustituye las capas 4-35 por un mapa lineal aprendido denominado bridge. El resultado es un borrador de aproximadamente la mitad de profundidad que propone tokens que el modelo verificador valida en paralelo.

Su relevancia radica en que la decodificacion especulativa clasica sufre penalizaciones de velocidad en arquitecturas hibridas (atencion + SSM/DeltaNet), y Uno aborda ese problema reutilizando la KV cache y el estado Gated DeltaNet ya comprometidos por el verificador, ademas del embedding y la cabeza de salida del mismo. El checkpoint se distribuye en bf16 (12.176.598.272 parametros en los pesos) y esta pensado para servirse con la pila vLLM-uno (vLLM 0.30.0 con el metodo Uno), tipicamente en su variante cuantizada int4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer con capas Gated DeltaNet y capas de atencion; subconjunto de 32 de las 64 capas del verificador Qwen3.8-27B (capas 0-3 y 36-63) mas un bridge lineal aprendido que reemplaza las capas 4-35 |
| Parametros totales | 12.176.598.272 (pesos del checkpoint en bf16) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de servicio usa `--max-model-len 8192`) |
| Tipos de cuantizacion | bf16 en este repositorio; existe una variante int4 en Celeris-AI/Qwen3.8-27B-Uno-Half-int4 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards `model-0000{1..5}-of-00005.safetensors`, `model.safetensors.index.json`, `bridge.safetensors`, `uno_config.json`, `SHA256SUMS`) |

## Arquitectura y entrenamiento

Uno-Half deriva de Qwen3.8-27B, un modelo hibrido con 64 capas que combina 24 capas Gated DeltaNet y 8 capas de atencion en el subconjunto retenido. El borrador conserva las capas 0-3 y 36-63 del verificador y reemplaza las capas 4-35 por un bridge lineal aprendido con la formula `h_36 = h_4 + h_4 @ W + c`, donde `W` es una matriz bf16 de [5120, 5120] y `c` un vector fp32 de [5120]. Los adaptadores LoRA se fusionan en los pesos mediante `W' = W + 64 · B @ A`, calculado en FP32 a partir del verificador en bf16 y redondeado despues a bf16. El borrador lee la KV cache comprometida y el estado Gated DeltaNet del verificador, y reutiliza su embedding y su cabeza de salida. De los 424 tensores del checkpoint, 176 proyecciones adaptadas contienen `W'` y los 248 restantes (norms, convoluciones, `in_proj_a`, `in_proj_b`, `in_proj_z` y parametros de Gated DeltaNet) son identicos a los del verificador.

El entrenamiento parte de Uno-Full y anade 540 actualizaciones: 240 para el bridge en solitario y 300 para la etapa conjunta. La etapa conjunta uso 38.400 secuencias con 39,5 millones de tokens, cuyas respuestas son las salidas greedy del verificador, y requirio 7,4 horas-GPU en dos H200. Tras el entrenamiento, los adaptadores se fusionan en los pesos. La innovacion tecnica clave es el self-drafting sobre modelo hibrido: en lugar de un borrador independiente, se reutiliza el estado interno del verificador para acelerar la propuesta de tokens sin duplicar el coste de memoria de un modelo auxiliar completo.

## Capacidades

- Generacion de tokens como borrador para decodificacion especulativa: propone hasta 16 tokens por ronda que el verificador valida en paralelo.
- Self-drafting sobre modelo hibrido: lee la KV cache comprometida y el estado Gated DeltaNet del verificador, y comparte su embedding y su cabeza de salida.
- Modo con y sin razonamiento (thinking on / thinking off): el checkpoint reporta metricas de aceptacion en ambos modos.
- Integracion con vLLM mediante la pila vllm-uno (vLLM 0.30.0 con el metodo Uno) y configuracion `--speculative-config`.
- No es un modelo autonomo: no genera respuestas finales por si mismo, solo tokens candidatos que el verificador acepta o rechaza.
- Soporte de tool calling, agentes, vision, audio o multilingue: no disponible en la informacion proporcionada (depende del verificador Qwen3.8-27B, no del borrador).

## Casos de uso

- Aceleracion de inferencia en produccion con Qwen3.8-27B: desplegar el verificador con `--speculative-config '{"method": "uno", "model": "Celeris-AI/Qwen3.8-27B-Uno-Half"}'` para reducir la latencia por token en cargas de generacion greedy, aprovechando que el borrador comparte estado con el verificador.
- Servicio de chat con razonamiento: el checkpoint reporta 4,90 tokens comprometidos por ronda con thinking activado y 5,30 con thinking desactivado sobre 1.055 prompts, lo que lo hace adecuado para escenarios donde el verificador genera cadenas de razonamiento largas.
- Despliegue con presupuesto de memoria ajustado: al conservar solo 32 de 64 capas y existir variante int4, el borrador anade una huella de memoria reducida frente a un draft model independiente de tamano comparable.
- Evaluacion de investigacion sobre decodificacion especulativa en arquitecturas hibridas: el repositorio permite reproducir los experimentos del paper Uno sobre Qwen3.8-27B con los ajustes exactos en `uno_config.json`.
- Integracion en pipelines de vLLM existentes: al servirse como configuracion de speculative decoding en vLLM 0.30.0, se puede incorporar a infraestructuras de serving ya basadas en vLLM sin cambiar el modelo verificado.
- Comparacion de aceptacion entre bf16 e int4: el par Uno-Half y Uno-Half-int4 permite medir el compromiso entre precision del borrador (85% de la longitud de aceptacion de Uno-Full en bf16, 84% en int4) y coste de memoria en el mismo sistema de serving.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tokens comprometidos por ronda (bf16, thinking on) | 4,90 |
| Tokens comprometidos por ronda (bf16, thinking off) | 5,30 |
| Longitud de aceptacion relativa a Uno-Full (bf16) | 85% en ambos modos |
| Longitud de aceptacion relativa a Uno-Full (int4) | 84% |
| Configuracion de evaluacion | 1.055 prompts, decoding greedy, 16 tokens borrador por ronda |
| Throughput del sistema servido | No disponible en este repositorio; se remite a Qwen3.8-27B-Uno-Half-int4 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este checkpoint, ya que es un borrador y no un modelo generativo autonomo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint en bf16 ocupa 24,4 GB en disco (12,18 mil millones de parametros) y la variante int4 reduce sustancialmente esa huella.
- GPU recomendadas: los kernels Uno estan compilados para una H200 (sm_90a) con CUDA 13.0, segun la model card; el entrenamiento se realizo en dos H200.
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada; los kernels del metodo Uno estan orientados a sm_90a.
- Opciones de despliegue: vLLM 0.30.0 con la pila vllm-uno (repositorio ai-celeris/vllm-uno), configurado con `--speculative-config` y `--no-enable-prefix-caching`; el ejemplo de servicio usa `--max-model-len 8192 --gpu-memory-utilization 0.85`.
- Latencia y throughput estimados: no disponibles para este repositorio; la model card remite a la variante int4 para las cifras del sistema servido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uno-Half (bf16) | 12,18 mil millones | No disponible (ejemplo de servicio: 8192) | 4,90 / 5,30 tokens comprometidos por ronda; 85% de la aceptacion de Uno-Full | Apache-2.0 | Hugging Face, requiere vllm-uno |
| Qwen3.8-27B-Uno-Half-int4 | No disponible | No disponible | 84% de la aceptacion de Uno-Full | Apache-2.0 | Hugging Face |
| Qwen3.8-27B-Uno-Full | No disponible | No disponible | Referencia de aceptacion (100%) | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (verificador) | No disponible en la informacion proporcionada | No disponible | Modelo verificado al que sirve el borrador | Apache-2.0 (segun la model card) | Hugging Face |

No se dispone de datos de otros borradores (EAGLE, Medusa u otros) en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo autonomo: `inference: false` en la model card; solo funciona como borrador dentro de un sistema de decodificacion especulativa con el verificador Qwen3.8-27B.
- Dependencia de la pila vllm-uno: el metodo Uno no esta en vLLM estandar y requiere vLLM 0.30.0 con los kernels del repositorio ai-celeris/vllm-uno.
- Restriccion de hardware: los kernels Uno estan compilados para sm_90a (H200) con CUDA 13.0, lo que limita el despliegue a esa generacion de GPU.
- El ejemplo de servicio desactiva el prefix caching (`--no-enable-prefix-caching`), lo que puede afectar a cargas con prefijos compartidos.
- La aceptacion del borrador es del 85% respecto a Uno-Full en bf16 y del 84% en int4, por lo que el rendimiento final depende del verificador y del regimen de decodificacion.
- El paper se anuncia como preprint de arXiv sin enlace publicado ("arXiv link to follow"), por lo que las cifras no son verificables de forma independiente en el momento de redactar esta ficha.
- Idiomas soportados, sesgos y riesgo de alucinacion: no disponibles para este checkpoint; dependen del verificador y del proceso de validacion.
- Licencia Apache-2.0, igual que el verificador, sin restricciones adicionales conocidas para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Celeris-AI/Qwen3.8-27B-Uno-Half
- Variante int4: https://huggingface.co/Celeris-AI/Qwen3.8-27B-Uno-Half-int4
- Coleccion Uno on Qwen3.8-27B: https://huggingface.co/collections/Celeris-AI/uno-on-qwen38-27b-6b23382ef52c855411cfa2db
- Pila de serving vllm-uno: https://github.com/ai-celeris/vllm-uno
- Modelo verificador: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper (pendiente de enlace arXiv): Making Self-Drafting Fast on a Hybrid Model: A Study of Uno on Qwen3.8-27B, Wan, Lu y Clark (2026), arXiv preprint
