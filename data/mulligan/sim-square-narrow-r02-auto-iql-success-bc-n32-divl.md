# mulligan/sim-square-narrow-r02-auto-iql-success-bc-n32-divl

## Resumen

`sim-square-narrow-r02-auto-iql-success-bc-n32-divl` es un agente de control robótico basado en estado (no en imagen) publicado por el proyecto Mulligan, una iniciativa de evaluación y comparación de políticas para tareas de manipulación simuladas. El modelo resuelve la tarea `sim-square-narrow`, un escenario de inserción o encaje de precisión en un entorno simulado con tolerancias estrechas, y se distribuye como un conjunto de cinco checkpoints independientes (semillas 1 a 5) acompañados de los ficheros `policy.pt` y `stats.json`.

Técnicamente no es un modelo de lenguaje: es un agente de aprendizaje por refuerzo compuesto por un actor de difusión congelado, heredado del checkpoint `...-idql` de la misma campaña, y un crítico distribucional DIVL (Distributional Implicit Value Learning) entrenado sobre él. La nomenclatura del identificador resume la receta: `auto-iql` indica generación automática de datos con IQL, `success-bc` filtrado por éxito y comportamiento clonado, `n32` el tamaño de la flota de políticas de recogida y `divl` el tipo de crítico.

Su relevancia es metodológica: forma parte de una campaña estructurada (ronda R2, celda `square_narrow_r2_auto_iql_success_bc_n32`) que publica checkpoints, configuraciones de ejecución, datasets de rollouts y evaluaciones sobre una rejilla de estados iniciales no vista durante el entrenamiento, lo que permite reproducir y auditar los resultados. El repositorio ocupa 1,4 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente actor-crítico: actor de difusión congelado + crítico distribucional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente de control por estado, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en `policy.pt`, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), más `stats.json` y `release.json` con SHA-256 por fichero |

## Arquitectura y entrenamiento

El agente combina un actor de política de difusión congelado, tomado del checkpoint `sim-square-narrow-r02-auto-iql-success-bc-n32-idql`, con un crítico DIVL que modela la distribución del retorno en lugar de una estimación puntual. Esta separación implica que el entrenamiento de esta ronda solo actualiza el crítico: el comportamiento del actor queda fijado y el DIVL actúa como evaluador de valor para el filtrado o la selección de acciones. El modelo es state-based, es decir, consume observaciones del estado del simulador en lugar de píxeles.

Los datos de entrenamiento proceden de tres conjuntos: `sim-square-narrow-c00-teleop-baseline` (demostraciones de teleoperación), `sim-square-narrow-c01-auto-iql-n32-policy-rollouts` (rollouts generados automáticamente por una flota de 32 políticas entrenadas con IQL) y `sim-square-narrow-c02-auto-iql-success-bc-n32-policy-rollouts` (rollouts de esas políticas filtrados por éxito y usados para clonación de comportamiento). El entrenamiento se detiene en el paso 150001 y se repite con cinco semillas independientes, cada una con su propio fichero de configuración de ejecución en `release/run-configs/`. No se documentan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO, lo cual es esperable al no tratarse de un modelo generativo de texto.

## Capacidades

- Control robótico de precisión en la tarea simulada `sim-square-narrow`, orientada al encaje de piezas con tolerancia estrecha.
- Política de acción basada en estado del simulador, sin percepción visual.
- Evaluación de valor mediante crítico distribucional DIVL, útil para seleccionar acciones o filtrar trayectorias.
- Reproducibilidad multi-semilla: cinco checkpoints entrenados con configuraciones idénticas salvo la semilla.
- Integración con el ecosistema de evaluación de Mulligan (Policy Arena) y con los datasets de rollouts publicados.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.

## Casos de uso

- Investigación en offline RL: el checkpoint sirve como referencia reproducible para comparar variantes de crítico (DIVL frente a IDQL) manteniendo el actor fijo, lo que aísla el efecto del componente de valor.
- Benchmarking de manipulación de precisión: la tarea `sim-square-narrow` permite medir tasas de éxito en inserción con holguras reducidas, un régimen donde los controladores clásicos suelen requerir ajuste fino.
- Generación de datos sintéticos: el agente puede desplegarse en el simulador para producir nuevos rollouts etiquetados por éxito, que alimenten posteriores rondas de entrenamiento por clonación filtrada.
- Estudio de sensibilidad a la semilla: los cinco checkpoints permiten cuantificar la varianza del rendimiento entre semillas (del 71,8 % al 75,6 % de éxito) y estimar intervalos de confianza en publicaciones.
- Selección de acciones con crítico distribucional: en pipelines de planificación basados en muestreo, el crítico DIVL puede puntuar candidatos del actor de difusión y descartar los de baja probabilidad de éxito.
- Validación de infraestructura de simulación a realidad: aunque el modelo es puramente simulado, sirve como línea base para estudiar la brecha de transferencia antes de invertir en políticas con entrada visual.
- Auditoría de reproducibilidad: los ficheros `release.json` con SHA-256 y las configuraciones de ejecución permiten reconstruir exactamente cada checkpoint en un entorno de confianza.

## Benchmarks y rendimiento

Evaluación sobre una rejilla de estados iniciales no vista (held-out), con N=32 por semilla y 8000 rollouts por semilla:

| Semilla | Rollouts | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 8000 | 5837 | 72,96 % |
| seed-2 | 8000 | 6048 | 75,60 % |
| seed-3 | 8000 | 5969 | 74,61 % |
| seed-4 | 8000 | 5838 | 72,98 % |
| seed-5 | 8000 | 5740 | 71,75 % |

La media aproximada es del 73,6 % con una dispersión de unos 1,7 puntos porcentuales entre la mejor y la peor semilla. No se han publicado en la información disponible resultados comparativos frente a otros métodos (por ejemplo, el checkpoint padre `...-idql`) ni métricas adicionales como retorno medio o longitud de episodio.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 1,4 GB e incluye cinco checkpoints, por lo que cada uno de ellos es sustancialmente menor y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; para inferencia de un actor de difusión pequeño basta una GPU de gama media. Para entrenamiento del crítico DIVL se recomienda al menos una GPU con 16 GB o superior, aunque el dato no está confirmado.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del artefacto; no se documenta el consumo exacto.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` es un pickle de PyTorch), integración con el simulador correspondiente de la campaña Mulligan. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de agente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Contexto | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| sim-square-narrow-r02-auto-iql-success-bc-n32-divl (este) | Actor de difusión + crítico DIVL | sim-square-narrow | no aplica | 71,8–75,6 % éxito | MIT |
| sim-square-narrow-r02-auto-iql-success-bc-n32-idql | Actor de difusión + crítico IDQL (padre) | sim-square-narrow | no aplica | no disponible en esta ficha | MIT |
| Otros agentes de la campaña Mulligan (rondas r00–r03) | Variables | sim-square-narrow | no aplica | recogidos en `sim-square-narrow-r00-r03-eval` | MIT |

No se dispone de datos de benchmarks de alternativas externas a Mulligan en la información proporcionada, por lo que la comparación cuantitativa con métodos como IQL, CQL o TD3+BC no puede establecerse aquí.

## Limitaciones y advertencias

- Ámbito muy restringido: el agente está entrenado exclusivamente para `sim-square-narrow` y no generaliza a otras tareas sin reentrenamiento.
- Entrada solo de estado: no procesa imágenes ni lenguaje, por lo que no es adecuado para escenarios con percepción visual o instrucciones en lenguaje natural.
- Sesgo de los datos de recogida: los rollouts de `c01` y `c02` provienen de una flota de 32 políticas IQL; el agente hereda los sesgos de cobertura y de modo de fallo de esa flota.
- Riesgo de sobreajuste a la distribución de estados iniciales del simulador; el rendimiento en el mundo real no está evaluado.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte el autor.
- La licencia MIT permite uso comercial, pero no se ofrece ninguna garantía sobre el rendimiento ni sobre la seguridad del agente en entornos físicos.
- Sin datos publicados sobre parámetros, latencia o requisitos de hardware, la planificación de despliegue requiere medir empíricamente.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere escasa validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-auto-iql-success-bc-n32-divl
- Checkpoint padre (IDQL): https://huggingface.co/mulligan/sim-square-narrow-r02-auto-iql-success-bc-n32-idql
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts IQL: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts filtrados por éxito: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-success-bc-n32-policy-rollouts
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
