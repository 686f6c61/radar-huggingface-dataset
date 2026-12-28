# EduardoMora/ColdSnow-Qwen3.8-27B

## Resumen

ColdSnow-Qwen3.8-27B es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.8-27B, publicado por EduardoMora, orientado a la clasificación de texto y a la emisión de decisiones probabilísticas tipadas. El modelo no genera texto libre: realiza una única pasada de prefill y expone la distribución de probabilidad sobre un conjunto reducido de candidatos, con un coste de `output_tokens = 0`. Está pensado para tareas de decisión con calibración, como elección entre opciones (`choice`), evaluación binaria con abstención (`noul`) y puntuación ordinal (`score`).

El autor lo presenta como un "decision model" de un solo paso ("System One"), entrenado y calibrado específicamente para el conjunto de evaluación JevBench, con una declaración explícita de que no se usaron ítems de JevBench (ni públicos ni sellados) durante el ajuste ni la calibración. La calibración por tipo se aplica a posteriori mediante temperaturas almacenadas en `calibration.json`.

Es relevante porque propone una interfaz de inferencia no generativa (lectura directa de logits sobre candidatos) con métricas de calibración (Brier, ECE, RPS) y consistencia ante paráfrasis, lo que encaja en pipelines de decisión automatizada donde importa más la probabilidad calibrada que el texto producido. El repo ocupa 53,8 GB y los metadatos del Hub declaran 26.895.998.464 parámetros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo `qwen3_5_text`, según los tags del Hub); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (pesos completos según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo distribuye pesos en BF16; no se listan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un fine-tune con fusión de pesos (merged BF16) sobre Qwen/Qwen3.8-27B. La información disponible no detalla la arquitectura interna más allá de la familia `qwen3_5_text` indicada en los tags, ni el número de tokens de entrenamiento, la composición del dataset o si se emplearon técnicas de alineación como RLHF o DPO.

La innovación principal es la interfaz de inferencia: una única pasada de prefill con `enable_thinking=False`, un prefijo final `"Answer:\n"` y lectura de logits con `logits_to_keep=1`, de modo que no se generan tokens (`output_tokens = 0`). Sobre esa distribución se aplican temperaturas de calibración por tipo de tarea (`choice`, `noul`, `score`) definidas en `calibration.json`. El autor declara que no se utilizaron ítems de JevBench ni en el ajuste ni en la calibración, lo que evita contaminación del benchmark declarado.

## Capacidades

- Clasificación de texto y decisión entre opciones candidatas (`choice`) en una sola pasada de prefill.
- Evaluación binaria con banda de abstención (`noul`), con umbrales 0.20/0.80 en la métrica JevCC.
- Puntuación ordinal (`score`) con métrica de error absoluto medio ordinal (MAE).
- Salida probabilística calibrada (temperaturas por tipo aplicadas a posteriori).
- Consistencia ante paráfrasis: 0,972 en el conjunto de 36 pares evaluado.
- Integración con vLLM mediante prefix caching y un shim `/v1/systemone` compatible con TypeSafe/JevBench.
- Adaptador directo en proceso (`Qwen38JevAdapter`) con `logits_to_keep=1` y verificación de conformidad sin violaciones ni avisos.
- No se documentan capacidades de generación libre, tool calling, agentes, visión ni audio.

## Casos de uso

- Enrutamiento de peticiones con probabilidad calibrada: leer directamente la distribución sobre un conjunto de rutas candidatas (`choice`) permite decidir con un umbral de confianza y derivar a revisión humana cuando la probabilidad es baja, gracias a la calibración por temperatura incluida.
- Moderación con abstención explícita: la tarea `noul` con banda 0.20/0.80 permite clasificar contenido como aceptable o no aceptable y abstenerse cuando la confianza cae en la zona intermedia, reduciendo falsos positivos en producción.
- Puntuación automática de respuestas o ítems: la tarea `score` con MAE ordinal de 0,1359 sirve para evaluar rúbricas en plataformas educativas o de anotación, donde se necesita una nota en escala ordinal y no texto explicativo.
- Control de calidad en pipelines de anotación: el modelo actúa como decisor rápido (`output_tokens = 0`) para validar etiquetas existentes y marcar desacuerdos antes de publicar datasets.
- Evaluación de robustez semántica: la consistencia ante paráfrasis de 0,972 permite usarlo como comprobador de que dos formulaciones equivalentes de una pregunta producen la misma decisión.
- Puerta de seguridad en agentes: integrado como shim `/v1/systemone` sobre vLLM, puede decidir si una acción propuesta por un agente se aprueba, se rechaza o se escala, con coste prácticamente nulo en tokens de salida.
- Selección de variantes en experimentación A/B: la tarea `choice` con calibración (Brier 0,2482 en el corte de 450 ítems) permite asignar probabilidades a variantes candidatas y priorizar pruebas.

## Benchmarks y rendimiento

Corte de validación reservado (450 ítems, temperatura bruta T=1.0), base frente a ColdSnow-Qwen3.8-27B:

| Esquema | Exactitud (base → fine-tune) | Error de calibración (base → fine-tune) | Tasa de cambio (base → fine-tune) | Masa mínima de vocabulario candidato |
|---|---:|---:|---:|---:|
| CHOICE | 80,0% → 83,3% (+3,3 pts) | Brier 0,2818 → 0,2482 (−11,9%) | 18,7% → 8,0% (−10,7 pts) | 0,495 → 0,998 |
| NOUL | 58,0% → 78,0% (+20,0 pts) | Brier 0,5897 → 0,3623 (−38,6%) | 8,7% → 3,3% (−5,3 pts) | 0,777 → 0,995 |
| SCORE | 46,7% → 62,7% (+16,0 pts) | RPS 0,1145 → 0,0844 (−26,3%) | 32,7% → 10,7% (−22,0 pts) | 0,699 → 0,999 |

Partición pública oficial de JevBench (231 ítems no vistos: easy + original + hard):

| Corte | N | Exactitud base → fine-tune | Brier base → fine-tune | ECE fine-tune (con escalado de temperatura) |
|---|---:|---:|---:|---:|
| Global | 231 | 0,853 → 0,900 (+4,8%) | 0,1972 → 0,1445 (bruto 0,1444) | 0,0304 (bruto 0,0270) |
| tier/easy | 48 | 1,000 → 1,000 | 0,0021 → 0,0000 | 0,0009 (bruto 0,0015) |
| tier/original | 72 | 0,958 → 0,986 (+2,8%) | 0,0787 → 0,0277 | 0,0259 (bruto 0,0295) |
| tier/hard | 111 | 0,721 → 0,802 (+8,1%) | 0,3584 → 0,2829 | 0,0507 (bruto 0,0431) |
| type/choice | 139 | 0,892 → 0,892 | 0,1663 → 0,1370 | 0,0415 (bruto 0,0382) |
| type/noul (binario) | 74 | 0,784 → 0,905 (+12,2%) | 0,2606 → 0,1595 | 0,0648 (bruto 0,0532) |
| type/score | 18 | 0,833 → 0,944 (+11,1%) | 0,1749 → 0,1413 | 0,1129 (bruto 0,1146) |
| Consistencia ante paráfrasis | 36 pares | 0,917 → 0,972 (35/36) | — | — |
| MAE ordinal (score) | 18 | 0,1457 → 0,1359 | — | — |
| Banda 0,20/0,80 de noul (JevCC) | 74 | Exactitud en banda 0,581 → 0,676 (abstención 40,5% → 31,1%) | JevCC +16,22 → +35,14 | — |

## Requisitos de hardware

- VRAM estimada: con 26.895.998.464 parámetros en BF16, el peso completo ocupa aproximadamente 53,8 GB, lo que exige más de 60 GB de VRAM para cargar el modelo sin cuantizar; el repo ocupa 53,8 GB en total.
- GPU recomendadas para BF16 completo: A100 80 GB, H100 80 GB o configuraciones multi-GPU equivalentes. No se dispone de estimaciones oficiales para cuantizaciones más agresivas.
- GPU de consumo: no cabe en tarjetas de consumo de 24 GB (RTX 4090) en BF16; no se publican variantes cuantizadas que permitan confirmar si cabría en ese rango.
- Opciones de despliegue: el autor documenta vLLM con `--dtype bfloat16`, `--enable-prefix-caching` y `--max-logprobs 64`, más un shim `/v1/systemone` compatible con JevBench/TypeSafe, y un adaptador directo en proceso (`Qwen38JevAdapter`) con `logits_to_keep=1`. No se documentan despliegues con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la interfaz de un solo prefill con `output_tokens = 0` evita la fase de decodificación, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ColdSnow-Qwen3.8-27B | 26.895.998.464 | No disponible | Decisión tipada en una pasada (choice/noul/score) con calibración | Apache 2.0 | Hugging Face (74 descargas, 0 likes) |
| Qwen/Qwen3.8-27B (base) | 26.895.998.464 (según este fine-tune) | No disponible | Modelo de texto general | No disponible en esta búsqueda | Hugging Face |
| Otros modelos de clasificación/calibración de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

Los únicos datos comparativos disponibles en la información proporcionada son las métricas base frente a fine-tune del propio Qwen/Qwen3.8-27B en JevBench. No se han localizado otras alternativas comparables con datos verificables.

## Limitaciones y advertencias

- El modelo está diseñado para emitir decisiones sobre candidatos, no texto libre; no debe emplearse como generador conversacional.
- Toda la bondad declarada se mide en JevBench y en un corte interno de 450 ítems; el tamaño de varios cortes es pequeño (score: 18 ítems; paráfrasis: 36 pares), por lo que la variabilidad estadística es alta.
- El ECE en `type/score` (0,1129) y en `type/noul` (0,0648) es notablemente peor que el global (0,0304): la calibración no es uniforme entre tipos de decisión.
- La abstención en la banda 0,20/0,80 sigue siendo del 31,1% de los casos de noul, lo que implica un volumen considerable de casos que requieren tratamiento externo.
- No se documentan sesgos, idiomas soportados ni evaluación fuera del dominio JevBench; el uso multilingüe no está verificado.
- La interfaz depende de detalles concretos de inferencia (`enable_thinking=False`, prefijo `"Answer:\n"`, `logits_to_keep=1`, `--max-logprobs 64`); un cambio en el servidor de inferencia que altere el prefill o el acceso a logits puede invalidar la calibración.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base no se distribuye en esta ficha y no se ha verificado si existen restricciones adicionales heredadas del modelo base.
- El proyecto es de un único autor, con 74 descargas y 0 likes; no hay señales públicas de mantenimiento, tests externos ni soporte comunitario.
- No se proporcionan datos de contexto máximo: los prompts largos pueden truncarse sin aviso documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EduardoMora/ColdSnow-Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la búsqueda web otros enlaces (paper, repositorio, blog o demo) asociados a este modelo.
