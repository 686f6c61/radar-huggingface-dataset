# mulligan/sim-square-broad-r01-baseline-straddled-auto-success-idql

## Resumen

`sim-square-broad-r01-baseline-straddled-auto-success-idql` es un agente de control robótico basado en estado (state-based) entrenado con IDQL (Implicit Diffusion Q-Learning), un algoritmo offline de reinforcement learning que combina un actor de difusión con un crítico IQL escalar. Lo publica el proyecto Mulligan dentro de su campaña de experimentos sobre la tarea de simulación `sim-square-broad`, en la ronda R1 y con la variante `baseline-straddled-auto-success`.

El repositorio no contiene un modelo de lenguaje, sino checkpoints de política (`policy.pt` en formato pickle de PyTorch) acompañados de ficheros `stats.json` con los normalizadores de observaciones y acciones. Incluye cinco semillas independientes (seed-1 a seed-5), todas entrenadas hasta el paso 250001, lo que permite medir la varianza entre ejecuciones de un mismo pipeline de entrenamiento.

Su relevancia es metodológica: forma parte de un conjunto de referencia (baseline) del benchmark Mulligan, asociado al artículo arXiv:2610.05882 y evaluado en la Policy Arena pública, lo que facilita comparar recetas offline frente a DAgger y rollouts de política base en tareas de manipulación simulada. El tamaño del repositorio es de 1,4 GB, repartido entre los cinco checkpoints y sus ficheros de normalización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión (diffusion policy) con crítico IQL escalar; agente IDQL state-based |
| Parámetros totales | No disponible (no se publica el recuento de parámetros) |
| Parámetros activos | No es un modelo MoE |
| Longitud de contexto | No aplica; agente de control por estado con observaciones step a step (horizonte no disponible) |
| Tipos de cuantización | No disponible; pesos en precisión nativa de PyTorch (dtype no especificado en la información proporcionada) |
| Idiomas soportados | No aplica (modelo robótico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | `policy.pt` (checkpoint PyTorch, fichero pickle) y `stats.json` (normalizadores) |

## Arquitectura y entrenamiento

El modelo implementa un agente IDQL: un actor parametrizado como modelo de difusión que genera acciones condicionadas en el estado observado, y un crítico Q escalar entrenado con Implicit Q-Learning (IQL) para estimar el valor de las acciones sin consultar acciones fuera del dataset. En inferencia, el actor muestrea candidatas de acción mediante el proceso de difusión y el crítico las reordena, lo que permite aplicar filtrado selectivo sobre los datos offline.

El entrenamiento utiliza tres datasets del proyecto Mulligan: `sim-square-broad-c00-teleop-baseline` (teleoperación base), `sim-square-broad-c01-baseline-policy-rollouts` (rollouts de una política base) y `sim-square-broad-c01-dagger-baseline` (datos de DAgger). La celda de campaña es `square_broad_r1_baseline_uniform_no_cf_straddled_auto_success`, que sugiere muestreo uniforme y ausencia de counterfactuals en esta configuración concreta; los detalles exactos del muestreo y del tamaño del dataset no están disponibles en la información proporcionada. Se entrenaron cinco ejecuciones con semillas 1 a 5 hasta el paso 250001, y cada checkpoint tiene su fichero de configuración de ejecución en `release/run-configs/` del repositorio de código del proyecto.

## Capacidades

- Control robótico continuo en la tarea simulada `sim-square-broad` a partir de observaciones de estado.
- Generación de acciones mediante muestreo de difusión con reordenación por crítico Q (IDQL).
- Selección de acciones con filtrado implícito (implicit Q-learning), sin entrenamiento online adicional.
- Reproducibilidad con cinco semillas independientes para estimar la varianza del algoritmo.
- Evaluación integrada en la Policy Arena del proyecto Mulligan y en el dataset `sim-square-broad-r00-r03-eval`.
- No dispone de capacidades de generación de texto, visión, tool calling, agentes multi-paso ni multilingüismo, por tratarse de un agente robótico, no de un LLM.

## Casos de uso

- Referencia offline (baseline) para experimentos de RL offline: sirve como punto de comparación frente a algoritmos alternativos en la misma tarea `sim-square-broad`, dado que comparte datasets y configuración de evaluación.
- Investigación en imitation learning y DAgger: los datos de entrenamiento incluyen una fase DAgger, por lo que el checkpoint permite estudiar cómo influye la agregación iterativa de datos en el rendimiento offline.
- Análisis de varianza entre semillas: los cinco checkpoints con semillas 1 a 5 permiten medir la reproducibilidad del algoritmo y calibrar intervalos de confianza en benchmarks.
- Reproducción de experimentos de un artículo: los ficheros de configuración en `release/run-configs/` permiten reentrenar cada checkpoint desde cero con las recetas del repositorio.
- Integración en validadores de pipelines robóticos: puede ejecutarse en simulador como política de referencia para lanzar pruebas de Control de calidad en evaluaciones offline.
- Estudio de difusión frente a políticas deterministas: el actor de difusión permite analizar el efecto de múltiples muestras de acción reordenadas por el crítico Q en tareas de manipulación.
- Pruebas de robustez en entornos simulados: al ser un agente puramente state-based y sin dependencias de lenguaje, es útil para probar bucle de control con observaciones variadas en el entorno `square_broad`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las evaluaciones se consultan en la Policy Arena (`arena.mulligan.page`) y que el checkpoint está referenciado por el dataset `sim-square-broad-r00-r03-eval`, pero no se aportan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 1,4 GB en total para los cinco checkpoints más normalizadores, por lo que un único checkpoint debe ser una fracción de ese tamaño y cabe con holgura en GPU consumer.
- GPU recomendadas: no se especifican; por el tamaño del repo, cualquier GPU con al menos unos pocos GB de VRAM debería poder cargar `policy.pt`, incluida una RTX 4090 o GPUs de gama media.
- Cabe en GPU consumer: muy probablemente sí, según el tamaño del repositorio; la cifra exacta no está disponible.
- Opciones de despliegue: carga directa en PyTorch; no se mencionan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI (no aplican, no es un LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se incluyen en la información proporcionada otros modelos comparables dentro de la campaña Mulligan ni de otras fuentes.

## Limitaciones y advertencias

- El modelo es un agente de control robótico state-based, no un modelo de lenguaje; no debe esperarse generación de texto ni capacidades generales.
- Es específico de una única tarea y configuración de simulación (`sim-square-broad`, celda `square_broad_r1_baseline_uniform_no_cf_straddled_auto_success`); su transferencia a otros entornos no está documentada.
- Los checkpoints son ficheros `.pt` en formato pickle de PyTorch; la propia model card advierte de cargarlos solo en un entorno de confianza.
- No se reportan métricas de rendimiento ni curvas de evaluación en la información disponible, por lo que no se puede estimar su calidad final frente a alternativas.
- No hay sesgos ni datos de idioma aplicables, pero tampoco hay documentación sobre qué observaciones de estado espera exactamente ni su rango; los normalizadores en `stats.json` son esenciales para el funcionamiento correcto.
- La licencia MIT permite uso comercial sin restricción, pero el autor no acompaña garantías ni soporte.
- El repositorio no incluye la configuración de ejecución en sí (está en el repositorio de código); sin ella, la reproducción completa depende de clonar el proyecto Mulligan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-baseline-straddled-auto-success-idql
- Artículo: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Rollouts de política base: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-baseline-policy-rollouts
- Datos DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-baseline
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
