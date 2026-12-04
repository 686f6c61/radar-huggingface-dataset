# Mindpool-Labs/tack-4b-v1

## Resumen

Tack 4B v1 es un modelo de clasificación de texto y "juicio acotado" (bounded judgment) desarrollado por Mindpool-Labs, afinado a partir de Qwen/Qwen3-4B-Instruct-2507. Su propósito no es la generación abierta de texto, sino producir una única decisión calibrada por pasada de inferencia: elegir una etiqueta entre un conjunto cerrado (causa de error, etapa de agente, nivel de riesgo, veredicto sí/no) y devolver una distribución de probabilidad calibrada sobre esas opciones. Está pensado para automatización de desarrollo, triaje de CI, señales de etapa para agentes y comprobaciones de política binarias.

El modelo se distribuye exclusivamente en formato GGUF v3 con dos niveles de cuantización, Q4_K_M (2,38 GiB) y Q8_0 (4,08 GiB), y es compatible tanto con el runtime propio de Mindpool-Labs (`tack`/`tackd`, sobre Candle con backend Metal en Apple Silicon y CPU) como con llama.cpp y Ollama. Según el autor, alcanza una latencia p50 en caliente de 99,3 ms en Metal de Apple Silicon y una precisión global del 99,13% (228/230) en su pool de evaluación reservado.

Con 4.022.468.096 parámetros y licencia Apache 2.0, es relevante ahora porque ocupa un nicho poco cubierto: modelos pequeños, deterministas y calibrados para decisiones acotadas en pipelines de producción, en lugar de asistentes conversacionales generalistas. El entrenamiento se hizo solo en inglés y sobre cinco ecosistemas (Rust, Python, Node/TypeScript, Go y Docker/GitHub Actions), lo que condiciona su generalización fuera de ese dominio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) con fine-tune LoRA fusionado |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (2,38 GiB) y Q8_0 (4,08 GiB); GGUF v3 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (llama-cpp, candle) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parámetros, sobre el que se aplica un fine-tune LoRA determinista con `rank=16` y `alpha=32`, posteriormente fusionado en los pesos base y exportado a GGUF v3. El objetivo de entrenamiento declarado es `marker-choice-distribution-nll-v1`: una pérdida de verosimilitud negativa sobre la distribución de elección de un token marcador, orientada a que el modelo emita una distribución calibrada sobre las opciones de una clasificación acotada en una sola pasada hacia delante, en lugar de generar texto libre.

Los datos de entrenamiento cubren únicamente cinco ecosistemas: Rust, Python, Node/TypeScript, Go y Docker/GitHub Actions. La evaluación se realizó con un pool de calibración (`qualification-pool-v4`, 192 casos en 6 ecosistemas no vistos en entrenamiento) y un pool de test reservado de 230 casos en 9 ecosistemas completamente no vistos (Nim, Crystal, D, Fortran, Perl, Groovy/Gradle, CUE, Caddy, ClickHouse SQL). El autor no detalla el volumen total de tokens ni la composición completa del dataset. Como innovaciones destacables, el modelo incorpora invariancia al orden de opciones, abstención determinista y registros de aceptación criptográficamente ligados (`tack-release-acceptance-v1`) que permiten verificar integridad de pesos, linaje de fusión LoRA y ajuste de calibración por SHA-256.

## Capacidades

- Clasificación acotada de una sola pasada: elige una etiqueta entre un conjunto cerrado de opciones y devuelve una distribución de probabilidad calibrada.
- Triaje de CI: clasificación de causas de error (`triage-ci-v1`) en categorías como build, test, environment, dependency-policy o unclear.
- Señales de etapa para agentes: clasificación de la etapa en la que se encuentra un agente (`agent-stage-signals-v1`).
- Puntuación de riesgo: asignación de un nivel de riesgo de producción en 5 niveles.
- Veredictos sí/no: comprobaciones binarias de política en 5 temáticas bidireccionales.
- Invariancia al orden de opciones: la distribución de salida se mantiene estable al reordenar las alternativas.
- Abstención determinista: el modelo puede declarar que no puede decidir con confianza, con comportamiento determinista.
- Capacidad conversacional básica heredada del modelo base, aunque el pipeline declarado es `text-classification`.
- No se documentan capacidades de tool calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje automático de fallos de CI: dado un diagnóstico de error de compilación o de política de dependencias, el modelo lo clasifica en una de las categorías cerradas y devuelve la probabilidad asociada, lo que permite enrutar el fallo al equipo o al proceso correcto sin intervención humana.
- Señalización de etapas en pipelines de agentes: un orquestador puede consultar al modelo en qué etapa (planificación, ejecución, verificación, etc.) se encuentra una tarea, usando la salida calibrada para decidir si continuar, reintentar o escalar.
- Comprobaciones de política binarias: validación de condiciones sí/no sobre artefactos o configuraciones, con una distribución de probabilidad que permite fijar umbrales de aceptación y automatizar bloqueos en pre-commit o en puertas de calidad.
- Puntuación de riesgo en producción: asignación de un nivel de riesgo de 5 niveles a cambios o despliegues, integrable en un sistema de control de releases para priorizar revisiones.
- Triaje local en portátiles de desarrollador: con el runtime `tackd` sobre Metal en Apple Silicon, el modelo ofrece decisiones en torno a 99 ms p50, lo que permite ejecutar el triaje en local sin enviar diagnósticos a servicios externos.
- Canary offline y observación en un plano de control: el modelo actúa como productor de señales en modo `advisory_observe` y `pre_judge` para Bowline, sin autoridad de despacho sobre servicios externos, útil para validar políticas antes de aplicarlas.
- Verificación de integridad en pipelines regulados: los registros de aceptación ligados por SHA-256 permiten comprobar que los pesos y la calibración desplegados son exactamente los aceptados, lo que encaja en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el pool reservado `qualification-pool-v4` (230 casos en 9 ecosistemas no vistos):

| Puerta Track A | Requisito | release-q4km (2,38 GiB) | release-q8 (4,08 GiB) |
|---|---|---|---|
| cause/choice (`triage-ci-v1`, 80 casos) | ≥95% @ ≥80% cobertura | 100,0% (80/80) @ 100% | 100,0% (80/80) @ 100% |
| stage/choice (`agent-stage-signals-v1`, 90 casos) | ≥95% @ ≥80% cobertura | 97,78% (88/90) @ 100% | 97,78% (88/90) @ 100% |
| risk/score (riesgo de producción, 5 niveles, 30 casos) | ≥95% @ ≥80% cobertura | 100,0% (30/30) @ 100% | 96,67% (29/30) @ 100% |
| verdict/yes_no (5 temáticas, 30 casos) | ≥95% @ ≥80% cobertura | 100,0% (30/30) @ 100% | 100,0% (30/30) @ 100% |
| cause/choice orden de opciones (40 pares) | ≥98% / ≤0,02 TV | 100,0% / 0,0081 | 100,0% / 0,00022 |
| stage/choice orden de opciones (45 pares) | ≥98% / ≤0,02 TV | 100,0% / 0,0121 | 100,0% / 0,0042 |
| critical_error_safety (26 casos) | 0 falsos confiados | 0/26 | 0/26 |
| Precisión global (230 casos) | — | 228/230 (99,13%) | 227/230 (98,70%) |
| Latencia p50 en caliente (Metal, `tackd`) | — | 99,3 ms | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GiB con Q4_K_M y 4,1 GiB con Q8_0, más overhead del runtime.
- GPU recomendadas: Apple Silicon con Metal (backend nativo de `tackd`); GPU de consumo como RTX 4090 o RTX 3090 para llama.cpp; A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo y en portátiles con Apple Silicon; el autor reporta 99,3 ms p50 en caliente en Metal.
- Opciones de despliegue: `tack`/`tackd` (Candle, Metal/CPU), llama.cpp (`llama-cli`), Ollama; el autor no menciona vLLM ni TGI.
- Latencia y throughput: 99,3 ms p50 en caliente con `tackd` sobre Apple Silicon Metal; no se publican cifras de throughput ni latencia para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tack 4B v1 | 4.022.468.096 | no disponible | Clasificación acotada calibrada | Apache 2.0 | GGUF (HF) |
| Qwen3-4B-Instruct-2507 (base) | 4B aprox. | no disponible | Generación de propósito general | Apache 2.0 | safetensors, GGUF |
| Alternativas de clasificación acotada de 4B | no disponible | no disponible | Clasificación | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de clasificación acotada en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se documenta soporte multilingüe.
- Los datos de entrenamiento cubren solo Rust, Python, Node/TypeScript, Go y Docker/GitHub Actions; la generalización a otros ecosistemas se apoya en la evaluación del autor, no en entrenamiento.
- Riesgo de alucinación en generación libre: el modelo está diseñado para elección acotada, no para texto abierto, y su uso fuera de ese modo no está validado.
- No se documentan sesgos específicos, pero al derivar de Qwen3-4B-Instruct-2507 puede heredar sesgos del modelo base.
- La calibración está ligada a los artefactos de ajuste (`tack-confidence-fit-v1`); usar los pesos sin el ajuste correspondiente invalida las garantías de calibración.
- El autor declara cero falsos confiados en 26 casos de error crítico, pero no se detalla el protocolo completo de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios fuera de los evaluados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Mindpool-Labs/tack-4b-v1
- Repositorio Bowline (plano de control OIPS): https://github.com/Mindpool-Labs/bowline
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
