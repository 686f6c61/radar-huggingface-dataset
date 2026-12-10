# ForeverBlue/RALF-SeizeIT2

## Resumen

RALF-SeizeIT2 (PhysioWave-T-RALF) es un modelo multimodal de deteccion de crisis epilepticas desarrollado por ForeverBlue, construido sobre tres codificadores independientes de la familia PhysioWave-T (EEG, ECG y sEMG) preentrenados con arquitectura wavelet token-eficiente. El modelo fusiona las tres senales biomedicas mediante RALF (Reliability-Aware Latent Fusion), un mecanismo que estima la fiabilidad de cada modalidad por muestra, condiciona la atencion cruzada con esa fiabilidad, enmascara modalidades ausentes y anade un residual de logits unimodales ponderados por fiabilidad.

El modelo esta especializado en la deteccion de crisis epilepticas sobre el dataset SeizeIT2, que combina EEG retroauricular, ECG y EMG del deltoides. Su relevancia reside en que demuestra una fusion robusta ante corrupcion o perdida de sensores: cuando una modalidad se degrada, su fiabilidad estimada cae y el modelo se apoya en las restantes, manteniendo el rendimiento.

El checkpoint liberado corresponde a la epoca 5 de la configuracion original (seleccionada por AUPRC de validacion, 0.380), con los codificadores congelados y un total de 69,4 M parametros. El modelo se distribuye como pesos PyTorch (.pth) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhysioWave-T: codificadores wavelet transformer con mezcla de expertos (C1), fusion multimodal RALF con atencion cruzada condicionada por fiabilidad |
| Parametros totales | 69,4 M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventanas de 4 s) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en punto flotante) |
| Idiomas soportados | no aplica (modelo de senales biomedicas, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth) |

## Arquitectura y entrenamiento

El modelo combina tres codificadores PhysioWave-T C1 preentrenados de forma independiente (EEG, ECG y sEMG), cada uno con arquitectura basada en wavelets y mezcla de expertos. Cada codificador entrega a la fusion unos pocos tokens resumen. El nucleo RALF predice una fiabilidad por modalidad y muestra, usa esa fiabilidad para condicionar la atencion cruzada, enmascara las modalidades ausentes y suma un residual de logits unimodales ponderados por fiabilidad.

Durante el ajuste fino, los codificadores permanecen congelados; solo se entrenan los adaptadores de montaje, los pools, el nucleo de fusion y las cabezas. El entrenamiento se realizo sobre el split oficial de SeizeIT2 (pacientes sub-097 a sub-125 como test, nunca vistos antes de la evaluacion final; 12% de los pacientes de entrenamiento reservados para seleccion de checkpoint). El checkpoint liberado corresponde a la epoca 5, seleccionada por AUPRC de validacion (0.380). La curva de entrenamiento muestra que la perdida de fiabilidad se mantiene en 0.04 hasta la epoca 7 (pico del warm-up de seis epocas); despues la cabeza de fiabilidad deriva y la perdida de tarea la sigue, motivo por el que la seleccion se detuvo en la epoca 5.

## Capacidades

- Deteccion binaria de crisis epilepticas (clases: background, seizure) sobre ventanas de 4 segundos.
- Fusion multimodal de EEG, ECG y EMG con estimacion de fiabilidad por modalidad y muestra.
- Robustez ante corrupcion de sensores: la fiabilidad de la modalidad degradada cae y las demas se mantienen.
- Tolerancia a modalidades ausentes mediante enmascaramiento explicito.
- Funcionamiento con subconjuntos de modalidades: EEG+ECG+EMG, EEG+ECG, EEG+EMG, ECG+EMG, y cada modalidad por separado.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Monitorizacion continua de pacientes epilepticos en ambito hospitalario: el modelo procesa ventanas de 4 s de EEG retroauricular, ECG y EMG para detectar crisis con una ventana de contexto corta y latencia compatible con alertas en tiempo real.
- Dispositivos wearables de deteccion de crisis: la tolerancia a la ausencia de modalidades permite desplegar el modelo en configuraciones con solo EEG o solo ECG si el hardware no incluye todos los sensores.
- Sistemas de alerta con sensores poco fiables: el mecanismo RALF degrada la confianza en sensores ruidosos (por ejemplo, EMG con dropout o EEG con deriva) y mantiene la deteccion con las modalidades restantes, util en entornos ambulatorios.
- Investigacion en fusion de senales biomedicas: sirve como referencia reproducible para estudiar fusion con fiabilidad aprendida, con resultados detallados por subconjunto de modalidades y por condicion de corrupcion en `results.json`.
- Evaluacion comparativa de detectores de crisis: el modelo incluye scoring a nivel de evento sobre grabaciones continuas (778 grabaciones, 2.912 h, 181 crisis), util como linea base en estudios de deteccion.
- Analisis retrospectivo de registros clinicos: el modelo puede puntuar grabaciones continuas largas para priorizar revision por parte de epileptologos, con sensibilidades del 32,0% a <=2 falsas alarmas/h y 74,4% a <=11 falsas alarmas/h.

## Benchmarks y rendimiento

Resultados sobre el split oficial de test de SeizeIT2 (778 grabaciones continuas, 2.912 h, 181 crisis; scoring any-overlap, medias sobre grabaciones):

| Metrica | Valor |
|---|---|
| Sensibilidad a <= 2 falsas alarmas/h | 32,0 % |
| Sensibilidad a <= 6,22 falsas alarmas/h | 58,1 % |
| Sensibilidad a <= 11 falsas alarmas/h | 74,4 % |
| AUROC (epoca, criterio del paper del dataset) | 0,741 |
| AUPR (epoca, criterio del paper del dataset) | 0,0121 |

Resultados a nivel de ventana (ventanas de 4 s; background submuestreado a 30 por hora):

| Modalidades presentes | AUPRC | AUROC |
|---|---|---|
| EEG + ECG + EMG | 0,399 | 0,773 |
| EEG + ECG | 0,394 | 0,768 |
| EEG + EMG | 0,265 | 0,691 |
| ECG + EMG | 0,337 | 0,746 |
| EEG | 0,252 | 0,692 |
| ECG | 0,313 | 0,746 |
| EMG | 0,192 | 0,615 |

Robustez ante corrupcion de una modalidad (severidad 0,7, conjunto completo, con fiabilidad asignada por el modelo):

| Condicion | AUPRC | Fiabilidad EEG | Fiabilidad ECG | Fiabilidad EMG |
|---|---|---|---|---|
| Limpio | 0,399 | 0,91 | 0,85 | 0,91 |
| Ruido EEG | 0,368 | 0,63 | 0,85 | 0,91 |
| Canal EEG defectuoso | 0,358 | 0,29 | 0,85 | 0,91 |
| Deriva EEG | 0,332 | 0,32 | 0,85 | 0,91 |
| Saturacion ECG | 0,367 | 0,91 | 0,33 | 0,91 |
| Ruido ECG | 0,395 | 0,91 | 0,65 | 0,91 |
| Dropout EMG | 0,403 | 0,91 | 0,85 | 0,29 |
| Ruido EMG | 0,398 | 0,91 | 0,85 | 0,24 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 69,4 M parametros en punto flotante, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con suficiente memoria para el modelo y el preprocesado de senales; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: si, por el reducido numero de parametros; no se detallan modelos especificos.
- Opciones de despliegue: carga via PyTorch con `physiowave.config.load_config`, `build_model` y `load_state_dict` estricto; requiere reconstruir el modelo desde las ventanas preparadas (`Fusion/seizeit2_prep.py`) y los checkpoints de los tres codificadores. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El propio modelo se compara internamente con las variantes de barrido de learning rate del paper (lr 1e-4, 15 epocas, seleccion en epocas 2 a 5 con AUPRC de validacion entre 0,376 y 0,401), pero no con detectores externos de crisis epilepticas.

## Limitaciones y advertencias

- Rendimiento modesto en sensibilidad a baja tasa de falsas alarmas: 32,0% a <=2 falsas alarmas/h, lo que limita su uso clinico autonomo sin supervision.
- AUPR bajo a nivel de epoca (0,0121), reflejando el fuerte desbalance de clases en deteccion de crisis.
- El checkpoint liberado es la epoca 5 de la configuracion original, seleccionada antes de que la cabeza de fiabilidad derivara; el paper reporta RALF como una banda sobre seis ejecuciones, no como una unica curva.
- Los codificadores estan congelados y el modelo esta especializado en SeizeIT2 (EEG retroauricular, ECG, EMG deltoides); la generalizacion a otras montajes o poblaciones no esta documentada.
- Requiere reconstruir el modelo desde las ventanas preparadas y los checkpoints de los tres codificadores para poder cargar los pesos de forma estricta.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingues.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan consideraciones regulatorias para uso clinico.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion.

## Enlaces

- Hugging Face: https://huggingface.co/ForeverBlue/RALF-SeizeIT2
- Paper PhysioWave-T: https://huggingface.co/papers/2611.08969
- arXiv: https://arxiv.org/abs/2611.08969
- arXiv adicional: https://arxiv.org/abs/2506.10351
- Codigo: https://github.com/ForeverBlue816/PhysioWave
- Codificador EEG: https://huggingface.co/ForeverBlue/EEG
- Codificador ECG: https://huggingface.co/ForeverBlue/ECG
- Codificador EMG: https://huggingface.co/ForeverBlue/EMG
