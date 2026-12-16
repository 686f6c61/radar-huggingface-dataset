# anusasaha/ICLR_new_baselines

## Resumen

`anusasaha/ICLR_new_baselines` no es un modelo de lenguaje, sino un repositorio de código que reimplementa desde cero una colección de baselines de investigación para el conjunto de datos CSA (Coevolving Social Agents Pipeline). El repositorio contiene seis implementaciones independientes (PPDPP, EPO, ETO, Sotopia-ToM, SOTOPIA-Ω, Sotopia-RL y DAT), cada una en su propia carpeta, orientadas a la evaluación de agentes sociales que participan en reuniones multiagente.

El dataset subyacente, `anusa-saha/Coevolving_Social_Agents_Pipeline` (carpeta `new_dataset`), comprende 11 dominios × 100 escenarios = 1100 reuniones con 5-7 participantes. Los baselines se apoyan en modelos externos como Qwen3-8B (para generación y self-play) y RoBERTa-large (como planner en PPDPP), además de un experto servido `qwen/qwen3-235b-a22b-2507` en SOTOPIA-Ω.

Su relevancia es metodológica: proporciona una infraestructura reproducible (tests de humo, self-tests, splits con hash, métricas alineadas con la tabla del paper) para comparar métodos de agentes sociales coevolutivos. El tamaño del repositorio es de 0,2 GB y no incluye pesos de modelo propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de código con baselines; los modelos subyacentes son LLM transformer como Qwen3-8B y RoBERTa-large) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repo contiene código Python, datos y checkpoints `*.pt` ignorados por git) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio, sino que implementa pipelines de entrenamiento y evaluación para agentes sociales. Cada baseline sigue un flujo de cuatro pasos: generación de datos de warm-start, entrenamiento supervisado (SFT), aprendizaje por refuerzo y evaluación sobre el conjunto de test (380 reuniones = 180 vistas + 200 no vistas).

Los métodos implementados incluyen: PPDPP (planner RoBERTa-large con SFT y RL sobre Qwen3-8B, 1000 episodios, gamma 0.999, 10 muestras de crítico); EPO y ETO (cada uno autocontenido con su propia copia de datos, split, reglas de reunión y verificador); Sotopia-ToM (solo prompting, sin entrenamiento); SOTOPIA-Ω (corpus generado por un experto servido y entrenamiento de todos los participantes); Sotopia-RL (self-play con Qwen3-8B, recompensas de Goal/Knowledge/Relationship, BC → reward model → GRPO sobre tres adaptadores); y DAT (Qwen3-8B congelado, planner con dos embeddings, 2700 reuniones de exploración, TD3+BC offline).

El estado declarado de todos los baselines es "implementado con smoke test superado", pero el código PyTorch de los planners, estrategas, chairs y entrenamientos aún no se ha ejecutado en máquinas con GPU ni con modelos reales.

## Capacidades

- Reimplementación reproducible de seis baselines de agentes sociales (PPDPP, EPO, ETO, Sotopia-ToM, SOTOPIA-Ω, Sotopia-RL, DAT).
- Infraestructura común (`common/`) con carga de datos, splits con hash, reglas de reunión, verificador y métricas alineadas con la tabla del paper.
- Self-tests automatizados (13 comprobaciones en `common.selftest`, 30 en SOTOPIA-Ω, 23 en DAT, 17 en Sotopia-RL) y smoke tests con modelo scriptado.
- Soporte de modelos locales (`--llm /path/to/model`) y servidores compatibles con OpenAI (`--llm api:<model>` con `LLM_API_BASE` y `LLM_API_KEY`).
- Registro completo de ejecuciones: `config.json`, `log.txt`, `results.json`, `conversations.json` turno a turno, gráficas PNG y `paper_table.txt`.
- Reanudación de ejecuciones por nombre de run y control de subconjuntos con `--limit`.
- No se declaran capacidades de visión, audio, tool calling ni agentes autónomos generales.

## Casos de uso

- Reproducción de resultados de investigación: ejecutar los cuatro pasos de PPDPP sobre el dataset CSA para obtener la fila de la tabla del paper con métricas calculadas por `common/metrics.py`.
- Evaluación comparativa de métodos de agentes sociales: lanzar los seis baselines sobre el mismo split (180 vistas + 200 no vistas) para comparar tasas de éxito, uso de actos y matrices de confusión por dominio.
- Desarrollo de nuevos baselines: usar `common/` como paquete compartido (datos, split, reglas de reunión, verificador) para implementar un método nuevo sin reescribir la infraestructura.
- Experimentación con self-play y RL: emplear Sotopia-RL (BC → reward model → GRPO con Qwen3-8B) como plantilla para entrenar agentes con recompensas de Goal/Knowledge/Relationship.
- Integración con servidores de inferencia: apuntar `--llm api:<model>` a un servidor vLLM compatible con OpenAI para evaluar modelos grandes sin cargarlos localmente.
- Validación de pipelines antes de gastar GPU: ejecutar `smoke_test.py` y los self-tests con modelos scriptados para verificar que el entorno, los datos y las métricas funcionan antes de lanzar entrenamientos reales.
- Análisis cualitativo de conversaciones: inspeccionar `conversations.json` para estudiar turno a turno qué hechos se revelan, cómo se liquidan y qué comprobaciones fallan en cada reunión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe la estructura de métricas (`common/metrics.py`) y la existencia de una tabla del paper, pero no incluye cifras numéricas de rendimiento.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo subyacente elegido (Qwen3-8B en PPDPP, Sotopia-RL y DAT; RoBERTa-large como planner; `qwen/qwen3-235b-a22b-2507` como experto servido en SOTOPIA-Ω).
- GPU recomendadas: no disponible. El código PyTorch de planners, estrategas y chairs no se ha ejecutado aún en máquinas con GPU según la model card.
- Los self-tests y smoke tests están diseñados para ejecutarse sin GPU y sin modelo (aproximadamente un minuto).
- Opciones de despliegue: modelos locales por ruta (`--llm /path/to/model`) o servidores compatibles con OpenAI como vLLM (`--llm api:<model>` con `LLM_API_BASE` y `LLM_API_KEY`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje, sino un conjunto de baselines de investigación; no se han proporcionado modelos comparables en la información disponible.

## Limitaciones y advertencias

- No es un modelo desplegable: no contiene pesos, tokenizador ni pipeline de inferencia propios.
- El código PyTorch de los componentes neuronales (planner de PPDPP, estratega de EPO, chair de ETO, entrenamientos de SOTOPIA-Ω, Sotopia-RL y DAT) no se ha ejecutado todavía en GPU ni con modelos reales; solo se han validado los smoke tests con modelos scriptados.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas no disponibles: no se especifica el idioma de los datos ni de las conversaciones.
- El dataset está fijado a un commit concreto (`448233552979`); cambios en el repositorio de datos pueden romper la reproducibilidad si no se respeta el pin.
- Los checkpoints `*.pt` se escriben en disco pero están ignorados por git, por lo que no se versionan.
- La evaluación depende de modelos externos (Qwen3-8B, RoBERTa-large, Qwen3-235B-A22B); el rendimiento final hereda las limitaciones y sesgos de esos modelos.
- El estado "implemented" de cada baseline no equivale a "reproduced": no hay resultados numéricos publicados en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anusasaha/ICLR_new_baselines
- Dataset referenciado: `anusa-saha/Coevolving_Social_Agents_Pipeline`, carpeta `new_dataset`, commit `448233552979` (enlace directo no proporcionado en la información disponible)
- Documentación interna por baseline: `ppdpp/README.md`, `epo/README.md`, `eto/README.md`, `sotopia_tom/README.md`, `sotopia_omega/README.md`, `sotopia_rl/README.md`, `dat/README.md` (rutas relativas dentro del repositorio)
- Paper, blog o demo: no disponibles en la información proporcionada
