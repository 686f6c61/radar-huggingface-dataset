# mark000071/World_model_ship_traj_pred_Framework

## Resumen

MARIS-Sim v2 es un repositorio de pesos y resultados asociado a MARIS-Sim, un benchmark de simulacion multi-buque en bucle cerrado al estilo WOSAC construido sobre datos AIS de cuatro jurisdicciones: DMA, NOAA y Noruega como aguas abiertas, y Piraeus como puerto de evaluacion zero-shot. El repositorio lo publica el usuario mark000071 bajo licencia Apache 2.0 y ocupa 3,2 GB. No es un modelo de lenguaje generativo al uso, sino un conjunto de checkpoints de modelos ligeros de prediccion de trayectorias maritimas y de modelos del mundo para simulacion.

El componente principal es SMART-ship, un modelo del mundo de prediccion de siguiente token con 6,5 millones de parametros, entrenado por behaviour cloning sobre aproximadamente 299.000 escenas del track largo procedentes de DMA, NOAA y Noruega. El benchmark define dos pistas: una pista larga (contexto de 11 minutos que se despliega en 60 minutos de rollout en bucle cerrado con pasos de 60 segundos) y una pista corta (10 minutos a 10 minutos con pasos de 20 segundos). Las escenas incluyen los buques evaluados mas buques de contexto reproducidos desde el log.

Su relevancia actual radica en que proporciona una infraestructura reproducible para evaluar modelos del mundo y predictores de trayectoria en dominios fisicos con datos reales, incluyendo evaluacion zero-shot en un puerto no visto durante el entrenamiento, estudios de semillas, controles de capacidad y una interfaz de plug-in para metodos nuevos. El codigo, la documentacion y las fuentes del articulo estan en un repositorio de GitHub separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SMART-ship: modelo del mundo de prediccion de siguiente token sobre vocabulario de tokens de movimiento k-disk; incluye tambien forecasters (GRU, Social-Env-SDF, EqMotion, EnvShip-DR, HELM, HELM-MoG) y conversiones FC-WM |
| Parametros totales | 1,3 M (control de capacidad), 6,5 M (modelo principal), 27,5 M (variante v1 s26m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 11 minutos de contexto con pasos de 60 s en pista larga; 10 minutos con pasos de 20 s en pista corta |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (dominio maritimo, datos AIS) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`), con `config.json`, `log.jsonl` y `SHA256SUMS`; ficheros auxiliares `mode_prior.npy` y `anchors.npz` en algunos modelos |

## Arquitectura y entrenamiento

SMART-ship es un modelo del mundo autorregresivo que opera sobre un vocabulario de tokens de movimiento k-disk: cada paso temporal se discretiza en tokens de movimiento y el modelo predice el siguiente token condicionado por el contexto de la escena, incluyendo los buques de contexto reproducidos desde el log. El modelo principal tiene 6,5 millones de parametros y se entrena por behaviour cloning sobre aproximadamente 299.000 escenas de la pista larga procedentes de DMA, NOAA y Noruega. Se publican semillas 1 y 2 del modelo de 6,5 M (desviacion estandar en test menor o igual a 0,002 en aguas abiertas y 0,006 en Piraeus), un control de capacidad de 1,3 M, una variante afinada con supervision en bucle cerrado CAT-K (K = 32) y controles como el modelo marginal (los buques solo se atienden a si mismos) y el entrenamiento con 30.000 escenas por region.

El repositorio incluye ademas 14 forecasters de trayectoria (GRU, Social-Env-SDF, EqMotion, EnvShip-DR, HELM, HELM-MoG, entre otros) y su conversion a modelos del mundo en bucle cerrado FC-WM mediante consulta por paso, cabeza de tokens y behaviour cloning por paso. Se publican ablaciones de conversion (cabeza de mezcla gaussiana, behaviour cloning solo en t0, backbone congelado) y estudios de semillas. La evaluacion cubre las pistas S, C y D, barridos de ruido y temperatura, pruebas C2ST y analisis de revision, con todos los JSON de resultados incluidos.

## Capacidades

- Prediccion de trayectorias de buques en escenarios maritimos multi-buque con buques de contexto.
- Simulacion en bucle cerrado de rollouts de hasta 60 minutos con pasos de 60 segundos (pista larga) o de 10 minutos con pasos de 20 segundos (pista corta).
- Evaluacion zero-shot en un puerto no visto (Piraeus) frente a modelos entrenados en dominio.
- Interfaz de plug-in para metodos nuevos mediante `--actor py:<module>:<factory>`, aceptada por las pistas S, C y D.
- Comparacion pareada de metodos con diferencias emparejadas, intervalos de confianza bootstrap al 95 %, guarda fisica y cierre de brecha.
- Modelos de referencia y controles: marginal, control de capacidad, semillas, ablaciones de conversion FC-WM.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Evaluacion de predictores de trayectoria maritima: el benchmark permite entrenar en DMA, NOAA y Noruega, seleccionar en validacion y ejecutar test una sola vez, comparando metodos con diferencias pareadas e intervalos bootstrap al 95 %.
- Simulacion de trafico maritimo en bucle cerrado: los modelos del mundo FC-WM y SMART-ship generan rollouts de hasta 60 minutos con pasos de 60 segundos, utiles para estudiar interacciones multi-buque a largo plazo.
- Estudio de generalizacion zero-shot: Piraeus actua como puerto no visto, lo que permite medir la degradacion de un metodo al cambiar de jurisdiccion sin reentrenar.
- Analisis de robustez y calibracion: los barridos de ruido y temperatura y las pruebas C2ST incluidos en los resultados permiten evaluar la fidelidad distribucional de los rollouts generados.
- Integracion de metodos propios: copiando `methods/template_wm/` se puede registrar un modelo nuevo y evaluarlo en las pistas S, C y D con `scripts/eval_method.sh`.
- Reproducibilidad de resultados: los JSON por escena y los checksums `SHA256SUMS` permiten verificar cada checkpoint y cada resultado del articulo sin depender de posiciones ni identificadores de buques.
- Investigacion en modelos del mundo fisicos: la conversion de forecasters a modelos del mundo con ablaciones controladas sirve de referencia metodologica para otros dominios con datos de trayectorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `RESULTS.md` y a los JSON de `results/` del repositorio de GitHub para las tablas del articulo, pero no incluye cifras concretas en el texto proporcionado. El unico dato numerico de rendimiento disponible es la desviacion estandar entre semillas del modelo de 6,5 M: menor o igual a 0,002 en aguas abiertas y 0,006 en Piraeus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,3 M a 27,5 M de parametros en PyTorch, los pesos ocupan del orden de decenas de MB, por lo que caben en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el cuello de botella previsible es la generacion de escenas y los rollouts largos, no el tamano del modelo.
- Cabe en GPU consumer: si, por el tamano de los checkpoints (1,3 M, 6,5 M y 27,5 M de parametros).
- Opciones de despliegue: el repositorio usa el paquete `marissim` con `run.sh` y scripts de evaluacion (`scripts/eval_method.sh`, `scripts/compare_method.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 3,2 GB; los tensores de escenas AIS procesadas (`data/processed/`) no se distribuyen y deben reconstruirse desde las fuentes publicas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye una comparativa con benchmarks de otros modelos del mundo o predictores de trayectoria; el propio repositorio incluye forecasters de referencia (GRU, Social-Env-SDF, EqMotion, EnvShip-DR, HELM, HELM-MoG) que actuan como linea base interna, pero sin cifras publicadas en el texto disponible.

## Limitaciones y advertencias

- Los tensores de escenas AIS procesados no se distribuyen: hay que reconstruirlos desde las fuentes publicas con el pipeline del repositorio de GitHub antes de evaluar.
- No se incluye el PDF del articulo; las cifras de rendimiento deben consultarse en `RESULTS.md` y en los JSON de resultados.
- Los resultados JSON contienen solo metricas por escena, sin posiciones ni identificadores de buques, lo que limita el analisis de errores a nivel de trayectoria individual.
- El modelo principal se entrena solo con DMA, NOAA y Noruega; Piraeus se usa como evaluacion zero-shot y su rendimiento puede degradarse respecto a aguas abiertas.
- No hay informacion sobre sesgos, riesgo de alucinacion en el sentido de modelos generativos, ni sobre cuantizacion o despliegue en entornos de produccion.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio no documenta garantias ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/mark000071/World_model_ship_traj_pred_Framework
- Repositorio de codigo: https://github.com/mark000071/World_model_ship_traj_pred_Framework
- Fuentes del articulo y resultados: `README.md` y `RESULTS.md` en el repositorio de GitHub (v2 snapshot)
