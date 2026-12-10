# Ayt1da/ZHA-V

## Resumen

ZHA-V es un conjunto de artefactos de investigación publicados por Ayt1da (con código asociado en el repositorio GitHub de Ad1tyaNarayana) sobre el modelo base Qwen/Qwen3.6-35B-A3B-FP8. No se trata de un modelo completo con pesos nuevos, sino de un paquete de routers entrenados (ficheros `router.pt` de decenas de miles de parámetros), calibración de top-p por cabeza de atención (`head_p.pt`) y registros de entrenamiento y evaluación. El objetivo declarado es implementar atención jerárquica dispersa (sparse attention) para extender el contexto largo sobre un modelo congelado.

El repositorio ocupa 0,0 GB en Hugging Face y contiene 127 ficheros (22,8 MB) según su `MANIFEST.json`. Los routers solo funcionan con el código `zhav` del repositorio GitHub, aplicado sobre el modelo base congelado; no son pesos autónomos ni un checkpoint utilizable de forma independiente.

La relevancia de esta publicación es metodológica: documenta curvas de perplejidad, barridos de latencia, validación KL por nivel y evaluaciones con intervalos de confianza emparejados, lo que permite reproducir el estudio de atención jerárquica dispersa. No obstante, en el momento de redactar esta ficha el repositorio no registra descargas ni interacciones, y la información técnica sobre el modelo base efectivo es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Atención jerárquica dispersa (sparse-attention, hierarchical-attention) aplicada sobre un transformer base congelado; MoE en el modelo base (sufijo A3B) |
| Parametros totales | No disponible para ZHA-V; el modelo base Qwen3.6-35B-A3B-FP8 indica 35B en su denominación |
| Parametros activos | No disponible con precisión; el sufijo A3B del modelo base sugiere del orden de 3B activos, sin confirmación en la información proporcionada |
| Longitud de contexto | No disponible (el modelo se etiqueta como long-context, sin cifra publicada) |
| Tipos de cuantizacion | No disponible; el modelo base se distribuye en FP8 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `router.pt`, `head_p.pt` (tensores PyTorch); registros en texto/JSON; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

ZHA-V añade sobre el modelo base congelado Qwen3.6-35B-A3B-FP8 un mecanismo de atención jerárquica dispersa con routers aprendidos. Los routers son consultas de referencia entrenadas (`router.pt`) de tamaño reducido (decenas de miles de parámetros) y, en la variante C4, una calibración de top-p por cabeza de atención (`head_p.pt`). El repositorio incluye dos configuraciones de entrenamiento: `ckpt_35b_c4l6r16` y `ckpt_35b_c8l3r4`, cuyas denominaciones sugieren variaciones en número de cabezas/niveles y tamaño de router, aunque la información proporcionada no detalla su significado exacto.

El entrenamiento se documenta mediante registros con validación KL por nivel, curvas de perplejidad (`runs/ppl*`), barridos de latencia (`runs/latency*`) y ejecuciones de un "4B Gate 0" (`runs/gate0*`). Las evaluaciones (`runs/eval_*`) guardan por prompt la predicción, la respuesta esperada, la puntuación, los "key shares" y el SHA-256 del prompt, que alimentan los intervalos de confianza emparejados del paper asociado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- No es un modelo generativo autónomo: requiere el código `zhav` del repositorio GitHub y el modelo base Qwen3.6-35B-A3B-FP8 para funcionar.
- Aplicación de atención dispersa jerárquica para procesamiento de contexto largo sobre el modelo base.
- Enrutamiento aprendido de consultas de referencia por nivel jerárquico.
- Calibración de top-p por cabeza de atención (solo en la variante C4).
- Registro de métricas de validación (KL por nivel) y de evaluación por prompt con trazabilidad mediante SHA-256.
- Soporte de tool calling, agentes, visión, audio o multilingüismo: no disponible en la información proporcionada (dependería del modelo base, no documentado aquí).

## Casos de uso

- Investigación en atención dispersa: reproducir los experimentos del paper asociado cargando `router.pt` y `head_p.pt` sobre el modelo base congelado y el código `zhav`, para validar las curvas de perplejidad y los KL por nivel publicados.
- Extensión de contexto en producción sobre Qwen3.6-35B-A3B-FP8: aplicar los routers para habilitar atención jerárquica sobre secuencias largas sin reentrenar el modelo base, siempre que se integre el código `zhav` en el pipeline de inferencia.
- Auditoría de evaluaciones: reutilizar `runs/eval_*` (predicción, respuesta esperada, puntuación, SHA-256 del prompt) para recalcular intervalos de confianza emparejados y verificar la significancia estadística de las mejoras reportadas.
- Análisis de latencia y coste: emplear `runs/latency*` y `runs/ppl*` para caracterizar el compromiso entre calidad (perplejidad) y latencia antes de desplegar la variante C4 o C8 en un entorno concreto.
- Estudio comparativo de configuraciones: contrastar `ckpt_35b_c4l6r16` frente a `ckpt_35b_c8l3r4` para decidir qué equilibrio de cabezas/niveles y tamaño de router conviene según la carga de trabajo.
- Docencia y formación: usar los artefactos y registros como material reproducible para explicar atención dispersa, calibración top-p y evaluación estadística en modelos de lenguaje de gran tamaño.
- Verificación de integridad: comprobar los 127 ficheros contra `MANIFEST.json` (SHA-256) antes de integrar los routers en un entorno de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye curvas de perplejidad, barridos de latencia y registros de evaluación con intervalos de confianza, pero no se proporcionan cifras concretas (MMLU, HumanEval, GSM8K u otras) en la información accesible.

## Requisitos de hardware

- VRAM para ZHA-V: los routers ocupan del orden de decenas de miles de parámetros (el repositorio completo son 22,8 MB), por lo que su huella es despreciable frente al modelo base.
- VRAM para el modelo base: no disponible con precisión; un modelo de 35B en FP8 requiere aproximadamente 35 GB solo para pesos, más caché KV y overhead, lo que exige GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- GPU consumer: no cabe en GPUs de 24 GB (RTX 4090) en FP8 sin cuantización adicional u offloading; no disponible confirmación de variantes cuantizadas del modelo base.
- Opciones de despliegue: el código `zhav` del repositorio GitHub es requisito; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles como cifras; el repositorio incluye barridos de latencia (`runs/latency*`) que habría que consultar directamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ZHA-V (este) | Routers de decenas de K sobre base 35B | No disponible (long-context) | MIT | Hugging Face + GitHub | Artefactos de investigación, no modelo autónomo |
| Qwen/Qwen3.6-35B-A3B-FP8 | 35B (A3B, MoE) | No disponible | No disponible en esta ficha | Hugging Face | Modelo base congelado sobre el que opera ZHA-V |
| Alternativas de atención dispersa | No disponible | No disponible | No disponible | No disponible | No se dispone de comparadores concretos en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo utilizable de forma autónoma: sin el código `zhav` y el modelo base Qwen3.6-35B-A3B-FP8, los routers no producen inferencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe; estas propiedades dependerían del modelo base, no documentado aquí.
- La licencia MIT del repositorio cubre los artefactos publicados, pero no aclara la licencia del modelo base subyacente; verificar antes de uso comercial.
- Los datos de benchmarks y de rendimiento no están publicados en la información disponible; las afirmaciones del paper asociado deben contrastarse con los registros `runs/eval_*`.
- El repositorio es de tamaño 0,0 GB según Hugging Face y contiene solo routers y logs; no incluye pesos del modelo base ni checkpoints completos.
- La fecha de creación (2026-12-10) y la actualización inmediata sugieren una publicación reciente y sin mantenimiento posterior documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Ayt1da/ZHA-V
- Repositorio GitHub: https://github.com/Ad1tyaNarayana/ZHA-V
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B-FP8
