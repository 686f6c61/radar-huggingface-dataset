# mulligan/sim-square-broad-r03-baseline-divl

## Resumen

sim-square-broad-r03-baseline-divl es un agente de control robótico basado en estado (state-based) publicado por el autor mulligan dentro del proyecto Mulligan, un banco de pruebas de políticas de aprendizaje por refuerzo para tareas de manipulación simuladas. El modelo resuelve la tarea sim-square-broad, un entorno de simulación en el que un agente debe manipular objetos sobre una superficie cuadrada amplia. No es un modelo de lenguaje: es una política de control entrenada con aprendizaje por refuerzo que combina un actor de difusión congelado con un crítico DIVL (distributional implicit value learning) de tipo distributional.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigación con 0 descargas y 0 likes en el momento de la consulta, orientado a reproducibilidad experimental más que a uso general. El repositorio ocupa 1,4 GB y contiene cinco carpetas (seed-1 a seed-5), una por semilla de entrenamiento, con los ficheros `policy.pt` y `stats.json`. El actor congelado procede del modelo hermano sim-square-broad-r03-baseline-idql, de modo que este checkpoint añade únicamente el crítico DIVL sobre una política previamente entrenada.

La información pública disponible no incluye detalles de arquitectura de red, número de parámetros, longitud de contexto ni idiomas soportados, ya que no son magnitudes aplicables a un agente robótico de este tipo. Los datos de evaluación sí están publicados: cinco semillas evaluadas sobre una rejilla de estados iniciales retenida, con tasas de éxito que oscilan entre el 72,5 % y el 83,0 %.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Agente de control state-based con actor de difusión congelado y crítico DIVL distributional |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), más `stats.json` por semilla |
| Tarea | sim-square-broad |
| Ronda de modelo | R3 |
| Brazo | baseline |
| Celda de campaña | `square_broad_r3_baseline_uniform_no_cf_human_only` |
| Semillas incluidas | 1, 2, 3, 4, 5 |
| Paso de entrenamiento | 250001 |
| Tamaño del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo es un agente de control para un entorno simulado de robótica. La arquitectura combina dos componentes: un actor de difusión congelado, heredado del checkpoint sim-square-broad-r03-baseline-idql, y un crítico DIVL de naturaleza distributional. El actor genera acciones mediante un proceso de difusión, mientras que el crítico DIVL estima la distribución del retorno en lugar de un valor escalar, lo que en la práctica permite un aprendizaje de valor más estable en entornos con recompensas ruidosas o multimodales. El crítico es el único componente entrenado en esta ronda, ya que el actor permanece congelado.

El entrenamiento se realizó hasta el paso 250001 y se repitió con cinco semillas independientes (seed-1 a seed-5), cada una con su propio fichero de configuración de ejecución en el repositorio de código de Mulligan. Los datos de entrenamiento provienen de siete conjuntos de datos del proyecto: una base de teleoperación (sim-square-broad-c00-teleop-baseline), rollouts de política base en tres campañas (c01, c02, c03) y tres conjuntos DAgger correspondientes a esas mismas campañas. La celda de campaña indica un régimen "uniform_no_cf_human_only", es decir, muestreo uniforme sin contrafactuales y con datos exclusivamente humanos en la fase inicial. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo.

## Capacidades

- Control robótico en simulación: genera acciones de manipulación para la tarea sim-square-broad a partir del estado del entorno.
- Política de difusión: el actor produce acciones mediante un proceso de difusión congelado, lo que permite modelar distribuciones de acción multimodales.
- Estimación de valor distributional: el crítico DIVL modela la distribución del retorno, útil para entrenamiento posterior y para análisis de incertidumbre.
- Reproducibilidad multi-semilla: cinco checkpoints independientes permiten medir varianza entre semillas.
- Aprendizaje por refuerzo offline y DAgger: los datos de entrenamiento incluyen rollouts de política y correcciones DAgger, lo que habilita entrenamiento con datos mixtos de política y humano.
- No soporta tool calling, function calling, agentes multi-paso basados en lenguaje, capacidades multilingües ni modos de razonamiento textual, ya que no es un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de RL: los cinco checkpoints con sus configuraciones permiten replicar exactamente los resultados publicados y medir la varianza entre semillas en la tarea sim-square-broad.
- Comparación de críticos: al compartir actor con sim-square-broad-r03-baseline-idql, este modelo sirve para aislar el efecto del crítico DIVL frente a otras variantes de crítico sobre la misma política.
- Investigación en aprendizaje distributional: el crítico DIVL puede analizarse para estudiar cómo la modelización de la distribución del retorno afecta a la evaluación de políticas en entornos simulados.
- Generación de datos sintéticos de evaluación: los rollouts del agente pueden volcarse en los conjuntos de evaluación del proyecto para ampliar la cobertura de estados iniciales.
- Punto de partida para fine-tuning: al estar el actor congelado y el crítico entrenado, el checkpoint puede servir como inicialización para nuevas rondas de entrenamiento con DAgger sobre la misma tarea.
- Docencia y divulgación de RL robótico: un agente con licencia MIT, tamaño manejable (1,4 GB) y evaluación pública es adecuado para prácticas y demostraciones en cursos de aprendizaje por refuerzo.
- Análisis de robustez ante estados iniciales: la rejilla de evaluación retenida permite estudiar la sensibilidad del agente a distintas condiciones de arranque.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la rejilla de estados iniciales retenida del conjunto de evaluación sim-square-broad-r00-r03-eval. Cada semilla se evalúa con N=32 y los éxitos se expresan sobre 30000 episodios.

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 24912/30000 | 83,04 % |
| seed-2 | 32 | 23884/30000 | 79,61 % |
| seed-3 | 32 | 23610/30000 | 78,70 % |
| seed-4 | 32 | 21757/30000 | 72,52 % |
| seed-5 | 32 | 23664/30000 | 78,88 % |

La media aritmética de las cinco semillas es del 78,55 %, con un rango de 10,52 puntos porcentuales entre la mejor (seed-1) y la peor (seed-4), lo que indica una variabilidad no desdeñable entre ejecuciones de entrenamiento. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño de los pesos no se detalla en la model card; el repositorio de 1,4 GB incluye cinco checkpoints y metadatos, por lo que el peso individual es previsiblemente mucho menor.
- GPU recomendadas: no disponible. Al tratarse de un agente de control de simulación, es probable que quepa en GPU de consumo, pero no se confirma en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; requiere verificación empírica.
- Opciones de despliegue: los pesos son ficheros PyTorch pickle (`.pt`) que se cargan con PyTorch en un entorno de confianza. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Actor | Crítico | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-broad-r03-baseline-divl | sim-square-broad | Difusión congelado | DIVL distributional | 5 | MIT | Hugging Face |
| sim-square-broad-r03-baseline-idql (modelo padre) | sim-square-broad | Difusión congelado | IDQL | no disponible | MIT | Hugging Face |
| Otras variantes de la campaña square_broad_r3_baseline | sim-square-broad | no disponible | no disponible | no disponible | MIT | Organización mulligan en Hugging Face |

La comparación directa más relevante es con el modelo padre, del que este hereda el actor congelado; la diferencia reside exclusivamente en el crítico. No se dispone de datos de rendimiento del modelo padre en la información proporcionada, por lo que no es posible cuantificar la mejora atribuible al crítico DIVL.

## Limitaciones y advertencias

- Ámbito muy restringido: el modelo solo resuelve la tarea sim-square-broad en simulación; no es transferible directamente a robots reales sin trabajo adicional de sim-a-real.
- Sin datos de arquitectura ni de parámetros: la model card no detalla la red del actor ni del crítico, lo que dificulta la auditoría técnica.
- Varianza entre semillas elevada: la diferencia de 10,52 puntos porcentuales entre la mejor y la peor semilla aconseja no usar un único checkpoint como referencia de rendimiento.
- Riesgo de sobreajuste a la rejilla de evaluación: la evaluación se realiza sobre estados iniciales retenidos, pero no se documenta la diversidad de la distribución de entrenamiento.
- Ficheros `.pt` como pickle de PyTorch: solo deben cargarse en entornos de confianza, tal como advierte la propia model card; el SHA-256 de cada fichero está en `release.json`.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantías y sin soporte del autor.
- Sin documentación de sesgos ni de alucinación en el sentido habitual: al no ser un modelo de lenguaje, estos riesgos no aplican, pero sí existe el riesgo de fallos silenciosos en la política de control.
- Adopción prácticamente nula: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación externa.
- Idiomas no disponibles: no aplica, pero se indica por completitud de la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-baseline-divl
- Modelo padre (IDQL): https://huggingface.co/mulligan/sim-square-broad-r03-baseline-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización mulligan en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación base: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-baseline-policy-rollouts
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-baseline
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-baseline-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-baseline
- Dataset de rollouts c03: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-baseline-policy-rollouts
- Dataset DAgger c03: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-dagger-baseline
