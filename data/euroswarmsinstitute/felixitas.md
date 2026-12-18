# EuroswarmsInstitute/felixitas

## Resumen

Felixitas es un modelo de generación de texto orientado específicamente a programación, publicado por EuroswarmsInstitute (la model card cita Aperture Institute y atribuye el trabajo a Felix Remigiyovich Leilion-Golovin). Está construido sobre un modelo MoE disperso abierto con atención híbrida Gated-DeltaNet, podado y "abliterado" (eliminación de mecanismos de rechazo), y se distribuye principalmente en formato GGUF listo para llama.cpp, con un tamaño de fichero de 8,3 GB.

Su propuesta diferencial no es solo el modelo, sino un arnés (harness) local que actúa como pasarela entre las herramientas del usuario y llama.cpp: mantiene un contexto virtual de 1M de tokens con archivado y recuperación de pasos antiguos, memoria persistente en ficheros Markdown anclados a hashes, mapa de repositorio, plan persistente, detección de bucles y consulta de firmas reales de librerías instaladas. Todo el procesamiento ocurre en la máquina del usuario.

El modelo declara explícitamente que el conocimiento general queda fuera de alcance: está diseñado para escribir, leer, depurar y verificar código. Su relevancia actual radica en que ofrece una alternativa de ejecución local con licencia Apache-2.0 frente a modelos propietarios de código accesibles solo por API, con una puntuación declarada del 86 % en problemas de concurso con tests ocultos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso con atención híbrida Gated-DeltaNet (modelo base abierto, podado y abliterado) |
| Parametros totales | No disponible (la model card no publica cifras de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | 1M de tokens en ventana virtual gestionada por el arnés; contexto nativo del modelo no disponible |
| Tipos de cuantizacion | GGUF (con matriz de importancia, etiqueta `imatrix`); cuantizaciones concretas no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Felixitas se basa en un modelo MoE disperso abierto con atención híbrida Gated-DeltaNet, según indica la model card, que además señala que el modelo fue podado y abliterado. No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El autor afirma que el entrenamiento y el arnés son propios, pero no desglosa qué parte del entrenamiento corresponde al modelo base y qué parte al ajuste.

La innovación técnica destacable no está en el modelo en sí, sino en el arnés que lo acompaña: un gateway local compatible con las APIs de OpenAI y Anthropic que implementa contexto virtual de 1M de tokens (archivando y recuperando pasos antiguos), memoria en ficheros Markdown anclados a hashes de fichero para invalidar notas obsoletas, un mapa de repositorio con módulos, aristas de importación y de tests, un plan persistente entre sesiones, detección de bucles (repeticiones exactas, estancamiento con parámetros variables y agotamiento) y consulta de firmas reales de librerías instaladas, salida de `--help` y páginas man. También incluye razonamiento en streaming y un modo agente con generación, verificación, reparación, selección y calificadores.

## Capacidades

- Generación de código en Python y otros lenguajes, con flujo de generación, búsqueda, verificación y reparación antes de responder.
- Razonamiento multi-paso orientado a tareas de repositorio, con plan persistente entre turnos.
- Soporte de tool calling y function calling a través del gateway compatible con las APIs de OpenAI y Anthropic.
- Modo agente para tareas estilo SWE, con sandbox para ejecutar tareas sin Docker.
- Contexto virtual de 1M de tokens mediante archivado, condensación y recuperación bajo demanda.
- Memoria persistente en ficheros Markdown editables por el usuario, con invalidación por hash.
- Detección de bucles y estancamiento durante sesiones largas.
- Razonamiento en streaming visible mientras se escribe.
- Capacidad multilingüe limitada al inglés.
- Modelo "uncensored": responde a peticiones que otros modelos rechazan.
- Conocimiento general explícitamente fuera de alcance.

## Casos de uso

- Asistente de programación en terminal: el comando `felixitas chat` ofrece una conversación local contra el modelo, útil para consultas de código sin enviar prompts a servicios externos.
- Integración en editores y agentes existentes: `felixitas setup` conecta el modelo con Claude Code, opencode, OpenClaw, Hermes y otras herramientas mediante un endpoint compatible con OpenAI en `http://127.0.0.1:8090/v1`, de modo que el usuario reutiliza su flujo de trabajo actual.
- Resolución de tareas de repositorio de varios turnos: el arnés mantiene plan, mapa de repositorio y memoria entre sesiones, lo que permite trabajar sobre un repositorio durante muchas interacciones sin perder el hilo.
- Depuración y reparación de código: el modo agente genera, verifica y repara antes de responder, y el plan solo marca un paso como completado cuando un resultado de herramienta muestra una comprobación superada.
- Automatización de tareas SWE en CI: el directorio `sandbox/` permite ejecutar tareas de agente estilo SWE sin Docker, lo que facilita integrarlas en pipelines de integración continua.
- Análisis de impacto de cambios: el mapa de repositorio incluye conjuntos de impacto y tests en riesgo, útil para estimar qué pruebas revisar tras modificar un módulo.
- Trabajo con código propietario o sensible: al ejecutarse en local y no salir nada de la máquina, es adecuado para entornos donde no se permite enviar código a APIs externas.
- Consulta de APIs de librerías instaladas: la búsqueda de conocimiento usa firmas reales, salida de `--help` y páginas man, y marca importaciones inexistentes con el nombre real más cercano, lo que reduce errores de API inventadas.

## Benchmarks y rendimiento

| Modelo | Puntuación | Benchmark | Coste |
|---|---|---|---|
| Felixitas | 86 % | LiveCodeBench 2026 (problemas de concurso con tests ocultos) / Terminal-Bench 2.1 | 0 USD (pesos propios) |
| Kimi-K3.1-Pro | 76 % | LiveCodeBench 2026 (mismo prompt y muestreo) | No disponible |
| Claude Fable 5 | 84,6 % | Terminal-Bench 2.1 (Vals) | API |
| GLM 5.3 Flash | 84,3 % | Terminal-Bench 2.1 | API |
| Kimi K3 | 80,9 % | Terminal-Bench 2.1 (Vals) | API |
| MiniMax M3.1 Flash | 71 % | Terminal-Bench 2.1 | API |

Advertencia: las cifras de LiveCodeBench 2026 y Terminal-Bench 2.1 proceden únicamente de la model card del autor; no se han verificado de forma independiente. La comparación entre Felixitas y los modelos de la tabla mezcla benchmarks distintos (LiveCodeBench en un caso, Terminal-Bench 2.1 en otros), por lo que no son directamente equivalentes. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card indica un fichero GGUF de 8,3 GB, pero no especifica cuantización ni tamaño de parámetros; el tamaño del repositorio completo es de 122,2 GB, lo que incluye otros artefactos además de los pesos.
- GPU recomendadas: no disponible. No se indican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada. Un fichero GGUF de 8,3 GB sugiere que podría caber en GPUs de consumo con 12-16 GB de VRAM, pero es una inferencia no verificada.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), endpoint compatible con OpenAI en `http://127.0.0.1:8090/v1` mediante el arnés `felixitas start`, y configuración para Hermes Agent. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Felixitas | No disponible (MoE) | 1M virtual vía arnés | 86 % LiveCodeBench 2026 (autor) | Apache-2.0 | Pesos abiertos en Hugging Face |
| Kimi-K3.1-Pro | No disponible | No disponible | 76 % LiveCodeBench 2026 | No disponible | API |
| Kimi K3 | No disponible | No disponible | 80,9 % Terminal-Bench 2.1 | No disponible | API |
| GLM 5.3 Flash | No disponible | No disponible | 84,3 % Terminal-Bench 2.1 | No disponible | API |
| Claude Fable 5 | No disponible | No disponible | 84,6 % Terminal-Bench 2.1 | Propietaria | API |

La comparación es incompleta: los modelos alternativos son propietarios y accesibles solo por API, y los datos de parámetros, contexto y licencia no están disponibles en la información proporcionada. La ventaja declarada de Felixitas es la ejecución local sin coste por token y la licencia Apache-2.0.

## Limitaciones y advertencias

- Conocimiento general ausente por diseño: no debe usarse para preguntas fuera del ámbito de programación.
- Modelo "uncensored": responde a peticiones que otros modelos rechazan; la responsabilidad del uso recae en el usuario.
- Solo inglés: la model card declara únicamente `en`; no hay soporte multilingüe confirmado.
- Riesgo de alucinación en APIs y firmas de librerías: el arnés mitiga parte del problema con búsqueda de firmas reales, pero fuera del arnés el modelo no tiene esa protección.
- Benchmarks no verificados: las cifras de 86 % en LiveCodeBench 2026 y la comparación con Terminal-Bench 2.1 proceden solo del autor y mezclan benchmarks distintos.
- Contexto de 1M tokens dependiente del arnés: es una ventana virtual con archivado y recuperación, no un contexto nativo de 1M; el contexto nativo del modelo no se publica.
- Tamaño de parámetros no publicado: la model card no indica parámetros totales ni activos, lo que dificulta estimar requisitos de hardware y comparar con alternativas.
- Repositorio de 122,2 GB: la descarga completa es pesada; el fichero GGUF de 8,3 GB es solo una parte.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base sobre el que se construye podría tener condiciones adicionales no detalladas en la información disponible.
- Inconsistencia de autoría: la ficha de Hugging Face atribuye el modelo a EuroswarmsInstitute, mientras que la model card cita Aperture Institute y a Felix Remigiyovich Leilion-Golovin; conviene verificar la procedencia antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/EuroswarmsInstitute/felixitas
- Script de instalación citado en la model card: https://huggingface.co/ApertureInstitute/felixitas/resolve/main/install.sh
- Documentación del arnés: `docs/harness.md` (incluido en el repositorio)
- Configuración de Hermes Agent: `hermes/config.yaml` (incluido en el repositorio)
- Licencia: `LICENSE` (Apache-2.0, incluido en el repositorio)
