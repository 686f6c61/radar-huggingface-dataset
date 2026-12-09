# LunLi/act_cup_stacking_r3s

## Resumen

ACT (Action Chunking Transformer) para apilar vasos, entrenado sobre el dataset `LunLi/cup_stacking_r3` en un entorno de simulacion Isaac Sim. Es un checkpoint intermedio del proyecto de curso "physical-ai26" del autor LunLi, concebido como baseline antes de la ronda 4 y conservado para comparacion con el checkpoint final `LunLi/act_cup_stacking_r4`.

El modelo parte de un `act_r3` entrenado 50.000 pasos y se afina 20.000 pasos adicionales con aumento de datos basado en fotogramas obsoletos (stale-frame augmentation). Con 51,67 millones de parametros y un repositorio de 0,2 GB, es un modelo compacto de politica visomotora, no un modelo de lenguaje: no genera texto ni razona, sino que predice secuencias de acciones de robot a partir de observaciones visuales.

Su relevancia es acotada y practica: sirve como referencia reproducible de ingenieria de entrenamiento (ensamblado temporal, frecuencia de replanificacion, robustez a latencia de sensores) para quien trabaje con LeRobot en tareas de manipulacion. La evaluacion oficial reporta 398/400 en modo ensamblado temporal sobre las semillas 1-7 y 42, y 140/150 en la variante de replanificacion cada 20 pasos sobre las semillas 1, 2 y 42.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), politica visomotora con encoder visual y decoder transformer de acciones |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observacion y horizonte de accion definidos por configuracion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer de troceado de acciones: un backbone visual procesa las imagenes de camara y un decoder autorregresivo predice un bloque de acciones futuras (chunk), lo que reduce el error de acumulacion frente a politicas paso a paso. El checkpoint se entrena sobre `LunLi/cup_stacking_r3`, un dataset de demostraciones de apilado de vasos generado en Isaac Sim.

El proceso de entrenamiento consta de dos fases: 50.000 pasos sobre el dataset base (`act_r3`) y 20.000 pasos adicionales de ajuste fino con stale-frame augmentation, una tecnica que simula retrasos de fotogramas para hacer la politica mas robusta a latencias reales de sensores. El repositorio incluye dos configuraciones de inferencia: la raiz con ensamblado temporal (`n_action_steps=1`, coeficiente 0,01) y `h20/config.json`, que replanifica cada 20 pasos. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Prediccion de secuencias de acciones de robot (action chunking) para tareas de manipulacion.
- Percepcion visual a partir de observaciones de camara en simulacion Isaac Sim.
- Apilado de vasos como tarea especifica entrenada.
- Ensamblado temporal de predicciones para suavizar la salida de acciones.
- Replanificacion configurable (cada 20 pasos en la variante `h20`).
- Robustez a fotogramas obsoletos gracias al aumento de datos con stale frames.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Baseline de referencia en experimentos de apilado: util para comparar variantes de entrenamiento (aumento de datos, frecuencia de replanificacion) contra un punto de partida reproducible con metricas publicadas.
- Investigacion sobre robustez a latencia: el ajuste con stale-frame augmentation permite estudiar como degrada una politica ACT cuando los fotogramas llegan con retraso, un escenario habitual en robots reales.
- Evaluacion de ensamblado temporal: la configuracion raiz (`n_action_steps=1`, coeficiente 0,01) sirve para medir el efecto del suavizado de acciones frente a la replanificacion cada 20 pasos.
- Docencia y cursos de IA fisica: el modelo y el repositorio de codigo asociado permiten reproducir el pipeline completo de LeRobot en un entorno simulado.
- Pruebas de simulación a realidad: al estar entrenado en Isaac Sim, es un candidato para experimentos de transferencia a un brazo real en tareas de pick-and-place de objetos cilindricos.
- Integracion en pipelines LeRobot: sirve como checkpoint de politica dentro de flujos de entrenamiento e inferencia de LeRobot para validar configuraciones antes de lanzar entrenamientos largos.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las tasas de exito de la evaluacion oficial:

| Configuracion | Metrica | Resultado | Semillas |
|---|---|---|---|
| Ensamblado temporal (raiz) | Exito | 398/400 | 1-7 y 42 |
| Replanificacion cada 20 pasos (`h20`) | Exito | 140/150 | 1, 2 y 42 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 51,67 M de parametros en fp32 el peso ocupa aproximadamente 0,2 GB, por lo que la VRAM dominante sera la del encoder visual y los buffers de inferencia.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente por tamano; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna, aunque el dato no esta confirmado en la model card.
- Opciones de despliegue: libreria LeRobot; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una politica de robotica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LunLi/act_cup_stacking_r3s | 51,67 M | Apilado de vasos (ACT) | no aplica | no disponible | Hugging Face |
| LunLi/act_cup_stacking_r4 | no disponible | Apilado de vasos (ACT) | no aplica | no disponible | Hugging Face |
| act_r3 (base) | no disponible | Apilado de vasos (ACT) | no aplica | no disponible | Referenciado en la model card |

La comparativa directa con `act_cup_stacking_r4` es el proposito declarado del checkpoint; no se dispone de sus metricas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de una unica tarea (apilado de vasos) y de un unico entorno simulado (Isaac Sim); no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- El rendimiento reportado (398/400 y 140/150) procede de evaluacion en simulacion; no hay evidencia de transferencia a robot real.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Riesgo de sobreajuste al dataset `cup_stacking_r3` y a las condiciones visuales de Isaac Sim.
- Cero descargas y cero likes en el momento de la consulta: sin validacion externa por parte de la comunidad.
- Sin documentacion sobre sesgos, datos de entrenamiento ni procedencia de las demostraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LunLi/act_cup_stacking_r3s
- Dataset: https://huggingface.co/datasets/LunLi/cup_stacking_r3
- Checkpoint de comparacion: https://huggingface.co/LunLi/act_cup_stacking_r4
- Codigo del proyecto (rama `cup-stacking`): https://github.com/LiLOUIS0803/physical-ai26-course-project
