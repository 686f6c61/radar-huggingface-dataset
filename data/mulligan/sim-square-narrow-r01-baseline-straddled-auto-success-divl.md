# mulligan/sim-square-narrow-r01-baseline-straddled-auto-success-divl

## Resumen

`sim-square-narrow-r01-baseline-straddled-auto-success-divl` es un checkpoint de agente robótico basado en estado publicado por el proyecto Mulligan (organización `mulligan` en Hugging Face). No es un modelo de lenguaje: es una política de control entrenada para la tarea de simulación `sim-square-narrow`, un entorno de manipulacion robótica cuyo objetivo es encajar una pieza cuadrada en un hueco estrecho.

Tecnicamente, el agente combina un actor de difusion congelado (heredado del checkpoint `sim-square-narrow-r01-baseline-straddled-auto-success-idql`) con un critico distribuido de tipo DIVL (`policy.pt`, `stats.json`). El entrenamiento corresponde a la ronda R1, brazo `baseline-straddled-auto-success`, celula de campana `square_narrow_r1_baseline_uniform_no_cf_straddled_auto_success`, en el paso 150001 y con cinco semillas (1 a 5), un directorio por semilla.

Su interes es metodologico: forma parte de un barrido sistematico de aprendizaje por refuerzo offline/off-policy sobre datasets de teleoperacion, rollouts de politica base y DAgger, con evaluacion reproducible sobre una rejilla de estados iniciales reservados. El repositorio ocupa 1,4 GB e incluye los cinco checkpoints y sus configuraciones de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente basado en estado: actor de difusion congelado (heredado de `...-idql`) mas critico distribuido DIVL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (politica de control por paso; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en `policy.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) y `stats.json`; fichero `release.json` con SHA-256 de cada archivo |

Atributos adicionales del checkpoint:

| Atributo | Valor |
|---|---|
| Tarea | sim-square-narrow |
| Ronda del modelo | R1 |
| Brazo | baseline-straddled-auto-success |
| Celula de campana | `square_narrow_r1_baseline_uniform_no_cf_straddled_auto_success` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Pipeline declarado | robotics |
| Tamano del repositorio | 1,4 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un agente de control por estado. Segun la model card, mantiene congelado el actor de difusion del checkpoint `sim-square-narrow-r01-baseline-straddled-auto-success-idql` y anade un critico distribuido DIVL. Es decir, el actor no se vuelve a entrenar en esta variante: la aportacion de DIVL se concentra en el critico de valor, lo que permite evaluar el efecto de la senal de valor sobre una politica ya fijada. Los artefactos publicados son `policy.pt` (pesos PyTorch) y `stats.json` (estadisticas de normalizacion), repetidos para cada una de las cinco semillas.

El entrenamiento se realizo sobre tres datasets de la organizacion `mulligan`: `sim-square-narrow-c00-teleop-baseline` (demostraciones de teleoperacion), `sim-square-narrow-c01-baseline-policy-rollouts` (rollouts de la politica base) y `sim-square-narrow-c01-dagger-baseline` (datos agregados con DAgger). En el nombre de la celula aparece `uniform` y `no_cf`, lo que sugiere muestreo uniforme sin pesado por contrafactuales, aunque la model card no detalla el algoritmo de muestreo ni hiperparametros. Las recetas completas de reentrenamiento estan en el repositorio de codigo de Mulligan y las configuraciones por semilla en `release/run-configs/`. No se documenta numero de tokens, composicion detallada de los datos ni uso de RLHF/DPO, que no aplican a este dominio.

## Capacidades

- Control robótico por estado para la tarea de simulacion `sim-square-narrow`: insercion de una pieza cuadrada en un espacio estrecho.
- Politica determinista basada en el actor de difusion congelado; el critico DIVL actua en el evaluacion/entrenamiento off-policy.
- Cinco checkpoints independientes (semillas 1 a 5) para medir varianza del entrenamiento.
- Evaluacion sobre una rejilla de estados iniciales reservados (grid de estados iniciales held-out, N=32 por semilla).
- Sin capacidades de generacion de texto, codigo, matematicas, vision ni tool calling.
- Sin soporte de agentes conversacionales ni razonamiento multi-paso en el sentido de un LLM.
- Sin multilingüismo ni etiquetas think: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en aprendizaje por refuerzo offline: el checkpoint sirve como linea base DIVL frente al checkpoint IDQL con el mismo actor congelado, permitiendo aislar el efecto del critico distribuido sobre el rendimiento en la tarea `sim-square-narrow`.
- Reproduccion de experimentos de la campana: los cinco directorios por semilla y las configuraciones en `release/run-configs/` permiten replicar cada ejecucion y comparar la dispersion entre semillas del proceso de entrenamiento.
- Evaluacion estandarizada en el Policy Arena: el checkpoint esta referenciado por el dataset `sim-square-narrow-r00-r03-eval` y se evalua junto al resto de brazos de la ronda R0-R03, lo que facilita comparativas homogeneas entre metodos.
- Estudio de DAgger en robótica sim: dado que el entrenamiento incluye `sim-square-narrow-c01-dagger-baseline`, el checkpoint permite analizar el impacto de los datos agregados por DAgger en una politica de difusion congelada.
- Generacion de rollouts para nuevas rondas: la politica puede desplegarse en el simulador para recolectar trayectorias etiquetadas por exito, reutilizables como datos de entrenamiento en rondas posteriores.
- Analisis de sensibilidad al estado inicial: la evaluacion sobre una rejilla held-out de 32 estados iniciales por semilla permite medir la tasa de exito por region del espacio de estados y detectar zonas de fallo sistematico.
- Validacion de infraestructura de evaluación: el repo, con 1,4 GB y cinco checkpoints, es un caso de prueba realista para pipelines de carga de checkpoints PyTorch y evaluacion masiva en paralelo.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card. La evaluacion se realizo sobre una rejilla de estados iniciales reservados con el dataset `sim-square-narrow-r00-r03-eval` y N=32 rollouts por semilla en la grid:

| Semilla | Dataset | N | Exitos | Tasa de exito |
|---|---|---|---|---|
| seed-1 | sim-square-narrow-r00-r03-eval | 32 | 6518/8000 | 81,47 % |
| seed-2 | sim-square-narrow-r00-r03-eval | 32 | 6530/8000 | 81,62 % |
| seed-3 | sim-square-narrow-r00-r03-eval | 32 | 6729/8000 | 84,11 % |
| seed-4 | sim-square-narrow-r00-r03-eval | 32 | 6528/8000 | 81,60 % |
| seed-5 | sim-square-narrow-r00-r03-eval | 32 | 6644/8000 | 83,05 % |

La tasa de exito agregada implicita (suma de exitos sobre suma de rollouts) es de 32949/40000, aproximadamente 82,4 %. La dispersion entre semillas es de 2,6 puntos porcentuales (minimo en seed-1, maximo en seed-3). La card no incluye tablas comparativas con otros brazos de la campana en esta pagina; esa comparacion se remite al Policy Arena.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 1,4 GB con cinco checkpoints, lo que implica aproximadamente 280 MB por semilla incluyendo `policy.pt` y `stats.json`; el espacio de inferencia real depende de la arquitectura del actor de difusion, que no se detalla.
- GPU recomendadas: no especificadas por el autor. Por tamano de checkpoint, cualquier GPU con al menos 1-2 GB de VRAM libre deberia poder cargar un unico checkpoint; no se indican modelos concretos (A100, H100, RTX 4090).
- GPU de consumo: probablemente viable en cualquier GPU consumer moderna (serie RTX) por el tamano del artefacto, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: carga directa en PyTorch (`policy.pt`), integrado en las recetas del repositorio `ankile/mulligan`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un agente de control.
- Latencia y throughput: no disponibles. No se publican tiempos por rollo ni frecuencia de control.
- Advertencia de seguridad al cargar: los `.pt` son pickles de PyTorch; deben cargarse solo en un entorno de confianza, como indica la propia card.

## Comparativa con modelos similares

| Modelo | Relacion | Actor | Critico | Semillas | Tasa de exito |
|---|---|---|---|---|---|
| sim-square-narrow-r01-baseline-straddled-auto-success-divl (este) | Variante DIVL | Difusion congelado de `...-idql` | Distribuido DIVL | 5 | 81,5 % - 84,1 % |
| sim-square-narrow-r01-baseline-straddled-auto-success-idql | Origen del actor | Difusion (base) | IDQL | no disponible | no disponible |
| Otros brazos de la campana `square_narrow_r1_baseline_*` | Misma tarea y ronda | no disponible | no disponible | no disponible | no disponible |
| Modelos de robótica comparables fuera de Mulligan | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite emparejar este checkpoint con el IDQL del que hereda el actor y con el nombre generico de la campana. No se ofrecen cifras de rendimiento del checkpoint IDQL en esta pagina, por lo que la comparativa cuantitativa queda pendiente de consultar el Policy Arena.

## Limitaciones y advertencias

- Modelo especifico de simulacion: entrenado para `sim-square-narrow`; no se documenta transferencia a hardware fisico ni a otras tareas.
- Sin datos de generalizacion fuera de la rejilla de evaluacion: los resultados son exitos en una rejilla held-out de 32 estados iniciales por semilla; la robustez ante perturbaciones fisicas, ruido de sensores o variaciones de objeto no esta medida.
- Politica congelada: el actor proviene de un checkpoint IDQL y no se reentrena en esta variante, por lo que el techo de rendimiento esta acotado por la politica original.
- Dispersion entre semillas de hasta 2,6 puntos porcentuales de tasa de exito; la eleccion de semilla afecta al resultado en aproximadamente 200 rollouts de diferencia sobre 8000.
- Riesgo de carga insegura: los ficheros `.pt` son pickles; el autor recomienda cargarlos solo en entornos de confianza.
- Licencia MIT: permite uso comercial y modificacion con obligacion de conservar el aviso de copyright; no se documentan restricciones adicionales de uso.
- Sin idiomas ni capacidades linguisticas: no apto para tareas de texto, codigo, atencion al cliente ni agentes conversacionales.
- No se publican hiperparametros, numero de parametros ni detalles de la arquitectura en la model card; hay que remitirse a las recetas del repositorio de codigo y al paper.
- El nombre de la celula (`uniform_no_cf`) sugiere ausencia de pesado por contrafactuales, pero no se explica en la card; conviene verificarlo en el paper antes de extraer conclusiones.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa independiente publicada aparte de la del propio proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-baseline-straddled-auto-success-divl
- Checkpoint origen del actor (IDQL): https://huggingface.co/mulligan/sim-square-narrow-r01-baseline-straddled-auto-success-idql
- Paper: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Evaluacion interactiva (Policy Arena): https://arena.mulligan.page
- Organizacion de datasets: https://huggingface.co/mulligan
- Dataset de entrenamiento (teleoperacion): https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de entrenamiento (rollouts de politica base): https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
- Dataset de entrenamiento (DAgger): https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
