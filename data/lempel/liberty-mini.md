# lempel/Liberty-Mini

## Resumen

Liberty Mini es un modelo multimodal de tipo Mixture-of-Experts (MoE) con 26.400 millones de parametros totales y 3.400 millones activos, desarrollado por lempel (Kasui AI) sobre la base `thinkingmachines/Inkling-2-Mini` (Apache 2.0). Se ha entrenado a partir de `Hikari`, el modelo de ajuste propietario de origen estadounidense de Kasui AI basado en Meta `Muse Glimmer 1.5`. Su pipeline es `image-text-to-text`, con vision nativa dentro del propio motor de inferencia.

Se distribuye como un unico artefacto de 19,6 GB (`Liberty-Mini-NVFP4-MX8-DFlash2.basalt`) empaquetado con cuantizacion NVFP4, MXFP8 y borrador especulativo DFlash-2, lo que le permite caber en una unica GPU de consumo de 32 GB (RTX 5090) con una ventana de contexto de 131K tokens. La velocidad medida es de 423 tok/s a concurrencia 1 en una RTX PRO 6000, con una proyeccion de 450-550+ tok/s en RTX 5090.

Su relevancia radica en que combina un MoE de 3,4B activos, vision nativa, contexto largo y decodificacion especulativa en un artefacto de menos de 20 GB, con una licencia (Kasui AI Model License Class A v1.0) que permite uso personal, autoalojado, investigacion y comercial por debajo de 1M USD de ARR o 100 empleados. El autor recomienda el ajuste `reasoning_effort="low"`, que segun sus mediciones ofrece el mejor equilibrio entre velocidad y precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con capas "looped" (recursivas); base `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | 26.400 millones (26.4B) |
| Parametros activos | 3.400 millones (3.4B) |
| Longitud de contexto | 131K tokens |
| Tipos de cuantizacion | NVFP4 + MXFP8 (artefacto empaquetado `.basalt`); DFlash-2 para drafting especulativo |
| Idiomas soportados | no disponible |
| Licencia | Kasui AI Model License - Class A v1.0 (`license: other`, `kasui-class-a`) |
| Formato de pesos | Artefacto propietario `.basalt` (`Liberty-Mini-NVFP4-MX8-DFlash2.basalt`, 19.6 GB); libreria `transformers` |

## Arquitectura y entrenamiento

Liberty Mini parte de `thinkingmachines/Inkling-2-Mini`, un MoE de 26,4B parametros totales y 3,4B activos con arquitectura "looped" (capas recursivas), licenciado bajo Apache 2.0. Sobre esa base se ha realizado un post-entrenamiento con `Hikari`, el modelo de ajuste propietario de Kasui AI, de origen estadounidense, construido a partir de Meta `Muse Glimmer 1.5`. El resultado se empaqueta en un unico artefacto `.basalt` con cuantizacion mixta NVFP4 + MXFP8 y decodificacion especulativa DFlash-2, ademas de vision nativa integrada en el motor.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La unica innovacion tecnica descrita con detalle es el empaquetado DFlash-2 para drafting especulativo y la cuantizacion NVFP4/MXFP8, que reduce el peso total a 19,6 GB y permite ejecutar el modelo en GPUs de consumo de 32 GB. Existe un informe tecnico adicional en el repositorio (`LIBERTY_MINI_TECHNICAL_REPORT.md`) con mas detalles.

## Capacidades

- Generacion de texto multimodal con entrada de imagen y texto (`image-text-to-text`), con vision nativa en el motor.
- Razonamiento de multiples pasos con "thinking mode" configurable mediante el parametro `reasoning_effort` (`low`, `medium`, `high`, `xhigh`).
- Contexto largo de 131K tokens, evaluado especificamente en la tarea `aa_briefcase` con `avg_in=82.7K` tokens.
- Razonamiento sobre codigo y tareas de software (`frontier_code`, `terminal_bench_science`, `terminal_bench_4_1`).
- Razonamiento cientifico y fisica de frontera (`frontier_physics`, `terminal_bench_science`).
- Razonamiento de conocimiento general y humanidad (`omniscience`, `hle_diamond`).
- Capacidad de extraer y analizar contenido de PDFs renderizados como imagenes reales (`gdp_pdf`, con 100% de acierto en la evaluacion del autor).
- Soporte de tool calling / function calling: la model card menciona el parametro `reasoning_effort` y tareas de agentes, pero no detalla la interfaz concreta de tool calling; **no disponible** en detalle.
- Multilingue: no disponible (idiomas soportados no especificados).

## Casos de uso

- Servicio local y personal de asistente multimodal: el modelo cabe en una GPU de 32 GB (RTX 5090) con 19,6 GB de pesos, lo que permite desplegar un asistente con vision y contexto de 131K en una estacion de trabajo individual o un servidor de gama alta.
- Analisis de documentos extensos con imagenes: usar la ventana de 131K tokens y la vision nativa para analizar informes de decenas de paginas renderizadas como imagenes o PDFs, como demuestra la tarea `aa_briefcase` (`avg_in=82.7K`) y `gdp_pdf`.
- Generacion y revision de codigo en produccion local: con 100% en `frontier_code` en la evaluacion del autor, es adecuado para asistencia de codigo en IDE con privacidad de datos, siempre en regimen de baja concurrencia (`c=1..4`).
- Automatizacion de tareas de investigacion cientifica: la tarea `terminal_bench_science` (80% en `reasoning_effort="low"`) indica utilidad para entornos de laboratorio con acceso a terminal.
- Agentes de razonamiento sobre tareas de frontera: el resultado de 50% en `hle_diamond` y un indice `omniscience` de -1,1 (88.9% NH) con `reasoning_effort="low"` lo hace util para prototipos de agentes de investigacion en entornos controlados.
- Servicio de endpoint propio para un equipo pequeno: soporta concurrencia de 1 a 4 de forma eficiente; por encima de `c ≥ 32`, la lectura de expertos del MoE satura el ancho de banda de memoria mas rapido que los modelos densos, por lo que no es adecuado para agregadores de API de terceros sin licencia.
- Prototipado de agentes de terminal para tareas de software: aunque `terminal_bench_4_1` se queda en 0% con 7 errores en el limite de 40 turnos / 64K de salida, el modelo puede utilizarse para evaluar y depurar la propia estrategia del agente en tareas de Docker/Harbor.

## Benchmarks y rendimiento

Resultados publicados en la model card bajo el marco `Open Analysis v1.3` (`AA v5.1.1`, `ArtificialAnalysis/Stirrup==0.2.2`). Se indica que `n=10` por pilar conlleva un error estandar binomial de ±12-16 pp y que la estimacion `[P]` de `AA v5.1.1` es provisional.

| Pilar | Peso | Liberty Mini (`low`) | Stock Inkling-2-Mini (`xhigh`) | Delta |
|---|---:|---:|---:|---:|
| `aa_briefcase` (131K ctx) | 10% | 60.0% (0 err, avg_in=82.7K) | 30.0% (3 err) | +30.0 pp |
| `gdp_pdf` (vision PNG real) | 5% | 100.0% (0 err) | 0.0% (text-only) | N/A |
| `terminal_bench_4_1` (Daytona real) | 10% | 0.0% (7 err, 0 cheat) | 0.0% (4/4 fail/trunc) | 0.0 pp |
| `frontier_code` | 15% | 100.0% (0 err) | 70.0% (3 err) | +30.0 pp |
| `terminal_bench_science` | 15% | 80.0% (0 err) | 70.0% (1 err) | +10.0 pp |
| `autobench` | 10% | 90.0% (0 err) | 90.0% (0 err) | 0.0 pp |
| `frontier_physics` | 10% | 10.0% (0 err) | 10.0% (2 err) | 0.0 pp |
| `omniscience` (idx / NH) | 10% | -1.1 (88.9% NH) | -67.8 (22.2% NH) | +66.7 idx |
| `hle_diamond` | 15% | 50.0% (0 err) | 20.0% (6 err) | +30.0 pp |
| Compuesto estricto 9 pilares | 100% | 60.45% | 38.61% | +21.84 pp |
| 8 pilares (excl. `gdp_pdf`) | 95% | 58.36% | 40.64% | +17.72 pp |
| Est. `AA v5.1.1` `[P]` | - | ~32.4 AA | 19.01 AA (ancla n=626) | ~+13 AA |

Barrido de `reasoning_effort` (4 niveles):

| Effort | 8 suites (ex-briefcase) | `fc` | `hle` | `omni_idx` (NH) | `auto` | Tokens de salida totales | Tiempo |
|---|---:|---:|---:|---:|---:|---:|---:|
| `low` (recomendado) | 66.05% | 100% | 50% | -1.1 (88.9%) | 90% | 258.8K | 168.9 s |
| `medium` | 58.47% | 90% | 30% | -17.5 (62.5%) | 90% | 294.3K | 208.1 s |
| `high` | 58.77% | 80% | 30% | -12.2 (77.8%) | 90% | 420.9K | 286.9 s |
| `xhigh` | 57.59% | 80% | 20% | -23.3 (66.7%) | 100% | 489.2K | 322.3 s |

Rendimiento de velocidad: 423 tok/s a `c=1` en RTX PRO 6000 (285 tok/s en conversacional, 507 tok/s en estructurado); proyeccion de 450-550+ tok/s en RTX 5090 con GDDR7 a 1.792 GB/s.

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 19,6 GB de pesos. En GPUs de 24 GB solo quedan ~3-4 GB de margen para KV cache, lo que el autor considera insuficiente para uso comodo. Recomendado 32 GB o mas.
- GPUs recomendadas: RTX 5090 (32 GB GDDR7), RTX PRO 6000 (medicion oficial), estaciones de trabajo con RAM unificada de 36-64 GB.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB); en GPUs de 24 GB con margen muy ajustado.
- Opciones de despliegue: `transformers` como libreria oficial; el artefacto es un `.basalt` empaquetado con NVFP4/MXFP8/DFlash-2, por lo que no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. Compatible con endpoints (`endpoints_compatible` en los tags).
- Latencia y throughput: 423 tok/s a concurrencia 1 en RTX PRO 6000 (285 tok/s conversacional, 507 tok/s estructurado); proyeccion de 450-550+ tok/s en RTX 5090. En regimen de alta concurrencia (`c ≥ 32`) el rendimiento se degrada porque las lecturas de expertos del MoE saturan el ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Liberty Mini** (`lempel/Liberty-Mini`) | 26.4B total / 3.4B activos, MoE | 131K | 60.45% compuesto estricto 9 pilares; ~32.4 AA [P] | Kasui Class A v1.0 | Hugging Face (artefacto `.basalt`) |
| `thinkingmachines/Inkling-2-Mini` (base) | 26.4B total / 3.4B activos, MoE | no disponible | 38.61% compuesto estricto; 19.01 AA (ancla n=626) | Apache 2.0 | Hugging Face |
| Meta `Muse Glimmer 1.5` (base de Hikari) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas solida es con `thinkingmachines/Inkling-2-Mini`, su modelo base, sobre el que Liberty Mini mejora en 21,84 pp en el compuesto estricto y en ~13 puntos en la estimacion AA v5.1.1, ademas de anadir vision nativa. No se dispone de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Concurrencia alta: el modelo destaca en servicio local y en solitario (`c=1..4`), pero a partir de `c ≥ 32` las lecturas de expertos del MoE saturan el ancho de banda de memoria mas rapido que los modelos densos.
- `terminal_bench_4_1`: las tareas reales multi-contenedor de Harbor/Docker no se resuelven dentro de los limites de 40 turnos / 64K tokens de salida (0% con 7 errores, el mismo 0% que el modelo base en `xhigh`).
- Suelo de VRAM: 19,6 GB de pesos dejan solo ~3-4 GB de margen para KV cache en GPUs de 24 GB, lo que puede limitar la longitud efectiva de contexto.
- Error estadistico de los benchmarks: `n=10` por pilar acarrea un error estandar binomial de ±12-16 pp; la estimacion AA v5.1.1 es provisional (`[P]`).
- Razonamiento de frontera debil: `frontier_physics` al 10%, `terminal_bench_4_1` al 0%.
- Restricciones de licencia: Kasui AI Model License - Class A v1.0 permite uso personal, autoalojado, investigacion y comercial por debajo de 1M USD de ARR o 100 empleados; la destilacion esta permitida bajo limite, excluyendo laboratorios de frontera competidores; el alojamiento en agregadores de API de terceros esta prohibido sin licencia.
- Idiomas soportados no disponibles: no hay informacion sobre cobertura multilingue ni sobre sesgos conocidos.
- Riesgo de alucinacion: no se ha publicado informacion especifica; los resultados de `omniscience` (-1.1 en indice, 88.9% NH) indican que el conocimiento factual no es un punto fuerte del modelo.
- Vision limitada a imagen: la model card solo detalla entrada de imagen y texto, sin audio ni video.
- Artefacto en formato propietario `.basalt`: puede requerir tooling especifico del autor, no disponible de forma general.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/lempel/Liberty-Mini
- Licencia: https://huggingface.co/kasui-ai/Liberty-Mini/blob/main/LICENSE
- Informe tecnico del repositorio: `LIBERTY_MINI_TECHNICAL_REPORT.md` (en el repositorio de Hugging Face)
- Modelo base: `thinkingmachines/Inkling-2-Mini`
- Contacto del autor: dev@kasui.ai
- Red social del autor: @kasuilabs (X/Twitter)
