# CyberCraze/scenario-routed-policy-specialist-autonomous-driving

## Resumen

Scenario-routed policy specialist for autonomous driving es un sistema de conduccion autonoma en simulacion (CARLA) desarrollado por CyberCraze. No es un modelo de lenguaje, sino un banco de politicas de conduccion basado en TransFuser++ combinado con un enrutador temporal entrenado con PPO que selecciona en tiempo real cual de cuatro decodificadores debe controlar el vehiculo.

La arquitectura comparte un codificador congelado de RGB y LiDAR entre cuatro politicas TransFuser++: un decodificador original para conduccion normal y tres decodificadores especializados (fine-tuned) en incorporaciones de vehiculos, frenadas bruscas del vehiculo lider y cruces de peatones. Un clasificador SimLingo genera cuatro puntuaciones por fotograma y una cabeza PPO temporal, que observa un segundo de probabilidades SimLingo, la politica activa, el tiempo de retencion, la velocidad del ego y detecciones recientes de objetos, elige el decodificador activo.

El interes del proyecto radica en que demuestra que una politica base puede especializarse por escenario sin reentrenar el codificador visual, y que un enrutador temporal con PPO reduce los cambios de politica de 25 a 5 y elimina los cambios rapidos (de 13 a 0) en tres escenarios emparejados, pasando de 3/3 colisiones con la politica original a 0/3 con el enrutador PPO. El repositorio ocupa 3,4 GB y esta etiquetado como pipeline de reinforcement-learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TransFuser++ (codificador RGB/LiDAR congelado + decodificadores de politica) + clasificador SimLingo + cabeza PPO temporal |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana temporal de 1 s de probabilidades SimLingo, con paso de 0,1 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | other / mixed-upstream-licenses (ver THIRD_PARTY_NOTICES.md) |
| Formato de pesos | pytorch (checkpoints y deltas de decodificador; formato concreto no disponible) |

## Arquitectura y entrenamiento

El sistema se compone de cuatro politicas TransFuser++ que comparten un codificador congelado de RGB y LiDAR. El decodificador original gestiona la conduccion normal y tres decodificadores ajustados (fine-tuned) especializan el comportamiento en tres maniobras: incorporacion de vehiculos (cut-in), frenada brusca del vehiculo lider y cruce de peatones. Sobre esta base, un clasificador SimLingo produce cuatro puntuaciones de escenario por fotograma, y una cabeza temporal PPO consume esas puntuaciones junto con el contexto reciente de conduccion para seleccionar el decodificador activo.

El entrenamiento del enrutador se realiza en bucle cerrado en CARLA: cada 0,1 s el enrutador observa un segundo de probabilidades SimLingo, la politica actual y su tiempo de retencion, la velocidad del ego y detecciones recientes derivadas de sensores. El actor genera cuatro logits de politica ajustados y su accion selecciona un decodificador TransFuser++, que controla el coche y modifica la siguiente observacion; un critico estima el retorno futuro. SimLingo y las cuatro politicas de conduccion permanecen congeladas durante el entrenamiento del enrutador. Se muestrea la eleccion de politica y se aplica PPO con recorte (clipped PPO) sobre rollouts en CARLA. La recompensa penaliza colisiones, casi-contactos proyectados, sacudidas longitudinales (jerk), cambios rapidos de politica, transiciones de peligro falladas o erroneas y el uso de especialistas con la vista de camara vacia; recompensa el progreso de ruta. Las etiquetas de escenario supervisan la transicion durante el entrenamiento y puntuan las repeticiones. La calibracion final de peatones entrena una pequena correccion del logit de peatones y actualiza el critico.

## Capacidades

- Conduccion autonoma en bucle cerrado dentro del simulador CARLA (Town12 en los escenarios de comparacion).
- Fusion multimodal de camara RGB y LiDAR mediante el codificador compartido de TransFuser++.
- Seleccion dinamica de politica por escenario: conduccion normal, incorporacion de vehiculo, frenada brusca del lider y cruce de peatones.
- Enrutamiento temporal con PPO: integra un segundo de historial de probabilidades, politica activa, tiempo de retencion, velocidad y detecciones de objetos.
- Clasificacion de escenario por fotograma con SimLingo (cuatro puntuaciones).
- Gestion de maniobras de espera: el especialista de peatones se detiene 5,0 s y reanuda la marcha cuando el segundo peaton ha cruzado.
- Capacidad de alternancia y retorno a la politica normal tras la maniobra (el enrutador PPO vuelve a Normal tras el cut-in y cerca del final del recorrido de peatones).
- No dispone de capacidades de lenguaje natural, tool calling ni agentes conversacionales; el idioma declarado (en) corresponde a la documentacion del repositorio.

## Casos de uso

- Evaluacion comparativa de politicas de conduccion en CARLA: usar los tres escenarios emparejados (cut-in, frenada brusca y cruce de peatones) con condiciones iniciales identicas para comparar politica original, especialista fijo, enrutador SimLingo y enrutador PPO con las mismas semillas.
- Investigacion en enrutamiento de politicas (mixture of experts a nivel de comportamiento): el sistema sirve como banco de pruebas para estudiar como un enrutador temporal con PPO reduce cambios de politica (de 25 a 5) y cambios rapidos (de 13 a 0) frente a un clasificador por fotograma.
- Analisis de fallos en conduccion autonoma: los overlays de video y los registros de repeticion (routing_traces.json) permiten aislar si un peligro recibio poca confianza SimLingo, si la cabeza temporal eligio mal la politica o si la politica activa colisiono igualmente.
- Desarrollo de especializacion por escenario sin reentrenar el codificador: el esquema de decodificador original mas tres deltas de decodificador permite anadir maniobras nuevas manteniendo congelado el codificador RGB/LiDAR y reduciendo el coste de entrenamiento.
- Calibracion de politicas conservadoras frente a agresivas: los especialistas fijos muestran exceso de cautela (huecos grandes en cut-in y frenada, parada de 5,0 s en peatones), lo que permite calibrar recompensas de progreso de ruta frente a penalizaciones de colision y casi-contacto.
- Validacion de seguridad en simulacion antes de transferir a vehiculo real: el pipeline de recompensas penaliza colisiones, casi-contactos proyectados y jerk longitudinal, util para definir criterios de aceptacion en pruebas de regresion de conduccion.
- Estudio de temporizacion de transiciones (handoffs): el caso de frenada brusca muestra que el enrutador PPO aplica el especialista a los 4,40 s, antes de que el lider frene a los 6,00 s, mientras el enrutador SimLingo elegia el especialista de cut-in a los 6,80 s y colisionaba a los 6,90 s.

## Benchmarks y rendimiento

Resultados de los tres escenarios emparejados publicados en la model card:

| Controlador | Colisiones (3 casos) | Comportamiento observado |
|---|---:|---|
| TransFuser++ original | 3/3 | Impacto con el vehiculo que se incorpora a 3,25 s, con el lider que frena a 6,95 s y con el segundo peaton a 5,60 s |
| Especialista fijo | 0/3 | Huecos inusualmente grandes en cut-in y frenada; en peatones se detiene 5,0 s y reanuda tras cruzar el segundo peaton |
| Enrutador SimLingo ajustado | 1/3 | En cut-in elige la politica de cut-in a 2,10 s y evita el contacto; en frenada elige la politica de cut-in a 6,80 s y colisiona a 6,90 s; en peatones alterna repetidamente entre frenada y peatones |
| Enrutador PPO temporal | 0/3 | Aplica cut-in a 1,50 s, frenada a 4,40 s (antes de la frenada del lider a 6,00 s) y peatones a 3,20 s; espera 5,2 s en el segundo cruce |

Metricas agregadas del enrutador PPO frente al enrutador SimLingo en las tres repeticiones:

| Metrica | SimLingo | PPO temporal |
|---|---:|---:|
| Cambios totales de politica | 25 | 5 |
| Cambios rapidos | 13 | 0 |
| Colisiones | 1/3 | 0/3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,4 GB en disco, lo que da una cota inferior del espacio de almacenamiento de los checkpoints (codificador congelado, cuatro decodificadores, clasificador SimLingo y cabeza PPO).
- GPU recomendadas: no disponible en la informacion proporcionada. El entorno de ejecucion es CARLA, que requiere simulacion grafica en tiempo real ademas de la inferencia de las redes.
- Cabe en GPU de consumo: no disponible; no se especifica el modelo de GPU usado en los experimentos.
- Opciones de despliegue: no disponible. El modelo se carga con PyTorch (library_name: pytorch) y se ejecuta en bucle cerrado con el simulador CARLA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el bucle de control opera a 10 Hz (paso de 0,1 s) y el enrutador consume una ventana de 1 s de probabilidades SimLingo; no se publican latencias ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en los 3 escenarios | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Scenario-routed policy specialist (este) | Banco de 4 politicas TransFuser++ + enrutador PPO | no disponible | Ventana de 1 s (10 pasos de 0,1 s) | 0/3 colisiones; 5 cambios de politica, 0 rapidos | other / mixed-upstream-licenses | Hugging Face |
| TransFuser++ original (incluido como politica base) | Politica de conduccion end-to-end | no disponible | no disponible | 3/3 colisiones en los escenarios emparejados | no disponible | Incluido en el repositorio |
| Especialista fijo (incluido como ablated) | Politica unica especializada | no disponible | no disponible | 0/3 colisiones, pero con exceso de cautela | no disponible | Incluido en el repositorio |
| Enrutador SimLingo ajustado (incluido como ablated) | Clasificador de escenario + politica | no disponible | Por fotograma | 1/3 colisiones; 25 cambios, 13 rapidos | no disponible | Incluido en el repositorio |

No se dispone de datos comparativos con otros sistemas externos de conduccion autonoma en CARLA (por ejemplo, TransFuser, InterFuser o LMDrive) en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados se basan en tres simulaciones seleccionadas (un caso por escenario), no en un benchmark completo; la propia model card advierte que son tres simulaciones elegidas.
- En los videos de cut-in y frenada brusca la puntuacion de contacto se limita al evento programado y a la ventana de grabacion, mientras que los de peatones incluyen tambien la finalizacion de ruta; las metricas no son directamente homogeneas entre escenarios.
- El enrutador PPO mantiene la politica de frenada hasta el final de la grabacion en el escenario de peatones, por lo que la temporizacion de liberacion de la politica aun tiene margen de mejora.
- El enrutador SimLingo ajustado colisiona en frenada brusca porque elige la politica de cut-in a 6,80 s, y en peatones alterna repetidamente entre frenada y peatones: las puntuaciones de un solo fotograma no capturan bien el movimiento y la temporizacion.
- Los especialistas fijos son excesivamente cautos (huecos grandes en cut-in y frenada, parada de 5,0 s en peatones), lo que puede degradar el progreso de ruta si se aplican durante toda la conduccion.
- El sistema depende de SimLingo y de los checkpoints TransFuser++ originales; la licencia es mixta (mixed-upstream-licenses) y las condiciones de uso comercial deben consultarse en THIRD_PARTY_NOTICES.md.
- Todo el comportamiento esta validado en simulacion CARLA (Town12); no hay evidencia de transferencia a vehiculo real ni a otros mapas o condiciones meteorologicas.
- No se publican datos de sesgo, alucinacion (no aplica a un modelo de lenguaje) ni de robustez ante condiciones fuera de distribucion.
- El idioma declarado es en, pero el modelo no procesa lenguaje natural; la etiqueta corresponde a la documentacion.

## Enlaces

- Hugging Face: https://huggingface.co/CyberCraze/scenario-routed-policy-specialist-autonomous-driving
- Avisos de terceros y licencias: https://huggingface.co/CyberCraze/scenario-routed-policy-specialist-autonomous-driving/blob/main/THIRD_PARTY_NOTICES.md
- Documentacion de hitos (rutas relativas dentro del repositorio): M1/README.md (datos), M2/README.md (especialistas), M3/README.md (enrutador SimLingo), M4/README.md (enrutador PPO temporal)
- Resultados y checkpoints: M4/results/comparison.json
- Trazas de decision: M4/results/routing_traces.json
- Escenarios finales: M4/final_scenarios/vehicle_cut_in.json, M4/final_scenarios/hard_braking.json, M4/final_scenarios/pedestrian_crossing.json
- Videos comparativos: videos/final_comparisons/ (cut-in, hard braking y pedestrian crossing, en versiones original-specialist-simlingo y simlingo-ppo)
