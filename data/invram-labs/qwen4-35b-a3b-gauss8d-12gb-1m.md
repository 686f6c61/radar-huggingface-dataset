# InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-12GB-1M

## Resumen

`Qwen4-35B-A3B-Gauss8D-12GB-1M` es una cuantización de 2 bits del modelo MoE `Qwen/Qwen4-35B-A3B` publicada por InVRAM-Labs, diseñada para ejecutar el modelo completo con contexto de hasta 1 millón de tokens en una única GPU de 12 GB de VRAM. El pack se distribuye en dos ediciones (`Full-Engram` y `Zero-Engram Flagship`) dentro del mismo repositorio, ambas con pesos de aproximadamente 11,97-11,98 GB y verificación mediante `SHA256SUMS`.

La propuesta técnica se apoya en el formato propietario `gauss8d` (`.g8d`) y en el runner `invram-run` v0.2.4 (marcado como patente pendiente), que expone una API compatible con OpenAI en `/v1` y con Anthropic `/v1/messages` para integrarse con agentes de programación como Claude Code, Cline/Roo, Aider o Cursor. La edición `Full-Engram` desplaza 10,56 GB de estado a RAM de CPU (sin VRAM) para preservar calidad, mientras que la edición `Zero-Engram` elimina ese requisito a cambio de una ligera pérdida de precisión.

El interés actual del modelo radica en la combinación de tres factores poco habituales: cuantización agresiva a 2 bits sobre un MoE de 35B parámetros totales, contexto de 1M tokens mantenido dentro de un presupuesto de 12 GB de VRAM, y métricas publicadas por el autor en tareas de agente (`AgentSmoke-50` 50/50 en modo estricto) y razonamiento científico (`GPQA-Diamond` 58,1%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de `Qwen/Qwen4-35B-A3B`; detalles internos de capas no disponibles |
| Parametros totales | 35B (según denominación del modelo base) |
| Parametros activos | 3B (según denominación `A3B` del modelo base) |
| Longitud de contexto | 1M tokens (1.048.576) |
| Tipos de cuantizacion | 2-bit (formato propietario `gauss8d` / `.g8d`); engram en `int4` para la edición Full-Engram |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | `.g8d` (formato propietario de InVRAM-Labs); no se ofrece GGUF ni safetensors en este repo |
| Tamano del repo | 58,6 GB |
| Huella en GPU | 11,98 GB (Full-Engram) / 11,97 GB (Zero-Engram); 10,76 GiB en arranque |
| Requisito de RAM de CPU | 10,56 GB (Full-Engram) / 0 MB (Zero-Engram) |
| Runner requerido | `invram-run` v0.2.4 (patente pendiente) |
| Descargas / likes | 541 descargas, 8 likes |
| Fecha de creacion / actualizacion | 2026-12-12 / 2026-12-16 |

## Arquitectura y entrenamiento

El modelo es una cuantización posterior al entrenamiento (PTQ) del modelo base `Qwen/Qwen4-35B-A3B`, un transformer con arquitectura de mezcla de expertos de 35B parámetros totales y 3B activos por token. InVRAM-Labs no documenta en la model card el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación; esa información corresponde al modelo original de Qwen y no está reproducida aquí.

La innovación técnica del pack reside en el esquema de compresión `gauss8d` (G8D) a 2 bits y en la gestión de estado auxiliar denominada "engram". En la edición `Full-Engram`, el estado engram (10,56 GB en `int4`) se mantiene en RAM de CPU y se consulta sin consumir VRAM, lo que permite conservar el contexto completo de 1M tokens en una GPU de 12 GB. La edición `Zero-Engram` elimina ese estado por completo (0 MB de RAM) a cambio de un aumento de perplejidad (PPL 10,07 frente a 9,52 en `WT2-8K`) y una caída en las métricas de agente y razonamiento. El runner `invram-run` v0.2.4 implementa kernels propios con mejoras declaradas de 6,5×-17,4× en prefill y 1,37×-1,46× en decode respecto a versiones anteriores, además de mecanismos de `--park ram` (hibernación instantánea de GPU) y `--loop-escape rollback` para evitar truncamientos en tareas de razonamiento largo.

## Capacidades

- Generación de texto en contexto largo: ventana efectiva de 1M tokens mantenida en 12 GB de VRAM.
- Razonamiento científico y de dominio: el autor reporta 58,1% en `GPQA-Diamond` (115/198) con la edición Full-Engram.
- Agentes de programación multi-paso: 50/50 en `AgentSmoke-50` en modo estricto, con 0 bucles, orientado a flujos de coding agent.
- Soporte de tool calling y function calling: la integración se realiza a través de la API compatible con OpenAI (`/v1`) y Anthropic (`/v1/messages`) que expone `invram-run`, lo que permite usar el modelo como backend de agentes que emiten llamadas a herramientas.
- Compatibilidad directa con clientes de agentes: Claude Code, Hermes, Cline/Roo, Aider, Cursor y Open WebUI, con configuración generada por el asistente `invram-run setup`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido: no disponible en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada (el runner menciona "0 MiB-idle Vision", pero no se detalla soporte multimodal del modelo).

## Casos de uso

- Agentes de programación autónomos en estación de trabajo: el modelo puede conectarse a Claude Code o Cline mediante `ANTHROPIC_BASE_URL` o la API OpenAI-compatible, ejecutando tareas de edición de código multi-paso con 1M tokens de contexto para mantener el historial del repositorio y las herramientas invocadas en una GPU de 12 GB.
- Análisis de repositorios completos: con 1M tokens de ventana, es posible cargar árboles de proyecto extensos, archivos de configuración y documentación en una sola pasada sin troceado ni recuperación externa, útil para auditorías de seguridad o refactorizaciones globales.
- Atención al cliente con historial largo: la ventana de 1M tokens permite conservar conversaciones multi-turno extensas y bases de conocimiento inyectadas en el prompt, manteniendo el modelo en una GPU consumer de 12-16 GB.
- Razonamiento científico asistido: los resultados en `GPQA-Diamond` (58,1%) lo sitúan como opción para preguntas de nivel posgrado en física, química y biología, con la ventaja de ejecutarse en local sin enviar datos a terceros.
- Procesamiento de documentos largos en entornos con requisitos de privacidad: la combinación de licencia Apache-2.0, ejecución local y contexto de 1M tokens permite analizar contratos, informes o expedientes completos en infraestructura propia o air-gapped.
- Generación de código en pipelines de CI/CD: mediante la API OpenAI-compatible se puede integrar como servicio de generación de parches, revisión de diffs o generación de tests, con el modelo servido en un nodo con GPU de 12 GB.
- Prototipado de agentes con tool calling: al exponer endpoints compatibles con OpenAI y Anthropic, sirve como backend local para frameworks de agentes (LangChain, LlamaIndex, AutoGen) sin coste de API externa.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card para el modelo base `Qwen4-35B-A3B` cuantizado en `gauss8d` v1.1.5:

| Metrica | Full-Engram | Zero-Engram | Unsloth UD-IQ2_XXS (GGUF) | ISTA-DASLab IQ2_S (GGUF) |
|---|---|---|---|---|
| `WT2-8K` PPL (↓) | 9,52 | 10,07 | no disponible | no disponible |
| `AgentSmoke-50` estricto (↑) | 50/50 (100,0%, 0 bucles) | 45/50 (90,0%) / 96% recuento | no disponible | no disponible |
| `GPQA-Diamond` (198 preguntas) (↑) | 58,1% (115/198, 0 trunc) | 50,5% (100/198, 0 trunc) | 55,0% (n=40) | no disponible |
| `TriviaQA-100` (↑) | 57-59% | 35% | no disponible | no disponible |
| Huella en GPU | 11,98 GB (10,76 GiB arranque) | 11,97 GB (10,75 GiB arranque) | 12,97 GiB | 13,76 GiB |
| Cabe en 12 GB con 1M contexto | Sí | Sí | No (excede) | No (excede) |

Nota: la comparación se realiza con todos los pesos en GPU, sin offload de capas MoE a CPU. Las cifras de `GPQA-Diamond` del modelo de Unsloth corresponden a una muestra de n=40, no al conjunto completo de 198.

## Requisitos de hardware

- VRAM estimada para inferencia: 10,76 GiB en arranque y 11,97-11,98 GB de pesos en GPU para ambas ediciones; el presupuesto total debe caber en 12 GB con el contexto de 1M tokens ya incluido según el autor.
- RAM de CPU adicional: 10,56 GB para la edición Full-Engram; 0 MB para Zero-Engram.
- GPU recomendadas: tarjetas de 12-16 GB (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090). El autor menciona rendimiento de 108,4 tok/s en JSON y 96,2 tok/s en código sobre RTX 3060 para el pack relacionado de 8 GB (`Qwen4-35B-A3B-8GB-v1.2`), no para este pack de 12 GB.
- Cabe en GPU consumer: sí, en modelos con 12 GB o más de VRAM.
- Opciones de despliegue: exclusivamente mediante `invram-run` v0.2.4 (patente pendiente), que expone servidor local en `http://127.0.0.1:8088` con endpoints `/v1` (OpenAI) y `/v1/messages` (Anthropic). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.g8d` es propietario.
- Latencia y throughput: no disponibles para este pack concreto; el autor solo publica cifras de throughput para el pack de 8 GB y para el pack de DeepSeek-V4.1-Flash.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Huella GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qwen4-35B-A3B-Gauss8D-12GB-1M` (Full-Engram) | 35B totales / 3B activos | 1M | 11,98 GB + 10,56 GB RAM | Apache-2.0 | Hugging Face, runner propietario |
| `Qwen4-35B-A3B-8GB-v1.2` (InVRAM-Labs) | 35B totales / 3B activos | no disponible | 7,98 GiB | Apache-2.0 | Hugging Face, runner propietario |
| `Qwen4-35B-A3B` (base, Qwen) | 35B totales / 3B activos | no disponible | no disponible (BF16 esperado > 60 GB) | Apache-2.0 | Hugging Face |
| `Unsloth UD-IQ2_XXS` (GGUF) | 35B totales / 3B activos | no disponible | 12,97 GiB | Apache-2.0 (heredada) | Hugging Face, llama.cpp |
| `ISTA-DASLab IQ2_S` (GGUF) | 35B totales / 3B activos | no disponible | 13,76 GiB | Apache-2.0 (heredada) | Hugging Face, llama.cpp |

La ventaja diferencial del pack de InVRAM-Labs frente a las cuantizaciones GGUF de 2 bits es la huella (11,97 GB frente a 12,97-13,76 GiB), que permite encajar en 12 GB con contexto de 1M, a cambio de depender de un runner propietario en lugar de llama.cpp.

## Limitaciones y advertencias

- Dependencia de un runner propietario: el formato `.g8d` solo es utilizable con `invram-run` v0.2.4, marcado como patente pendiente; no hay interoperabilidad con vLLM, llama.cpp, Ollama ni TGI.
- Cuantización a 2 bits: la pérdida de calidad es medible (PPL 9,52-10,07 en `WT2-8K`), y la edición Zero-Engram cae a 50,5% en `GPQA-Diamond` y 35% en `TriviaQA-100`, frente a 58,1% y 57-59% de la edición Full-Engram.
- Requisito de RAM en Full-Engram: 10,56 GB de RAM de CPU adicionales, lo que puede ser limitante en equipos con poca memoria del sistema.
- Idiomas soportados no documentados: no se especifica cobertura multilingüe ni calidad por idioma.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación; los resultados en `TriviaQA-100` (57-59%) indican margen de mejora en recuperación de conocimiento.
- Benchmarks del autor: las métricas de `AgentSmoke-50` y `GPQA-Diamond` proceden del propio autor y no se han replicado de forma independiente; la comparación con Unsloth usa n=40 en lugar de 198 preguntas.
- Licencia: Apache-2.0 heredada del modelo base, pero el uso del runner está sujeto a los términos de InVRAM-Labs; la model card menciona uso gratuito para uso local e interno, sin detallar restricciones comerciales adicionales.
- Contexto de 1M tokens: el autor declara que cabe en 12 GB, pero no publica latencia ni throughput específicos para este pack a longitud máxima, por lo que el comportamiento a 1M tokens no está cuantificado.
- Fecha de creación (2026-12-12) y actualización (2026-12-16): el repositorio es muy reciente y las métricas podrían cambiar entre revisiones; la model card indica que la revisión `v1.0` requiere fijar `--revision v1.0`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-12GB-1M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio web del autor: https://invram.ai
- Runner `invram-run`: https://github.com/invram-labs/invram-run
- Benchmark `agent-smoke-50`: https://github.com/invram-labs/agent-smoke-50
- Especificación legacy `.g8d` v1: https://github.com/invram-labs/invram-gauss8d
- Release relacionado de 8 GB: https://huggingface.co/InVRAM-Labs/Qwen4-35B-A3B-8GB-v1.2
- Release relacionado de DeepSeek-V4.1-Flash: https://huggingface.co/InVRAM-Labs/DeepSeek-V4.1-Flash-1214-MaxCrush-96GB
- Contacto enterprise: enterprise@invram.ai
