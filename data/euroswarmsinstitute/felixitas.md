# EuroswarmsInstitute/felixitas

## Resumen

Felixitas es un modelo de lenguaje especializado en programación, desarrollado por el Aperture Institute (autor de la cuenta EuroswarmsInstitute en Hugging Face) y atribuido a Felix Remigiyovich Leilion-Golovin. Se presenta como un modelo de código "frontier-class" que se ejecuta en hardware propio, con un harness o entorno de orquestación local que gestiona memoria, planes y verificación a lo largo de sesiones largas sobre un repositorio. El modelo base es un MoE disperso abierto con atención híbrida Gated-DeltaNet, podado y "abliterado" (eliminación de rechazos), con 18.543.997.568 parámetros totales.

El modelo resuelve el problema de asistencia de código agéntica en local: el harness actúa como pasarela entre la herramienta del usuario y llama.cpp, expone una ventana de contexto virtual de 1M de tokens y mantiene notas de memoria en markdown, un mapa del repositorio, un plan persistente y detección de bucles. Según la model card, alcanza un 86% en problemas de concurso con tests ocultos (LiveCodeBench 2026) frente al 76% de Kimi-K3.1-Pro.

Es relevante ahora porque combina licencia Apache-2.0, pesos en safetensors y GGUF, despliegue local sin coste por token y un enfoque explícito en código y agentes, no en conocimiento general. La model card advierte que el conocimiento general queda fuera de alcance por diseño y que el modelo es "uncensored".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE disperso con atención híbrida Gated-DeltaNet (modelo base podado y abliterado) |
| Parámetros totales | 18.543.997.568 |
| Parámetros activos | no disponible |
| Longitud de contexto | 1M tokens de ventana virtual vía harness; contexto nativo no disponible |
| Tipos de cuantización | GGUF (incluye imatrix según tags); cuantizaciones concretas no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Felixitas se construye sobre un modelo MoE disperso abierto con atención híbrida Gated-DeltaNet, que combina mecanismos de atención lineal y atención clásica para manejar secuencias largas con menor coste. El modelo base fue podado y abliterado (eliminación de comportamientos de rechazo) por el Aperture Institute, que declara como propios el entrenamiento y el harness. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación principal no está en el modelo aislado sino en el harness: una pasarela local compatible con las APIs de OpenAI y Anthropic que implementa contexto virtual de 1M de tokens, archivado y recuperación bajo demanda de pasos antiguos, memoria en ficheros markdown anclada a hashes de fichero, un mapa de repositorio con módulos, aristas de importación y tests en riesgo, un plan persistente que solo marca un paso como completado cuando una herramienta muestra una comprobación superada, detección de bucles y consulta de firmas reales de librerías instaladas. El razonamiento se emite en streaming con etiquetas think.

## Capacidades

- Generación de código en Python y otros lenguajes, con foco declarado en escritura, lectura, depuración y verificación.
- Razonamiento agéntico multi-paso sobre repositorios, con planificación persistente y verificación por resultados de herramientas.
- Tool calling y function calling mediante el harness, que expone endpoints compatibles con OpenAI y Anthropic.
- Memoria entre sesiones: notas markdown en `~/.felix/memory/` y lecciones guardadas tras ejecuciones verificadas.
- Mapa de repositorio con propósito de módulos, aristas de importación, aristas de test e impacto de cambios.
- Detección de bucles: repeticiones exactas, estancamiento con parámetros variables y agotamiento.
- Consulta de conocimiento local: firmas reales de librerías instaladas, salida de `--help` y páginas man; marca importaciones inexistentes con el nombre real más cercano.
- Contexto virtual de 1M de tokens con archivado, búsqueda, condensación y recuperación de pasos antiguos.
- Modo agéntico con generación, verificación, reparación y selección, además de graders.
- Sandbox para tareas agénticas estilo SWE sin Docker.
- Capacidades multilingües limitadas al inglés según la model card.
- Sin capacidades de visión ni audio declaradas.
- Modelo "uncensored": responde a peticiones que otros modelos rechazan.

## Casos de uso

- Asistencia de código agéntica en local: el harness mantiene plan, memoria y mapa del repositorio durante sesiones largas, de modo que el modelo puede trabajar sobre un repositorio durante muchos turnos sin perder el hilo. Adecuado por la ventana virtual de 1M tokens y la verificación por herramientas.
- Corrección de bugs con verificación: el modelo genera un parche, lo verifica con tests y repara si falla; el plan solo marca el paso como completado cuando una comprobación pasa. Útil en tareas de depuración donde se exige evidencia de éxito.
- Resolución de problemas de concurso de programación: con 86% en LiveCodeBench 2026 sobre tests ocultos, es adecuado para generar, buscar, verificar y reparar soluciones antes de responder.
- Integración en herramientas de desarrollo existentes: `felixitas setup` conecta el modelo con Claude Code, opencode, OpenClaw, Hermes y otras herramientas mediante endpoints compatibles con OpenAI y Anthropic.
- Automatización de tareas SWE: el directorio `sandbox/` permite ejecutar tareas agénticas estilo SWE sin Docker, útil para evaluar y ejecutar flujos de ingeniería de software en entornos controlados.
- Privacidad de prompts en entornos sensibles: al ejecutarse en local y no salir nada de la máquina, encaja en equipos que no pueden enviar código a APIs externas.
- Revisión de impacto de cambios: el mapa de repositorio con aristas de importación y tests en riesgo permite identificar qué módulos y pruebas se ven afectados por una modificación.
- Chat de terminal para desarrollo: `felixitas chat` ofrece una interfaz de chat contra el modelo local para consultas de código puntuales.

## Benchmarks y rendimiento

| Modelo | Puntuación | Benchmark | Coste |
|---|---|---|---|
| Felixitas | 86% | LiveCodeBench 2026 / Terminal-Bench 2.1 | 0 USD (pesos propios) |
| Kimi-K3.1-Pro | 76% | LiveCodeBench 2026 | no disponible |
| Claude Fable 5 | 84,6% | Terminal-Bench 2.1 (Vals) | API |
| GLM 5.3 Flash | 84,3% | Terminal-Bench 2.1 | API |
| Kimi K3 | 80,9% | Terminal-Bench 2.1 (Vals) | API |
| MiniMax M3.1 Flash | 71% | Terminal-Bench 2.1 | API |

La model card indica que las pruebas de LiveCodeBench 2026 usan problemas de concurso con tests ocultos, idéntico prompt y muestreo para ambos modelos. No se detallan resultados de MMLU, HumanEval o GSM8K. El dato de 86% aparece asociado tanto a LiveCodeBench como a Terminal-Bench 2.1 en la tabla de costes, sin desglose adicional.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 18,54 mil millones de parámetros, en FP16 requeriría en torno a 37 GB; en cuantizaciones de 4 bits, alrededor de 10-12 GB, aunque el tamaño exacto depende de la cuantización GGUF concreta.
- El badge de la model card menciona un fichero GGUF de 8,3 GB, lo que sugiere una cuantización de aproximadamente 4 bits para el modelo completo.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, una GPU consumer de 12-16 GB podría ejecutar cuantizaciones de 4 bits; para FP16 harían falta A100 40/80 GB o H100.
- Cabe en GPU consumer: probablemente sí en cuantización GGUF de 4 bits con 12 GB o más de VRAM; no confirmado oficialmente.
- Opciones de despliegue: llama.cpp (soporte nativo declarado), endpoints compatibles con OpenAI y Anthropic vía el harness `felixitas start` en `http://127.0.0.1:8090/v1`; vLLM, TGI y Ollama no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Felixitas | 18,54 mil millones (MoE) | 1M virtual vía harness; nativo no disponible | Apache-2.0 | 86% LiveCodeBench 2026 | Pesos en HF (safetensors, GGUF) |
| Kimi-K3.1-Pro | no disponible | no disponible | no disponible | 76% LiveCodeBench 2026 | API |
| Claude Fable 5 | no disponible | no disponible | propietaria | 84,6% Terminal-Bench 2.1 | API |
| GLM 5.3 Flash | no disponible | no disponible | no disponible | 84,3% Terminal-Bench 2.1 | API |

La comparación se limita a los datos publicados en la model card. No hay información sobre parámetros, contexto ni licencia de los modelos alternativos, y las puntuaciones no siempre corresponden al mismo benchmark.

## Limitaciones y advertencias

- El conocimiento general está ausente por diseño; no es adecuado para preguntas fuera del ámbito de código.
- El modelo es "uncensored" y responde a peticiones que otros modelos rechazan; la responsabilidad de lo que se solicita recae en el usuario.
- Solo declara inglés como idioma soportado; el rendimiento en castellano no está garantizado.
- No se detallan sesgos conocidos, pero la abliteración puede alterar el comportamiento en dominios sensibles.
- Riesgo de alucinación en APIs o librerías: el harness mitiga parte con consulta de firmas reales, pero no elimina el problema.
- La ventana de 1M tokens es virtual y depende del harness; el contexto nativo del modelo no se especifica.
- Los benchmarks publicados proceden del propio autor y no hay verificación independiente.
- La model card mezcla identificadores de dos cuentas (EuroswarmsInstitute y ApertureInstitute) y hace referencia a modelos y benchmarks de 2026; conviene verificar la procedencia antes de usarlo en producción.
- Licencia Apache-2.0 permite uso comercial, pero no se detallan obligaciones adicionales del harness o de los assets.
- El número de likes (1) y el volumen de descargas (5.908) son bajos, lo que limita la evidencia de uso en comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EuroswarmsInstitute/felixitas
- Instalador: https://huggingface.co/ApertureInstitute/felixitas/resolve/main/install.sh
- Documentación del harness: `docs/harness.md` (dentro del repositorio)
- Configuración de Hermes Agent: `hermes/config.yaml` (dentro del repositorio)
- No se han encontrado papers, blogs o demos adicionales en la información disponible.
