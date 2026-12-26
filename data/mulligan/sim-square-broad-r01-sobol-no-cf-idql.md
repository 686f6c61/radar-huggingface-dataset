# mulligan/sim-square-broad-r01-sobol-no-cf-idql

## Resumen

`sim-square-broad-r01-sobol-no-cf-idql` es un agente de control robótico basado en estados (state-based) publicado por el autor `mulligan` como parte del proyecto Mulligan, asociado al paper arXiv:2610.05882. Implementa IDQL (Implicit Q-Learning con actor de difusión): un actor generativo de tipo diffusion y un crítico escalar IQL, entrenados para la tarea simulada `sim-square-broad`. No es un modelo de lenguaje: su pipeline es `robotics` y su salida es una política de acciones para un entorno de simulación robótica, no texto.

El repositorio incluye cinco checkpoints independientes (semillas 1 a 5), cada uno en su carpeta, junto con ficheros `stats.json` de normalización y un `release.json` con hashes SHA-256 de todos los ficheros. Ocupa 1,4 GB en total. La ronda experimental es R1, el brazo `sobol-no-cf`, y la celda de campaña `square_broad_r1_sobol_no_cf_human_only`, con entrenamiento hasta el paso 250001.

Su relevancia es metodológica: forma parte de una campaña de evaluación comparativa de algoritmos de aprendizaje por imitación y offline RL (teleoperación, DAgger, rollouts de política) sobre el entorno `sim-square-broad`, publicada en Policy Arena. Es un artefacto de investigación reproducible, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion + critico escalar IQL (IDQL, offline RL) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de politica, no de lenguaje) |
| Tipos de cuantizacion | no disponible; checkpoint en PyTorch (`policy.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) + `stats.json` (normalizadores) |

Datos adicionales del repositorio: tarea `sim-square-broad`, ronda R1, brazo `sobol-no-cf`, celda `square_broad_r1_sobol_no_cf_human_only`, semillas 1 a 5, paso de entrenamiento 250001, tamano del repo 1,4 GB, 0 descargas y 0 likes en el momento de la consulta (creado el 2026-09-28, actualizado el 2026-12-25).

## Arquitectura y entrenamiento

IDQL combina un crítico escalar entrenado con IQL (Implicit Q-Learning), que aprende una función de valor Q sin consultar acciones fuera del dataset, con un actor de difusión que genera acciones condicionadas por el estado. En la inferencia, el actor propone un conjunto de acciones candidatas mediante difusión y el crítico selecciona la de mayor valor estimado. El modelo es state-based: consume el estado del entorno, no imágenes, y no existe componente de visión ni de lenguaje.

El entrenamiento se realizó sobre tres conjuntos de datos del entorno `sim-square-broad`: teleoperación (`sim-square-broad-c00-teleop-sobol`), datos de DAgger sin contrafactual (`sim-square-broad-c01-dagger-sobol-no-cf`) y rollouts de política (`sim-square-broad-c01-sobol-policy-rollouts`). El brazo `sobol-no-cf` indica que la recolección de datos usó muestreo tipo Sobol y que no se aplicó contrafactualidad en la fase de DAgger. La configuración exacta de cada ejecución está en `release/run-configs/sim-square-broad-r01-sobol-no-cf-idql__seed-N.json` dentro del repositorio de código de Mulligan. No se dispone de información sobre número de transiciones, tamaño de lote, hiperparámetros de difusión ni presupuesto de cómputo.

## Capacidades

- Generación de acciones de control robótico a partir de estados del entorno `sim-square-broad`.
- Política offline: se entrena con datos previamente recogidos y no requiere interacción en línea para aprender.
- Selección de acciones guiada por crítico: el actor de difusión produce candidatos y el crítico IQL elige el de mayor valor estimado.
- Reproducibilidad multi-semilla: cinco checkpoints entrenados con semillas distintas permiten estimar la varianza del algoritmo.
- No soporta tool calling, agentes conversacionales, razonamiento multi-paso en lenguaje, ni capacidades multilingües.
- No dispone de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación comparativa en offline RL: usar los cinco checkpoints para medir la varianza entre semillas de IDQL en `sim-square-broad` frente a otros brazos de la campaña Mulligan.
- Reproducción de resultados del paper arXiv:2610.05882: cargar `policy.pt` y `stats.json` y ejecutar la evaluación con las recetas del repositorio de código para verificar las cifras publicadas.
- Estudio de recolección de datos con Sobol: comparar el brazo `sobol-no-cf` con variantes con contrafactualidad (`cf`) para aislar el efecto de la estrategia de muestreo en la calidad de la política.
- Análisis de DAgger con datos humanos: el brazo `human_only` permite estudiar cómo afecta limitar la recolección a teleoperación humana frente a rollouts de política.
- Línea base para nuevos algoritmos: servir como referencia congelada (paso 250001) al evaluar métodos propios sobre el mismo entorno y los mismos datasets.
- Auditoría de artefactos de investigación: verificar la integridad de los checkpoints mediante los SHA-256 de `release.json` antes de reutilizarlos en experimentos.
- Docencia en aprendizaje por imitación: ilustrar la combinación de actor de difusión y crítico escalar en un entorno simulado de tamaño manejable (1,4 GB de repo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card remite a Policy Arena (`arena.mulligan.page`) y al dataset de evaluación `mulligan/sim-square-broad-r00-r03-eval`, pero no incluye tasas de éxito, retorno medio ni comparaciones numéricas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo completo ocupa 1,4 GB (cinco checkpoints más normalizadores), por lo que un solo checkpoint ocupa previsiblemente unos cientos de MB; no hay cifra oficial por checkpoint.
- GPU recomendadas: no disponibles en la información proporcionada. Al tratarse de una política de difusión de tamaño moderado y entrenada en simulación, es esperable que quepa en GPU de consumo, pero no se confirma con datos.
- Cabe en GPU de consumo: no confirmado; sin datos de parámetros ni de memoria pico.
- Opciones de despliegue: carga directa en PyTorch (`policy.pt` + `stats.json`) dentro del bucle de simulación del repositorio de código de Mulligan. No se mencionan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La inferencia con actor de difusión implica varias pasadas de denoising por paso de control, lo que condiciona la frecuencia de control alcanzable, pero no hay mediciones publicadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r01-sobol-no-cf-idql` | IDQL (actor de difusion + critico IQL), state-based | no disponible | no aplica | MIT | Hugging Face, 5 semillas |
| Otros brazos de la campana Mulligan `sim-square-broad` (p. ej. variantes `cf`) | Algoritmos de offline RL comparados en el mismo entorno | no disponible | no aplica | MIT (proyecto Mulligan) | Organización `huggingface.co/mulligan` |
| Metodos de imitation learning clasicos (BC, DAgger) sobre los mismos datasets | Supervisado sobre acciones | no disponible | no aplica | no disponible | Requieren reentrenamiento con las recetas de Mulligan |

La comparación cuantitativa entre alternativas no está disponible en la información proporcionada; las cifras de rendimiento se publican en Policy Arena y en el paper, no en esta ficha.

## Limitaciones y advertencias

- Modelo específico de una única tarea y entorno (`sim-square-broad`); no generaliza a otras tareas ni a robots reales sin reentrenamiento.
- Depende de la normalización exacta de `stats.json`; usar los normalizadores de otra ejecución degrada la política.
- Los ficheros `.pt` son pickles de PyTorch: la propia model card advierte de cargarlos solo en entornos de confianza, por riesgo de ejecución de código arbitrario.
- Es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Sin información sobre sesgos, dominios de fallo ni robustez ante perturbaciones del estado.
- La licencia MIT permite uso comercial, pero la ausencia de benchmarks y de documentación de despliegue hace inviable una evaluación de producción con los datos disponibles.
- No hay datos de contexto, idiomas ni cuantizaciones porque el modelo no es de lenguaje; cualquier comparación con LLM carece de sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-sobol-no-cf-idql
- Paper: https://arxiv.org/abs/2610.05882
- Proyecto Mulligan: https://mulligan.page
- Código: https://github.com/ankile/mulligan
- Evaluaciones (Policy Arena): https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset de DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-sobol-no-cf
- Dataset de rollouts: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
