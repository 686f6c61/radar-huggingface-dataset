# mulligan/sim-square-narrow-r03-auto-iql-success-bc-n32-divl

## Resumen

`sim-square-narrow-r03-auto-iql-success-bc-n32-divl` es un agente de control robotico basado en estado, publicado por el autor `mulligan` como parte del proyecto Mulligan, un banco de pruebas de politicas para tareas de manipulacion simulada. No es un modelo de lenguaje: es un actor de difusion congelado (heredado del checkpoint `sim-square-narrow-r03-auto-iql-success-bc-n32-idql`) acompanado de un critico DIVL de tipo distributional, empaquetado en `policy.pt` junto con `stats.json` para la normalizacion de observaciones. El repositorio ocupa 1,4 GB e incluye cinco semillas independientes (seed-1 a seed-5) entrenadas hasta el paso 150001.

La tarea objetivo, `sim-square-narrow`, corresponde a una variante estrecha del entorno de insercion de una pieza cuadrada, un problema clasico de ensamblaje de precision con tolerancias reducidas. El modelo resuelve el problema de aprender una politica robusta a partir de datos heterogeneos: teleoperacion humana de referencia, rollouts generados por politicas IQL automaticas y rollouts filtrados por exito con behavioral cloning. La variante DIVL anade un critico que modela la distribucion de retornos en lugar de un valor escalar, lo que permite un aprendizaje mas estable en regimenes de recompensa dispersa.

Su relevancia actual es acotada pero concreta: forma parte de una campana de evaluacion reproducible (Policy Arena) con resultados publicados sobre una rejilla de estados iniciales retenidos, lo que lo convierte en un punto de comparacion util para investigacion en imitation learning y offline-to-online RL aplicado a robotica. No debe confundirse con un modelo generativo de proposito general; su unico uso previsto es la inferencia de acciones en el simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion (politica) con critico DIVL distributional; agente de control basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de observaciones de estado, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en `policy.pt`; no se documentan variantes GGUF ni INT8) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) mas `stats.json` de normalizacion; SHA-256 de cada fichero en `release.json` |

## Arquitectura y entrenamiento

El agente combina dos componentes. El primero es un actor de difusion congelado, procedente del checkpoint `sim-square-narrow-r03-auto-iql-success-bc-n32-idql`; la generacion de acciones se realiza por muestreo difusivo condicionado al estado observado, lo que permite representar distribuciones multimodales de acciones, habitual en tareas de insercion donde existen varias trayectorias validas. El segundo es un critico DIVL de tipo distributional, que estima la distribucion del retorno en lugar de un unico valor esperado; este critico se entrena sobre el actor congelado y se usa para seleccionar o puntuar acciones.

El entrenamiento se apoya en cuatro conjuntos de datos: una base de teleoperacion (`c00-teleop-baseline`), rollouts de una politica IQL automatica con 32 muestras (`c01-auto-iql-n32-policy-rollouts`) y dos rondas de rollouts filtrados por exito con behavioral cloning (`c02` y `c03`, ambas con n=32). La receta exacta se encuentra en los ficheros `release/run-configs/...__seed-N.json` del repositorio de codigo de Mulligan, que permiten reproducir cada checkpoint. No se documentan en la model card el numero de tokens, la composicion porcentual del dataset ni el uso de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Generacion de acciones de control continuo para la tarea `sim-square-narrow` a partir de observaciones de estado del simulador.
- Politica multimodal via actor de difusion: puede representar varias estrategias de insercion validas para un mismo estado.
- Evaluacion de acciones mediante critico distributional DIVL, util para filtrado o seleccion de muestras en tiempo de inferencia.
- Cinco semillas independientes que permiten analisis de varianza entre ejecuciones.
- Reproducibilidad completa: configuraciones de ejecucion publicadas y hashes SHA-256 de todos los ficheros.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Investigacion en imitation learning: usar el actor congelado como politica de referencia para comparar nuevas tecnicas de behavioral cloning sobre la misma tarea y rejilla de evaluacion.
- Estudio de criticos distributional: el critico DIVL permite analizar como la modelizacion de la distribucion de retornos afecta a la seleccion de acciones frente a criticos escalares, comparando con la variante IDQL del mismo autor.
- Benchmarking reproducible: las cinco semillas y la rejilla de estados iniciales retenidos permiten medir varianza entre ejecuciones y establecer intervalos de confianza en publicaciones.
- Filtrado de datos para reentrenamiento: el critico puede puntuar rollouts generados por otras politicas y descartar trayectorias de baja calidad antes de incorporarlas a un nuevo dataset.
- Inicializacion de politicas para ensamblaje de precision: el actor preentrenado sirve como punto de partida en tareas de insercion con tolerancias estrechas, reduciendo el numero de episodios necesarios en el simulador.
- Docencia y divulgacion en robotica: el paquete compacto (1,4 GB, cinco semillas) y la licencia MIT facilitan su uso en cursos y laboratorios sin restricciones de licencia.
- Analisis de robustez: comparar el rendimiento entre semillas sobre los mismos estados iniciales permite estudiar la sensibilidad del entrenamiento a la aleatoriedad.

## Benchmarks y rendimiento

Evaluacion sobre rejilla de estados iniciales retenidos, 8000 rollouts por semilla (N=32 por semilla):

| Semilla | N | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 6128/8000 | 76,60 % |
| seed-2 | 32 | 6151/8000 | 76,89 % |
| seed-3 | 32 | 6179/8000 | 77,24 % |
| seed-4 | 32 | 6298/8000 | 78,73 % |
| seed-5 | 32 | 6189/8000 | 77,36 % |

La dispersion entre semillas es reducida (rango de 76,60 % a 78,73 %, aproximadamente 2,1 puntos porcentuales), lo que sugiere un entrenamiento estable. No se han publicado en la informacion disponible resultados de benchmarks estandar de robotica (por ejemplo, tasas de exito en variantes de Meta-World o RLBench) ni comparaciones numericas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio completo ocupa 1,4 GB e incluye cinco semillas, por lo que cada checkpoint individual es sustancialmente menor y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos unos pocos GB de VRAM; no se requiere A100 ni H100. Una RTX 3060 o superior es suficiente para inferencia.
- Cabe en GPU consumer: si, practicamente en todas las GPU consumer modernas; el cuello de botella sera el muestreo difusivo del actor, no la memoria.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` es un pickle de PyTorch); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La latencia dependera del numero de pasos de difusion configurados y del hardware; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tipo de agente | Tarea | Semillas | Tasa de exito publicada | Licencia |
|---|---|---|---|---|---|
| sim-square-narrow-r03-auto-iql-success-bc-n32-divl (este) | Actor de difusion + critico DIVL | sim-square-narrow | 5 | 76,60-78,73 % | MIT |
| sim-square-narrow-r03-auto-iql-success-bc-n32-idql | Actor de difusion + critico IDQL (referencia del actor) | sim-square-narrow | no disponible | no disponible en la informacion proporcionada | MIT (presumible, no confirmado) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa identificable es con el checkpoint IDQL del que hereda el actor congelado; la model card no incluye sus metricas de evaluacion, por lo que no es posible cuantificar la mejora atribuible al critico DIVL.

## Limitaciones y advertencias

- Especificidad de tarea: el agente solo es valido para `sim-square-narrow`; no generaliza a otras tareas de manipulacion sin reentrenamiento.
- Dependencia del simulador: las observaciones son de estado, no visuales; el modelo no procesa imagenes ni texto.
- Riesgo de sobreajuste a la distribucion de datos: al entrenarse con rollouts de politicas IQL y teleoperacion, puede degradarse ante estados iniciales fuera de la rejilla de evaluacion.
- Sesgos de los datos de teleoperacion: las trayectorias humanas pueden incorporar sesgos de estilo o de velocidad que se reflejan en la politica aprendida.
- Alucinacion en sentido estricto no aplica, pero si existe riesgo de acciones fisicamente invalidas o fuera de distribucion en estados no vistos.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias; los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte la model card.
- Los ficheros `.pt` requieren la version de PyTorch y las dependencias del repositorio de Mulligan; no se documentan requisitos de version en la informacion disponible.
- No hay datos publicados sobre latencia, throughput ni consumo energetico, lo que dificulta planificar despliegues en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-auto-iql-success-bc-n32-divl
- Checkpoint padre (IDQL): https://huggingface.co/mulligan/sim-square-narrow-r03-auto-iql-success-bc-n32-idql
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts IQL: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts con BC (ronda 2): https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-success-bc-n32-policy-rollouts
- Dataset de rollouts con BC (ronda 3): https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-iql-success-bc-n32-policy-rollouts
- Organizacion Mulligan en Hugging Face: https://huggingface.co/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
