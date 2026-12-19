# adamhadani/onepass-gemma-4-31b-v7

## Resumen

`onepass-gemma-4-31b-v7` es un adaptador LoRA de rango 64 sobre el modelo base `google/gemma-4-31B-it`, desarrollado por el usuario `adamhadani`. No es un modelo generativo al uso: es un "decision model" de tipo System One que, dado un estado textual o JSON, una pregunta tipada (elección entre opciones, sí/no o puntuación ordenada) y una lista de opciones, devuelve una distribución de probabilidad calibrada sobre esas opciones en un único forward pass, sin generar ningún token.

El adaptador se sirve mediante PEFT o vLLM y emplea una cabeza causal `LabelHead` con configuración `questions_first=True` y lectura doble hasta 3.000 tokens. La innovación principal es el plegado de la temperatura de decisión (`T=1,485857`) dentro de `Gemma4RMSNorm` y `final_logit_softcapping`, lo que permite servir con `enable_lora=False` en `fp8_per_block` y reducir la latencia entre un 26 % y un 42 % frente a `FlexDM-LoRA 2.1` en una RTX PRO 6000.

Su relevancia radica en que convierte un LLM de 31.000 millones de parámetros en un clasificador calibrado de baja latencia (mediana de 84,7 ms en OpenDecisions) con licencia CC BY-SA 4.0 y datos de entrenamiento estrictamente compatibles con esa licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (`r=64`, `lora_alpha=54.4`) sobre transformer `google/gemma-4-31B-it` con cabeza causal `LabelHead` |
| Parametros totales | ~31.000 millones (modelo base); adaptador LoRA de ~1,96 GB en safetensors |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `read_twice_max_tokens=3000` (lectura doble configurada); contexto máximo del base no disponible |
| Tipos de cuantizacion | `fp8_per_block` (verificado en vLLM); `bfloat16` en el ejemplo de PEFT |
| Idiomas soportados | `en`, `multilingual` |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `safetensors` (PEFT); subcarpeta `vllm_lora/` con `adapter_model.safetensors` y `adapter_config.json` |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de rango 64 (`lora_alpha=54.4`, con `lora_scale=0.85` de WiSE-FT ya incorporado en `lora_B` del fichero `trainable.safetensors`) montado sobre `google/gemma-4-31B-it` en la revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`. La cabeza de decisión es causal (`LabelHead`), con `questions_first=True`, lectura doble hasta 3.000 tokens y estrategia `low_conf_reverse_smart` (`reverse_below=0.85`) para el ordenamiento de opciones. En las capas de Gemma-4 con `attention_k_eq_v`, el adaptador copia `k_proj` a `v_proj`.

El entrenamiento se realizó exclusivamente con datos públicos permisivos o compatibles con CC BY-SA 4.0 y datos sintéticos, sin filas de `j11_generator` ni de `OpenDecisions`, y con decontaminación completa de identidad y estado del Decision Index 0.3. No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO; esa información no está disponible. La temperatura de decisión se pliega en `Gemma4RMSNorm` y `final_logit_softcapping`, de modo que el modelo se sirve a temperatura estándar 1,0 con `enable_lora=False`.

## Capacidades

- Clasificación de decisión calibrada en un único forward pass: devuelve una distribución de probabilidad sobre opciones sin generar tokens.
- Tres tipos de pregunta: `choice` (elección entre opciones), `noul` (sí/no) y `score` (puntuación ordenada).
- Entrada de estado en texto libre o JSON, con preguntas formuladas antes del estado (`questions_first=True`).
- Lectura doble hasta 3.000 tokens para estados largos.
- Estrategia de ordenamiento de baja confianza (`low_conf_reverse_smart`, `reverse_below=0.85`).
- Temperaturas de servicio calibradas por tipo de pregunta: `choice=1,4859`, `noul=1,4291`, `score=1,6356`.
- Soporte multilingüe declarado (`en`, `multilingual`), aunque los benchmarks publicados son en inglés.
- Integración con vLLM (`OnepassVllmEngine`) y con la librería `onepass` (`DecisionEngine`, `Choice`, `Noul`).
- No dispone de generación de texto libre, visión, audio ni tool calling; es un clasificador, no un asistente conversacional.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia, el modelo devuelve en un forward pass la probabilidad de que corresponda a `billing`, `shipping` o `sales`, con latencia mediana inferior a 100 ms, lo que permite clasificar en tiempo real sin coste de generación.
- Triaje de urgencia: con una pregunta `noul` del tipo "¿está el cliente bloqueado ahora mismo?", el modelo produce una probabilidad calibrada que puede umbralizarse para escalar a un humano.
- Puntuación ordenada de candidatos: con preguntas `score`, se puede ordenar una lista de respuestas, documentos o acciones por relevancia usando la distribución de probabilidad como señal de ranking.
- Enrutamiento de agentes en pipelines multi-paso: cada paso del agente puede consultar al modelo para elegir la siguiente herramienta o acción entre un conjunto cerrado, aprovechando su calibración (86,41 de calibración en el split de test de OpenDecisions).
- Filtrado y moderación de contenido: la formulación como elección o sí/no permite construir clasificadores binarios o multiclase calibrados con un modelo de 31B sin generar texto, reduciendo el coste frente a un LLM generativo.
- Evaluación de decisiones en producción: el modelo está pensado para el benchmark Decision Index (DI-lite, 9.743 peticiones, 37 benchmarks), por lo que sirve como motor de decisión evaluable y reproducible en pipelines de investigación.
- Clasificación de documentos largos: la lectura doble de hasta 3.000 tokens permite procesar contratos, informes o correos extensos y devolver una decisión tipada sobre ellos.

## Benchmarks y rendimiento

Mediciones realizadas en 1× NVIDIA RTX PRO 6000 Blackwell (96 GB), `fp8_per_block`, `TRITON_ATTN`, `concurrency=1`, `vllm==0.30.0`, `transformers==5.16.1`.

OpenDecisions (`jgeuter/OpenDecisions`, 2.352 elementos):

| Modelo / split | Capacidad | Inteligencia | Calibración | Choice / Noul / Score Acc | Soft TVD | Latencia mediana |
|---|---:|---:|---:|---|---:|---:|
| Stock `google/gemma-4-31B-it` (sin calibrar) | 72,3 | — | — | — | — | — |
| Stock `google/gemma-4-31B-it` (calibrado) | 79,3–79,6 | — | — | — | — | — |
| Baseline propietario `Jev` | 80,1 | — | — | — | — | — |
| `onepass-gemma-4-31b-v7` (dev, n=1.180) | 84,25 | 81,58 | 86,92 | 91,9 % / 91,8 % / 82,3 % | 0,1499 | 84,8 ms |
| `onepass-gemma-4-31b-v7` (test, n=1.172) | 83,74 | 81,06 | 86,41 | 89,6 % / 92,2 % / 86,7 % | 0,1530 | 84,7 ms |

Decision Index DI-lite (`dilite-light-s1`, 9.743 peticiones, 37 benchmarks) y `latency-750`:

| Modelo (RTX PRO 6000, concurrency=1) | DI-lite Skill | Raw | Breadth | latency-750 Med / Mean / p80 / p95 |
|---|---:|---:|---:|---|
| `FlexDM-LoRA 2.1` | 68,43 | — | — | 201,6 / 714,8 / 897,1 / 2.968,1 ms |
| `onepass-gemma-4-31b-v7` | 68,38 | 75,82 | 67,79 | 149,4 / 503,6 / 521,4 / 1.976,1 ms |

Desglose por área en DI-lite: Knowledge 57,27 · Language 64,08 · Retrieval 73,99 · Tools 85,22 · Arts 59,04. La evaluación completa sobre Public 0.3 (140.620 filas) estaba en curso en el momento de publicar la model card.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene ~31.000 millones de parámetros; en `bfloat16` requiere aproximadamente 62 GB de VRAM, y en `fp8_per_block` alrededor de 31–35 GB. El adaptador LoRA añade ~1,96 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB), A100 80 GB, H100 80 GB. La configuración verificada usa una única RTX PRO 6000.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bfloat16 ni en fp8 con el modelo completo; requeriría cuantizaciones más agresivas no documentadas en la información disponible.
- Despliegue: vLLM (`vllm==0.30.0`, `transformers==5.16.1`, `torch==2.13.0+cu130`) con `enable_lora=False` y `fp8_per_block` tras plegar la temperatura; también PEFT/Transformers mediante la subcarpeta `vllm_lora/`.
- Latencia: mediana de 84,7 ms en OpenDecisions (test) y 149,4 ms en `latency-750`; p95 de 1.976,1 ms en `latency-750`. Mejora del 25,9 % al 41,9 % frente a `FlexDM-LoRA 2.1` en todos los percentiles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OpenDecisions (capacidad) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `onepass-gemma-4-31b-v7` | ~31B + LoRA r=64 | 3.000 tokens (lectura doble) | 83,74 (test) | CC BY-SA 4.0 | Hugging Face |
| `google/gemma-4-31B-it` (stock calibrado) | ~31B | No disponible | 79,3–79,6 | Gemma (no disponible en detalle) | Hugging Face |
| `FlexDM-LoRA 2.1` | No disponible | No disponible | DI-lite Skill 68,43 | No disponible | No disponible |
| Baseline propietario `Jev` | No disponible | No disponible | 80,1 | Propietaria | No disponible |

## Limitaciones y advertencias

- Es un clasificador de decisión, no un modelo generativo: no produce texto libre ni mantiene conversaciones.
- Los benchmarks publicados son en inglés; el soporte multilingüe está declarado pero no cuantificado.
- La evaluación completa sobre Public 0.3 (140.620 filas) no estaba finalizada al publicar la model card.
- La licencia CC BY-SA 4.0 obliga a compartir las obras derivadas bajo la misma licencia y a dar atribución; puede ser restrictiva para uso comercial propietario.
- El modelo base `google/gemma-4-31B-it` tiene sus propias condiciones de uso que deben respetarse además de la licencia del adaptador.
- Riesgo de alucinación no aplica en el sentido generativo, pero la calibración de probabilidades depende de la temperatura de servicio configurada (`served_temperatures.json`); usar temperaturas distintas degrada la calibración.
- El adaptador está fijado a la revisión `842da3794eaa0b77d5f08bae87a17459d91ff475` del base; otras revisiones pueden romper la compatibilidad.
- La estrategia `low_conf_reverse_smart` con `reverse_below=0.85` es específica para el ordenamiento de opciones y debe respetarse en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/adamhadani/onepass-gemma-4-31b-v7
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Paper de referencia OpenDecisions: https://arxiv.org/abs/2610.17205
- Dataset OpenDecisions: https://huggingface.co/datasets/jgeuter/OpenDecisions
