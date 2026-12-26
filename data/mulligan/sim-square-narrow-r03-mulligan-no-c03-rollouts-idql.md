# mulligan/sim-square-narrow-r03-mulligan-no-c03-rollouts-idql

## Resumen

`sim-square-narrow-r03-mulligan-no-c03-rollouts-idql` es un agente de control robótico basado en el algoritmo IDQL (Implicit Q-Learning con actor de difusión) publicado por el usuario `mulligan` dentro del proyecto del mismo nombre, asociado al artículo arXiv:2610.05882 y al repositorio de código `ankile/mulligan`. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo offline con estado, que recibe una observación del entorno y devuelve una acción continua para una tarea simulada de manipulación denominada `sim-square-narrow`.

El repositorio contiene cinco checkpoints independientes, uno por semilla (de `seed-1` a `seed-5`), capturados en el paso de entrenamiento 150001, junto con ficheros de normalización (`stats.json`) y un `release.json` con hashes SHA-256 de todos los archivos. El peso del repositorio es de 1,4 GB y la licencia es MIT.

Su relevancia radica en el protocolo de evaluación del proyecto Mulligan: cada checkpoint corresponde a una celda de campaña concreta (`square_narrow_r3_mulligan_with_cf_human_only_no_c03_rollouts`) y está pensado para ser comparado con otras variantes y rondas de entrenamiento (R0 a R3) mediante conjuntos de evaluación y una arena pública de políticas. La información disponible no detalla la arquitectura interna de la red, el número de parámetros ni la dimensionalidad del espacio de observación y acción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico escalar IQL (IDQL) sobre estado |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (política de control por estado, sin ventana de contexto textual) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (modelo de robótica, sin capacidad lingüística) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch (`.pt`) más ficheros `stats.json` de normalización |

## Arquitectura y entrenamiento

El modelo implementa IDQL: un actor de difusión que genera muestras de acción y las puntúa con un crítico escalar entrenado con IQL. La política es state-based, es decir, opera directamente sobre el vector de estado del entorno simulado y no sobre píxeles. El repositorio incluye cinco ejecuciones con semillas 1 a 5, todas detenidas en el paso 150001; cada una se corresponde con un fichero de configuración de ejecución (`release/run-configs/sim-square-narrow-r03-mulligan-no-c03-rollouts-idql__seed-N.json`) alojado en el repositorio de código de Mulligan, que permite reproducir el entrenamiento con sus recetas.

Los datos de entrenamiento provienen de seis conjuntos del espacio `mulligan`: demonstraciones de teleoperación (`sim-square-narrow-c00-teleop-sobol`), datos de DAgger de rondas c01, c02 y c03 (`sim-square-narrow-c01-dagger-mulligan`, `sim-square-narrow-c02-dagger-mulligan`, `sim-square-narrow-c03-dagger-mulligan`) y rollouts de política de las rondas c01 y c02. La celda de campaña indica que esta variante emplea únicamente datos humanos (sin rollouts de la ronda c03), lo que la convierte en el control frente a brazos de la misma ronda que sí incorporan rollouts. No se detalla el número de transiciones totales, el tamaño de la red ni el detalle del entrenamiento del actor de difusión.

## Capacidades

- Control robótico sobre estado en la tarea simulada `sim-square-narrow`.
- Generación de acciones continuas mediante muestreo con modelo de difusión condicionado por la observación.
- Puntuación de acciones con crítico escalar IQL para seleccionar muestras de alta calidad.
- Normalización de entradas y salidas mediante `stats.json`, lista para integrarse en un bucle de evaluación.
- Entrenamiento offline a partir de datos mixtos de teleoperación, DAgger y rollouts de política.
- No dispone de generación de texto, razonamiento lingüístico, código, tool calling, capacidades de agente textual, multimodalidad ni soporte multilingüe.

## Casos de uso

- Reproducción de experimentos de RL offline: cargar los cinco checkpoints y ejecutar la tarea `sim-square-narrow` con las configuraciones de ejecución publicadas para verificar los resultados de la ronda R3.
- Evaluación comparativa de rondas: usar este brazo como referencia sin rollouts de c03 frente a los brazos que sí los incluyen, aislar su contribución en el rendimiento y generar tablas comparativas de la arena de políticas.
- Estudio de variabilidad entre semillas: los cinco checkpoints permiten estimar varianza de retorno y estabilidad del entrenamiento con la misma receta y distintas semillas.
- Base para entrenamiento posterior con DAgger: la política se puede desplegar en el simulador para recolectar nuevas trayectorias y añadirlas a un siguiente ciclo de datos, como ya se hizo en las rondas c01 y c02.
- Prototipado de pipelines de evaluación automática: integrarla en un script que cargue `policy.pt`, aplique los normalizadores de `stats.json` y ejecute episodios con métricas de tasa de éxito y retorno.
- Referencia para depuración de algoritmos: la combinación actor de difusión más crítico IQL con un conjunto controlado de datos sirve como línea base al implementar variantes propias de RL offline.
- Auditoría de reproducibilidad: los hashes SHA-256 de `release.json` permiten verificar la integridad de los artefactos en un entorno de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio apunta al conjunto `sim-square-narrow-r00-r03-eval` y a la Policy Arena como fuentes de evaluación, pero los valores numéricos no aparecen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el tamaño del repositorio (1,4 GB) corresponde a cinco checkpoints, por lo que cada uno es sustancialmente menor, pero no se indica la arquitectura ni el número de parámetros.
- GPU recomendadas: no disponibles. Al ser una política state-based con actor de difusión, es previsible que pueda ejecutarse en GPU de consumo, aunque no hay datos publicados que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada por el autor; no se especifica.
- Opciones de despliegue: carga directa del checkpoint de PyTorch (`policy.pt`) junto con `stats.json` en un bucle de evaluación propio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sim-square-narrow-r03-mulligan-no-c03-rollouts-idql` | Actor de difusión IDQL (state-based) | Teleoperación c00, DAgger c01, c02 y c03, rollouts c01 y c02 | MIT | Hugging Face (`mulligan`) |
| Variantes de la misma campaña con rollouts de c03 | IDQL, misma arquitectura | Añaden rollouts de c03 | MIT | Misma organización; no se enumeran en la información disponible |
| Rondas anteriores (R0, R1, R2) del proyecto Mulligan | Políticas de la misma familia | Datos de rondas previas | MIT | Mismo espacio `mulligan`; no se detallan |

No se dispone de información sobre modelos de terceros comparables en parámetros, contexto o rendimiento para esta tarea concreta.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el comportamiento depende por completo de la distribución de los datos de demostración y de DAgger empleados.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el actor de difusión puede generar acciones fuera de la distribución de entrenamiento sin garantía de seguridad.
- Limitaciones de contexto e idioma: el modelo no procesa texto ni tiene ventana de contexto; su ámbito se limita a la tarea `sim-square-narrow` y a políticas state-based.
- Restricciones de licencia: MIT, permite uso comercial y modificación siempre que se conserve el aviso de copyright y la atribución.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse únicamente en entornos de confianza, tal como advierte la propia model card.
- El entrenamiento se detuvo en el paso 150001; no hay evidencia en la información disponible de que ese punto sea óptimo.
- No se documentan métricas de éxito, latencias ni pruebas fuera del simulador `sim-square-narrow`; no hay garantía de transferencia a hardware real.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-no-c03-rollouts-idql
- Artículo: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset `sim-square-narrow-c00-teleop-sobol`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset `sim-square-narrow-c01-dagger-mulligan`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan
- Dataset `sim-square-narrow-c01-sobol-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset `sim-square-narrow-c02-dagger-mulligan`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan
- Dataset `sim-square-narrow-c02-mulligan-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
- Dataset `sim-square-narrow-c03-dagger-mulligan`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-mulligan
- Conjunto de evaluación `sim-square-narrow-r00-r03-eval`: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
