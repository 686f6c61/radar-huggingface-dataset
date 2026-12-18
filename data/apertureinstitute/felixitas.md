# ApertureInstitute/felixitas

## Resumen

Felixitas es un modelo de lenguaje orientado especificamente a programacion, publicado por Aperture Institute y distribuido en Hugging Face bajo licencia Apache-2.0. Se presenta como un modelo de codigo para ejecucion local, acompanado de un harness propio (un gateway local compatible con las APIs de OpenAI y Anthropic sobre llama.cpp) que anade contexto virtual de hasta 1M de tokens, memoria persistente en ficheros Markdown, mapa de repositorio, plan persistente y deteccion de bucles. El modelo se distribuye principalmente en formato GGUF, con un fichero de aproximadamente 8,3 GB, y el repositorio completo ocupa 122,2 GB.

Segun la model card, Felixitas esta basado en un modelo MoE disperso abierto con atencion hibrida Gated-DeltaNet, podado y "abliterated" (eliminacion de direcciones de rechazo), con entrenamiento y harness propios de Aperture Institute. El autor declara explicitamente que es un modelo de codigo y que el conocimiento general queda fuera de alcance por diseno. Es relevante ahora porque propone una alternativa local y sin coste por token a APIs comerciales para tareas de agente sobre repositorios, con una puntuacion declarada del 86% en LiveCodeBench 2026 (problemas de concurso con tests ocultos) frente al 76% de Kimi-K3.1-Pro en la misma comparativa.

No se han publicado en la informacion disponible datos sobre numero de parametros totales, parametros activos, longitud de contexto nativa del modelo ni composicion del dataset de entrenamiento; el contexto de 1M de tokens corresponde al harness (contexto virtual), no necesariamente a la ventana nativa del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso con atencion hibrida Gated-DeltaNet (segun model card); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el modelo; el harness expone una ventana virtual de 1M de tokens |
| Tipos de cuantizacion | GGUF (cuantizacion concreta no especificada); fichero de ~8,3 GB; mencion de imatrix en los tags |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card indica que Felixitas se basa en un modelo MoE disperso abierto con atencion hibrida Gated-DeltaNet, que fue podado y sometido a un proceso de abliteration, y que tanto el harness como el entrenamiento son propios de Aperture Institute. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no esta solo en el modelo, sino en el harness que lo acompana: un gateway local entre las herramientas del usuario y llama.cpp que implementa contexto virtual de 1M de tokens con archivado y recuperacion bajo demanda de pasos antiguos, memoria en ficheros Markdown anclada a hashes de fichero, un mapa de repositorio con aristas de importacion y tests en riesgo, un plan persistente entre sesiones, deteccion de bucles (repeticiones exactas, estancamiento con parametros variables y agotamiento) y consulta de firmas reales de librerias instaladas. El harness expone endpoints compatibles con OpenAI y Anthropic y se integra con herramientas como Claude Code, opencode, OpenClaw o Hermes.

## Capacidades

- Generacion de codigo, lectura de codigo, depuracion y verificacion, segun la model card.
- Modo agente con generacion, busqueda, verificacion y reparacion antes de responder (el harness ejecuta tests y comprobaciones).
- Tool calling y function calling mediante endpoints compatibles con OpenAI y Anthropic.
- Razonamiento multi-paso con plan persistente y memoria entre sesiones.
- Razonamiento en streaming ("live reasoning").
- Ejecucion de tareas SWE-style sin Docker mediante el directorio `sandbox/`.
- Capacidad multilingue limitada al ingles.
- Modelo "uncensored": responde a peticiones que otros modelos rechazan.
- No incluye vision, audio ni conocimiento general (fuera de alcance por diseno).

## Casos de uso

- Agente de programacion sobre repositorios locales: el harness mantiene un mapa del repositorio, un plan persistente y memoria en ficheros, de modo que el modelo puede trabajar sobre un proyecto durante muchas interacciones sin perder el hilo.
- Resolucion de problemas de programacion competitiva: la model card reporta un 86% en LiveCodeBench 2026 con tests ocultos, gracias al ciclo de generar, buscar, verificar y reparar del harness.
- Integracion en herramientas de desarrollo existentes: `felixitas setup` conecta el modelo con Claude Code, opencode, OpenClaw o Hermes mediante una API local compatible con OpenAI en `http://127.0.0.1:8090/v1`.
- Depuracion y reparacion de codigo: el harness ejecuta comprobaciones y solo marca un paso como completado cuando una herramienta muestra un test en verde, lo que reduce respuestas no verificadas.
- Tareas de agente tipo SWE-bench en sandbox: el directorio `sandbox/` permite ejecutar tareas de agente sin Docker, util en entornos donde no se puede usar contenedores.
- Asistencia de codigo con privacidad: al ejecutarse en local, los prompts y el codigo no salen de la maquina, lo que resulta adecuado para codigo propietario o entornos con restricciones de confidencialidad.
- Generacion y revision de codigo en pipelines de CI/CD: el endpoint local compatible con OpenAI permite integrarlo como paso de revision o generacion en flujos automatizados sin coste por token.

## Benchmarks y rendimiento

| Modelo | Puntuacion | Benchmark | Coste |
|---|---|---|---|
| Felixitas | 86% | LiveCodeBench 2026 (problemas de concurso con tests ocultos) | 0 USD, pesos propios |
| Kimi-K3.1-Pro | 76% | LiveCodeBench 2026 (mismo prompt y muestreo) | no disponible |
| Felixitas | 86% | Terminal-Bench 2.1 | 0 USD, pesos propios |
| Claude Fable 5 | 84,6% | Terminal-Bench 2.1 (Vals) | API |
| GLM 5.3 Flash | 84,3% | Terminal-Bench 2.1 | API |
| Kimi K3 | 80,9% | Terminal-Bench 2.1 (Vals) | API |
| MiniMax M3.1 Flash | 71% | Terminal-Bench 2.1 | API |

Nota: las puntuaciones de Felixitas proceden de la model card del autor y corresponden al sistema completo (modelo mas harness), no solo al modelo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El fichero GGUF indicado en la model card ocupa aproximadamente 8,3 GB, lo que sugiere que la cuantizacion distribuida cabe en GPUs de consumo con 12-16 GB de VRAM, aunque la model card no confirma requisitos.
- GPU recomendadas: no disponibles. Por el tamano del GGUF, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) deberian ser suficientes para el fichero de 8,3 GB; para el repositorio completo (122,2 GB) se necesitarian GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: probablemente si, con la cuantizacion GGUF de 8,3 GB; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (soporte oficial), gateway propio `felixitas start` con endpoint compatible con OpenAI, y por extension cualquier runtime que consuma GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Felixitas | no disponible (MoE) | 1M virtual via harness | 86% LiveCodeBench 2026; 86% Terminal-Bench 2.1 | Apache-2.0 | Pesos abiertos en Hugging Face (GGUF y safetensors) |
| Kimi-K3.1-Pro | no disponible | no disponible | 76% LiveCodeBench 2026 | no disponible | API |
| Claude Fable 5 | no disponible | no disponible | 84,6% Terminal-Bench 2.1 (Vals) | propietaria | API |
| GLM 5.3 Flash | no disponible | no disponible | 84,3% Terminal-Bench 2.1 | no disponible | API |
| Kimi K3 | no disponible | no disponible | 80,9% Terminal-Bench 2.1 (Vals) | no disponible | API |

La comparativa se limita a los datos publicados en la model card; no hay informacion sobre parametros, contexto nativo ni licencias de los modelos de referencia.

## Limitaciones y advertencias

- Modelo especializado en codigo: el conocimiento general esta ausente por diseno, por lo que no es adecuado para preguntas fuera de programacion.
- Solo soporta ingles; no hay soporte multilingue declarado.
- Es un modelo "uncensored" (abliterated): responde a peticiones que otros modelos rechazan y el usuario es responsable de lo que solicita.
- Las puntuaciones de benchmarks (86% en LiveCodeBench y Terminal-Bench 2.1) provienen del autor y miden el sistema completo con harness, no el modelo aislado; no son directamente comparables con puntuaciones de modelos evaluados sin harness.
- No se han publicado datos de parametros, contexto nativo ni dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo y alucinacion.
- El contexto de 1M de tokens es virtual (archivado y recuperacion bajo demanda en el harness), no una ventana nativa del modelo; el comportamiento con contextos largos reales no esta documentado.
- El repositorio completo ocupa 122,2 GB, muy por encima del fichero GGUF de 8,3 GB; es necesario planificar el espacio en disco.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el fichero `LICENSE` del repositorio para confirmar los terminos exactos.
- La model card no documenta latencias, throughput ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/ApertureInstitute/felixitas
- Script de instalacion: https://huggingface.co/ApertureInstitute/felixitas/resolve/main/install.sh
- Documentacion del harness: `docs/harness.md` dentro del repositorio
- Configuracion de Hermes Agent: `hermes/config.yaml` dentro del repositorio
- Licencia: `LICENSE` dentro del repositorio
