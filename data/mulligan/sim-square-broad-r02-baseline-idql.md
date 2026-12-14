# mulligan/sim-square-broad-r02-baseline-idql

## Resumen

sim-square-broad-r02-baseline-idql es un agente de control robótico entrenado con el algoritmo IDQL (Implicit Diffusion Q-Learning) sobre la tarea de simulación `sim-square-broad`. Lo desarrolla el proyecto Mulligan, una plataforma de evaluación comparativa de políticas robóticas que publica checkpoints y datasets de forma abierta. El modelo resuelve el problema de aprendizaje por refuerzo offline a partir de datos de teleoperación y rollouts de políticas, sin interacción adicional con el entorno durante el entrenamiento.

Técnicamente se trata de un actor de difusión (diffusion policy) combinado con un crítico escalar IQL (Implicit Q-Learning), un diseño habitual para RL offline que evita consultar acciones fuera de la distribución del dataset. El repositorio incluye cinco checkpoints independientes, uno por semilla (seeds 1 a 5), todos en el paso de entrenamiento 250001, junto con ficheros de normalización `stats.json`. No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto en el sentido habitual, sino que mapea observaciones del estado del simulador a acciones de control.

Su relevancia es metodológica: forma parte de una campaña estructurada de ablaciones (ronda R2, brazo `baseline`, celda `square_broad_r2_baseline_uniform_no_cf_human_only`) que permite comparar variantes de entrenamiento con protocolo fijo y evaluación sobre una rejilla de estados iniciales retenidos. El tamaño del repositorio es de 1,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión (diffusion policy) con crítico escalar IQL; agente IDQL para RL offline |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política estado-acción, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (checkpoint PyTorch en coma flotante, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), más `stats.json` con normalizadores |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor generativo basado en difusión que modela la distribución de acciones condicionada al estado, y un crítico Q entrenado con IQL (expectile regression sobre el valor y sin consultar acciones fuera del dataset). La inferencia del actor requiere varios pasos de denoising para producir cada acción, lo que introduce un coste computacional mayor que una política determinista o gaussiana equivalente, pero aporta expresividad para distribuciones multimodales de comportamiento.

El entrenamiento se realiza exclusivamente offline sobre cinco datasets: teleoperación base (`c00-teleop-baseline`), rollouts de política base (`c01`, `c02`) y datos de DAgger sobre la política base (`c01`, `c02`). La model card no indica el número total de transiciones ni la composición exacta del dataset, más allá de las fuentes. Cada checkpoint corresponde a un seed distinto con su propio fichero de configuración de ejecución (`release/run-configs/...json`); no se documentan detalles de hiperparámetros, número de pasos de difusión ni función de pérdida en la información disponible.

## Capacidades

- Control robótico continuo en simulación para la tarea `sim-square-broad` (manipulación orientada a alcanzar una región objetivo amplia).
- Aprendizaje por refuerzo offline: no requiere interacción online durante el entrenamiento.
- Política estocástica basada en difusión, capaz de representar distribuciones multimodales de acciones.
- Evaluación reproducible sobre una rejilla fija de estados iniciales retenidos.
- Cinco semillas independientes para estimar varianza entre ejecuciones.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en lenguaje, agentes conversacionales ni capacidades multilingües.
- No dispone de visión ni audio: la política es puramente basada en estado.

## Casos de uso

- Investigación en RL offline: servir como referencia base (baseline) contra la que comparar variantes de algoritmo, datasets o configuraciones en la misma campaña de ablaciones.
- Reproducción de experimentos: los ficheros `release.json` con SHA-256 de cada archivo y los run-configs permiten verificar y reentrenar cada checkpoint con recetas del repositorio de código de Mulligan.
- Estudio de estabilidad entre semillas: los cinco checkpoints permiten cuantificar la varianza del éxito (del 67,2 % al 74,3 % en la evaluación publicada) y decidir cuántas semillas son necesarias en experimentos futuros.
- Benchmarking de políticas robóticas: integración en Policy Arena para comparar agentes de distintos autores bajo el mismo protocolo de evaluación con 30 000 estados iniciales por semilla.
- Docencia y formación: ejemplo completo y abierto de un pipeline IDQL con datos de teleoperación, rollouts y DAgger, útil para cursos de aprendizaje por refuerzo aplicado.
- Punto de partida para fine-tuning o destilación: el actor de difusión puede destilarse a una política más rápida para despliegue en tiempo real en simuladores con presupuesto de cómputo limitado.
- Análisis de datos de DAgger: al haberse entrenado con datasets de DAgger, permite estudiar el efecto de la corrección humana sobre el rendimiento final en tareas de manipulación.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales retenidos, 30 000 episodios por semilla:

| Semilla | Éxitos / episodios | Tasa de éxito |
|---|---|---|
| seed-1 | 21551 / 30000 | 71,84 % |
| seed-2 | 22282 / 30000 | 74,27 % |
| seed-3 | 21455 / 30000 | 71,52 % |
| seed-4 | 20150 / 30000 | 67,17 % |
| seed-5 | 21170 / 30000 | 70,57 % |

Media aproximada: 71,07 %; rango de 67,17 % a 74,27 %, lo que indica una variabilidad entre semillas de unos 7 puntos porcentuales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 1,4 GB e incluye cinco checkpoints, por lo que cada uno ocupa del orden de cientos de MB. Cabe holgadamente en cualquier GPU consumer con 8 GB o más.
- GPU recomendadas: no hay requisitos publicados; para entrenamiento con RL offline y actor de difusión se recomienda una GPU con al menos 16-24 GB (RTX 4090, A100, H100) si se replican las recetas, y para inferencia basta una GPU de gama media.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 o superiores, dado el tamaño del checkpoint.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` + `stats.json`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La inferencia por difusión implica varios pasos de denoising por acción, lo que puede limitar el control a alta frecuencia; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Paradigma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| sim-square-broad-r02-baseline-idql | IDQL (actor de difusión + crítico IQL) | sim-square-broad | MIT | Hugging Face (mulligan) |
| Otras variantes de la campaña Mulligan R2 | Distintos brazos y celdas de la misma campaña | sim-square-broad | MIT (previsiblemente) | Hugging Face (mulligan) |
| Políticas de difusión tipo Diffusion Policy | Actor de difusión con imitación supervisada | Manipulación robótica | Variable según implementación | Repositorios públicos |
| IQL puro | Crítico IQL con actor determinista | RL offline genérico | Variable | Implementaciones públicas |

No se dispone de datos de rendimiento de las alternativas en la misma rejilla de evaluación dentro de la información proporcionada, por lo que la comparación cuantitativa directa no está disponible.

## Limitaciones y advertencias

- Especialización estrecha: la política solo está entrenada para la tarea `sim-square-broad` en simulación; no generaliza a otras tareas ni a un robot físico sin trabajo adicional.
- Sin capacidades de lenguaje: no debe evaluarse como modelo conversacional ni usarse para tareas de texto, código o razonamiento simbólico.
- Dependencia del dataset: al ser RL offline, el rendimiento está acotado por la cobertura y calidad de los datos de teleoperación y DAgger; los estados fuera de distribución pueden degradar la política.
- Varianza entre semillas: la tasa de éxito oscila entre el 67,17 % y el 74,27 %, por lo que conclusiones basadas en una sola semilla son poco fiables.
- Riesgo de sobreajuste a la rejilla de evaluación: los resultados provienen de estados iniciales retenidos de una rejilla concreta; el comportamiento en condiciones no representadas no está caracterizado.
- Seguridad al cargar pesos: los ficheros `.pt` son pickles de PyTorch y la propia model card advierte de cargarlos solo en entornos de confianza.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece ninguna garantía ni soporte; conviene citar la procedencia y conservar el aviso de licencia.
- Documentación incompleta: no se publican hiperparámetros, número de pasos de difusión, tamaño del dataset ni requisitos de hardware, lo que dificulta la replicación sin consultar el repositorio de código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-baseline-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Plataforma Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación base: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-baseline-policy-rollouts
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-baseline
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-baseline-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-baseline
