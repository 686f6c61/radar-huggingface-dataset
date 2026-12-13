# mulligan/sim-square-narrow-r02-auto-filtered-bc-n1-idql

## Resumen

sim-square-narrow-r02-auto-filtered-bc-n1-idql es un agente de control robotico basado en aprendizaje por imitacion iterativo (offline RL / imitation learning) desarrollado por el usuario mulligan dentro del proyecto Mulligan, una infraestructura de evaluacion de politicas de robotica. No es un modelo de lenguaje: es una politica de actuacion (policy) entrenada para resolver la tarea de simulacion "sim-square-narrow", presumiblemente una variante de manipulacion de tipo Square (insercion de una pieza cuadrada en un hueco estrecho) del benchmark de robotica simulado.

Tecnicamente implementa IDQL (Implicit Q-Learning con actor de difusion): un actor generativo de tipo diffusion model que produce acciones y un critico escalar basado en IQL para filtrar o ponderar las muestras del actor. El checkpoint se distribuye como `policy.pt` (PyTorch) junto con `stats.json` para la normalizacion de observaciones y acciones. El repositorio incluye cinco semillas independientes (seed-1 a seed-5) entrenadas hasta el paso 150001.

Su relevancia es metodologica mas que de producto: forma parte de una campana comparativa de metodos de imitation learning iterativo (la celda "iterative-IL comparator"), donde se contrasta el filtrado automatico de rollouts de politica (auto-filtered BC) frente a otras estrategias de recogida de datos. Los resultados de evaluacion publicados son consistentes entre semillas, lo que lo convierte en una referencia util para reproducir y comparar pipelines de aprendizaje por imitacion en robotica simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion (diffusion policy) con critico escalar IQL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica de control por paso, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `policy.pt` sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo de robotica; sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) + `stats.json` con normalizadores |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor de difusion que modela la distribucion de acciones condicionada al estado y un critico de valor escalar entrenado con Implicit Q-Learning, que se emplea para seleccionar entre multiples acciones candidatas generadas por el actor. El estado de entrada es el estado del simulador (no vision), segun indica la model card ("state-based IDQL agent"). El entrenamiento se ejecuta hasta el paso 150001, con cinco semillas independientes, cada una con su propio fichero de configuracion de ejecucion en el repositorio de codigo de Mulligan.

Los datos de entrenamiento combinan tres fuentes: un baseline de teleoperacion (`sim-square-narrow-c00-teleop-baseline`), rollouts de una politica compartida autoentrenada con BC (`c01-auto-bc-n1-shared-policy-rollouts`) y rollouts de politica filtrados automaticamente (`c02-auto-filtered-bc-n1-policy-rollouts`). Este esquema corresponde a un ciclo de imitation learning iterativo en el que los datos generados por la propia politica se filtran (presumiblemente por exito o por valor del critico) antes de reentrenar. El modelo esta ademas referenciado por los metadatos de `c03-auto-filtered-bc-n1-policy-rollouts` y del conjunto de evaluacion `sim-square-narrow-r00-r03-eval`, lo que sugiere que alimenta la siguiente iteracion de la campana. No se detalla en la informacion disponible el numero de transiciones, la composicion exacta del dataset ni si se aplico RLHF/DPO (no aplicable en este dominio).

## Capacidades

- Generacion de acciones de control continuo para la tarea simulada sim-square-narrow a partir del estado del simulador.
- Seleccion de acciones mediante muestreo del actor de difusion y reordenacion por el critico IQL (best-of-N implicito).
- Aprendizaje por imitacion a partir de datos mixtos de teleoperacion y de rollouts de politica filtrados.
- Reproducibilidad multi-semilla: cinco checkpoints independientes con resultados de evaluacion publicados por semilla.
- Normalizacion de observaciones y acciones incluida (`stats.json`), lo que facilita el despliegue consistente con el entrenamiento.
- No soporta tool calling, function calling, agentes linguisticos, razonamiento multi-paso simbolico, vision ni audio.
- No tiene capacidades multilingues: no procesa ni genera texto.

## Casos de uso

- Reproduccion de experimentos de imitation learning iterativo: cargar `policy.pt` y `stats.json` de cada semilla para replicar los resultados de exito publicados y validar pipelines propios frente a la referencia.
- Comparacion de metodos de filtrado de datos: usar este agente como brazo "auto-filtered-bc-n1" en una campana A/B frente a politicas entrenadas solo con teleoperacion o con rollouts sin filtrar.
- Generacion de datos sinteticos de politica: desplegar el agente en el simulador para producir rollouts que alimenten la siguiente ronda de entrenamiento (como indica su referencia desde `c03-auto-filtered-bc-n1-policy-rollouts`).
- Analisis de robustez entre semillas: comparar las tasas de exito de seed-1 a seed-5 (5681, 5528, 5732, 5928 y 5698 exitos sobre 8000) para estimar la varianza del metodo antes de comprometer recursos en entrenamientos largos.
- Baseline en investigacion de offline RL: emplear el par actor de difusion + critico IQL como punto de partida para probar variantes de critico, de funcion de perdida o de estrategias de seleccion de acciones.
- Validacion de infraestructura de evaluacion: integrar el checkpoint en el arnes de evaluacion de Mulligan (Policy Arena) para verificar que el entorno simulado y las metricas coinciden con las reportadas.
- Docencia y divulgacion: ejemplo compacto y de licencia permisiva (MIT) para explicar diffusion policies y filtrado por critico en cursos de robotica o RL.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card (grid de estados iniciales retenidos, 8000 rollouts por semilla):

| Semilla | Exitos / total | Tasa de exito |
|---|---|---|
| seed-1 | 5681 / 8000 | 71,0 % |
| seed-2 | 5528 / 8000 | 69,1 % |
| seed-3 | 5732 / 8000 | 71,7 % |
| seed-4 | 5928 / 8000 | 74,1 % |
| seed-5 | 5698 / 8000 | 71,2 % |

La media aproximada es del 71,4 % con una desviacion entre semillas de en torno a 1,8 puntos porcentuales. No se han publicado en la informacion disponible resultados de benchmarks comparativos frente a otros metodos (por ejemplo, BC puro o IQL sin actor de difusion) en esta misma ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio completo ocupa 1,4 GB e incluye cinco checkpoints, por lo que cada `policy.pt` individual es del orden de cientos de MB. Cabe holgadamente en cualquier GPU consumer con 8 GB o mas.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (RTX 3060/4090, A100, H100) es suficiente; para esta politica de control el cuello de botella sera el simulador, no el modelo.
- Cabe en GPU consumer: si, incluidas GTX/RTX de gama media y probablemente incluso en CPU para inferencia por paso, dado el reducido tamano del checkpoint.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `policy.pt`, en entorno de confianza por ser un pickle), integracion en el bucle de control del simulador y en el arnes de evaluacion de Mulligan. No se publican artefactos para vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del numero de muestras del actor de difusion por paso de control y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-narrow-r02-auto-filtered-bc-n1-idql (este) | IDQL (actor de difusion + critico IQL) | no disponible | no aplica | ~71,4 % de exito medio en 5 semillas | MIT | Hugging Face |
| Diffusion Policy (referencia metodologica) | Actor de difusion para control | no disponible | no aplica | no disponible en esta ficha | MIT (implementacion original) | Repositorio publico |
| IQL (referencia metodologica) | Offline RL con expectile regression | no disponible | no aplica | no disponible en esta ficha | MIT | Repositorio publico |
| BC con teleoperacion (brazo c00 del propio proyecto) | Clonacion de comportamiento | no disponible | no aplica | no disponible en esta ficha | MIT | Hugging Face (dataset) |

La comparacion cuantitativa con alternativas del mismo proyecto no esta publicada en la informacion disponible; solo se dispone de los resultados de este brazo.

## Limitaciones y advertencias

- Especifico de una unica tarea y entorno (sim-square-narrow, estado del simulador): no es transferible a otros robots, tareas o modalidades sin reentrenamiento.
- No es un modelo de lenguaje ni multimodal; cualquier uso fuera de control robotico en simulacion carece de sentido.
- Tasa de exito del orden del 71 %: aproximadamente 3 de cada 10 rollouts fallan, lo que exige mecanismos de recuperacion o supervision en aplicaciones reales.
- Riesgo de sobreajuste al grid de estados iniciales de evaluacion; el rendimiento en estados fuera de distribucion no esta documentado.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, tal como advierte la propia model card.
- Licencia MIT permite uso comercial, pero no se ofrece ninguna garantia ni soporte; el autor no documenta sesgos (no aplica en el sentido linguistico) ni limitaciones de idioma.
- Ausencia de artefactos de despliegue estandarizados (ONNX, TorchScript, GGUF) y de configuraciones de inferencia publicadas: la integracion requiere leer el codigo del repositorio de Mulligan.
- Cero descargas y cero likes en el momento de la consulta: modelo de investigacion sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-auto-filtered-bc-n1-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperacion baseline: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts de politica compartida: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts
- Dataset de rollouts filtrados: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-filtered-bc-n1-policy-rollouts
- Dataset de rollouts filtrados (iteracion siguiente): https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-filtered-bc-n1-policy-rollouts
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
