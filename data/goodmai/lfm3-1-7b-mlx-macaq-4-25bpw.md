# goodmai/LFM3-1.7B-MLX-MACaQ-4.25bpw

## Resumen

LFM3-1.7B-MLX-MACaQ-4.25bpw es una cuantización del modelo LFM3-1.7B de Liquid AI, publicada por el usuario goodmai como espejo sin modificar del checkpoint original de hermitdave. El modelo base pertenece a la familia LFM3 (Liquid Foundation Models), una arquitectura híbrida que combina convoluciones, atención deslizante y atención completa, diseñada para generación de texto y conversación. Esta versión aplica la técnica de cuantización MACaQ con rotación de Hadamard, en formato MXFP4 W4A16, lo que reduce el peso del artefacto a 1,3 GB frente a los 3,46 GB del modelo en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 1,7B parámetros en hardware Apple Silicon mediante MLX, con una fidelidad respecto al modelo original que el autor documenta con métricas de perplejidad y evaluaciones zero-shot. El checkpoint requiere `trust_remote_code=True` porque incluye un módulo de runtime personalizado (`macaq_model.py`) que implementa la decodificación de los pesos empaquetados.

El modelo está pensado para desarrolladores que quieran desplegar inferencia local en Macs con chip M-series, priorizando el ahorro de memoria y una velocidad de decodificación superior a la del modelo en BF16, a costa de una ligera degradación en perplejidad y de una mayor complejidad de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm3` (`Lfm3ForCausalLM`), híbrida conv / atención deslizante / atención completa, 24 capas |
| Parametros totales | 1,7B (según model card); 492.084.992 en los safetensors del repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 W4A16, 4,25 bpw, escala per-channel D1 + Hadamard ortonormal de bloque 32, group_size=32 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (other) |
| Formato de pesos | MLX packed (`mxfp4`), safetensors + `macaq_model.py` (custom code) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura híbrida de 24 capas que alterna convoluciones, atención deslizante y atención completa, con un tamaño oculto de 2048, tamaño intermedio de 7680 y un vocabulario de 128.000 tokens. Esta combinación busca reducir el coste computacional de la atención completa en contextos largos manteniendo capacidad expresiva. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación de esta ficha es la cuantización MACaQ con rotación de Hadamard: se aplica una transformación ortonormal de Hadamard por bloques de 32 sobre los pesos antes de cuantizar a MXFP4, lo que reduce el error de cuantización. Se cuantizan 153 capas lineales del decodificador, mientras que los embeddings y las normas se mantienen en BF16. El resultado es un promedio de 4,25 bits por peso sobre los pesos cuantizados y un artefacto de 1,305 GB. El checkpoint incluye un módulo de runtime (`macaq_model.py`) declarado en el config, por lo que la carga exige `trust_remote_code=True`.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y respuesta a preguntas de conocimiento general, evaluado en tareas zero-shot como arc_challenge, arc_easy, hellaswag, winogrande y mmlu.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Ejecución local en Apple Silicon mediante MLX y el runtime Basalt.

## Casos de uso

- Inferencia local en Macs con chip M-series: el modelo cabe en memoria unificada de 8 GB o más y ofrece 132,6 tok/s de decodificación a contexto de ~1K en un M3 Max de 64 GB, lo que lo hace adecuado para asistentes personales que deben funcionar sin conexión.
- Prototipado rápido de aplicaciones conversacionales: la carga vía `mlx_lm.load` con `trust_remote_code=True` permite tener un chatbot funcional en pocas líneas de Python, útil para validar ideas antes de pasar a modelos mayores.
- Generación de texto asistida en editores y herramientas de escritura: con 1,3 GB de artefacto y decodificación por encima de 130 tok/s, es viable integrarlo en un flujo de autocompletado o reescritura sobre hardware de consumo.
- Evaluación de técnicas de cuantización: el checkpoint documenta métricas de perplejidad, KL y acuerdo top-1 frente al profesor BF16, por lo que sirve como referencia reproducible para comparar métodos como DWQ o MACaQ sin rotación.
- Despliegue de servidor local con Basalt: el comando `basalt serve` permite exponer el modelo como servicio en una máquina Apple Silicon, adecuado para entornos de desarrollo o demos internas.
- Investigación sobre arquitecturas híbridas: al ser un LFM3 con capas conv, deslizante y completa, permite estudiar el comportamiento de estos modelos bajo cuantización agresiva sin necesidad de infraestructura GPU dedicada.
- Docencia y experimentación con MLX: el modelo y su shim de runtime son un ejemplo práctico de cómo empaquetar pesos MXFP4 personalizados y cargarlos con código remoto en el ecosistema MLX.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 test (256 filas x 512 tokens, 130.816 tokens):

| Modelo | Perplejidad | vs BF16 |
|---|---:|---:|
| BF16 | 30,839 ± 0,289 | — |
| MACaQ weight-only (histórico) | 35,472 ± 0,336 | +4,63 |
| DWQ de Liquid AI 4-bit | 29,382 ± 0,262 | −1,46 |
| Este modelo (Hadamard) | 33,732 ± 0,319 | +2,89 |

Protocolo de fidelidad token-level (8 filas compartidas x 256 tokens):

| Modelo | PPL | KL(ref‖q) ↓ | Acuerdo top-1 ↑ |
|---|---:|---:|---:|
| MACaQ weight-only | 47,184 | 0,2881 | 73,53% |
| DWQ | 37,049 | 0,1534 | 80,00% |
| Este modelo (Hadamard) | 39,597 | 0,1251 | 82,16% |

Zero-shot (5 tareas x 400 ítems idénticos, intervalos Wilson 95%):

| Tarea | BF16 | Hadamard | Recuperación |
|---|---:|---:|---:|
| arc_challenge | 0,2175 | 0,2100 | 0,9655 |
| arc_easy | 0,4175 | 0,3900 | 0,9341 |
| hellaswag | 0,3800 | 0,3700 | 0,9737 |
| winogrande | 0,4800 | 0,5050 | 1,0521 |
| mmlu | 0,2975 | 0,2775 | 0,9328 |
| Media | — | — | 0,9716 |

Rendimiento medido en M3 Max (64 GB), 256 tokens generados, warmup de 8 tokens:

| Contexto | Modelo | Prompt tok/s | Decode tok/s | Pico GB |
|---|---|---:|---:|---:|
| ~1K | BF16 | 3244,7 | 79,0 | 4,41 |
| ~1K | MACaQ weight-only | 3245,5 | 167,6 | 4,41 |
| ~1K | DWQ | 3245,7 | 167,0 | 4,41 |
| ~1K | Este modelo (Hadamard) | 2900,6 | 132,6 | 4,41 |
| ~8K | BF16 | 3281,6 | 75,4 | 4,95 |
| ~8K | MACaQ weight-only | 3071,9 | 161,6 | 4,95 |
| ~8K | DWQ | 3162,7 | 156,5 | 4,95 |
| ~8K | Este modelo (Hadamard) | 2851,5 | 129,0 | 4,95 |

El autor indica que ninguna tarea muestra degradación significativa bajo McNemar pareado exacto (Bonferroni alpha=0,01; p sin corregir más pequeño = 0,16). El checkpoint no es estadísticamente lossless bajo la regla 0,99, pero es indistinguible del BF16 en estos ítems.

## Requisitos de hardware

- VRAM/memoria estimada: el artefacto pesa 1,305 GB; el pico medido en inferencia es de 4,41 GB a contexto ~1K y 4,95 GB a ~8K.
- GPU recomendadas: Apple Silicon con MLX (medido en M3 Max de 64 GB). No hay datos para GPU NVIDIA o AMD en la información disponible.
- Cabe en hardware de consumo: sí, en Macs con memoria unificada de al menos 8 GB; el pico medido de 4,41-4,95 GB lo permite.
- Opciones de despliegue: `mlx-lm` (API Python con `trust_remote_code=True`), Basalt (`basalt run` / `basalt serve`). La CLI `mlx_lm.generate --trust-remote-code` falla con `KeyError: 'conv'` en la configuración de rope híbrida de LFM3 con mlx-lm 0.32.2.
- Latencia y throughput: 132,6 tok/s de decodificación a ~1K de contexto y 129,0 tok/s a ~8K en M3 Max; prompt processing de 2900,6 tok/s a ~1K y 2851,5 tok/s a ~8K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Este modelo (LFM3-1.7B MACaQ Hadamard) | 1,7B | no disponible | 33,732 | lfm1.0 | MLX, Apple Silicon |
| LFM3-1.7B BF16 (base) | 1,7B | no disponible | 30,839 | lfm1.0 | MLX / varios |
| LFM3-1.7B MACaQ weight-only | 1,7B | no disponible | 35,472 | lfm1.0 | MLX |
| LFM3-1.7B DWQ 4-bit | 1,7B | no disponible | 29,382 | lfm1.0 | MLX |

La comparativa se limita a variantes de cuantización del mismo modelo base, ya que la información proporcionada no incluye datos de modelos de otros desarrolladores con los que contrastar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica y los idiomas soportados no están documentados.
- Restricciones de licencia: licencia lfm1.0, que puede imponer condiciones para uso comercial; conviene revisar el enlace de licencia antes de desplegar en producción.
- Requiere `trust_remote_code=True` y ejecuta `macaq_model.py` del repositorio, lo que implica confiar en código de terceros.
- La CLI de mlx-lm está rota para LFM3 con la versión indicada; hay que usar la API Python.
- Degradación medible frente a BF16: +2,89 de perplejidad en WikiText-2 y recuperación media zero-shot de 0,9716, con mmlu y arc_easy por debajo de 0,94.
- El rendimiento de decodificación es inferior al del checkpoint weight-only (132,6 frente a 167,6 tok/s a ~1K) y el artefacto es un 42% más grande.
- Los datos de rendimiento proceden de una sola ejecución por celda, sin promedio de tres runs, por lo que son indicativos.
- El modelo es un espejo de un repositorio de terceros (hermitdave); la autoría y el mantenimiento corresponden al upstream.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/LFM3-1.7B-MLX-MACaQ-4.25bpw
- Repositorio upstream: https://huggingface.co/hermitdave/LFM3-1.7B-MLX-MACaQ-4.25bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Repositorio MACaQ: https://github.com/huawei-csl/MACaQ
