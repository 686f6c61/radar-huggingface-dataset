# ApertureInstitute/felixitas

## Resumen

Felixitas es un modelo de lenguaje especializado en programación desarrollado por Aperture Institute (autor: Felix Remigiyovich Leilion-Golovin) y publicado bajo licencia Apache-2.0. Se distribuye principalmente en formato GGUF para su ejecución local con llama.cpp, junto con un arnés (harness) propio que actúa como pasarela local entre el cliente y el motor de inferencia. El modelo declara 18.543.997.568 parámetros totales según los pesos en safetensors, aunque la model card no especifica el número de parámetros activos pese a describirse como un MoE disperso.

La propuesta del modelo es ofrecer capacidades de programación de nivel "frontier" ejecutables en hardware propio, con un enfoque explícito en tareas de agente sobre repositorios: generación, búsqueda, verificación y reparación de código a lo largo de sesiones multi-turno. Su arnés implementa contexto virtual de hasta 1M de tokens, memoria persistente en ficheros markdown, mapa de repositorio, planes persistentes y detección de bucles. El autor declara un 86% en problemas de concurso con tests ocultos (LiveCodeBench 2026) frente al 76% de Kimi-K3.1-Pro, si bien estos datos provienen únicamente de la model card y no se han verificado de forma independiente.

El modelo está etiquetado como "uncensored" y "abliterated", lo que implica que responde a solicitudes que otros modelos rechazan. El conocimiento general queda explícitamente fuera de alcance: es un modelo de código, no un asistente generalista. Solo declara soporte de inglés. La relevancia actual reside en la combinación de pesos abiertos, licencia permisiva y un arnés orientado a agentes que se integra con herramientas existentes (Claude Code, opencode, OpenClaw, Hermes) mediante una API compatible con OpenAI y Anthropic.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE disperso con atención híbrida Gated-DeltaNet (según model card); transformer con componentes de atención lineal |
| Parámetros totales | 18.543.997.568 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible para el modelo; el arnés expone una ventana virtual de 1M de tokens |
| Tipos de cuantización | GGUF (el repo incluye un fichero GGUF de 8,3 GB); niveles concretos de cuantización no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card describe Felixitas como un modelo MoE disperso basado en un modelo abierto, con atención híbrida Gated-DeltaNet, sometido a poda (pruning) y a un proceso de "abliteration" para eliminar los rechazos. El autor afirma que el arnés y el entrenamiento son propios, pero no detalla la composición del dataset, el número de tokens de entrenamiento ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. Tampoco se especifican los parámetros activos por token ni la configuración de expertos, datos relevantes para estimar coste de inferencia y latencia.

La innovación destacable no está en el modelo en sí, sino en el arnés que lo acompaña: contexto virtual con archivado y recuperación bajo demanda, memoria como ficheros markdown anclados a hashes de fichero (de modo que una nota obsoleta deja de recuperarse), mapa de repositorio con aristas de importación y de tests, planes persistentes que solo marcan un paso como completado ante una comprobación superada, detección de bucles (repeticiones exactas, estancamiento con parámetros variables y agotamiento) y consulta de conocimiento real de librerías instaladas (firmas, `--help`, páginas man). El razonamiento se emite en streaming mediante etiquetas think.

## Capacidades

- Generación, lectura, depuración y verificación de código, con foco declarado en tareas de repositorio.
- Razonamiento multi-paso orientado a agentes: generación, búsqueda, verificación y reparación antes de responder.
- Integración con herramientas de agente mediante API compatible con OpenAI (`/v1`, modelo "felixitas") y con Anthropic, expuesta localmente en `http://127.0.0.1:8090/v1`.
- Contexto virtual de 1M de tokens gestionado por el arnés, con archivado completo y recuperación de pasos antiguos.
- Memoria persistente entre sesiones y aprendizaje de lecciones tras ejecuciones verificadas.
- Detección de bucles y planificación persistente con criterios de verificación.
- Consulta de firmas reales de librerías instaladas y detección de imports inexistentes con sugerencia del nombre real más cercano.
- Modo agente con sandbox para tareas tipo SWE sin Docker.
- Capacidades multilingües: solo inglés declarado.
- No declara visión, audio ni otras modalidades.

## Casos de uso

- Agente de programación sobre repositorios: el arnés mantiene mapa de módulos, aristas de importación y tests en riesgo, permitiendo que el modelo navegue un codebase grande durante muchas vueltas sin perder el hilo gracias al contexto virtual de 1M de tokens.
- Reparación de tests en CI: el plan persistente solo marca un paso como completado cuando una herramienta muestra una comprobación superada, lo que encaja con flujos de corrección iterativa hasta que la suite pasa.
- Migraciones y refactors de larga duración: el archivado completo y la recuperación bajo demanda de pasos antiguos permiten abordar cambios que exceden la ventana nativa del modelo.
- Integración en editores y CLIs existentes: mediante `felixitas setup` se conecta a Claude Code, opencode, OpenClaw o Hermes, de modo que equipos ya equipados con esas herramientas pueden apuntar a un endpoint local sin cambiar de interfaz.
- Entornos con requisitos de privacidad: todo el procesamiento ocurre en la máquina (el arnés es una pasarela local y los prompts no salen del equipo), lo que sirve para código propietario o regulado.
- Automatización de tareas tipo SWE-bench en local: el directorio `sandbox/` permite ejecutar tareas de agente estilo SWE sin Docker, útil para evaluación interna y desarrollo de flujos propios.
- Asistencia a desarrolladores en terminal: `felixitas chat` ofrece una conversación contra el modelo local para consultas de código puntuales.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor y no se han verificado de forma independiente.

| Modelo | Puntuación | Benchmark | Coste |
|---|---|---|---|
| Felixitas | 86% | LiveCodeBench 2026 (problemas de concurso con tests ocultos) / Terminal-Bench 2.1 | 0 USD (pesos propios) |
| Kimi-K3.1-Pro | 76% | LiveCodeBench 2026 (mismo prompt y muestreo) | no disponible |
| Claude Fable 5 | 84,6% | Terminal-Bench 2.1 (Vals) | API |
| GLM 5.3 Flash | 84,3% | Terminal-Bench 2.1 | API |
| Kimi K3 | 80,9% | Terminal-Bench 2.1 (Vals) | API |
| MiniMax M3.1 Flash | 71% | Terminal-Bench 2.1 | API |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El fichero GGUF indicado ocupa 8,3 GB, lo que sugiere que esa cuantización concreta podría ejecutarse en GPUs de consumo con al menos ~10-12 GB de VRAM libre, aunque el nivel de cuantización no se especifica y la estimación no está confirmada por el autor.
- Pesos completos en safetensors: 18.543.997.568 parámetros; en bf16/fp16 requerirían del orden de 37 GB solo para pesos, más caché KV y overhead, por lo que no caben en GPUs de consumo.
- GPU recomendadas: no disponibles. Por tamaño de pesos completos, encajarían en A100 80 GB, H100 80 GB o configuraciones multi-GPU; para el GGUF de 8,3 GB, GPUs de consumo con suficiente VRAM.
- Despliegue: llama.cpp (soporte declarado y formato GGUF), con endpoint compatible con OpenAI y Anthropic a través del arnés propio. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Felixitas | 18,5B totales (activos no disponibles) | no disponible (1M virtual vía arnés) | 86% LiveCodeBench 2026 (autor) | Apache-2.0 | Pesos abiertos (safetensors, GGUF) |
| Kimi-K3.1-Pro | no disponible | no disponible | 76% LiveCodeBench 2026 (autor) | no disponible | API |
| Claude Fable 5 | no disponible | no disponible | 84,6% Terminal-Bench 2.1 (Vals) | propietaria | API |
| GLM 5.3 Flash | no disponible | no disponible | 84,3% Terminal-Bench 2.1 | no disponible | API |

La comparación es limitada: los rivales citados son modelos propietarios servidos por API, sin parámetros ni contexto publicados en la información disponible. La ventaja diferencial de Felixitas es la ejecución local con licencia Apache-2.0; la desventaja, la ausencia de verificación independiente de sus cifras y de datos de arquitectura completos.

## Limitaciones y advertencias

- Conocimiento general ausente por diseño: no es apto como asistente generalista ni para preguntas fuera de programación.
- Solo inglés declarado; el rendimiento en otros idiomas no está documentado.
- Modelo "uncensored" y "abliterated": responde a solicitudes que otros modelos rechazan; la responsabilidad del uso recae en el usuario.
- Riesgo de alucinación: el autor mitiga parcialmente con verificación de firmas e imports reales, pero no hay datos independientes sobre tasas de error.
- Benchmarks autodeclarados y sin replicación externa; las cifras de LiveCodeBench y Terminal-Bench deben tomarse con cautela.
- Parámetros activos, contexto nativo y niveles de cuantización no documentados, lo que dificulta planificar el despliegue.
- El rendimiento del 86% depende del arnés (generación, búsqueda, verificación y reparación); no está claro cuánto rinde el modelo desnudo sin él.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el fichero `LICENSE` del repositorio y las obligaciones de atribución.
- El repositorio ocupa 88,7 GB, con lo que la descarga y el almacenamiento requieren planificación.
- Fecha de creación indicada como 2026-11-29, posterior a la fecha habitual de referencia; verificar la vigencia de los datos antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ApertureInstitute/felixitas
- Script de instalación: https://huggingface.co/ApertureInstitute/felixitas/resolve/main/install.sh
- Documentación del arnés: `docs/harness.md` (dentro del repositorio)
- Configuración de Hermes Agent: `hermes/config.yaml` (dentro del repositorio)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
