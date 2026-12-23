# jungwook2358/HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2-SingleAxis

## Resumen

HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2-SingleAxis es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, desarrollado por el usuario jungwook2358 y orientado a robótica. El modelo toma observaciones en formato de texto e imagen y genera acciones, por lo que su pipeline es `image-text-to-text`. Se entrenó sobre el dataset `jungwook2358/hexashell-opus-success1k-range-d2`, con 7.688 ejemplos y 241 actualizaciones de optimizador.

La variante "SingleAxis" aplica una selección de alternativas que difieren del original en exactamente un componente numérico y renormaliza los pesos retenidos dentro de cada grupo. El ajuste congela el codificador de visión y el merger, entrenando únicamente el modelo de lenguaje. El modelo base tiene 4.539.265.536 parámetros y el repositorio ocupa 9,1 GB en formato safetensors (BF16).

Es relevante como ejemplo de especialización de un modelo multimodal de ~4,5B en un dominio concreto (robótica) mediante SFT de bajo coste computacional, con licencia Apache 2.0 y compatibilidad con el ecosistema `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B, con codificador de visión y merger congelados) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text. Durante el ajuste fino supervisado se congelaron el codificador de visión y el merger, de modo que solo se actualizó el modelo de lenguaje. El entrenamiento usó un split de 7.688 ejemplos, batch global de 32 y una tasa de aprendizaje máxima de 1e-5, con un total de 241 actualizaciones de optimizador.

La variante SingleAxis retiene alternativas que difieren del original en exactamente un componente numérico y renormaliza los pesos retenidos dentro de cada grupo. La model card no detalla la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; únicamente indica que se trata de SFT supervisado.

## Capacidades

- Generación de acciones robóticas a partir de observaciones multimodales (texto e imagen) en el formato de observación HexaShell.
- Procesamiento de entradas de imagen y texto mediante el procesador multimodal del modelo base.
- Conversación multi-turno (tag `conversational`).
- Capacidades heredadas del modelo base Qwen3.5-4B (razonamiento, código, matemáticas), aunque el ajuste se centra en robótica.
- Modo de pensamiento (etiquetas think) disponible en el modelo base, pero la model card recomienda desactivarlo para este ajuste.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Control de robots en simulación: el modelo genera acciones a partir de observaciones en formato HexaShell; la model card recomienda validar las acciones generadas en simulación antes de usarlas en hardware.
- Manipulación robótica de un solo eje: la variante SingleAxis está diseñada para tareas donde la acción varía en un único componente numérico respecto a una referencia, útil en control de precisión de un grado de libertad.
- Evaluación de políticas aprendidas por imitación: los 7.688 ejemplos de éxito del dataset permiten reproducir y comparar políticas en entornos simulados.
- Investigación en SFT multimodal de bajo coste: sirve como referencia de cómo especializar un modelo de ~4,5B congelando visión y entrenando solo el LM.
- Generación de trayectorias en entornos simulados: el modelo puede producir secuencias de acciones condicionadas por imágenes de la escena.
- Prototipado de pipelines image-text-to-text con `transformers`: al estar en safetensors y ser compatible con endpoints, se integra directamente en flujos estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos (4,54B parámetros × 2 bytes), más overhead de activaciones y del codificador de visión.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB; en 4 bits: aproximadamente 3-4 GB (estimación, no confirmada por el autor).
- GPU recomendadas: A100, H100 o L40S para BF16; RTX 4090 (24 GB) permite BF16 con margen; RTX 3090 (24 GB) también es viable.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más usando cuantización; en BF16 se recomienda 24 GB.
- Opciones de despliegue: `transformers` (librería declarada), endpoints compatibles; vLLM, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-SingleAxis | 4,54B | no disponible | Apache 2.0 | Robótica (SFT multimodal) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Apache 2.0 | Multimodal general |
| Otros ajustes de robótica de ~4B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La model card recomienda explícitamente desactivar el modo de pensamiento (etiquetas think) para este ajuste.
- Las acciones generadas deben validarse en simulación antes de ejecutarse en hardware real; no hay garantía de seguridad en robótica física.
- El ajuste congela el codificador de visión y el merger, por lo que la percepción visual no se ha especializado en el dominio robótico.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del formato de observación HexaShell.
- El modelo tiene 0 descargas y 0 likes en el Hub, por lo que no existe validación comunitaria.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B debe cumplir también su propia licencia.
- Riesgo de alucinación en la generación de acciones no cuantificado; no se han publicado evaluaciones.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2-SingleAxis
- Dataset: https://huggingface.co/datasets/jungwook2358/hexashell-opus-success1k-range-d2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
