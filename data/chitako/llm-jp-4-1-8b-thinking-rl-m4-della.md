# ChiTako/llm-jp-4.1-8b-thinking-rl-m4-della

## Resumen

llm-jp-4.1-8b-thinking-rl-m4-della es un modelo de lenguaje de 8.590 millones de parámetros desarrollado por ChiTako como parte del proyecto LLM-jp-4-RL. Se construye sobre el checkpoint `llm-jp/llm-jp-4.1-8b-thinking` (sistema `A''`) y resulta de la fusión, sin entrenamiento adicional, de tres checkpoints especializados: un RL denso de propósito general (`val_ckpt/v4`), un especialista en operación de terminal (`sft_v2`) y un especialista en herramientas de negocio (`biz_a2_v2/best`). El objetivo es combinar capacidades de razonamiento, uso de herramientas y operación de agentes en un único modelo equilibrado.

La fusión emplea la técnica DELLA (MagPrune con selección de signo y ancla exacta en el índice 0), con hiperparámetros `density=0.5` y `epsilon=0.15`. Según la model card, el modelo consigue simultáneamente mejoras en operación de terminal (+11,30 pt), razonamiento difícil (GPQA Diamond 0,570, el mejor de su serie) y mantenimiento del rendimiento en código (LiveCodeBench v6 0,380), algo que ningún otro de los 13 modelos comparados en el experimento logró.

Es relevante por su enfoque metodológico: documenta empíricamente que los checkpoints RL/SFT en bf16 presentan asimetrías de norma de 35 a 63 veces y una dispersión extrema (nnz entre 0,01 % y 2,1 %), y que técnicas de media simple, SLERP o compresión SVD de bajo rango destruyen entre el 20 % y el 39 % de las actualizaciones RL. El modelo es un checkpoint intermedio de desarrollo, no la versión final del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de llm-jp-4.1-8b-thinking, familia `A''`); detalles internos no disponibles |
| Parametros totales | 8.590.200.832 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens segun el ejemplo de despliegue vLLM de la model card (la extension a 128K esta planificada, no implementada) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor recomienda `--dtype bfloat16`) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base `llm-jp/llm-jp-4.1-8b-thinking`, un transformer denso de aproximadamente 8.590 millones de parámetros. No se dispone de detalles sobre el número de capas, dimensión oculta, mecanismo de atención ni composición exacta del dataset de preentrenamiento del modelo base. El modelo incorpora un modo de razonamiento (thinking) heredado de la familia base, con etiquetas think en la plantilla de chat, que se mantiene sin cambios (`chat_template.jinja`, md5 `85a654879f153ec4216bbcc935c799df`).

El entrenamiento del modelo final no implica entrenamiento adicional: es una fusión 3-way mediante DELLA. Los tres especialistas fusionados son `val_ckpt/v4` (RL denso general, peso 1.0, ancla), `sft_v2` (operación de terminal, peso 0.35) y `biz_a2_v2/best` (herramientas de negocio, peso 1.0). La innovación técnica clave es el anclaje exacto de `v4` en la retícula bf16, seguido de una poda por amplitud DELLA que elimina únicamente la cola de ruido de baja amplitud de `sft_v2` (causante de la degradación en código), logrando una tasa de supervivencia de norma en bf16 del 100,0 %. Según el autor, esto evita la pérdida de precisión que provocan la media simple, SLERP y la compresión SVD de bajo rango sobre actualizaciones RL de escala 1 ULP.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking.
- Razonamiento matemático (Math500) y de nivel experto (GPQA Diamond).
- Generación de código (LiveCodeBench v6).
- Uso de herramientas y function calling (evaluado con BFCL 800).
- Operación de terminal y agentes de entorno (evaluado con tareas de terminal s3).
- Uso de herramientas de negocio y flujos empresariales.
- Capacidades multilingües limitadas a japonés e inglés.
- Soporte de tool calling en vLLM mediante `--enable-auto-tool-choice` y `--tool-call-parser openai`.

## Casos de uso

- Automatización de operaciones de terminal: el modelo muestra una mejora de +11,30 pt en tareas de terminal s3 (54,78 % frente a 43,48 % del RL base), lo que lo hace adecuado para agentes que ejecutan comandos, gestionan ficheros y resuelven tareas de administración de sistemas en entornos controlados.
- Asistentes de atención al cliente en japonés e inglés: su rendimiento en herramientas de negocio (84,72 % en el conjunto limpio x3) permite gestionar conversaciones multi-turno con llamadas a APIs de CRM o ticketing.
- Agentes con function calling en producción: la puntuación BFCL de 0,743 (con 0,890 en la subcategoría de irrelevancia) lo hace viable para pipelines que requieren decidir cuándo invocar una herramienta y cuándo responder directamente.
- Razonamiento matemático asistido: con Math500 de 0,660, puede emplearse en tutoría o verificación de cálculos en flujos educativos o financieros.
- Resolución de problemas científicos y de nivel experto: GPQA Diamond de 0,570 lo sitúa como opción para asistencia en investigación preliminar, siempre con verificación humana.
- Generación y revisión de código en CI/CD: LiveCodeBench v6 de 0,380 (por encima del umbral de 0,370) permite integrarlo en pipelines de revisión automática o generación de parches, con supervisión.
- Agentes de larga duración con contexto extendido: la ventana de 65.536 tokens permite mantener historiales extensos de interacción y trazas de herramientas en tareas de varios pasos.

## Benchmarks y rendimiento

Datos publicados en la model card. Las métricas marcadas como x1 son valores de referencia de una sola ejecución.

| Benchmark | `A''` (SFT original) | `rl-v4` (`D*`) | `rl-m4-della` | Delta vs `rl-v4` |
|---|---:|---:|---:|---:|
| Terminal s3 no solapado (115 tareas) | — | 43,48 % (AL2 18,33 %) | 54,78 % (AL2 26,67 %) | +11,30 pt |
| Herramientas de negocio limpias x3 (360 eps) | 86,11 % | 85,00 % | 84,72 % (BL2 86,67 %) | -0,28 pt |
| BFCL 800 (irrelevancia) | 0,752 | 0,733 (0,900) | 0,743 (0,890) | +0,010 |
| Math500 [high] (x1) | 0,640 | 0,640 | 0,660 | +0,020 |
| GPQA Diamond [high] (x1) | 0,537 | 0,540 | 0,570 | +0,030 |
| LiveCodeBench v6 [high] (x1) | 0,403 | 0,383 | 0,380 | -0,003 |

No se han publicado resultados de MMLU ni HumanEval en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 17,2 GB de pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB de VRAM para contexto moderado.
- GPU recomendadas: A100 (40/80 GB) o H100 para contexto completo de 65.536 tokens; RTX 4090 (24 GB) puede servir en bf16 con contexto reducido o en cuantización de 8 bits.
- En GPU de consumo: cabe en RTX 4090 y, con cuantización a 4 bits, en GPUs de 16 GB, aunque la cuantización no está documentada por el autor.
- Despliegue: vLLM es la opción documentada (comando con `--dtype bfloat16`, `--max-model-len 65536`, `--enable-auto-tool-choice`, `--tool-call-parser openai`, `--trust-remote-code`). No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| llm-jp-4.1-8b-thinking-rl-m4-della (este) | 8,59 B | 65.536 | Apache 2.0 | Mejor equilibrio: terminal +11,30 pt, GPQA 0,570, LCB 0,380 |
| ChiTako/llm-jp-4.1-8b-thinking-rl-v4 | 8,59 B | no disponible | Apache 2.0 | Línea base general de 7 líneas; peor en terminal (43,48 %) y GPQA (0,540) |
| ChiTako/llm-jp-4.1-8b-thinking-rl-m11-della-synergy | 8,59 B | no disponible | Apache 2.0 | Mejor en herramientas de negocio (87,50 %) y Math500 (0,690); peor equilibrio general |
| llm-jp/llm-jp-4.1-8b-thinking (base) | 8,59 B | no disponible | no disponible | Checkpoint SFT de origen; sin las mejoras RL |

## Limitaciones y advertencias

- Es un checkpoint intermedio de desarrollo, no la versión final: están previstos RL especializado en ciberseguridad, DPO para naturalidad del japonés, conversión arquitectónica GDN-1 + HC, extensión a 128K y RL de tareas largas. Las especificaciones y el rendimiento pueden cambiar.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad factual.
- Idiomas limitados a japonés e inglés; el rendimiento en castellano no está evaluado y probablemente sea bajo.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base puede tener sus propias condiciones que conviene verificar.
- Algunos resultados de benchmarks son de una sola ejecución (x1) y pueden presentar varianza.
- El despliegue requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio; conviene auditar antes de usar en producción.
- El contexto de 65.536 tokens está documentado solo en el ejemplo de vLLM; no se garantiza en otros motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-m4-della
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Hermano (línea base general): https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-v4
- Hermano (herramientas de negocio y Math500): https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-m11-della-synergy
