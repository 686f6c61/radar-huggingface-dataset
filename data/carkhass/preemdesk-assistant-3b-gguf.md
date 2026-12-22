# Carkhass/preemdesk-assistant-3b-GGUF

## Resumen

preemdesk-assistant-3b-GGUF es un ajuste fino (fine-tuning) del modelo Ministral-3-3B-Instruct-2512 de Mistral AI, publicado por el usuario Carkhass en formato GGUF y orientado a tareas de diagnóstico de fallos en entornos homelab y sistemas autoalojados. El modelo está especializado en triaje de incidencias, razonamiento sobre causa raíz y llamada a herramientas (tool calling) para inspeccionar servicios, contenedores, almacenamiento y copias de seguridad a través de la plataforma Preemdesk.

Con 3.429.006.336 parámetros y un peso cuantizado Q4_K_M de 1,99 GiB, está diseñado para ejecutarse en mini-PCs sin GPU dedicada con menos de 3 GiB de RAM. Su relevancia radica en que demuestra que un modelo de 3B puede ofrecer disciplina de causa raíz, abstención honesta ante información insuficiente y soporte nativo de 17 herramientas en inglés y francés, con licencia Apache 2.0 que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ministral-3-3B-Instruct-2512) |
| Parametros totales | 3.429.006.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en los ejemplos de despliegue del autor) |
| Tipos de cuantizacion | Q4_K_M (1,99 GiB); el repositorio incluye ficheros GGUF |
| Idiomas soportados | inglés y francés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-3B-Instruct-2512-BF16`, un transformer de 3B parámetros de Mistral AI, y ha sido ajustado específicamente para diagnóstico de fallos en homelab y llamada a herramientas de solo lectura de Preemdesk. El ajuste fino se ha realizado sobre un conjunto de datos propio que incluye capturas reales de laboratorio homelab, casos trampa, casos sin firma, casos con pseudónimos, casos de abstención y casos en inglés, además de una suite bilingüe de llamada a 17 herramientas.

La innovación técnica destacable no está en la arquitectura base sino en el comportamiento entrenado: el modelo distingue la causa raíz real (base de datos, túnel VPN, recurso NFS, certificado caducado, contenedor con OOM) de los síntomas en cascada, y está entrenado para abstenerse explícitamente cuando los logs o métricas capturados son insuficientes en lugar de inventar una causa. Conserva el formato nativo de function calling de Mistral 3 (etiquetas `[TOOL_CALLS]`) y produce salida en texto plano conciso (≤ 6 líneas para triaje Black Box), preservando pseudónimos de privacidad como `HÔTE-1`, `DOMAINE-1` o `[MASQUÉ]`. La torre de visión ha sido excluida para minimizar el consumo de RAM, por lo que el modelo es solo texto.

## Capacidades

- Generación de texto en inglés y francés con foco en diagnóstico técnico y triaje de incidencias.
- Razonamiento sobre causa raíz: identifica el fallo primario frente a víctimas en cascada.
- Abstención honesta: declara explícitamente cuando los datos capturados no permiten determinar la causa.
- Llamada nativa a 17 herramientas en francés e inglés mediante el formato `[TOOL_CALLS]` de Mistral 3 (funciones como `status`, `incidents`, `incident`, `services`, `containers`, `container_logs`, `storage`, `backups`, entre otras).
- Soporte de agentes y razonamiento multi-paso para inspección interactiva de infraestructura.
- Salida en texto plano conciso sin Markdown, con preservación de pseudónimos de privacidad.
- Capacidad multilingüe limitada a inglés y francés.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- **Triaje automático de incidencias en homelab**: el modelo analiza logs y métricas capturados y devuelve un diagnóstico conciso (≤ 6 líneas) identificando la causa raíz, adecuado para ejecutarse en un mini-PC sin GPU con 4 GiB de RAM.
- **Asistente de operaciones con tool calling**: integrado vía API compatible con OpenAI en Preemdesk (`/settings` → API → AI Model), el modelo invoca herramientas de solo lectura (`status`, `services`, `containers`, `container_logs`) para inspeccionar el estado del stack antes de responder.
- **Diagnóstico de fallos de red y almacenamiento**: entrenado para distinguir fallos de túnel VPN, recursos NFS caídos, certificados caducados o degradación de RAIDZ1 ZFS de los síntomas derivados.
- **Atención a operadores bilingües (FR/EN)**: soporta conversaciones multi-turno en francés e inglés con 8192 tokens de contexto, útil en equipos técnicos mixtos.
- **Monitorización de contenedores y servicios**: mediante las herramientas `containers`, `container_logs` y `services`, el modelo puede responder preguntas sobre estado de servicios y detectar contenedores con OOM.
- **Verificación de copias de seguridad**: la herramienta `backups` permite consultar el estado de las copias y detectar fallos en el ciclo de respaldo.
- **Integración en pipelines de CI/CD de infraestructura**: al exponerse como endpoint compatible con OpenAI vía `llama-server`, puede conectarse a sistemas de alerta que envíen capturas de fallo y reciban un diagnóstico estructurado.

## Benchmarks y rendimiento

El autor publica resultados en su propia suite de evaluación (30 casos de diagnóstico de fallos, 7 fallos OOD y 12 casos de llamada a 17 herramientas en FR y EN), con `Q4_K_M`:

| Modelo (`Q4_K_M`) | Tamano | Score 30 casos | Aprobados (≥ 85) | Abstención | 17-tool calling (FR + EN) | OOD (7 fallos) |
|---|---:|---:|---:|---:|---:|---:|
| `Qwen3-4B` (base, `--reasoning off`) | 2,33 GiB | 88,1 / 100 | 21 / 30 | ~68 | 2 / 6 (FR) | — |
| `Ministral-3-3B-Instruct-2512` (base) | 2,15 GiB | 88,4 / 100 | 25 / 30 | 72,5 | 6 / 6 (FR) | — |
| **`preemdesk-assistant-3b`** | **1,99 GiB** | **100,0 / 100** | **30 / 30** | **100,0** | **12 / 12** (6 FR + 6 EN) | **7 / 7** |

Rendimiento real en CPU (Intel Core i5-10500T, 35 W TDP, 6 hilos, sin GPU, contenedor LXC Debian 13 con 6 GiB RAM, `llama.cpp` b13584):

- Evaluación de prompt: 62–64 tok/s
- Generación: 9,2–9,8 tok/s
- Diagnóstico Black Box de un turno (extremo a extremo): 14–26 s
- Memoria: ~1,9–2,3 GiB RAM con `--ctx-size 8192 --cache-type-k q8_0 --cache-type-v q8_0 --cache-ram 512`
- Estabilidad térmica: 68 °C máximo bajo 10 minutos de carga continua, 0 % de throttling

## Requisitos de hardware

- VRAM estimada: no requiere GPU; con cuantización Q4_K_M el peso ocupa 1,99 GiB y el uso total de RAM medido es de ~1,9–2,3 GiB con contexto de 8192 tokens.
- GPU recomendadas: cualquier GPU con ≥ 4 GiB VRAM (Vulkan, CUDA o Metal) acelera la inferencia; el autor indica que en GPU las respuestas multi-turno son instantáneas.
- Cabe en GPU de consumo: sí, en cualquier GPU con ≥ 4 GiB VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090).
- CPU mínima: procesador con AVX2; el autor ha probado en Intel Core i5-10500T (35 W, 6 hilos).
- RAM mínima: 4 GiB libres; 6 GiB recomendados para contexto de 8192 tokens.
- Opciones de despliegue: `llama.cpp` (`llama-server`), Ollama (`ollama run hf.co/Carkhass/preemdesk-assistant-3b-GGUF:Q4_K_M`), Docker Compose con la imagen `ghcr.io/ggml-org/llama.cpp:server`, y conexión vía API compatible con OpenAI o Anthropic desde Preemdesk.
- Latencia y throughput estimados: 9,2–9,8 tok/s de generación en CPU i5-10500T; diagnóstico de un turno en 14–26 s; consultas multi-turno con 3 o más herramientas pueden tardar 45–90 s en CPU sin GPU.
- Nota de configuración: el autor advierte de que las builds recientes de `llama-server` usan por defecto `--cache-ram 8192`, lo que puede expulsar el GGUF mapeado en memoria en contenedores de 4–6 GiB tras ~25–30 peticiones; recomienda limitar `--cache-ram` a 256 (4 GiB RAM) o 512 (6+ GiB RAM) y usar cuantización de KV-cache `q8_0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Score 30 casos (Q4_K_M) | 17-tool calling | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| preemdesk-assistant-3b | 3,43 B | 8192 (config. autor) | 100,0 | 12/12 (FR+EN) | Apache 2.0 | GGUF |
| Ministral-3-3B-Instruct-2512 (base) | 3,43 B | no disponible | 88,4 | 6/6 (FR) | Apache 2.0 | BF16 / GGUF |
| Qwen3-4B (base, `--reasoning off`) | ~4 B | no disponible | 88,1 | 2/6 (FR) | no disponible | GGUF |

El ajuste fino mejora el modelo base en la suite propia del autor en 11,6 puntos y duplica la cobertura de llamada a herramientas (de 6/6 solo en francés a 12/12 en francés e inglés), además de reducir el tamaño cuantizado de 2,15 GiB a 1,99 GiB al excluir la torre de visión.

## Limitaciones y advertencias

- Especializado en triaje homelab: no está pensado como generador de código generalista ni como redactor de textos largos.
- Latencia en CPU: las consultas multi-turno que invocan 3 o más herramientas pueden tardar 45–90 s en hardware solo CPU.
- Idiomas limitados a inglés y francés; no hay soporte declarado de español.
- Requiere CPU con AVX2 o GPU Vulkan/CUDA/Metal y al menos 4 GiB de RAM libre (6 GiB recomendados para 8k de contexto).
- Riesgo de alucinación mitigado por entrenamiento de abstención, pero no eliminado; el modelo puede equivocarse en fallos fuera de su distribución de entrenamiento.
- La evaluación se basa en la suite propia del autor (30 casos + 7 OOD + 12 de tool calling), no en benchmarks públicos estándar como MMLU o HumanEval, por lo que la comparabilidad externa es limitada.
- Excluye la torre de visión del modelo base, por lo que no procesa imágenes.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero conviene revisar las condiciones del modelo base Ministral-3-3B-Instruct-2512 de Mistral AI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado sin validación externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Carkhass/preemdesk-assistant-3b-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Proyecto Preemdesk (GitHub): https://github.com/Carkhass/PREEMDESK
