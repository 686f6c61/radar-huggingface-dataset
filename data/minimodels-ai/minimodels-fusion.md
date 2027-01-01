# minimodels-ai/minimodels-fusion

## Resumen

Minimodels Fusion es un checkpoint de decisión fusionado de 31.000 millones de parámetros publicado por minimodels-ai el 23 de diciembre de 2026 y actualizado el 31 de diciembre del mismo año. Se presenta como un modelo único (single-model fused) que integra en un solo juego de pesos los componentes de dos modelos previos: `MachinePulseAI/karpo-decision-31B` (basado en `google/gemma-4-31B-it`) y `PelaAI/KnowLine-31B-Gen2`, ambos con licencia Apache-2.0. Su propósito declarado es servir como cabecera de decisión y clasificación de texto (pipeline `text-classification`) dentro del ecosistema Minimodels Skyfall mediante la bandera `--decision-head-readout` y una longitud máxima de 49.152 tokens.

El modelo se posiciona en el HF Decision Index con una puntuación total de 74,1 (empate en el puesto 2, séptimo en ranking bruto), lo que supone +7,8 puntos frente a Jev 1.16 (66,3). En el conjunto público oficial Decision Index 0.3 (140.620 filas) obtiene 75,14 en `balanced_skill` y 81,01 en Balanced Raw, con cobertura del 100% sobre 43 benchmarks repartidos en cinco áreas. Es relevante ahora porque ofrece una latencia de 114 ms de mediana en una RTX PRO 6000 y un 99,9% de fiabilidad en una muestra serial de 1.000 llamadas, lo que lo sitúa como candidato para pipelines de decisión y enrutamiento en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4`; checkpoint de decisión fusionado sobre base tipo transformer) |
| Parametros totales | 31.273.088.876 (31B) |
| Parametros activos | no disponible |
| Longitud de contexto | 49.152 tokens (`MAX_LEN = 49152`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`readout.safetensors` incluido) |

## Arquitectura y entrenamiento

La model card describe Minimodels Fusion como un checkpoint de decisión fusionado de 31B construido a partir de `MachinePulseAI/karpo-decision-31B`, derivado a su vez de `google/gemma-4-31B-it`, y de `PelaAI/KnowLine-31B-Gen2`. La arquitectura concreta (tipo de atención, capas, configuración MoE o densa) no está detallada en la información disponible. El modelo conserva el archivo `readout.safetensors` y aplica una calibración de temperatura fija `T = {choice: 1.5, noul: 1.5, score: 1.5}` definida en `configs/calibration.json`.

El entrenamiento o proceso de fusión no se describe en detalle: no se indica el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. Sí se documenta una innovación técnica relevante: el uso de una atención global con online-softmax en teselas (tiled) para secuencias largas, con bloques de 128×1024 cuando el número de claves supera 24.576 y activación a partir de 12.288. Esta técnica es la que permite alcanzar el 99,9% de fiabilidad en la muestra de 1.000 llamadas y sostener el contexto declarado de 49.152 tokens.

## Capacidades

- Clasificación de texto y toma de decisiones sobre opciones (cabecera de decisión con salidas `choice`, `noul` y `score`).
- Enrutamiento y selección entre alternativas, con calibración de temperatura por salida.
- Evaluación de habilidades equilibradas: la model card reporta cobertura del 100% en áreas de herramientas, recuperación, lenguaje, artes y conocimiento.
- Procesamiento de contextos largos de hasta 49.152 tokens mediante atención global con online-softmax en teselas.
- Capacidad multilingüe: no disponible según los metadatos del Hub.
- Generación de texto libre, visión, audio o modo de razonamiento explícito: no se documentan en la información disponible.

## Casos de uso

- Enrutamiento de solicitudes en una plataforma multiagente: el modelo actúa como cabecera de decisión (`POST /v1/systemone` en Minimodels Skyfall) para elegir qué herramienta o flujo ejecutar, gracias a su área `tools` con un 88,70% de skill y 90,19% en bruto.
- Clasificación y filtrado de consultas en atención al cliente: con 49.152 tokens de contexto puede procesar conversaciones multi-turno extensas y emitir una decisión calibrada sobre la siguiente acción.
- Verificación automática de respuestas en pipelines de QA: sus métricas de calibración (NLL = 0,1406, Brier = 0,0626 sobre 7.476 preguntas graduadas) permiten usar la puntuación como umbral de confianza.
- Evaluación de relevancia en sistemas de recuperación: la puntuación `retrieval` de 77,04% de skill lo hace apto para reordenar o descartar documentos candidatos en un pipeline RAG.
- Decisión de continuar o detener en agentes de múltiples pasos: la salida `noul` con temperatura calibrada sirve para decidir cuándo no actuar o no responder.
- Despliegue en hardware Blackwell en producción: su empaquetado en Docker (`docker run --gpus all`) y una latencia de mediana de 114 ms en RTX PRO 6000 permiten integrarlo como servicio HTTP detrás de un balanceador.

## Benchmarks y rendimiento

Los datos publicados provienen del HF Decision Index y del suite públicoDecision Index 0.3 (140.620 filas):

| Benchmark / metrica | Resultado |
|---|---:|
| Rank / Full Score (HF Decision Index) | Tied #2 (7.º bruto) · 74,1 |
| Mejora vs Jev 1.16 (66,3) | +7,8 |
| Public / Private same-skills / New domains | 75,1 · 70,5 · 62,5 |
| Answered | 100,0% (110.201 / 110.201) |
| Paridad de verificación en lab privado | 100,00% (827 filas) |
| Decision Index 0.3 Public (`balanced_skill`) | 75,14 |
| Balanced Raw | 81,01 |
| Breadth Skill | 74,75 |
| Completadas | 140.178 puntuables (0 errores, 100,00% cobertura) |
| Latencia p50 / p80 / p95 / p99 / media | 125,72 / 396,04 / 1.000,01 / 3.696,22 / 384,63 ms |
| Latencia p50 / p95 (1× RTX PRO 6000, 1.000 llamadas) | 114 ms / 794 ms |
| Precisión y calibración (7.476 preguntas) | 84,54% (6.320/7.476) · NLL 0,1406 · Brier 0,0626 |
| Fiabilidad | 99,9% (999/1.000) |
| VRAM | 57,18 GiB activa / 68,60 GiB pico |
| Media de 36 benchmarks vs `karpo-decision-31B` | 79,90% vs 79,86% (+0,04 pp) |
| Media de 36 benchmarks vs `KnowLine 31B Gen2` | 79,90% vs 78,28% (+1,61 pp) |

Desglose por área del suite público Decision Index 0.3:

| Area | Benchmarks | Skill | Raw | Cobertura |
|---|---:|---:|---:|---:|
| tools | 5 | 88,70% | 90,19% | 100,00% |
| retrieval | 6 | 77,04% | 81,46% | 100,00% |
| language | 9 | 77,06% | 84,05% | 100,00% |
| arts | 6 | 67,79% | 80,43% | 100,00% |
| knowledge | 11 | 64,98% | 71,34% | 100,00% |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 57,18 GiB activa y 68,60 GiB pico en cargas estándar; como referencia, cualquier despliegue con pesos en fp16 de ~31B requiere al menos ~62 GiB de VRAM solo para pesos, por lo que el uso en cuantización no está documentado.
- GPU recomendadas: RTX PRO 6000 (amplitud medida en la model card, tanto en configuraciones GCP, Vast y HF); en la documentación se instruye el despliegue en Blackwell (`compute_cap == 12.0`), por lo que la pasarela indicada se orienta a RTX Blackwell.
- Cabe en consumer GPU: no de forma directa; con 68,60 GiB de pico no cabe en tarjetas de consumo como la RTX 4090 (24 GiB) o similares. No se documentan opciones de cuantización que reduzcan el requisito.
- Opciones de despliegue: imagen Docker del repositorio (`docker build --platform linux/amd64 -t minimodels-fusion .`) con `docker run --rm --gpus all -p 127.0.0.1:8000:8000 minimodels-fusion`, servicio HTTP `POST /v1/systemone` en el puerto 8000 y endpoint `GET /health` para verificar el estado de carga. También se indica su servido mediante Minimodels Skyfall con la bandera `--decision-head-readout`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 114 ms y p95 de 794 ms en 1× RTX PRO 6000; en el suite de 140.620 filas sobre mix de GCP/Vast/HF, p50 = 125,72 ms, p80 = 396,04 ms, p95 = 1.000,01 ms, p99 = 3.696,22 ms y media = 384,63 ms. En muestra serial de 1.000 llamadas: p50 = 166,3 ms, p80 = 888,3 ms, media = 737,8 ms, p95 = 3.548,1 ms. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Index (skill) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minimodels-ai/minimodels-fusion | 31.273.088.876 | 49.152 | 75,14 (`balanced_skill`) · 74,1 Full Score | Apache-2.0 | Hugging Face, 129 descargas |
| MachinePulseAI/karpo-decision-31B | 31B | no disponible | 79,86% (media 36 benchmarks) | no disponible | citado como componente |
| PelaAI/KnowLine-31B-Gen2 | 31B | no disponible | 78,28% (media 36 benchmarks) | Apache-2.0 | citado como componente |
| Jev 1.16 | no disponible | no disponible | 66,3 Full Score | no disponible | referencia de comparación |

La comparativa directa con `karpo-decision-31B` y `KnowLine 31B Gen2` muestra una ganancia de +0,04 pp y +1,61 pp respectivamente en la media de 36 benchmarks. Frente a Jev 1.16 la mejora en Full Score es de +7,8 puntos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: el modelo no genera texto libre en el modo de decisión; la calibración (NLL 0,1406, Brier 0,0626) indica probabilidades razonablemente ajustadas, aunque la precisión global en la muestra graduada es del 84,54%, por lo que un 15,46% de las decisiones son incorrectas.
- Idiomas: los metadatos del Hub no listan idiomas soportados; no hay garantía de comportamiento en castellano ni en otros idiomas distintos del inglés de los benchmarks.
- La instalación y el servido requieren `compute_cap == 12.0` (RTX Blackwell) según la documentación; no se detalla compatibilidad con Ampere, Hopper u otras arquitecturas.
- El archivo `NOTICES.md` recoge atribuciones de componentes; cualquier uso en producción debe revisar las condiciones de los modelos de origen (ambos Apache-2.0 según la card).
- La evaluación de benchmarks proviene del propio autor a través del HF Decision Index y del repositorio `apolinario/decision-index` (PR #695), sin revisión independiente documentada.
- Uso comercial: Apache-2.0 lo permite, pero la licencia de `MachinePulseAI/karpo-decision-31B` no se detalla en la información disponible.
- No hay datos de cuantización, por lo que el despliegue queda ligado a hardware de al menos 68,60 GiB de VRAM pico.

## Enlaces

- Hugging Face: https://huggingface.co/minimodels-ai/minimodels-fusion
- Minimodels Skyfall: https://huggingface.co/minimodels-ai/skyfall
- Modelo componente `MachinePulseAI/karpo-decision-31B`: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Modelo componente `PelaAI/KnowLine-31B-Gen2`: https://huggingface.co/PelaAI/KnowLine-31B-Gen2
- Modelo base `google/gemma-4-31B-it`: https://huggingface.co/google/gemma-4-31B-it
- HF Decision Index (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Repositorio `decision-index` (PR #695): https://github.com/apolinario/decision-index/pull/695
- Perfil en X/Twitter: https://x.com/minimodels_ai
