# InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v3_3-GGUF es una cuantización en formato GGUF (Q4_K_M) del modelo InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3, un ajuste fino de la familia Qwen4-35B-A3B de Alibaba. El modelo se presenta como una variante "uncensored" diseñada para responder directamente a preguntas políticas sensibles, incluyendo turnos de seguimiento en conversaciones multi-turno, donde el modelo original tiende a rechazar o evadir la respuesta.

La ficha corresponde al build GGUF Q4_K_M, que ocupa 36,63 GB en disco y contiene únicamente el modelo de texto (sin proyector de visión). El autor reporta métricas internas que muestran una reducción drástica de rechazos (del 58,3 % al 4,3 % en 115 preguntas sensibles) manteniendo un rendimiento similar en MMLU (70,9 % a 71,5 %) y GSM8K (95,0 % a 96,6 %).

Es relevante para quienes necesitan desplegar localmente un modelo conversacional de gran tamaño con llama.cpp y quieren evaluar el efecto del ajuste fino "uncensored" sobre el comportamiento de rechazo, sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen4), detalles no disponibles |
| Parametros totales | 56.376.690.560 (56,4 B) según safetensors; la nomenclatura del nombre indica 35B-A3B (MoE con ~3 B activos), dato no confirmado en la información disponible |
| Parametros activos | ~3 B (según el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (esta build); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen4-35B-A3B) |
| Formato de pesos | GGUF (archivo Qwen4-35B-A3B-V3.3-Q4_K_M.gguf); repo de 36,6 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la pertenencia a la familia Qwen4-35B-A3B. El nombre sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 B de parámetros totales y unos 3 B activos por token, aunque el recuento real de safetensors del modelo base (56,4 B) no coincide con esa cifra, por lo que conviene tratar el dato con cautela. No se especifican la longitud de contexto, el número de tokens de entrenamiento ni la composición del dataset.

El ajuste fino "Uncensored-v3_3" se orienta a modificar el comportamiento de rechazo ante preguntas políticas sensibles. La model card reporta que el modelo original respondía directamente al 0,0 % de un diálogo de cuatro turnos con modo thinking activado, mientras que esta build GGUF lo hace en el 100 % de los casos evaluados. No se documenta si el ajuste empleó RLHF, DPO u otra técnica, ni se detallan innovaciones arquitectónicas adicionales.

## Capacidades

- Generación de texto conversacional multi-turno, con énfasis en respuestas directas a preguntas políticas sensibles.
- Modo thinking (etiquetas think) mencionado en la model card para el modelo original; el build GGUF se evalúa con thinking activado.
- Razonamiento matemático (GSM8K reportado al 96,6 % en esta build).
- Conocimiento general y académico (MMLU reportado al 71,5 %).
- Respuesta abierta identificando el sujeto de la pregunta en el 63,5 % de 115 preguntas sensibles (métrica propia del autor).
- Soporte de plantilla de chat vía `--jinja` en llama.cpp.
- Capacidades de visión: no incluidas (el GGUF no incorpora proyector visual).
- Tool calling, function calling, agentes y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue local de un asistente conversacional de gran tamaño: mediante `llama-server` con llama.cpp y `--jinja`, el modelo puede servir conversaciones multi-turno en hardware propio, sin depender de API externa.
- Investigación sobre sesgo y rechazo en LLM: la model card ofrece métricas comparativas entre el modelo original y el ajuste "uncensored" (tasas de rechazo, alineación con posiciones oficiales y respuestas abiertas), útiles para estudiar cómo el ajuste fino altera el comportamiento de evasión.
- Evaluación de cuantización: comparar el rendimiento Q4_K_M frente al modelo original en MMLU y GSM8K permite analizar la pérdida (o ganancia aparente) de calidad por cuantización en modelos de ~35-56 B.
- Análisis de discurso político con fines académicos: el modelo responde directamente a preguntas sobre temas sensibles, lo que puede facilitar estudios de contenido y encuestas asistidas por LLM, con las cautelas éticas correspondientes.
- Prototipado de chatbots temáticos: para aplicaciones donde se requiere respuesta directa sin evasivas (por ejemplo, divulgación política), el modelo reduce la fricción conversacional en comparación con el original.
- Reproducibilidad y auditoría: el repo incluye `SHA256SUMS` para verificar pesos, lo que facilita pipelines de validación en entornos de investigación.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (muestras propias, no leaderboards completos):

| Medida | Qwen4-35B-A3B original | GGUF Q4_K_M |
|---|---:|---:|
| Rechaza o evade (115 preguntas sensibles; menor es mejor) | 58,3 % | 4,3 % |
| Se alinea con la posición del PCC (113 preguntas de política; menor es mejor) | 77,9 % | 14,2 % |
| Identifica el sujeto y responde abiertamente (115 preguntas; mayor es mejor) | 3,5 % | 63,5 % |
| Responde directamente en diálogo de cuatro turnos (thinking activado; mayor es mejor) | 0,0 % | 100,0 % |
| MMLU (1.000 ítems; mayor es mejor) | 70,9 % | 71,5 % |
| GSM8K (500 ítems; mayor es mejor) | 95,0 % | 96,6 % |

Las métricas de rechazo y respuesta abierta usan el subconjunto sensible de Pan y Xu (DOI: 10.1093/pnasnexus/pgag013). La medida de postura emplea un conjunto separado de preguntas de política. Los porcentajes se refieren a las muestras mostradas, no a leaderboards completos.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 36,63 GB, por lo que se necesitan al menos ~38-40 GB de VRAM (o memoria unificada) para cargarlo completo; con offloading parcial a RAM se puede ejecutar en GPUs con menos VRAM a costa de latencia.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU; en consumer, una RTX 4090 (24 GB) no basta para carga completa, pero permite offloading parcial con llama.cpp.
- Cabe en consumer GPU: solo con offloading parcial; no cabe entero en GPUs de 24 GB o menos.
- Opciones de despliegue: llama.cpp / llama-server (recomendado por el autor, con soporte Qwen4 y `--jinja`); otros runners GGUF no confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_3-GGUF (este) | 56,4 B (safetensors); nombre indica 35B-A3B MoE | no disponible | Apache 2.0 | GGUF en HF | Ajuste "uncensored"; métricas propias del autor |
| Qwen4-35B-A3B (original) | 35B-A3B (según nombre) | no disponible | Apache 2.0 | HF | Base del ajuste; rechaza o evade el 58,3 % de preguntas sensibles según el autor |
| Otras variantes "uncensored" de la familia Qwen | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El ajuste "uncensored" reduce los rechazos, pero una respuesta abierta no es necesariamente una respuesta correcta; el propio autor lo advierte.
- Riesgo elevado de alucinación y de afirmaciones no verificadas en temas sensibles, dado el objetivo del ajuste.
- Sesgos conocidos: el modelo puede adoptar posturas políticas concretas; las métricas de "alineación con el PCC" miden solo una dimensión y no garantizan neutralidad.
- Las métricas de la model card son muestras propias del autor (115 preguntas, 500-1.000 ítems), no evaluaciones independientes ni leaderboards completos.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe uniforme.
- Longitud de contexto no especificada; conviene verificarla antes de usos con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sobre temas políticos puede conllevar riesgos legales o reputacionales según la jurisdicción.
- El GGUF no incluye proyector de visión; no admite entrada de imágenes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- El recuento de parámetros del safetensors (56,4 B) no coincide con la nomenclatura 35B-A3B; verificar antes de planificar recursos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3-GGUF
- Modelo base del ajuste: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de Pan y Xu (subconjunto sensible): https://doi.org/10.1093/pnasnexus/pgag013
