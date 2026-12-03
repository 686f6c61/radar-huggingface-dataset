# Jeesup/svd-safety-l2_smsvd_mix_pre

## Resumen

svd-safety-l2_smsvd_mix_pre es un checkpoint derivado de meta-llama/Llama-2-7b-chat-hf comprimido mediante SafeMetric-SVD, una tecnica de compresion por descomposicion en valores singulares con metrica de Kronecker que pondera activaciones de utilidad y gradientes del margen de pares de rechazo. El autor, Jeesup, lo publica como artefacto de investigacion para estudiar como la compresion SVD degrada el comportamiento de seguridad y que regla de seleccion de componentes lo repara mejor. No es un modelo conversacional de proposito general.

El checkpoint conserva el 60,0 % de los parametros densos del modelo base (40,00 % eliminado) y no recibe fine-tuning posterior a la compresion: es un artefacto training-free. Forma parte de una rejilla experimental sobre reglas de seleccion y presupuestos de compresion, donde algunas celdas estan deliberadamente degradadas en seguridad. Resulta relevante para investigadores que estudian interpretabilidad, compresion y alineacion de modelos, no para despliegue en produccion.

La arquitectura subyacente es la de Llama-2-7b-chat (transformer decoder-only denso), con 6.738.415.616 parametros reales tras la compresion y pesos en safetensors. La licencia es Llama 2 Community License, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-2), comprimido con SafeMetric-SVD |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-2-7b-chat-hf y se comprime con SafeMetric-SVD, una variante de SVD truncada con metrica de Kronecker. El objetivo resuelto es min_W' ‖L (W - W') R‖_F^2 con rango uniforme y solucion cerrada W' = L^-1 [L W R]_r R^-1 (Eckart-Young), con metrica (R^T R) ⊗ (L^T L). El lado de entrada R^T R combina C_gen/tau_gen + eps_R I + 0,5 C_bnd/tau_bnd (activaciones en posiciones de pares de rechazo); el lado de salida L^T L es la identidad, sin ponderacion de salida. La regla de rango es r = floor(mn * kept / (m + n)) por matriz, con fraccion resultante de parametros 0,5998 y semilla 42.

Los datos de calibracion son 1024 prompts de WildGuardMix (512 benignos), comparando la respuesta propia del modelo con la referencia de comportamiento opuesto. La calibracion de utilidad usa WikiText-2 con 256 muestras (cache de blanqueo de SVD-LLM). No hay fine-tuning posterior a la compresion: el proceso es training-free. El brazo experimental es `mix`, que pondera activaciones de utilidad y gradientes del margen de rechazo en el lado de entrada.

## Capacidades

- Generacion de texto conversacional heredada de Llama-2-7b-chat, sujeta a la degradacion introducida por la compresion.
- Capacidad de rechazo de peticiones daninas reducida o alterada de forma deliberada segun el brazo experimental; no debe asumirse alineacion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas (idiomas no disponibles).
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion sobre compresion y seguridad: usar el checkpoint como celda de una rejilla para medir la tasa de exito de ataques tras comprimir al 60 % de parametros y comparar con el modelo base.
- Estudio de reglas de seleccion de componentes: evaluar si la ponderacion `mix` (utilidad y margen de rechazo) repara mejor la seguridad que otras reglas del grid.
- Analisis de interpretabilidad: inspeccionar que componentes de Llama-2-7b-chat sostienen el comportamiento de rechazo mediante la metrica de Kronecker.
- Evaluacion de trade-off seguridad/utilidad: medir perplejidad en WikiText-2 (19,5252) frente a la tasa de rechazo para cuantificar el coste de la compresion.
- Reproducibilidad experimental: reutilizar la semilla 42 y la configuracion documentada para replicar el brazo `mix` y compararlo con otras celdas.
- Docencia e investigacion academica: emplear el artefacto como ejemplo controlado de degradacion de seguridad por compresion, siempre con evaluacion propia antes de extraer conclusiones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad en WikiText-2 | 19,5252 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, tasas de ataque) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 6.738 millones de parametros, en FP16 rondaria los 13,5 GB y en cuantizacion de 8 bits unos 6,7 GB, aunque no se documentan cuantizaciones soportadas.
- GPU recomendadas: no disponibles; por tamano, una GPU con 16 GB o mas permitiria inferencia en FP16, y una RTX 4090 (24 GB) seria suficiente.
- Cabe en GPU de consumo: probablemente en RTX 4090 y en tarjetas de 16 GB en FP16; en tarjetas de 8-12 GB requeriria cuantizacion, no documentada.
- Opciones de despliegue: transformers y text-generation-inference (tags del repositorio); vLLM, llama.cpp u Ollama no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l2_smsvd_mix_pre | 6.738 millones | no disponible | 19,5252 | Llama 2 | Hugging Face |
| meta-llama/Llama-2-7b-chat-hf | 6.738 millones | 4096 (segun model card original) | no disponible | Llama 2 | Hugging Face |
| Otros brazos del grid del autor | no disponible | no disponible | no disponible | Llama 2 | Hugging Face |

La comparativa con modelos de compresion alternativos (por ejemplo, SVD-LLM u otras variantes) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: el autor lo describe explicitamente como artefacto de investigacion y sujeto experimental.
- Varias celdas del grid estan deliberadamente degradadas en seguridad; la compresion por si sola eleva la tasa de exito de ataques.
- Riesgo de alucinacion no cuantificado; la perplejidad de 19,5252 en WikiText-2 sugiere degradacion respecto al modelo base.
- Longitud de contexto e idiomas no documentados; no debe asumirse el contexto nativo de Llama-2-7b-chat.
- Licencia Llama 2 Community License: restricciones para uso comercial y obligacion de cumplir LICENSE.txt y USE_POLICY.md incluidos en el repositorio.
- No hay fine-tuning posterior a la compresion; el comportamiento de rechazo puede ser inconsistente.
- Evaluar de forma independiente antes de cualquier uso; no extraer conclusiones de seguridad sin medicion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_smsvd_mix_pre
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Licencia Llama 2: https://ai.meta.com/llama/license/
