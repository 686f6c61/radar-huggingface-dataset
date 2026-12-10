# EuroswarmsInstitute/felixitas

## Resumen

Felixitas es un modelo de lenguaje especializado en programación, publicado por EuroswarmsInstitute y atribuido en la model card a Felix Remigiyovich Leilion-Golovin. Se distribuye bajo licencia Apache-2.0 y está diseñado para ejecutarse en local sobre llama.cpp, con un peso en formato GGUF de aproximadamente 8,3 GB. El modelo se presenta como una alternativa de coste cero frente a APIs comerciales para tareas de código agéntico, y su propuesta diferencial no es solo el modelo, sino un harness o gateway local que gestiona memoria, planes, verificación y detección de bucles a lo largo de sesiones largas.

La arquitectura declarada es un MoE disperso con atención híbrida Gated-DeltaNet, podado y sometido a abliteration (eliminación de rechazos) según la model card. El recuento real de parámetros en safetensors es de 18.543.997.568 (unos 18,5 mil millones), aunque el autor no detalla cuántos están activos por token ni la longitud de contexto nativa del transformer. El harness añade una ventana de contexto virtual de 1 millón de tokens mediante archivado, condensación y recuperación bajo demanda de pasos antiguos.

El modelo es relevante ahora porque combina tres tendencias: modelos abiertos de código ejecutables en hardware de consumo, herramientas agénticas con memoria persistente en ficheros y una postura explícitamente "uncensored". No obstante, la información pública es escasa y los benchmarks que reporta el autor proceden de su propia evaluación, sin replicación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso con atención híbrida Gated-DeltaNet (según model card) |
| Parametros totales | 18.543.997.568 (18,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en el transformer; el harness ofrece contexto virtual de 1M tokens |
| Tipos de cuantizacion | GGUF (el repo incluye versión GGUF de ~8,3 GB); no se detallan niveles Q4/Q5/Q8 |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Según la model card, Felixitas parte de un modelo MoE disperso abierto con atención híbrida Gated-DeltaNet, que ha sido podado y abliterado. El autor afirma que el harness y el entrenamiento son propios, pero no publica el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. Tampoco se detalla la proporción de expertos activos por token ni la dimensión de las capas.

La innovación técnica más destacada no reside en el transformer en sí, sino en el harness que lo acompaña: un gateway local compatible con las APIs de OpenAI y Anthropic que implementa contexto virtual de 1M tokens, memoria en ficheros markdown anclada a hashes de fichero, mapa de repositorio con aristas de importación y pruebas, plan persistente entre sesiones, detección de bucles y consulta de firmas reales de librerías instaladas. Este diseño traslada parte de la carga de razonamiento de largo plazo fuera del modelo, hacia un sistema de ficheros y herramientas deterministas.

## Capacidades

- Generación de código en Python y otros lenguajes, orientada a escritura, lectura, depuración y verificación.
- Modo agente con generación, búsqueda, verificación y reparación antes de responder.
- Integración con herramientas mediante endpoint compatible con OpenAI (`/v1`) y con la API de Anthropic.
- Memoria persistente entre sesiones en `~/.felix/memory/`, editable por el usuario.
- Mapa de repositorio con módulos, propósito, importaciones, pruebas e impacto de cambios.
- Plan persistente con criterio de finalización basado en resultados de herramientas.
- Detección de bucles por repetición exacta, estancamiento con parámetros variables y agotamiento.
- Consulta de firmas de librerías instaladas, salida de `--help` y páginas man.
- Razonamiento en vivo transmitido mientras se escribe.
- Capacidades multilingües limitadas al inglés según la model card.
- No se declaran capacidades de visión, audio ni tool calling genérico más allá del harness.

## Casos de uso

- Refactorización de repositorios grandes: el harness archiva pasos antiguos y los recupera bajo demanda, de modo que el modelo puede trabajar sobre un repositorio durante muchas iteraciones sin perder el hilo del plan original.
- Corrección de errores en producción: el mapa de repositorio identifica módulos afectados y pruebas en riesgo, y el modelo propone parches que se validan contra las pruebas antes de darse por buenos.
- Agentes de CI/CD: al exponer un endpoint compatible con OpenAI en `127.0.0.1:8090/v1`, se puede integrar en pipelines que lancen tareas de generación y verificación de código sin enviar datos a la nube.
- Asistencia en terminal: el comando `felixitas chat` ofrece una interfaz de chat local contra el modelo, útil para consultas de código sin conexión.
- Migración de dependencias: la consulta de firmas reales de librerías instaladas permite detectar importaciones inexistentes y sugerir el nombre correcto más cercano.
- Entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, los prompts y el código no salen de la máquina, lo que encaja en auditorías o desarrollo de código propietario.
- Tareas SWE-style sin Docker: el directorio `sandbox/` permite ejecutar tareas agénticas de estilo SWE-bench sin contenedores, útil en equipos con restricciones de virtualización.
- Exploración de código heredado: el mapa de módulos y sus aristas de importación ayuda a reconstruir la estructura de proyectos poco documentados.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el propio autor en la model card. No hay resultados independientes ni réplica externa.

| Modelo | Puntuación | Benchmark | Coste |
|---|---|---|---|
| Felixitas | 86% | LiveCodeBench 2026 (hidden-test contest, Python) | 0 USD, pesos propios |
| Kimi-K3.1-Pro | 76% | LiveCodeBench 2026 (hidden-test contest, Python) | no disponible |
| Felixitas | 86% | Terminal-Bench 2.1 | 0 USD, pesos propios |
| Claude Fable 5 | 84,6% | Terminal-Bench 2.1 (Vals) | API |
| GLM 5.3 Flash | 84,3% | Terminal-Bench 2.1 | API |
| Kimi K3 | 80,9% | Terminal-Bench 2.1 (Vals) | API |
| MiniMax M3.1 Flash | 71% | Terminal-Bench 2.1 | API |

No se han publicado resultados de benchmarks independientes ni de MMLU, HumanEval o GSM8K en la información disponible. La comparación entre LiveCodeBench y Terminal-Bench en la misma fila del autor no está desglosada, lo que impide atribuir el 86% a un único benchmark con precisión.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa unos 8,3 GB, por lo que la inferencia completa en esa cuantización requiere del orden de 9-10 GB de VRAM o memoria unificada, más overhead de contexto.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100 80 GB para mayor contexto y throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más usando la cuantización GGUF publicada; en 8 GB requeriría cuantizaciones más agresivas no detalladas.
- Opciones de despliegue: llama.cpp como motor principal, con gateway propio compatible con OpenAI y Anthropic; el harness se instala mediante `install.sh` y expone `felixitas start`, `stop`, `status`, `stats`, `setup`, `chat`, `claude`, `logs`, `test` y `update`.
- Latencia y throughput: no disponibles. No se publican tokens por segundo ni latencias medidas.
- Almacenamiento: el repo completo ocupa 88,7 GB, aunque la descarga efectiva del GGUF es de unos 8,3 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Felixitas | 18,5 B (MoE) | no disponible nativo; 1M virtual vía harness | Apache-2.0 | Hugging Face, GGUF + safetensors | Especializado en código, uncensored, harness propio |
| Kimi K3 / K3.1-Pro | no disponible | no disponible | no disponible | API | Citado por el autor como referencia; 76-80,9% en sus benchmarks |
| GLM 5.3 Flash | no disponible | no disponible | no disponible | API | 84,3% en Terminal-Bench 2.1 según el autor |
| Claude Fable 5 | no disponible | no disponible | propietaria | API | 84,6% en Terminal-Bench 2.1 según el autor |

La comparación es limitada porque los modelos alternativos citados son propietarios y de API, sin pesos abiertos ni especificaciones públicas de parámetros o contexto. No se dispone de una comparativa con modelos abiertos de código de tamaño similar (por ejemplo, familias Qwen-Coder o DeepSeek-Coder) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado solo para código; el conocimiento general está explícitamente fuera de alcance, lo que lo inutiliza para tareas de cultura general, redacción o dominio.
- Los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente; la comparación mezcla LiveCodeBench y Terminal-Bench en una misma fila.
- No se publican detalles de entrenamiento: ni tokens, ni composición del dataset, ni método de alineación, lo que dificulta evaluar sesgos y robustez.
- El modelo es "uncensored" y responde a solicitudes que otros modelos rechazan; el usuario asume la responsabilidad del uso y de las salidas generadas.
- El soporte de idiomas se limita al inglés según la model card; el rendimiento en castellano no está documentado.
- La licencia Apache-2.0 permite uso comercial, pero el harness, el instalador y los scripts asociados deben revisarse por separado para confirmar que comparten la misma licencia.
- Riesgo de alucinación en APIs y firmas de librerías: aunque el harness consulta firmas reales, el modelo puede proponer importaciones o funciones inexistentes fuera de ese contexto.
- El contexto nativo del transformer no se documenta; el 1M de tokens es virtual y depende de la calidad del archivado y la recuperación del harness.
- El número de descargas (14) y likes (1) es muy bajo, lo que sugiere poca validación comunitaria y escaso soporte a largo plazo.
- El repositorio ocupa 88,7 GB, lo que puede ser problemático en entornos con almacenamiento limitado aunque el GGUF sea mucho menor.
- La fecha de creación indicada (2026-11-29) es futura respecto a la información habitual de modelos, lo que conviene verificar antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EuroswarmsInstitute/felixitas
- Instalador referenciado en la model card: https://huggingface.co/ApertureInstitute/felixitas/resolve/main/install.sh (nótese que el espacio de nombres difiere del ID del modelo)
- Documentación del harness: `docs/harness.md` dentro del repositorio
- Configuración de Hermes Agent: `hermes/config.yaml` dentro del repositorio
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
