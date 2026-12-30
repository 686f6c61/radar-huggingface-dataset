# mulligan/sim-square-broad-r03-auto-iql-success-bc-n32-divl

## Resumen

`mulligan/sim-square-broad-r03-auto-iql-success-bc-n32-divl` es un checkpoint de agente robotico basado en estado (no en imagen) publicado por el autor mulligan dentro del proyecto Mulligan (arXiv:2610.05882). Corresponde a la ronda R3 de la campana `square_broad_r3_auto_iql_success_bc_n32` sobre la tarea de simulacion `sim-square-broad`, y combina un actor difusor congelado heredado del modelo padre `sim-square-broad-r03-auto-iql-success-bc-n32-idql` con un critico distribuido DIVL.

El artefacto contiene cinco semillas (carpetas `seed-1` a `seed-5`), cada una con pesos `policy.pt` y estadisticas `stats.json`, entrenados hasta el paso 250001 sobre cuatro datasets de rollouts y teleoperacion. En la evaluacion sobre rejilla de estados iniciales retenidos (32 rollouts por semilla, 30000 episodios por semilla), las tasas de exito oscilan entre el 52,2 % y el 55,3 %, lo que lo sitúa como una referencia reproducible para comparar metodos de aprendizaje por refuerzo offline frente a imitacion pura.

Su relevancia es metodologica: forma parte de un banco de evaluacion abierto con configuraciones de ejecucion publicadas y evaluaciones registradas en Policy Arena, pensado para comparar variantes de algoritmos (IQL, BC, DIVL, IDQL) bajo condiciones controladas en lugar de modelos fundacionales de proposito general. El repositorio ocupa 1,4 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor difusor congelado (heredado del modelo padre IDQL) mas critico DIVL distribuido (agente basado en estado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de estado del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) y `stats.json`; `release.json` con SHA-256 de cada fichero |

Especificaciones adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Tarea | `sim-square-broad` |
| Ronda de modelo | R3 |
| Brazo experimental | `auto-iql-success-bc-n32` |
| Celda de campana | `square_broad_r3_auto_iql_success_bc_n32` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamano del repositorio | 1,4 GB |
| Pipeline de Hugging Face | robotics |

## Arquitectura y entrenamiento

El modelo es un agente de control por refuerzo offline para robotica, basado exclusivamente en estado. El actor es un difusor congelado procedente del modelo `sim-square-broad-r03-auto-iql-success-bc-n32-idql`; sobre ese actor fijo se entrena un critico con el metodo DIVL (critico distribuido), de modo que la innovacion de este checkpoint no esta en el actor sino en el critico que guia la mejora de la politica. El prefijo del brazo `auto-iql-success-bc-n32` indica el origen de los datos y el criterio de filtrado: datos generados automaticamente con IQL, filtrados por exito y usados para comportamiento clonado (BC) con 32 recogidas por configuracion.

El entrenamiento se realizo hasta el paso 250001 en cinco ejecuciones independientes (semillas 1 a 5), con configuraciones de ejecucion versionadas en el repositorio de codigo (`release/run-configs/...`). Los datos de entrenamiento provienen de cuatro datasets: `sim-square-broad-c00-teleop-baseline` (teleoperacion base), `sim-square-broad-c01-auto-iql-n32-policy-rollouts`, `sim-square-broad-c02-auto-iql-success-bc-n32-policy-rollouts` y `sim-square-broad-c03-auto-iql-success-bc-n32-policy-rollouts`. No se especifica en la informacion disponible el numero total de transiciones, la composicion exacta del dataset ni detalles de arquitectura interna de la red difusora (numero de capas, dimensiones o pasos de denoising).

## Capacidades

- Control robotico en simulacion sobre la tarea `sim-square-broad`, tomando observaciones de estado como entrada y produciendo acciones.
- Mejora de politica por refuerzo offline mediante critico DIVL sobre un actor difusor congelado.
- Ejecucion reproducible con cinco semillas independientes para estimar la varianza del metodo.
- Evaluacion estandarizada sobre rejilla de estados iniciales retenidos (32 rollouts por semilla, 30000 episodios por semilla).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene modo de razonamiento explicito, no procesa vision ni audio y no tiene capacidades multilingues.
- Integracion con los datasets de rollouts asociados para analisis posterior de trayectorias (resultados por rollout en `sim-square-broad-r00-r03-eval`).

## Casos de uso

- Comparacion reproducible de algoritmos de RL offline: usar las cinco semillas como linea base `divl` frente a las variantes `idql`, `iql` o `bc` de la misma campana, midiendo la tasa de exito sobre `sim-square-broad-r00-r03-eval` con 30000 episodios por semilla.
- Analisis de varianza entre semillas: las tasas de exito por semilla (51,9 % a 55,3 %) permiten estudiar la estabilidad del metodo antes de escalar a tareas reales.
- Estudio de criticos distribuidos: al mantener el actor congelado y variar solo el critico, el checkpoint sirve para aislar el efecto de DIVL respecto a IDQL en la misma configuracion de datos.
- Generacion de nuevos datasets de rollouts: desplegar la politica en simulacion para producir trayectorias etiquetadas que alimenten una siguiente ronda de entrenamiento, como ya se hizo con las series `c01`, `c02` y `c03`.
- Validacion de pipelines de evaluacion: el artefacto incluye `release.json` con SHA-256 por fichero, util para verificar integridad en procesos de CI de investigacion.
- Formacion y depuracion de recetas de entrenamiento: las configuraciones de ejecucion publicadas permiten reentrenar cada checkpoint y comprobar que los resultados se reproducen antes de modificar hiperparametros.
- Referencia para despliegue en bucle cerrado en simulador: aunque no hay datos de latencia, un agente basado en estado con actor difusor se ejecuta tipicamente en tiempo real en GPU de gama media (estimacion no confirmada en la informacion disponible).

## Benchmarks y rendimiento

Evaluacion sobre `sim-square-broad-r00-r03-eval` (rejilla de estados iniciales retenidos, 32 rollouts por semilla, 30000 episodios por semilla):

| Semilla | Episodios evaluados | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 30000 | 16129 | 53,76 % |
| seed-2 | 30000 | 16582 | 55,27 % |
| seed-3 | 30000 | 16498 | 54,99 % |
| seed-4 | 30000 | 15665 | 52,22 % |
| seed-5 | 30000 | 16139 | 53,80 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a un agente de control robotico) ni comparaciones numericas con modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el repositorio ocupa 1,4 GB con cinco semillas, por lo que cada checkpoint individual es sustancialmente menor, pero no se publica el numero de parametros ni el pico de memoria de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; al ser un actor difusor pequeno en un dominio de simulacion, es plausible que quepa en GPU de consumo, pero no hay datos que lo respalden.
- Opciones de despliegue: no se listan servidores de inferencia (vLLM, TGI, Ollama, llama.cpp no aplican). La carga es directa con PyTorch desde `policy.pt` y `stats.json`; existen recetas de reentrenamiento en el repositorio de codigo de Mulligan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / observacion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r03-auto-iql-success-bc-n32-divl` (este) | Agente RL offline (actor difusor + critico DIVL) | Estado, tarea `sim-square-broad` | 52,22 %–55,27 % (30000 episodios por semilla) | MIT | Hugging Face, 1,4 GB, 0 descargas |
| `mulligan/sim-square-broad-r03-auto-iql-success-bc-n32-idql` (padre) | Agente RL offline (actor difusor + critico IDQL) | Estado, tarea `sim-square-broad` | no disponible en esta ficha | MIT (misma organizacion) | Hugging Face |
| Otras variantes de la campana `square_broad_r3_*` | Agentes RL offline (IQL, BC y variantes) | Estado, tarea `sim-square-broad` | no disponible en esta ficha | MIT (misma organizacion) | Organizacion `mulligan` en Hugging Face |
| Modelos fundacionales de robotica (p. ej. VLA) | Vision-lenguaje-accion | Imagen + texto | no disponible en esta ficha | variable | no aplica como comparacion directa |

La comparacion directa mas pertinente es con el modelo padre `sim-square-broad-r03-auto-iql-success-bc-n32-idql`, del que se hereda el actor congelado; las cifras de rendimiento de ese checkpoint no estan en la informacion proporcionada, por lo que no se puede cuantificar la mejora debida a DIVL.

## Limitaciones y advertencias

- Dominio muy restringido: el agente solo actua sobre la tarea `sim-square-broad` en simulacion; no hay evidencia de transferencia a robot real ni a otras tareas.
- Sin datos de arquitectura ni de numero de parametros: no se puede planificar el despliegue ni estimar requisitos de memoria a partir de la model card.
- Los pesos son `policy.pt`, pickles de PyTorch; deben cargarse unicamente en entornos de confianza, tal como advierte la propia model card. Verificar el SHA-256 de `release.json` antes de cargarlos.
- Variabilidad entre semillas apreciable (52,22 % frente a 55,27 %, una diferencia de mas de tres puntos porcentuales): conviene reportar la media y la desviacion de las cinco semillas en lugar de un unico resultado.
- Tasa de exito por debajo del 56 %: el modelo no resuelve la tarea de forma fiable y no es apto para produccion sin politica de respaldo.
- Cero descargas y cero likes en Hugging Face: el artefacto no ha sido validado por terceros externos mas alla de las evaluaciones del propio autor.
- Restricciones de licencia: MIT permite uso comercial, pero no se especifican condiciones adicionales del entorno de simulacion asociado a la tarea, que deberian revisarse por separado.
- Sesgos conocidos: no disponible en la informacion proporcionada; en RL offline los sesgos provienen principalmente de la distribucion de los datos de entrenamiento (teleoperacion y rollouts de IQL ya filtrados por exito), lo que puede infrarepresentar trayectorias de recuperacion ante fallos.
- Idiomas: no aplica; el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-auto-iql-success-bc-n32-divl
- Modelo padre (actor congelado): https://huggingface.co/mulligan/sim-square-broad-r03-auto-iql-success-bc-n32-idql
- Paper (arXiv:2610.05882): https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Web del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion de modelos y datasets: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperacion base: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts IQL: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts BC filtrados por exito (c02): https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-success-bc-n32-policy-rollouts
- Dataset de rollouts BC filtrados por exito (c03): https://huggingface.co/datasets/mulligan/sim-square-broad-c03-auto-iql-success-bc-n32-policy-rollouts
