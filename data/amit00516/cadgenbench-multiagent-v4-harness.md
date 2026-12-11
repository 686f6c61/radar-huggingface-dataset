# amit00516/cadgenbench-multiagent-v4-harness

## Resumen

`amit00516/cadgenbench-multiagent-v4-harness` no es un modelo de lenguaje en el sentido habitual, sino un paquete de validación y reproducción (harness) para CADGenBench, un benchmark de generación y edición de geometría CAD. Lo publican Amit Mishra y Kinan Mahdi bajo licencia Apache 2.0 y contiene el código de orquestación multiagente, las trazas por tarea y la evidencia de las puntuaciones oficiales obtenidas en el servidor del benchmark. El repositorio pesa 0.0 GB según Hugging Face y no incluye pesos de ningún modelo.

El sistema descrito combina varios agentes comerciales (GPT-6 Astra, Claude Opus/Fable, Antigravity) con jueces visuales (Gemini 3.1 Pro, GPT-6 Astra y Claude Opus) para resolver tareas de conversión 2D a 3D y de edición de ficheros STEP mediante scripts de CadQuery y OpenCASCADE. La relevancia del paquete es metodológica: documenta de forma exhaustiva cómo se obtuvo una puntuación agregada de 0.7933 sobre 81 muestras, con una tasa de validez del 100%, frente al baseline de GPT-6 Astra high (0.7546).

Al tratarse de un artefacto de evaluación y no de un modelo entrenado, las secciones de arquitectura, capacidades y benchmarks se refieren al pipeline y a los resultados del harness, no a pesos neuronales. Cualquier dato no presente en la model card se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multiagente de orquestación (no es un modelo neuronal propio); agentes basados en LLM comerciales + verificación geométrica con OpenCASCADE |
| Parametros totales | no disponible (no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende de los modelos subyacentes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica; el paquete contiene scripts Python, JSON de evidencia y trazas (5.781 ficheros en `traces/`) |

## Arquitectura y entrenamiento

El harness no entrena ningún modelo. Su arquitectura es un bucle agéntico (`run_agentic_loop_v2..v4.py`, `run_top10_ensemble.py`, `run_fable_pass2.py`) que genera scripts de CadQuery, los ejecuta contra OpenCASCADE para producir geometría, y valida el resultado con comprobaciones de malla y comparaciones visuales. La verificación incluye un chequeo `meshcheck` de vértices soldados a `1e-5 mm` y una rama `mesh_rescue` en Stage-1, introducidos tras observar 250 muestras marcadas como inválidas en la iteración v3.

La evolución v3 a v4 modificó cinco ficheros STEP con una ganancia agregada de +0.0097. Los agentes constructores fueron GPT-6 Astra (Codex CLI) y Claude Opus/Fable (Claude Code CLI), con Antigravity como agente interactivo ganador en cinco tareas (212, 224, 230, 238, 245). Los jueces visuales fueron Gemini 3.1 Pro, GPT-6 Astra y Claude Opus. No se usaron STEP de ground truth privados ni tareas del benchmark en entrenamiento, y no se retroalimentaron puntuaciones por muestra a los agentes durante la selección.

## Capacidades

- Generación de código CadQuery a partir de descripciones 2D para producir geometría 3D.
- Edición de ficheros STEP existentes (32 tareas evaluadas, puntuación 0.7348).
- Conversión 2D a 3D (49 tareas evaluadas, puntuación 0.8314).
- Verificación geométrica offline mediante OpenCASCADE (`scripts/cad_tool.py`).
- Auditoría ciega A/B entre variantes generadas por distintos agentes.
- Metrología visual con renderizado HLR y comparación por jueces multimodales.
- Empaquetado reproducible con hashes SHA-256 (`verify_and_pack_top10.py`).
- Trazabilidad completa por tarea en `traces/` (81 carpetas, scripts `solution.py` y `current.py`).

## Casos de uso

- Investigación en benchmarks CAD: el paquete permite reproducir la metodología de evaluación de CADGenBench y auditar las decisiones de selección por tarea gracias a los JSON de evidencia (`v1`, `v3`, `v4`, `final_audit_81_v4.json`).
- Diseño de sistemas multiagente: sirve como referencia de orquestación entre agentes constructores y jueces, con reglas de decisión explícitas en `METHODOLOGY.md`.
- Validación de pipelines de geometría: los scripts de verificación (`meshcheck`, `mesh_rescue`) son reutilizables para comprobar la validez de mallas generadas por cualquier herramienta CAD programática.
- Auditoría de reproducibilidad: los hashes SHA-256 del zip de envío (46.618.052 bytes) y de los ficheros de evidencia permiten verificar la integridad del paquete en revisiones por pares.
- Formación de evaluadores: las trazas por tarea documentan cómo se resolvieron casos concretos, útiles para enseñar flujos de trabajo agénticos en CAD.
- Integración en CI/CD de generación CAD: el patrón de verificación offline con OpenCASCADE puede adaptarse a pipelines que necesiten validar STEPs generados automáticamente antes de publicarlos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Puntuacion agregada (81/81 muestras) | 0.7933 |
| Baseline GPT-6 Astra high | 0.7546 |
| Tasa de validez | 100.0% (81/81, 0 invalidas, 0 ausentes) |
| Generacion 2D a 3D (n=49) | 0.8314 |
| Edicion de STEP (n=32) | 0.7348 |
| Delta v3 a v4 | +0.0097 (5 STEPs modificados) |

Cambios destacados v3 a v4: tarea 250 pasó de inválida (0.0) a válida (0.7823); tarea 244 subió de 0.9433 a 0.9670; tarea 214 bajó de 0.9285 a 0.9249; tarea 207 se mantuvo en 0.9946 con `fine_mesh` corregido; tarea 127 bajó de 0.6690 a 0.6509.

## Requisitos de hardware

- No se aplican requisitos de VRAM para el harness en sí: la verificación y el empaquetado corren offline con OpenCASCADE (`code/requirements-lock.txt`).
- La reejecución completa de los agentes requiere acceso a las CLI externas `claude` y `codex`, además del layout de directorios local original.
- El renderizado y la metrología visual dependen de las capacidades de los modelos juez (Gemini 3.1 Pro, GPT-6 Astra, Claude Opus), cuyos requisitos de hardware no se detallan en la información disponible.
- No se especifican GPU recomendadas, latencia ni throughput.

## Comparativa con modelos similares

| Sistema | Tipo | Puntuacion agregada | Validez | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CADGenBench-Top10-MultiAgent-v4 | Harness multiagente | 0.7933 | 100% | Apache 2.0 | Hugging Face |
| GPT-6 Astra high (baseline) | Agente unico | 0.7546 | no disponible | propietaria | API comercial |

No se dispone de datos de otros sistemas comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo reutilizable: no contiene pesos ni pipeline de inferencia; solo sirve como harness y evidencia.
- La reejecución end-to-end depende de CLI propietarias (`claude`, `codex`) y del layout de directorios original, por lo que la reproducibilidad completa está limitada.
- Las trazas de Antigravity contienen scripts pero no transcripciones de chat; `v4_dual_audit.json` cubre 73 de 81 tareas (faltan 105, 117, 121, 128, 131, 132, 138, 149).
- Los prompts de `run_top10_ensemble.py` (líneas 292 y 360) contienen objetivos aspiracionales de puntuación (>= 0.8633 y >= 0.892) que no se alcanzaron.
- La etiqueta `selection_mode` termina en `_dual_family` por convención de plantilla aunque en la tarea 127 solo puntuó un juez.
- Los desarrolladores descargaron informes HF con puntuaciones por muestra de v1 y v3, lo que introduce un riesgo de sesgo de selección parcial, aunque declaran no haber usado esas puntuaciones para la selección de v4.
- No se documentan sesgos lingüísticos ni de otro tipo porque no hay modelo de lenguaje propio.

## Enlaces

- Hugging Face: https://huggingface.co/amit00516/cadgenbench-multiagent-v4-harness
- Documentación de validación del benchmark: https://github.com/huggingface/cadgenbench/blob/main/docs/benchmark/validation.md
- Repositorio CADGenBench: https://github.com/huggingface/cadgenbench
