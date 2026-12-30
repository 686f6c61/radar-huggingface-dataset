# mulligan/sim-square-narrow-r02-auto-iql-n32-idql

## Resumen
El modelo `sim-square-narrow-r02-auto-iql-n32-idql`, publicado por el usuario mulligan, es un agente de aprendizaje por refuerzo offline para la tarea de robotica simulada `sim-square-narrow`, parte del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es una politica de control estado-accion, emparejada con un critico escalar IQL, entrenada con el algoritmo IDQL (Implicit Diffusion Q-Learning). Se distribuye como cinco checkpoints de PyTorch (`policy.pt`), uno por semilla (1 a 5), junto con ficheros `stats.json` de normalizacion.

La relevancia del artefacto esta en su rol dentro de una campana experimental de rondas (R2, brazo `auto-iql-n32`, celda `square_narrow_r2_auto_iql_n32`): cada checkpoint corresponde al paso de entrenamiento 150001 y se evalua sobre una rejilla de estados iniciales retenidos, con resultados registrados por rollout en el dataset `sim-square-narrow-r00-r03-eval`. El tamano total del repositorio es de 1,4 GB y la licencia es MIT, lo que permite reutilizacion comercial sin restricciones.

El modelo resuelve el problema de aprender una politica de manipulacion a partir de datos mixtos (teleoperacion humana mas rollouts de politicas previas), sin interaccion adicional con el entorno durante el entrenamiento. Su interes practico es que proporciona una linea base reproducible y trazable con cinco semillas, util para comparar variantes del algoritmo y para estudiar varianza entre semillas en una misma celda experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (algoritmo IDQL), entrada basada en estado |
| Parametros totales | No disponible (el repositorio pesa 1,4 GB, pero no se desglosa por fichero) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (politica de control estado-accion; no hay ventana de contexto textual) |
| Tipos de cuantizacion | No disponible; se distribuye como checkpoint PyTorch (`policy.pt`) en precision nativa del entrenamiento, sin variantes cuantizadas publicadas |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, pickle de PyTorch) y normalizadores en `stats.json` |

## Arquitectura y entrenamiento
El agente implementa IDQL: un actor de difusion que modela la distribucion de acciones condicionada al estado y un critico escalar Q entrenado con Implicit Q-Learning (IQL) para estimar valores conservadores sin consultar acciones fuera del soporte del dataset. Las acciones se muestrean del actor de difusion y se seleccionan con el critico, lo que permite extraer politicas de datos de calidad mixta. La entrada es el estado del entorno simulado; el modelo no procesa imagenes ni texto segun la informacion disponible.

El entrenamiento se realizo sobre tres conjuntos de datos del dominio `sim-square-narrow`: `c00-teleop-baseline` (demostraciones de teleoperacion) y `c01-auto-iql-n32-policy-rollouts` y `c02-auto-iql-n32-policy-rollouts` (rollouts generados automaticamente por politicas IQL previas con n32). Se liberan cinco ejecuciones independientes con semillas 1 a 5, todas detenidas en el paso 150001, y cada una con su fichero de configuracion en `release/run-configs/`. El repositorio registra el SHA-256 de cada fichero en `release.json` para trazabilidad, y las recetas de reentrenamiento estan en el repositorio de codigo de Mulligan.

## Capacidades
- Generacion de acciones de control continuas para la tarea robotica simulada `sim-square-narrow` a partir de observaciones de estado.
- Seleccion de acciones guiada por un critico escalar IQL (muestreo del actor de difusion mas clasificacion con el critico).
- Entrenamiento offline puro: no requiere interaccion con el entorno mas alla de los datasets publicados.
- Replicabilidad estadistica mediante cinco semillas independientes del mismo brazo experimental.
- Evaluacion trazable por rollout a traves del dataset `sim-square-narrow-r00-r03-eval` (requiere el entorno simulado y el codigo de Mulligan).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual, vision, audio ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso
- Reproduccion de resultados de investigacion: los cinco checkpoints con semillas 1 a 5 permiten reproducir la evaluacion del brazo `auto-iql-n32` sobre la rejilla de estados iniciales retenidos y verificar las cifras publicadas (entre 6141/8000 y 6476/8000 por semilla).
- Linea base para nuevos algoritmos de aprendizaje por refuerzo offline: la celda `square_narrow_r2_auto_iql_n32` sirve como referencia cuantitativa frente a la que comparar variantes de IQL, IDQL o de actor de difusion en el mismo dominio.
- Estudio de varianza entre semillas: al existir cinco ejecuciones identicas en hiperparametros salvo la semilla, el artefacto permite estimar la dispersion de exito (de 6183/8000 a 6476/8000) y decidir cuantas semillas son necesarias en experimentos futuros.
- Arranque de campanas de autoentrenamiento iterativo: dado que los datasets `c01` y `c02` son rollouts de politicas IQL previas, los checkpoints sirven como eslabon intermedio para generar los rollouts de la ronda siguiente (`c03`), que el autor referencia en los metadatos.
- Integracion en pipelines de simulacion robotica: con el codigo de `ankile/mulligan` y el entorno sim correspondiente, la politica puede cargarse en un bucle de evaluacion para medir tasas de exito en tareas de encaje o insercion en sentido amplio.
- Auditoria y trazabilidad de artefactos de investigacion: `release.json` con SHA-256 por fichero y las configuraciones de ejecucion permiten verificar que un checkpoint publicado corresponde exactamente a una receta dada, algo util en revisiones por pares o en replicaciones industriales.
- Docencia y experimentacion en aprendizaje por refuerzo offline: el par actor de difusion y critico IQL en un dominio simulado acotado es un caso de estudio manejable para ilustrar el sesgo de extrapolacion de acciones fuera de distribucion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son las evaluaciones propias del autor sobre la rejilla de estados iniciales retenidos del dataset `sim-square-narrow-r00-r03-eval`, con N=32 por semilla:

| Semilla | Dataset de evaluacion | N | Exitos |
|---|---|---|---|
| seed-1 | sim-square-narrow-r00-r03-eval | 32 | 6388/8000 |
| seed-2 | sim-square-narrow-r00-r03-eval | 32 | 6358/8000 |
| seed-3 | sim-square-narrow-r00-r03-eval | 32 | 6476/8000 |
| seed-4 | sim-square-narrow-r00-r03-eval | 32 | 6183/8000 |
| seed-5 | sim-square-narrow-r00-r03-eval | 32 | 6141/8000 |

No hay comparacion con otros modelos en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; el repositorio completo ocupa 1,4 GB repartidos en cinco semillas, por lo que cada checkpoint individual es previsiblemente muy ligero, pero no se publica el tamano por fichero.
- GPU recomendadas: no se indica ninguna; el codigo de Mulligan (repositorio `ankile/mulligan`) no especifica requisitos en la informacion disponible.
- Cabe en GPU de consumo: no disponible como afirmacion respaldada; el usuario debe medir el tamano de `policy.pt` antes de asumirlo.
- Opciones de despliegue: carga directa con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de control. El despliegue real requiere el codigo de Mulligan y el entorno simulado `sim-square-narrow`.
- Latencia y throughput estimados: no disponibles.

Nota de seguridad: la propia model card advierte de que los ficheros `.pt` son pickles de PyTorch y que deben cargarse unicamente en entornos de confianza.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye otros agentes IDQL comparables del mismo proyecto ni de dominios adyacentes con cifras que permitan una comparacion rigurosa. Dentro del propio proyecto existen otros brazos y rondas de la campana `sim-square-narrow` (por ejemplo, los referenciados en los datasets `c03` y `r00-r03-eval`), pero sus resultados no se detallan aqui.

## Limitaciones y advertencias
- Especificidad de dominio: la politica esta entrenada exclusivamente para la tarea simulada `sim-square-narrow`; no se ha validado en otros entornos ni en hardware fisico.
- Datos y generalizacion: al ser aprendizaje offline sobre datos mixtos (teleoperacion mas rollouts de politicas previas), el rendimiento depende criticamente de la cobertura de esos datasets; acciones fuera de la distribucion de entrenamiento no estan respaldadas.
- Varianza entre semillas: la tasa de exito oscila entre 6183/8000 y 6476/8000 (una diferencia de aproximadamente 4 puntos porcentuales entre la mejor y la peor semilla), por lo que una sola semilla no es una medida fiable del brazo.
- Riesgo de sobreajuste a la rejilla de evaluacion: las cifras provienen de una rejilla de estados iniciales retenidos con N=32; no se publican evaluaciones en otras condiciones.
- Seguridad en la carga: los `.pt` son pickles de PyTorch; cargarlos fuera de un entorno de confianza permite ejecucion de codigo arbitrario segun la propia model card.
- Licencia: MIT, sin restricciones de uso comercial documentadas; se recomienda conservar el aviso de copyright y el enlace a la licencia.
- Riesgo de alucinacion: no aplica en el sentido habitual, al no ser un modelo generador de texto; el riesgo analogo es la extrapolacion de acciones no respaldadas por los datos.
- Ausencia de metadatos de hardware y de rendimiento: no se publican latencias, throughput ni requisitos de VRAM por checkpoint.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-auto-iql-n32-idql
- Articulo: https://arxiv.org/abs/2610.05882 (arXiv:2610.05882)
- Codigo: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Arena de politicas: https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-n32-policy-rollouts
- Dataset referenciado: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-iql-n32-policy-rollouts
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
