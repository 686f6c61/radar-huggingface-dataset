# albones80/route-optimizer

## Resumen

RouteOptimizer es un repositorio publicado en Hugging Face por Alfonso Bonillas (alioit.com) que combina una pequeña red neuronal de política de despacho con un conjunto de resolvedores de investigación operativa para planificación de flotas mineras. No es un modelo de lenguaje: la red neuronal es un perceptrón multicapa de 13 entradas, dos capas ocultas de 16 y 8 neuronas y una salida escalar (13 → 16 → 8 → 1) que puntúa acciones legales de despacho de camiones en un estado de flota dado. El repositorio incluye además un planificador A* de movimientos de camión y un modelo MILP de flujo de camiones a escala de mina resuelto con PuLP y CBC.

El problema que aborda es el despacho de flotas en minería: decidir qué camión va a qué destino en cada paso, y construir un plan de turno completo que cumpla restricciones de demanda, capacidad y tiempo. La red se entrenó por imitación del resolvedor A* sobre minas sintéticas y acierta la acción del profesor aproximadamente el 91 % de las veces en un conjunto de validación, frente al 56 % de una heurística voraz de demanda. El propio autor advierte que el checkpoint no demuestra optimalidad del plan.

Su relevancia es acotada y muy específica: el repositorio pesa 0,0 GB, tiene 0 descargas y 1 like, y no ha publicado resultados de benchmarks más allá de la precisión de imitación. Es útil como referencia de integración entre aprendizaje por imitación y solvers de investigación operativa en un dominio industrial concreto, no como modelo generativo ni como componente de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (13 → 16 → 8 → 1) para la política de despacho; A* y MILP (PuLP + CBC) para los resolvedores |
| Parametros totales | 13×16 + 16 + 16×8 + 8 + 8×1 + 1 = 361 pesos y sesgos (red de despacho) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje); la ventana la define el horizonte del escenario en horas y segmentos |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en formato NumPy (`weights.npz`) con matrices y media/desviación de características |
| Idiomas soportados | No disponible (no procesa lenguaje natural; las entradas son vectores de características numéricas) |
| Licencia | MIT |
| Formato de pesos | NumPy `.npz` (`dispatch_policy/weights.npz`) más `dispatch_policy/config.json` con arquitectura, nombres de características y precisión de validación |

## Arquitectura y entrenamiento

La política de despacho es una red feedforward de tres capas con 13 características de entrada, capas ocultas de 16 y 8 unidades y una salida escalar que puntúa cada acción legal; se elige la acción con mayor puntuación. La entrada se normaliza con media y desviación almacenadas en el checkpoint. El entrenamiento es por imitación supervisada: el profesor es el resolvedor A* ejecutado sobre escenarios sintéticos en formato v1, y la red aprende a reproducir su elección entre las acciones legales de cada estado. No se documenta el número de escenarios, épocas ni composición del dataset de entrenamiento.

Los resolvedores son la parte que produce planes con garantías: el despacho A* construye un plan de movimiento de camiones sobre el horizonte del turno a partir de un fichero de escenario JSON, y el plan de turno MILP resuelve el flujo de camiones a escala de mina con PuLP y CBC, sin necesidad de licencias de solvers comerciales. Ambos leen escenarios JSON locales y escriben resultados JSON, sin llamadas a red ni a SQL Server en tiempo de ejecución. No hay modelo de historial de acarreo ni se afirma que la red sustituya al solver.

## Capacidades

- Puntuación y ordenación de acciones legales de despacho de flota en un estado dado (red de 361 parámetros).
- Construcción de planes de movimiento de camiones mediante A* sobre escenarios sintéticos en formato v1.
- Resolución de planes de turno a escala de mina mediante MILP con PuLP y CBC.
- Lectura y escritura de escenarios y resultados en JSON local, con unidades en toneladas, horas y minutos.
- Ejecución offline: los resolvedores no llaman a SQL Server ni a la red en tiempo de ejecución.
- Interfaz de línea de órdenes (`route-optimizer`, `route-optimizer-dispatch`, `route-optimizer-shift-plan`) y empaquetado pip y Docker.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso en lenguaje natural, visión, audio ni capacidades multilingües.

## Casos de uso

- Planificación de turno en mina a cielo abierto: se carga un escenario JSON con destinos, demandas y flota, y el comando `shift-plan` resuelve el flujo de camiones con PuLP y CBC para obtener un plan de turno verificable sin licencias comerciales.
- Despacho paso a paso con garantías: el resolvedor A* genera el plan de movimiento de camiones sobre el horizonte del turno, útil cuando se necesita una traza reproducible de decisiones de despacho.
- Selección rápida de acciones en entornos con restricciones de latencia: la red de 361 parámetros puntúa acciones legales en microsegundos, adecuada como heurística de arranque o para preclasificar acciones antes de invocar el solver.
- Evaluación de heurísticas de despacho: el repositorio permite comparar la política neuronal (91 % de coincidencia con A*) frente a una heurística voraz de demanda (56 %) sobre escenarios sintéticos, como referencia para experimentos de investigación operativa.
- Integración en pipelines de CI/CD: la imagen Docker se ejecuta con `--network=none` y volúmenes montados de solo lectura, lo que permite validar escenarios y planes en entornos aislados y reproducibles.
- Docencia y prototipado en investigación operativa: los escenarios de ejemplo (`tiny_feasible.json`, `toy_mine.json`) y el formato documentado permiten reproducir el flujo completo escenario → plan en un cuaderno de Colab.
- Sustitución de solvers comerciales en prototipos: al no requerir Gurobi ni CPLEX, sirve para evaluar la viabilidad de un enfoque MILP abierto antes de invertir en licencias.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son la precisión de imitación de la política de despacho sobre un conjunto de validación:

| Metrica | RouteOptimizer (politica neuronal) | Baseline voraz de demanda |
|---|---|---|
| Coincidencia con la accion del solver A* (holdout) | ~91 % | ~56 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible, ni métricas de optimalidad, gap frente al MILP, tiempos de resolución o throughput de los resolvedores.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable; el checkpoint `weights.npz` contiene 361 pesos y sesgos, por debajo de 1 MB, y la inferencia se ejecuta en CPU.
- GPU recomendadas: ninguna necesaria; cualquier CPU sirve para la política y para los resolvedores A* y MILP.
- Cabe en cualquier GPU consumer y en entornos sin GPU; también en contenedores con recursos mínimos.
- Opciones de despliegue: paquete pip (`pip install route-optimizer`), scripts de consola (`route-optimizer`, `route-optimizer-dispatch`, `route-optimizer-shift-plan`), imagen Docker construida con `scripts/build_docker.sh` (etiqueta `route-optimizer:0.1.0`) y cuaderno de Colab.
- Latencia y throughput estimados: no disponibles. El comando de despacho admite un límite de tiempo de reloj opcional (`--time-limit`), lo que sugiere que el coste lo domina el resolvedor y no la red.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas neuronales de despacho de flota minera combinadas con resolvedores MILP abiertos) con parámetros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- La red de despacho no demuestra optimalidad del plan; solo imita la elección del solver A* en aproximadamente el 91 % de los casos de validación.
- No es un modelo de lenguaje ni un modelo generativo: no procesa texto, no responde preguntas y no tiene capacidades de razonamiento, código, visión ni audio.
- El repositorio no entrena ni sirve modelos ML; la parte ML se limita al checkpoint de política incluido.
- No incluye bases de datos de acarreo en producción ni telemática en vivo; los resolvedores trabajan solo con escenarios JSON locales.
- Una segunda muestra anonimizada de historial de acarreo no se publica hasta que el propietario de los datos apruebe su liberación.
- El entrenamiento se realizó sobre minas sintéticas; no se documenta validación en datos reales de mina, por lo que la generalización a topologías y restricciones reales es incierta.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no opera sobre lenguaje natural.
- La licencia MIT permite uso comercial y modificación, pero el autor no ofrece garantías sobre la idoneidad de los planes para operación real; cualquier despliegue en producción requiere validación independiente.
- El proyecto tiene 0 descargas y 1 like en Hugging Face, lo que indica ausencia de adopción y de validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/albones80/route-optimizer
- Dataset de escenarios sintéticos: https://huggingface.co/datasets/albones80/route-optimizer-scenarios
- Código fuente e instalación pip: https://github.com/AlfonsoALIO/RouteOptimizer
- Script de construcción Docker: https://github.com/AlfonsoALIO/RouteOptimizer/blob/master/scripts/build_docker.sh
- Formato de escenario: `docs/scenario-format.md` en el repositorio
- Demo interactiva (Space): https://huggingface.co/spaces/albones80/route-optimizer-demo
- Cuaderno de Colab: https://colab.research.google.com/github/AlfonsoALIO/RouteOptimizer/blob/master/notebooks/route_optimizer_demo.ipynb
- Página del autor: https://www.alioit.com/route-optimizer
- Licencia MIT: `LICENSE` en el repositorio
