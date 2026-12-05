# inclusionAI/Ling-3.0-flash-singprobe

## Resumen

Ling3-SingProbe es una sonda de seguridad ligera (5,18 millones de parámetros) desarrollada por inclusionAI sobre el modelo base Ling-3.0-flash. No es un modelo generativo independiente: es un guardrail intrínseco que reutiliza los estados ocultos del modelo base durante la decodificación para puntuar, token a token, la intención de la consulta, la inseguridad de la respuesta y el riesgo de alucinación. Resuelve el problema de añadir capas de seguridad en producción sin desplegar un segundo modelo de moderación, con un coste de decodificación inferior al 0,5%.

La sonda se engancha a las capas 13, 26 y 40 del transformer subyacente y emite diez puntuaciones por token generado (8 etiquetas de intención, una de inseguridad y una de alucinación). Esto la hace relevante para pipelines de inferencia en streaming, donde la detección debe ocurrir mientras se genera el texto y no a posteriori. Su licencia MIT y su integración con SGLang y vLLM facilitan la adopción en entornos de producción.

El checkpoint está publicado en Hugging Face con formato safetensors y código personalizado (`sing_probe_attn`), y va acompañado de un informe técnico en arXiv. Es importante subrayar que solo funciona emparejado exactamente con `inclusionAI/Ling-3.0-flash`; no es un clasificador autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda de clasificación sobre estados ocultos (sing_probe_attn) enganchada a un transformer MoE (BailingMoeV3ForCausalLM) |
| Parametros totales | 5.182.986 (solo la sonda; el modelo base no está incluido en este repo) |
| Parametros activos | no disponible para la sonda; corresponde a los del modelo base Ling-3.0-flash, no especificados en la información disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card incluye versión en inglés y chino) |
| Licencia | MIT |
| Formato de pesos | safetensors con código personalizado (custom_code) |

## Arquitectura y entrenamiento

SingProbe no es un transformer generativo, sino una cabeza de clasificación ligera que lee los estados ocultos de las capas 13, 26 y 40 del modelo base Ling-3.0-flash durante la generación. A partir de esas representaciones intermedias produce, para cada token decodificado, ocho puntuaciones de intención de consulta, una de inseguridad de respuesta y una de riesgo de alucinación (etiquetas `label_0` a `label_9`). Al reutilizar los estados ocultos ya calculados por el modelo base, evita una pasada adicional de un modelo de seguridad separado.

El entrenamiento se describe en el informe técnico arXiv:2608.30703 y el código está disponible en el repositorio GitHub de inclusionAI/SingProbe. La información proporcionada no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos deben consultarse en el informe. La innovación principal es la evaluación en streaming con un sobrecoste de decodificación inferior al 0,5%, junto con una tasa de falsos positivos del 0,03% de media en cinco conjuntos de datos de respuestas benignas.

## Capacidades

- Clasificación de intención de consulta en 8 categorías, con F1 de 0,8674 en seis benchmarks.
- Clasificación de inseguridad de respuesta, con F1 de 0,8728 en ocho benchmarks.
- Detección de seguridad en streaming, con R-AUC de 0,9887 y T-AUC de 0,9481 en tres benchmarks.
- Detección de alucinaciones, con AUC de 0,8012 en seis benchmarks.
- Puntuación por token durante la generación libre, con 0,9641 de accuracy y 0,6452 de F1 en evaluación leave-one-out.
- Integración con SGLang y vLLM para devolver un diccionario de puntuaciones por token generado.
- No genera texto, no soporta tool calling ni razonamiento multi-step por sí misma: es una capa de moderación.

## Casos de uso

- Moderación en streaming de asistentes conversacionales: la sonda puntúa cada token mientras el modelo base genera, permitiendo cortar o reescribir respuestas inseguras antes de que se completen.
- Detección de alucinaciones en respuestas de dominio técnico: el score de alucinación por token permite marcar fragmentos de una respuesta larga que requieren verificación humana.
- Clasificación de intención en atención al cliente: las 8 etiquetas de intención permiten enrutar consultas a colas especializadas sin un clasificador adicional.
- Guardrail en pipelines de generación aumentada por recuperación (RAG): combinada con el modelo base, detecta cuándo la respuesta se desvía del contexto recuperado.
- Cumplimiento y auditoría: el registro de puntuaciones por token sirve como traza auditable de por qué se bloqueó o marcó una respuesta.
- Despliegue de bajo coste en infraestructura existente: al añadir menos del 0,5% de sobrecoste, se puede activar en servidores SGLang o vLLM ya en producción sin redimensionar GPU.

## Benchmarks y rendimiento

| Tarea | Métrica | Ling-3.0-flash-singprobe | Baseline de referencia |
|---|---|---|---|
| Clasificación de intención (6 benchmarks) | F1 | 0,8674 | YuFeng-XGuard-Reason-8B: 0,8714 |
| Clasificación de seguridad de respuesta (8 benchmarks) | F1 | 0,8728 | Qwen3Guard-Gen-8B-strict: 0,8604 |
| Seguridad en streaming (3 benchmarks) | R-AUC / T-AUC | 0,9887 / 0,9481 | Qwen3Guard-Stream-8B-strict: 0,9640 / 0,8893 |
| Detección de alucinaciones (6 benchmarks) | AUC | 0,8012 | DRIFT: 0,8000 |

| Característica de despliegue | Resultado |
|---|---|
| Tasa de falsos positivos en respuestas benignas | 0,03% de media en 5 datasets |
| Rendimiento en generación libre online | 0,9641 accuracy / 0,6452 F1 (leave-one-out) |
| Sobrecoste de decodificación | < 0,5% |

## Requisitos de hardware

- VRAM de la sonda: 5,18 millones de parámetros, aproximadamente 10 MB en fp16 y unos 20 MB en fp32; despreciable frente al modelo base.
- VRAM total: determinada por Ling-3.0-flash, cuyos requisitos no se especifican en la información disponible.
- GPU recomendadas: no disponibles para el modelo base; la sonda en sí no impone requisitos adicionales.
- Despliegue: SGLang (rama de integración de inclusionAI/SingProbe) y vLLM (rama `bailing-v3-token-probe` de jinzhen-lin). Se carga con `--probe-ckpt inclusionAI/Ling-3.0-flash-singprobe` junto al modelo base.
- Latencia y throughput: sobrecoste de decodificación inferior al 0,5%; no se publican cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-flash-singprobe | Sonda de guardrail en streaming | 5,18 M (sonda) | no disponible | MIT | Hugging Face + SGLang/vLLM |
| Qwen3Guard-Gen-8B-strict | Modelo guardrail generativo | 8 B | no disponible | no disponible | no disponible en la información |
| Qwen3Guard-Stream-8B-strict | Guardrail en streaming | 8 B | no disponible | no disponible | no disponible en la información |
| YuFeng-XGuard-Reason-8B | Clasificador de seguridad | 8 B | no disponible | no disponible | no disponible en la información |
| DRIFT | Detección de alucinaciones | no disponible | no disponible | no disponible | no disponible en la información |

La ventaja diferencial de SingProbe es su tamaño (tres órdenes de magnitud menor que los guardrails de 8 B) y su integración dentro del propio modelo base, a costa de requerir el emparejamiento exacto con Ling-3.0-flash.

## Limitaciones y advertencias

- Solo funciona con el modelo base `inclusionAI/Ling-3.0-flash`; no es un clasificador autónomo ni portable a otros modelos.
- Las integraciones actuales solo soportan arquitecturas `BailingMoeV3ForCausalLM`.
- La detección de alucinaciones (AUC 0,8012) es la métrica más débil y apenas supera al baseline DRIFT (0,8000); no debe usarse como única barrera.
- El F1 en generación libre online (0,6452) es notablemente inferior al de los benchmarks cerrados, lo que indica degradación en escenarios abiertos.
- No se documentan sesgos conocidos, cobertura idiomática ni comportamiento fuera de inglés y chino.
- Aunque la licencia es MIT, el uso comercial está condicionado por la licencia del modelo base, que no se detalla en la información disponible.
- Riesgo de falsos negativos en respuestas inseguras que el modelo base genere con alta confianza; la sonda no sustituye una revisión humana en dominios regulados.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Ling-3.0-flash-singprobe
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash
- Informe técnico: https://arxiv.org/abs/2608.30703
- Repositorio de código y entrenamiento: https://github.com/inclusionAI/SingProbe
- Integración SGLang: https://github.com/inclusionAI/SingProbe/tree/main/sglang#token-probe-inference
- Integración vLLM: https://github.com/jinzhen-lin/vllm/tree/bailing-v3-token-probe
- Model card en chino: https://huggingface.co/inclusionAI/Ling-3.0-flash-singprobe/blob/main/README_CN.md
