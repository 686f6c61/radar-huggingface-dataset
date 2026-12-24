# gatilin/Kinesis-JEPA-M0-OnlineLinear

## Resumen

Kinesis-JEPA M0 Online Linear (`KinesisOnlineLinearBaseline`) es el modelo de referencia superior? inferior? de la suite de ablaciones controladas de Kinesis, un proyecto de world models para robótica y IA encarnada desarrollado por el autor gatilin (Lin Xu). No es un modelo de lenguaje: es un modelo de dinámica latente visuomotora que aprende a predecir la evolución del estado visual del entorno a partir de acciones, sin utilizar coordenadas 3D privilegiadas de los objetos. Su papel es servir de cota inferior de rendimiento dentro de una comparativa de cuatro modelos (M0, M1, M2 y el flagship v2).

Tecnicamente es un modelo diminuto de 362.114 parámetros entrenables (593.826 elementos tensoriales totales), con dimensión latente 256. Combina una proyección visual semiortogonal fija obtenida mediante descomposición QR (`W_enc`) con una transición lineal aditiva de un solo paso (`z_{t+1} = z_t + W_a a_t`), sin BPTT multi-paso ni alineamiento tangencial ZT-CTA. Se entrenó sobre el mismo dataset dual-view MuJoCo LIBERO que el resto de la suite (4.706 fotogramas, 3.061 ventanas de entrenamiento y 554 de validación).

Su relevancia es metodológica: permite aislar cuánto aportan las componentes más sofisticadas de la arquitectura JEPA (predictor temporal factorizado, alineamiento tangencial, regularización EMA/VICReg) comparando contra una línea base trivial y ultrarrápida (1,29 ms, 775 Hz en Apple M3 Max MPS). Publicado el 21 de diciembre de 2026, con 34 descargas y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KinesisOnlineLinearBaseline (`m0_online_linear`): proyección visual semiortogonal QR fija (`W_enc`) + transición lineal aditiva de 1 paso (`z_{t+1} = z_t + W_a a_t`) |
| Parametros totales | 593.826 elementos tensoriales (362.114 parámetros entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de dinámica latente sobre ventanas de secuencia; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint exportado en F32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `m0_online_linear.pt` (checkpoint PyTorch con `state_dict`, `stats`, `meta`, `train_info`, `eval_offline`) y `model.safetensors` (F32, 593.826 elementos) |
| Dimension latente | 256 |
| Pipeline (Hub) | robotics |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El modelo es un JEPA (Joint Embedding Predictive Architecture) reducido a su expresión mínima. La rama visual no se entrena: se fija una proyección semiortogonal `W_enc` construida por factorización QR que mapea observaciones visuales a un espacio latente de dimensión 256. Sobre ese espacio, la dinámica se modela con una única transformación lineal de acciones: `z_{t+1} = z_t + W_a a_t`. No hay decodificador de píxeles, no hay BPTT multi-paso y no hay alineamiento tangencial entre plantillas (ZT-CTA), a diferencia de las variantes M1 y M2 de la misma suite.

El entrenamiento emplea exactamente el mismo dataset dual-view MuJoCo LIBERO que el resto de las ablaciones: 4.706 fotogramas, 3.061 ventanas de entrenamiento y 554 de validación, 56 clips de verbos direccionales y 12 pares de antónimos no vistos, sin coordenadas 3D privilegiadas de objetos. No se documenta el número de tokens ni el uso de RLHF o DPO (no aplica a este tipo de modelo). La innovación aquí no es arquitectónica sino experimental: fijar una línea base lineal de un paso que permite atribuir las mejoras de M1, M2 y v2 a sus componentes específicas.

## Capacidades

- Predicción de dinámica latente visuomotora a 1, 4, 8 y 16 pasos en el espacio de representación (coseno de rollout de 0,9503 en t+1 hasta 0,5625 en t+16).
- Estimación de bloques de acciones (action chunking) con MAE de 0,1243 en validación.
- Detección de sorpresa visual (visual surprise) para anomalías tipo teleport, con ROC-AUC de 0,9965 en teleport y 0,5069 en slip.
- Métricas de rango efectivo del espacio latente (24,60 en distribución y 161,07 fuera de distribución, sin dimensiones muertas).
- Inferencia en tiempo real: 1,29 ms por paso (775,2 Hz) en Apple M3 Max con backend MPS.
- No soporta tool calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: el pipeline es puramente robótico (world model visuomotor).
- No resuelve tareas de control cerrado: 0/8 de tasa de éxito en LIBERO puramente visual, lo que confirma su rol de cota inferior.

## Casos de uso

- Línea base de ablación en investigación JEPA: sirve para cuantificar el delta de rendimiento que aportan el predictor temporal factorizado (M1), el alineamiento ZT-CTA (M2) y la arquitectura flagship (v2) frente a una dinámica lineal trivial. Es el uso principal documentado.
- Evaluación de sensibilidad a anomalías visuales en simulación: su ROC-AUC de 0,9965 en teleport permite usarlo como detector rápido de transiciones físicamente imposibles en entornos MuJoCo, a coste computacional despreciable.
- Prototipado ultrarrápido de pipelines robóticos: con 775 Hz en portátiles Apple Silicon, permite validar integrar el bucle de entrenamiento/evaluación (dataloaders, métricas, visualización) antes de invertir en modelos de 6-12 M de parámetros.
- Reproducción de benchmarks LIBERO: forma parte de la suite que mide tasa de éxito de control cerrado puramente visual, útil para comparar implementaciones de evaluadores.
- Enseñanza de world models: por su tamaño (0,59 M elementos) y simplicidad lineal, es adecuado como ejemplo mínimo de JEPA sin decodificador en cursos y tutoriales.
- Referencia de coste en despliegue: su latencia de 1,29 ms permite fijar presupuestos de latencia máximos para los modelos superiores (v2, v3) en el mismo hardware.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rollout cosine (t+1 / t+4 / t+8 / t+16) | 0,9503 / 0,8451 / 0,7211 / 0,5625 |
| Rollout rel-L2 drift (t+1 / t+4 / t+8 / t+16) | 0,3078 / 0,6116 / 0,9767 / 1,5841 |
| Rango efectivo (ID / OOD) | 24,60 / 161,07 (`dead_dims=0`) |
| MAE de action chunk en validación (todo / paso 1) | 0,1243 / 0,1270 |
| ROC-AUC de sorpresa visual (global / teleport / slip) | 0,7517 / 0,9965 / 0,5069 |
| Precisión en inversión de verbos antónimos no vistos | 0,0 % (`antisym=0,0 %`, `mutual_cos=0,9579`) |
| Tasa de éxito en LIBERO puramente visual | 0,0 % (0/8) |
| Latencia / frecuencia en Apple M3 Max MPS | 1,29 ms / 775,2 Hz |

Datos comparativos de la familia proporcionados por el autor (mismo dataset de entrenamiento salvo v3):

| Modelo | Parametros | Latente | Coseno t+16 | Rango efectivo | Sorpresa AUC | LIBERO SR |
|---|---|---|---|---|---|---|
| M0 Online Linear (este) | 0,36 M | 256 | 0,5625 | 24,60 | 0,7517 | 0,0 % |
| M1 RollJEPA | 2,84 M | 256 | no disponible | 4,48 | 0,9756 | no disponible |
| M2 OpenSolved-ZTCTA | 4,53 M | 256 | no disponible | no disponible | no disponible | no disponible |
| v2 Flagship | 5,93 M | 256 | 0,9758 | 24,95 | 0,9976 | 37,5 % |

Nota: los datos de M1, M2 y v2 son los publicados en la model card; no se dispone de sus valores completos de rollout rel-L2 ni de sus benchmarks LIBERO detallados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en F32, ya que el checkpoint safetensors ocupa 593.826 elementos (aproximadamente 2,37 MB en F32) y el modelo en memoria ronda los 362.114 parámetros entrenables.
- GPU recomendadas: el autor reporta 1,29 ms y 775,2 Hz en Apple M3 Max vía MPS. Cualquier GPU NVIDIA con CUDA, incluso consumer, ejecuta el modelo con holgura; no se documentan mediciones en A100 o H100.
- Cabe en cualquier GPU consumer (RTX 3060, 4060, 4090) y en CPU; el cuello de botella es el paso visual frontal (proyección de la imagen), no el modelo.
- Opciones de despliegue: el quickstart oficial carga el `.pt` con PyTorch puro; para despliegue integrado en el repo Kinesis se importa `KinesisOnlineLinearBaseline` desde `jepa_lab.models`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un world model robótico).
- Latencia y throughput: 1,29 ms por paso (775,2 Hz) en MPS sobre M3 Max; no se documentan mediciones en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / latente | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinesis-JEPA-M0-OnlineLinear | 0,36 M entrenables (0,59 M elementos) | latente 256 | cos(t+16)=0,5625; LIBERO SR 0,0 % | Apache 2.0 | Hugging Face (34 descargas) |
| Kinesis-JEPA-M1-RollJEPA | 2,84 M | latente 256 | Sorpresa AUC 0,9756; rango efectivo 4,48 | no disponible en la información | Hugging Face |
| Kinesis-JEPA-M2-OpenSolved-ZTCTA | 4,53 M | latente 256 | datos completos no disponibles | no disponible en la información | Hugging Face |
| Kinesis-JEPA-v2 (flagship) | 5,93 M | latente 256 | cos(t+16)=0,9758; LIBERO SR 37,5 % | no disponible en la información | Hugging Face |

No se dispone de comparación con world models externos (por ejemplo, de repositorios distintos al de Kinesis) en la información proporcionada.

## Limitaciones y advertencias

- Es una ablación de línea base, no un modelo para producción: su tasa de éxito en LIBERO puramente visual es 0/8 y su precisión en inversión de verbos antónimos no vistos es 0,0 %.
- El drift rel-L2 crece de 0,3078 a 1,5841 entre t+1 y t+16, por lo que la predicción multi-paso se degrada rápido y no es fiable más allá de los primeros horizones.
- El detector de sorpresa falla en el caso de slip (ROC-AUC 0,5069, equivalente a azar), frente al acierto casi perfecto en teleport (0,9965).
- La arquitectura asume dinámica lineal aditiva de un paso, por lo que no puede modelar contactos complejos, fuerzas no lineales ni efectos dependientes de la historia y el contacto.
- Licencia Apache 2.0: permisiva para uso comercial con atribución, aunque el autor no documenta garantías ni soporte.
- Todos los datos de comparación dentro de la familia provienen de la propia model card del autor; no hay evaluaciones independientes.
- El modelo requiere clonar el repositorio Kinesis (código externo al Hub) para usar `KinesisOnlineLinearBaseline`; no es autocontenido con `transformers`.
- No soporta idiomas ni tareas textuales: no debe evaluarse con benchmarks de lenguaje (MMLU, HumanEval, GSM8K), para los que no es aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/Kinesis-JEPA-M0-OnlineLinear
- Repositorio del proyecto (GitHub): https://github.com/isLinXu/Kinesis
- Página del proyecto: https://islinxu.github.io/Kinesis/
- Modelo relacionado M1: https://huggingface.co/gatilin/Kinesis-JEPA-M1-RollJEPA
- Modelo relacionado M2: https://huggingface.co/gatilin/Kinesis-JEPA-M2-OpenSolved-ZTCTA
- Modelo flagship v2: https://huggingface.co/gatilin/Kinesis-JEPA-v2
- Modelo v3: https://huggingface.co/gatilin/Kinesis-JEPA-v3
- Modelo v3.1: https://huggingface.co/gatilin/Kinesis-JEPA-v3.1
- Modelo v3.2: https://huggingface.co/gatilin/Kinesis-JEPA-v3.2
- Modelo v3.3: https://huggingface.co/gatilin/Kinesis-JEPA-v3.3
