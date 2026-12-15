# Asteromorph/rngd-kernel-agent-qwen3.8-27b-FP8

## Resumen

`Asteromorph/rngd-kernel-agent-qwen3.8-27b-FP8` es una cuantización en FP8 de un modelo de la familia Qwen 3.5 (identificador interno `qwen3_5`) afinado por Asteromorph para tareas de agente de optimización de kernels, con soporte multimodal de entrada imagen-texto y despliegue orientado a NPU de FuriosaAI (RNGD). El modelo base declarado es `Asteromorph/rngd-kernel-agent-qwen3.8-27b`, y esta variante FP8 está empaquetada para la librería `furiosa-llm`, lo que la hace directamente consumible en hardware NPU de FuriosaAI en lugar de GPUs convencionales.

El interés de esta ficha radica en que combina tres elementos poco habituales: un ajuste específico para agentes que escriben y optimizan kernels (orientado a aceleradores tipo NPU), un formato de pesos FP8 empaquetado para un runtime propietario (`furiosa-llm`) y un acceso restringido (gated) que exige aceptar condiciones en Hugging Face antes de la descarga. Con aproximadamente 27,8 mil millones de parámetros y un repositorio de 32,2 GB, el modelo está pensado para inferencia en servidor con aceleradores dedicados, no para equipos de consumo.

La información pública disponible en la model card es limitada: no se detallan la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks. Esta ficha refleja únicamente los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (identificador `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (variante publicada); se desconoce si el modelo base ofrece otras |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetado para la libreria `furiosa-llm` (NPU FuriosaAI RNGD) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen 3.5, según el tag `qwen3_5` del repositorio, y se distribuye como una cuantización FP8 del checkpoint `Asteromorph/rngd-kernel-agent-qwen3.8-27b`. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo acepta tanto texto como imágenes como entrada, aunque no se especifica el codificador visual ni la resolución soportada. El sufijo "kernel-agent" y los tags `code`, `kernel-optimization` y `agent` sugieren un ajuste fino orientado a tareas de generación y optimización de kernels para aceleradores, en línea con el ecosistema FuriosaAI (`furiosa-ai`, `furiosa-opt`, `rngd`, `npu`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. Tampoco se detalla el procedimiento de cuantización FP8 (escala por tensor, por canal o dinámica) ni si se aplicó calibración específica para el runtime `furiosa-llm`. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Procesamiento de entradas multimodales imagen-texto (pipeline `image-text-to-text`).
- Generación y asistencia en código, con enfoque declarado en optimización de kernels (`code`, `kernel-optimization`).
- Comportamiento de agente: los tags `agent` y `kernel-optimization` indican soporte para flujos de trabajo agénticos orientados a mejorar kernels.
- Soporte multilingüe limitado a inglés y coreano según los metadatos del repositorio.
- Ejecución en NPU FuriosaAI RNGD mediante la librería `furiosa-llm`.
- Soporte de tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Optimización automática de kernels para NPU FuriosaAI: el modelo está ajustado específicamente para el stack `furiosa-opt`/`rngd`, por lo que puede emplearse como asistente que propone y refina kernels dirigidos a ese acelerador, reduciendo el ciclo manual de prueba y error.
- Asistente de desarrollo en pipelines de compilación: integrado como agente que recibe fragmentos de código y sugerencias de perfilado, y devuelve versiones optimizadas de kernels para revisión humana antes de fusionar.
- Análisis de imágenes técnicas: gracias al pipeline `image-text-to-text`, puede recibir diagramas de arquitectura, capturas de perfiladores o gráficas de rendimiento y generar explicaciones o propuestas de mejora.
- Documentación técnica bilingüe inglés-coreano: el soporte declarado de ambos idiomas permite generar y traducir documentación de APIs y guías de optimización para equipos mixtos.
- Evaluación comparativa de kernels: como agente conversacional, puede mantener contexto multi-turno para analizar distintas variantes de un kernel y justificar cuál es preferible según métricas aportadas por el usuario.
- Prototipado de agentes de código en entornos restringidos: al ejecutarse sobre NPU en lugar de GPU, encaja en infraestructuras con aceleradores FuriosaAI donde no hay GPUs disponibles para experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU: el repositorio ocupa 32,2 GB en FP8 para 27,8 B de parámetros; se requiere memoria de acelerador suficiente para cargar esos pesos más las cachés de activaciones y KV, cuyo tamaño exacto no está disponible.
- Hardware objetivo: NPU FuriosaAI RNGD, según los tags `npu`, `rngd` y la librería `furiosa-llm`.
- GPU de consumo: no disponible; el empaquetado está orientado a `furiosa-llm` y no se indica compatibilidad con CUDA, llama.cpp u Ollama.
- Opciones de despliegue: `furiosa-llm` (runtime declarado). No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Asteromorph/rngd-kernel-agent-qwen3.8-27b-FP8 | ~27,8 B | no disponible | Apache 2.0 | NPU FuriosaAI RNGD | Gated en Hugging Face |
| Asteromorph/rngd-kernel-agent-qwen3.8-27b (base) | ~27,8 B | no disponible | Apache 2.0 (heredada) | NPU FuriosaAI RNGD | no disponible |
| Qwen 3.5 27B (familia general) | ~27 B (aproximado) | no disponible | Apache 2.0 (familia Qwen) | GPU/NPU genéricos | Pública en Hugging Face |

La comparativa con la familia Qwen 3.5 general es aproximada: no se dispone de datos verificados de contexto ni de rendimiento para ninguna de las variantes en la información proporcionada, por lo que la tabla debe interpretarse solo como orientación de categoría.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede bloquear automatizaciones y pipelines de CI.
- Dependencia de hardware propietario: el formato está empaquetado para `furiosa-llm` y NPU RNGD; no hay evidencia de que los pesos sean directamente utilizables en GPUs convencionales.
- Idiomas limitados: solo inglés y coreano según los metadatos; el rendimiento en castellano no está documentado ni garantizado.
- Riesgo de alucinación en código de kernels: como todo modelo generativo de código, puede producir kernels sintácticamente plausibles pero incorrectos o inseguros; requiere validación y pruebas antes de usarse en producción.
- Ausencia de benchmarks: no hay métricas publicadas que permitan estimar calidad frente a alternativas, lo que dificulta justificar su adopción en entornos productivos.
- Contexto desconocido: al no documentarse la longitud de contexto, no es posible planificar casos de uso que dependan de ventanas largas.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar las condiciones adicionales del acceso gated y las licencias del modelo base Qwen subyacente.
- Modelo con pocas señales de comunidad (0 descargas, 0 likes en el momento de la consulta): menor probabilidad de soporte, parches o documentación de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Asteromorph/rngd-kernel-agent-qwen3.8-27b-FP8
- Modelo base: https://huggingface.co/Asteromorph/rngd-kernel-agent-qwen3.8-27b
- Librería `furiosa-llm`: no disponible (no se proporciona URL en la información)
- Documentación de FuriosaAI RNGD: no disponible (no se proporciona URL en la información)
- Paper o blog técnico: no disponible
