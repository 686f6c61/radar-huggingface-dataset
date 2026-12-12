# mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-GGUF

## Resumen

Tenet-3B-Qwen2.5-Unslop-v1-GGUF es la versión cuantizada en formato GGUF del modelo Tenet-3B-Qwen2.5-Unslop-v1, desarrollado por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un ajuste fino de 3.085.938.688 parámetros construido sobre la base de Qwen2.5-3B, orientado a tareas agénticas, uso de herramientas (tool calling), generación de código y conversación. El modelo incorpora técnicas de entrenamiento por refuerzo (GRPO) y un pipeline de datos propio denominado "Unslop", según los tags y datasets declarados en la model card.

La relevancia de esta ficha radica en que ofrece el modelo en múltiples niveles de cuantización GGUF (desde Q2_K de 1,4 GB hasta f16 de 6,3 GB), lo que permite ejecutarlo en hardware de consumo y en entornos de despliegue ligero como llama.cpp u Ollama. El modelo base declara compatibilidad con vLLM, FP8 y OpenRouter, además de soporte para conversación multi-turno y tool use.

La licencia es Apache 2.0, lo que facilita su uso comercial. La información pública disponible es limitada: la model card del repositorio GGUF es principalmente una guía de cuantizaciones, y no se detallan arquitectura interna, composición del dataset ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-3B; detalles internos no disponibles) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen2.5-3B, por lo que hereda la arquitectura transformer decoder-only de esa familia, con 3.085.938.688 parámetros totales. La model card no detalla el número de capas, dimensiones ocultas ni la longitud de contexto nativa; estos datos deben consultarse en el repositorio del modelo base.

Según los tags y datasets declarados, el entrenamiento incorpora GRPO (Group Relative Policy Optimization) y un proceso de datos propio con tres conjuntos: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Los tags indican un enfoque en comportamiento agéntico, tool use y coding, así como el uso de FP8 y compatibilidad con vLLM. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO adicionales. El autor etiqueta el modelo con "unslop", término que en la comunidad suele referirse a la eliminación de respuestas excesivamente genéricas o "slop" en la generación.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de tareas de tipo agéntico (tags "agentic").
- Tool calling / function calling (tag "tool-use").
- Generación de código (tag "coding").
- Entrenamiento con GRPO orientado a mejorar el comportamiento en tareas de razonamiento y uso de herramientas.
- Capacidades multilingües limitadas a inglés, chino y ruso según la model card.
- Compatibilidad declarada con vLLM, FP8 y OpenRouter.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Asistentes conversacionales multi-turno: el modelo está entrenado para conversación y puede gestionar diálogos con historial, aunque la longitud de contexto no está documentada y debe validarse empíricamente.
- Agentes con tool calling: los tags "agentic" y "tool-use" indican que puede integrarse en pipelines donde el modelo decide qué función invocar, por ejemplo en orquestadores de tareas o asistentes de API.
- Generación de código en entornos de desarrollo: adecuado para autocompletado, explicación de fragmentos y generación de tests en flujos de CI/CD, con la ventaja de su reducido tamaño (3B) para despliegue local.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (2,0 GB) y Q5_K_M (2,3 GB) permiten ejecución en GPUs de gama media y en CPU mediante llama.cpp u Ollama.
- Prototipado rápido y evaluación de agentes: al ser un modelo pequeño con licencia Apache 2.0, es útil para experimentar con arquitecturas de agentes antes de escalar a modelos mayores.
- Procesamiento de texto en inglés, chino y ruso: útil para aplicaciones multilingües en esos tres idiomas, con la advertencia de que no se documenta calidad por idioma.
- Servicio en infraestructura ligera: la compatibilidad con vLLM y OpenRouter permite desplegarlo como endpoint en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~1,4 GB; Q4_K_M ~2,0 GB; Q5_K_M ~2,3 GB; Q8_0 ~3,4 GB; f16 ~6,3 GB (tamaños de archivo, la VRAM real requiere margen adicional para el contexto KV).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor throughput; A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 6 GB o más para cuantizaciones Q4/Q5; incluso en CPU mediante llama.cpp con Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (según tags del modelo base), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-3B-Qwen2.5-Unslop-v1 | 3,09B | no disponible | Apache 2.0 | GGUF / safetensors | Ajuste fino de Qwen2.5-3B con GRPO y datos propios |
| Qwen2.5-3B (base) | 3,09B | 32K (según documentación pública de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo base sobre el que se construye Tenet |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B (MoE, ~3B activos) | no disponible | no disponible | GGUF | Alternativa mayor de otro autor; no directamente comparable por tamaño |

La comparación con Qwen2.5-3B es la más directa, ya que Tenet es un ajuste fino de ese modelo. No se dispone de datos de rendimiento comparativos entre Tenet y su base en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al derivar de Qwen2.5, puede heredar sesgos de los datos de entrenamiento originales.
- Riesgo de alucinación inherente a modelos de 3B, especialmente en tareas de razonamiento complejo o datos factuales.
- Idiomas soportados limitados a inglés, chino y ruso según la model card; no se garantiza calidad en castellano.
- Longitud de contexto no documentada; debe validarse antes de usarlo en aplicaciones con contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen2.5 y de los datasets utilizados.
- El repositorio es una cuantización estática; las cuantizaciones de baja precisión (Q2_K, Q3_K) pueden degradar notablemente la calidad.
- No hay benchmarks publicados que permitan validar las capacidades declaradas (agentic, tool use, coding).
- La model card del repositorio GGUF es genérica y no aporta información específica sobre el comportamiento del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Tenet-3B-Qwen2.5-Unslop-v1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24845085
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
