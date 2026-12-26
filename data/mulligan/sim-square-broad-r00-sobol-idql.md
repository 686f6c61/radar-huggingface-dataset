# mulligan/sim-square-broad-r00-sobol-idql

## Resumen

`sim-square-broad-r00-sobol-idql` es un agente de control robótico basado en estados ("state-based") entrenado con el algoritmo IDQL (Implicit Diffusion Q-Learning), que combina un actor de difusión con un crítico IQL escalar. Lo publica el proyecto Mulligan, un esfuerzo de investigación sobre aprendizaje por refuerzo offline para manipulación robótica descrito en el paper arXiv:2610.05882, con código abierto en GitHub.

El modelo resuelve una tarea concreta de simulación, `sim-square-broad` (variante "square broad" de un entorno de manipulación tipo inserción de cuadrado), y se libera como parte de una campaña experimental con múltiples "rondas" (R0) y brazos de muestreo (`sobol`). El repositorio contiene cinco semillas independientes (seed-1 a seed-5) entrenadas hasta el paso 250001, cada una con un checkpoint `policy.pt` y normalizadores `stats.json`, con un tamaño total de 1.4 GB.

Su relevancia es metodológica más que de producto: proporciona checkpoints reproducibles y evaluaciones exhaustivas sobre una rejilla fija de estados iniciales (30 000 rollouts por semilla), lo que permite comparar variantes de algoritmos y configuraciones de datos bajo condiciones controladas dentro del ecosistema Mulligan y su Policy Arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion (policy de denoising) con critico IQL escalar (IDQL); entrada basada en estados observados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; actua sobre observaciones por paso) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `policy.pt` en precision nativa) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) mas `stats.json` para normalizacion |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: una politica generativa de difusion que modela la distribucion de acciones en el conjunto de datos, filtrada por un critico Q escalar entrenado con Implicit Q-Learning (IQL), de forma que durante la inferencia se seleccionan acciones de alta calidad segun el valor estimado. La entrada es el estado del entorno (state-based), no imagenes, por lo que el pipeline es mas ligero que un agente visomotor.

El entrenamiento se realiza offline sobre el dataset `mulligan/sim-square-broad-c00-teleop-sobol`, compuesto por demostraciones de teleoperacion generadas con muestreo Sobol, y se ejecuta hasta el paso 250001 en cada una de las cinco semillas. Las configuraciones exactas de cada run estan en `release/run-configs/sim-square-broad-r00-sobol-idql__seed-{1..5}.json` dentro del repositorio de codigo de Mulligan, junto con las recetas de reentrenamiento. No se dispone de informacion detallada sobre hiperparametros, numero de tokens/pasos de difusion o composicion del dataset en la informacion proporcionada.

## Capacidades

- Control robótico continuo basado en estados para la tarea `sim-square-broad` en simulación.
- Generación de acciones mediante política de difusión condicionada al estado y filtrada por un crítico de valor (IDQL).
- Ejecución determinista por sesión con normalización de observaciones y acciones incluida (`stats.json`).
- Reproducibilidad experimental: cinco semillas independientes con evaluación en rejilla de estados iniciales.
- Integración con el ecosistema Mulligan (Policy Arena y datasets asociados) para comparación sistemática entre variantes.
- No soporta tool calling, agentes multi-paso en lenguaje natural, visión, audio ni capacidades multilingües: es un controlador específico de tarea.

## Casos de uso

- Investigación en RL offline: usar el checkpoint como línea base reproducible para comparar algoritmos (IDQL, IQL, SAC, difusión) en el mismo entorno y campaña, aprovechando las cinco semillas y la rejilla fija de evaluación.
- Evaluación comparativa en Policy Arena: cargar los checkpoints y reproducir las métricas publicadas (por ejemplo, seed-3 con 16397/30000 éxitos) para validar implementaciones propias antes de lanzar experimentos nuevos.
- Reentrenamiento con nuevos datos: partir de las configuraciones `release/run-configs/...` y sustituir el dataset de teleoperación Sobol por datos propios para comprobar sensibilidad al tipo de muestreo.
- Análisis de robustez entre semillas: el rango observado de éxito (15808 a 16741 sobre 30000 rollouts) permite estudiar varianza de entrenamiento y diseño de experimentos con presupuesto de cómputo.
- Pruebas de inferencia en tiempo real en bucle de simulación: al ser un modelo basado en estados y de tamaño modesto (1.4 GB en total para cinco checkpoints), se puede integrar en un bucle de control en CPU/GPU sin grandes requisitos.
- Docencia y formación: ejemplo completo de pipeline de RL offline con un agente de difusión moderno, datos abiertos y métricas transparentes para cursos de robótica o aprendizaje por refuerzo.
- Integración en pipelines de simulación masiva: evaluar éxito por política en miles de episodios en paralelo, dado que la rejilla de estados iniciales está fijada y documentada en el dataset de evaluación.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales de retención (`sim-square-broad-r00-r03-eval`), N=1 lote por semilla con 30 000 rollouts:

| Semilla | Rollouts | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 30000 | 16424 | 54,75 % |
| seed-2 | 30000 | 15808 | 52,69 % |
| seed-3 | 30000 | 16397 | 54,66 % |
| seed-4 | 30000 | 15968 | 53,23 % |
| seed-5 | 30000 | 16741 | 55,80 % |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K, ya que no es un modelo de lenguaje. No se han publicado comparativas numéricas con otros algoritmos en la información disponible.

## Requisitos de hardware

- Los cinco checkpoints ocupan 1.4 GB en total, de modo que cada `policy.pt` individual cabe con holgura en memoria de GPU consumer (RTX 3060, RTX 4090) y también en CPU.
- VRAM estimada: no disponible de forma explícita, pero un agente state-based de este tamaño requiere muy poca memoria; se puede ejecutar en GPU de gama baja o incluso solo en CPU.
- GPU recomendadas: cualquiera con PyTorch operativo; para evaluaciones masivas de 30 000 rollouts conviene una GPU (RTX 4090, A100) para acelerar las simulaciones acopladas.
- Opciones de despliegue: PyTorch nativo (carga directa de `policy.pt` y `stats.json`); no se ofrecen formatos GGUF, ONNX ni integraciones con vLLM/Ollama/TGI, porque no es un modelo generativo de texto.
- Latencia y throughput: no disponibles en la información proporcionada; dependen más del entorno de simulación que del propio modelo.

## Comparativa con modelos similares

| Modelo / agente | Tipo | Datos de entrenamiento | Metrica clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mulligan/sim-square-broad-r00-sobol-idql | IDQL (difusion + critico IQL) | teleoperacion Sobol | 52,7 % - 55,8 % exito (5 semillas) | MIT | HF |
| Otros brazos de la campana Mulligan (mismas tareas y rondas) | IDQL u otros algoritmos | datos equivalentes | publicados en Policy Arena | MIT (segun repositorio) | HF |
| IQL puro (sin actor de difusion) | IQL | mismo dataset | no disponible en esta ficha | MIT | codigo en repositorio |

La comparativa exhaustiva con variantes es posible consultando los datasets de evaluación y Policy Arena enlazados; en la información proporcionada no figuran cifras de otros brazos concretos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación; el rendimiento esta limitado a la distribución de teleoperación Sobol del dataset.
- Riesgo de sobreajuste al dominio: el modelo esta entrenado y evaluado exclusivamente en `sim-square-broad`; no hay garantia de transferencia a otras tareas ni a robot real.
- No es un modelo de lenguaje: no genera texto ni procesa instrucciones en lenguaje natural.
- Tasa de exito moderada: aproximadamente la mitad de los rollouts fracasan (44-47 %), por lo que no es apto para aplicaciones donde se requiera alta fiabilidad sin mecanismos de recuperacion.
- Seguridad al cargar pesos: los `.pt` son pickles de PyTorch; el propio autor advierte de cargarlos solo en entornos confiables.
- Licencia MIT permite uso comercial, pero conviene verificar los terminos del dataset de entrenamiento (`sim-square-broad-c00-teleop-sobol`) y del codigo del repositorio.
- Versionado: corresponde a la ronda R0 y al paso 250001; puede existir una variante R3 relacionada con el dataset de evaluación, que no debe confundirse con este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r00-sobol-idql
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- arXiv: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
