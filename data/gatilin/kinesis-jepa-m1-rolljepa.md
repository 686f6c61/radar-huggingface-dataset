# gatilin/Kinesis-JEPA-M1-RollJEPA

## Resumen

Kinesis-JEPA M1 (RollJEPA) es un modelo de world model latente de 2,84 millones de parametros desarrollado por el autor gatilin (proyecto Kinesis, atribuido a Xu Lin) para IA encarnada y robotica visuomotora. Implementa un predictor latente con BPTT factorizado temporalmente en 16 pasos (h = 4 x 4) y anclaje de acciones L1 en doble extremo, sobre un tronco visual compartido y entrenable, sin encoder objetivo EMA, sin stop-gradient y sin regularizacion VICReg.

Se trata de un modelo de ablacion controlada (M1) dentro de una suite de cuatro variantes JEPA entrenadas sobre el mismo conjunto de datos MuJoCo LIBERO de doble vista (4.706 fotogramas, 3.061 ventanas de entrenamiento y 554 de validacion, 56 clips de verbos direccionales y 12 pares de antonimos no vistos, sin coordenadas 3D privilegiadas). Su relevancia radica en que sirve como referencia experimental para medir el efecto de cada componente arquitectonico en la prediccion latente a largo plazo, la sensibilidad a sorpresas visuales y la compresion de representaciones.

El checkpoint destaca por su sensibilidad a sorpresas visuales (ROC-AUC de 0,9756 global y 0,9907 en eventos de deslizamiento) junto a una compresion latente de bajo rango (rango efectivo de 4,48) y una tasa de inversion de verbos antonimos no vistos del 0,0%. No es un modelo de lenguaje: no procesa texto ni dispone de ventana de contexto linguistico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RollJEPAModel (JEPA latente con BPTT factorizado temporalmente, tronco visual compartido) |
| Parametros totales | 2.843.522 entrenables (2.843.554 elementos de tensor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de rollout de 16 pasos: t+1, t+4, t+8, t+16) |
| Tipos de cuantizacion | no disponible (pesos en F32) |
| Idiomas soportados | no disponible (modelo visuomotor, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch nativo (.pt) y safetensors (F32) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia de arquitecturas JEPA (Joint Embedding Predictive Architecture) aplicadas a control visuomotor. Concretamente, RollJEPAModel combina un tronco visual compartido y entrenable con un predictor latente que realiza retropropagacion a traves del tiempo (BPTT) factorizada en dos ejes de 4 pasos cada uno, cubriendo un horizonte total de 16 pasos. El anclaje de acciones se realiza mediante una perdida L1 en doble extremo, lo que vincula las representaciones latentes predichas con las acciones reales en ambos extremos del rollout. A diferencia de otras variantes JEPA, esta implementacion prescinde deliberadamente de encoder objetivo con media movil exponencial (EMA), de stop-gradient y de la regularizacion VICReg, lo que la convierte en una ablacion limpia para aislar el efecto de esos componentes.

El entrenamiento se realizo sobre el conjunto de datos MuJoCo LIBERO de doble vista, con 4.706 fotogramas totales, 3.061 ventanas de entrenamiento y 554 de validacion, abarcando 56 clips de verbos direccionales y 12 pares de antonimos no vistos. No se emplearon coordenadas 3D privilegiadas de objetos, de modo que el modelo debe aprender la dinamica exclusivamente a partir de observaciones visuales y acciones. La dimension latente es de 256, con un rango efectivo medido de 4,48 en distribucion y 7,67 fuera de distribucion, y sin dimensiones muertas (dead_dims = 0).

## Capacidades

- Prediccion latente multi-paso de la dinamica visuomotora con horizonte de 16 pasos (rollout coseno de 0,9561 en t+16).
- Deteccion de sorpresas visuales y anomalias fisicas: ROC-AUC de 0,9756 global, 0,9604 en eventos de teletransporte y 0,9907 en eventos de deslizamiento.
- Prediccion de bloques de acciones (action chunks) con MAE de validacion de 0,0966 global y 0,0986 en el primer paso.
- Control cerrado puramente visual en el entorno LIBERO, con tasa de exito del 12,5% (1 de 8 tareas).
- Compresion latente de bajo rango con ausencia de dimensiones muertas, adecuada para analisis de representaciones.
- Inferencia en tiempo real: 3,00 ms por paso (333,3 Hz) en Apple M3 Max con backend MPS.
- No dispone de soporte de tool calling, agentes conversacionales, generacion de texto, codigo, matematicas, vision general ni capacidades multilingues.

## Casos de uso

- Deteccion de fallos en manipulacion robotica: el modelo puede monitorizar la prediccion latente en tiempo real y activar una senal de sorpresa cuando la trayectoria observada se desvia de la prevista (por ejemplo, un objeto que se desliza), gracias a su ROC-AUC de 0,9907 en eventos de slip.
- Planificacion de acciones a corto horizonte: con un rollout fiable hasta t+16 (coseno de 0,9561), puede evaluar mentalmente secuencias de acciones candidatas antes de ejecutarlas en el robot.
- Investigacion en representaciones latentes: su rango efectivo bajo (4,48) y la ausencia de dimensiones muertas lo hacen util como linea base para estudiar colapso representacional en arquitecturas JEPA.
- Ablacion controlada de componentes: al carecer de EMA, stop-gradient y VICReg, permite cuantificar experimentalmente la contribucion de cada uno de esos mecanismos frente a las variantes M0, M2 y el modelo insignia v2.
- Control visuomotor en simulacion MuJoCo/LIBERO: puede integrarse en pipelines de evaluacion de politicas puramente visuales sin acceso a estado privilegiado, con una tasa de exito del 12,5% en las tareas evaluadas.
- Prototipado rapido en hardware de consumo: con 2,84 M de parametros y 3 ms por inferencia en MPS, es viable para experimentos iterativos en un portatil Apple Silicon sin GPU dedicada.
- Generacion de datos sinteticos de trayectorias: el predictor latente puede usarse para simular rollouts de dinamica y aumentar datos de entrenamiento para politicas downstream.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Clase de arquitectura | RollJEPAModel (m1_roll_jepa) |
| Parametros entrenables | 2.843.522 (2.843.554 elementos totales) |
| Coseno de rollout (t+1 / t+4 / t+8 / t+16) | 0,9909 / 0,9358 / 0,9476 / 0,9561 |
| Deriva Rel-L2 de rollout (t+1 / t+4 / t+8 / t+16) | 0,1229 / 0,2852 / 0,2810 / 0,2698 |
| Rango efectivo (ID / OOD) | 4,48 / 7,67 (dead_dims = 0) |
| MAE de action chunk en validacion (global / paso 1) | 0,0966 / 0,0986 |
| ROC-AUC de sorpresa visual (global / teletransporte / deslizamiento) | 0,9756 / 0,9604 / 0,9907 |
| Precision de inversion de verbos antonimos no vistos | 0,0% (antisym = 0,0%, mutual_cos = 0,9926) |
| Tasa de exito LIBERO en control cerrado puramente visual | 12,5% (1/8) |
| Latencia de inferencia en Apple M3 Max MPS | 3,00 ms (333,3 Hz) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo no es de proposito general sino un world model visuomotor.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en F32, dado que el modelo tiene 2,84 M de parametros (aproximadamente 11,4 MB de pesos en F32 mas activaciones y buffers).
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor reporta 3,00 ms por paso (333,3 Hz) en Apple M3 Max con backend MPS. En GPUs NVIDIA como RTX 4090, A100 o H100 la latencia sera igualmente baja, aunque no se han publicado cifras especificas.
- Cabe holgadamente en GPUs de consumo, incluidas integradas y Apple Silicon; tambien es ejecutable en CPU.
- Opciones de despliegue: PyTorch nativo (carga directa del checkpoint .pt o del export safetensors). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 3,00 ms por inferencia (333,3 Hz) en Apple M3 Max MPS, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Dim. latente | Contexto / horizonte | Rendimiento destacado | Licencia |
|---|---|---|---|---|---|
| Kinesis-JEPA-M1-RollJEPA (este) | 2,84 M | 256 | Rollout de 16 pasos | Surprise AUC 0,9756; EffRank 4,48; LIBERO SR 12,5% | Apache 2.0 |
| Kinesis-JEPA-M0-OnlineLinear | 0,36 M | 256 | 1 paso lineal | 775 Hz; transicion lineal z_{t+1} = z_t + W_a a_t | Apache 2.0 |
| Kinesis-JEPA-M2-OpenSolved-ZTCTA | 4,53 M | 256 | 1 paso | ZT-CTA + actor de intencion de 4 slots | Apache 2.0 |
| Kinesis-JEPA-v2 | 5,93 M | 256 | Rollout de 16 pasos | cos(t+16) 0,9758; Surprise AUC 0,9976; LIBERO SR 37,5% | Apache 2.0 |
| Kinesis-JEPA-v3 | 11,76 M | 384 | no disponible | Entrenado en 78.893 fotogramas, 4 dominios reales y 3 simulados | Apache 2.0 |

No se dispone de comparativas con modelos externos a la familia Kinesis en la informacion proporcionada.

## Limitaciones y advertencias

- Tasa de exito baja en control cerrado puramente visual (12,5%, 1 de 8 tareas), muy inferior al modelo insignia v2 (37,5%).
- Precision nula (0,0%) en la inversion de verbos antonimos no vistos, lo que indica una generalizacion semantica limitada en ese eje.
- Rango efectivo bajo (4,48) en distribucion: la representacion latente comprime fuertemente la informacion, lo que puede limitar la expresividad en tareas mas complejas.
- Es un modelo de ablacion, no un modelo de produccion; su proposito es experimental y comparativo dentro de la suite Kinesis.
- Entrenado exclusivamente sobre el conjunto MuJoCo LIBERO de doble vista (4.706 fotogramas); no hay evidencia de transferencia a dominios reales en esta variante (a diferencia de v3).
- No procesa lenguaje ni dispone de capacidades conversacionales, de codigo o multilingues.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta disenado ni validado para aplicaciones roboticas en produccion sin evaluacion adicional.
- Riesgo de deriva en rollouts superiores a 16 pasos, no medido en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/Kinesis-JEPA-M1-RollJEPA
- Repositorio Kinesis en GitHub: https://github.com/isLinXu/Kinesis
- Pagina del proyecto Kinesis: https://islinxu.github.io/Kinesis/
- Modelo insignia v2: https://huggingface.co/gatilin/Kinesis-JEPA-v2
- Modelo v3: https://huggingface.co/gatilin/Kinesis-JEPA-v3
- Modelo v3.1: https://huggingface.co/gatilin/Kinesis-JEPA-v3.1
- Ablacion M2: https://huggingface.co/gatilin/Kinesis-JEPA-M2-OpenSolved-ZTCTA
- Ablacion M0: https://huggingface.co/gatilin/Kinesis-JEPA-M0-OnlineLinear
