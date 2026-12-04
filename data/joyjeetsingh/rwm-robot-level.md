# Joyjeetsingh/rwm-robot-level

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de artefactos de investigación en torno al Robotic World Model (RWM), un simulador aprendido para robots con patas desarrollado originalmente por Chenhao Li, Andreas Krause y Marco Hutter (ETH Zurich). Lo que publica el autor independiente Joyjeetsingh son los pesos de 19 simuladores (el modelo original liberado por los autores y 18 versiones afinadas con distintos grados de ajuste), junto con las políticas de locomoción entrenadas dentro de cada uno de ellos, como material reproducible del estudio "Auditing a Learned Simulator for Legged Robots: The Robotic World Model on ANYmal D".

El problema que aborda es metodológico: un world model puede puntuarse sin robot midiendo cuánto se desvía su predicción del estado siguiente respecto a datos registrados, pero no está claro si esas métricas predicen si una política entrenada dentro del simulador caminará de verdad. El estudio concluye que la cuestión no queda resuelta: versiones afinadas mejoran en error a un paso y a ocho pasos pero ordenan las políticas al revés (correlación de Spearman en torno a −0,4), y solo la prueba secundaria de ejecutar la política de los autores dentro de cada simulador ordena bien (+0,79).

El repositorio ocupa 596 MB repartidos en 490 ficheros, con pesos en formato PyTorch `.pt`, y se distribuye bajo licencia Apache 2.0. No es un modelo generativo de texto ni tiene parámetros en el sentido habitual de un LLM: los "parámetros" son los pesos de redes predictoras de dinámica y de políticas de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales predictoras de dinámica (world model) con capas recurrentes, más políticas actor entrenadas por RL; los autores originales describen RWM como modelo de mundo aprendido, y el estudio incluye baselines MLP, RSSM y Transformer |
| Parametros totales | no disponible (el repositorio no publica recuento de parámetros; el tamaño del repo es de 596 MB en 490 ficheros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (opera sobre ventanas de 8 pasos de rollout y ventanas de entrenamiento de 256 muestras) |
| Tipos de cuantizacion | Copias comprimidas evaluadas en el estudio: fp16 (redondeo a 16 bits), int8w (pesos a 8 bits), poda de pesos al 10, 20, 30, 40 y 50 % (u10–u50) y recorte de capas recurrentes a 192 o 128 unidades (s192, s128) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (pickle), con `MANIFEST.json` para verificación de tamaño y SHA-2 |

## Arquitectura y entrenamiento

El material se organiza en varios experimentos. La "escalera" (Opción D) parte del modelo liberado por los autores y lo afina sobre datos del robot ANYmal D en MuJoCo, guardando instantáneas tras 5, 20, 40, 80, 160 y 320 pasos de actualización (un paso equivale a una actualización sobre 256 ventanas de entrenamiento). Las variantes incluyen entrenamiento con datos de marcha (549.773 transiciones), con datos mixtos (999.973 transiciones, muchas de políticas débiles o ruidosas), entrenamiento a un paso en lugar de rollouts de 8 pasos, una tasa de aprendizaje diez veces menor (1e-5 frente a 1e-4) y dos semillas distintas.

El resto de carpetas cubre estudios complementarios: políticas entrenadas dentro del modelo liberado y de ocho copias comprimidas (Estudio S2), simuladores entrenados desde cero sobre 10.000 o 6 millones de transiciones de MuJoCo (Opción C, que fallaron la prueba de marcha), copias con el 30 % o 50 % de los pesos a cero y reafinadas durante 500 actualizaciones (Estudio FT), y doce simuladores de referencia con arquitecturas MLP, RSSM y Transformer entrenados con rollouts de 8 pasos o a un paso, dos semillas cada uno y guardados tras 500 y 2.500 actualizaciones (Estudio AR). La validación se hace en un modelo MuJoCo del ANYmal D construido a partir de la descripción publicada por ANYbotics (licencia BSD 3-Clause) con un modelo de motor ajustado a los pares articulares registrados.

## Capacidades

- Predicción de dinámica de robots cuadrúpedos: estima el cambio de estado del robot entre instantes consecutivos.
- Entrenamiento de políticas de locomoción por refuerzo dentro del simulador aprendido, sin acceso al robot físico.
- Evaluación de políticas en un simulador MuJoCo independiente del entorno de entrenamiento.
- Análisis de robustez frente a compresión: versiones en fp16, int8, podadas y con capas recurrentes recortadas.
- Reproducibilidad: scripts, preregistros, resultados y comprobaciones de integridad SHA-256 de los ficheros.
- No soporta generación de texto, tool calling, agentes conversacionales, visión ni capacidades multilingües.

## Casos de uso

- Auditoría de métricas de world models: usar los 19 simuladores y sus políticas para comprobar si el error de predicción a uno y ocho pasos correlaciona con el éxito de la política entrenada, replicando el análisis de Spearman del estudio.
- Investigación en model-based RL para locomoción: entrenar políticas dentro de `runs/d/` y medirlas en MuJoCo para estudiar la brecha sim-a-real antes de tocar hardware.
- Estudio de compresión de simuladores aprendidos: comparar las variantes fp16, int8w y podadas de `runs/s2/` para determinar cuánta compresión tolera un world model sin degradar la política resultante.
- Desarrollo de baselines de dinámica: reutilizar los doce simuladores MLP, RSSM y Transformer de `runs/s1_baselines/` como referencia en experimentos propios de predicción de estado.
- Reproducción de resultados académicos: descargar los artefactos en la ruta esperada por los scripts (`runs/...`) y verificar cada `.pt` contra `MANIFEST.json` antes de ejecutar el pipeline.
- Formación y docencia en robótica con patas: emplear las políticas `actor.pt` y sus registros de entrenamiento como ejemplo completo de un ciclo entrenamiento-evaluación con world models.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Correlación de rango (Spearman) entre error de predicción y éxito de marcha | aproximadamente −0,4 (orden inverso) |
| Simuladores que fallaron la regla preregistrada | 13 de 18 versiones afinadas |
| Correlación de rango al ejecutar la política de los autores dentro de cada simulador | +0,79 (prueba secundaria) |
| Simuladores evaluados | 19 (modelo liberado + 18 afinados) |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio completo pesa 596 MB y los checkpoints individuales son de tamaño reducido, por lo que es plausible su manejo en GPU de consumo, aunque no se confirma en la información.
- GPU recomendadas: no disponible. El estudio no documenta el hardware empleado.
- Cabe en GPU de consumo: no confirmado; por el tamaño de los ficheros no se espera un requisito elevado, pero es una inferencia, no un dato del repositorio.
- Opciones de despliegue: PyTorch con los scripts de https://github.com/joyjeet-singh/rwm-robot-level; MuJoCo para la evaluación de políticas. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefactos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|
| RWM (autores originales) | World model para locomoción con patas | rollouts de 8 pasos | no disponible en esta ficha | https://github.com/leggedrobotics/robotic_world_model_lite |
| RWM-U (autores originales) | Variante con conciencia de incertidumbre | no disponible | no disponible en esta ficha | arXiv:2504.16680 |
| Reproducción de Joyjeetsingh (`rwm-reproduction`) | Reproducción del modelo de dinámica de RWM | no disponible | no disponible en esta ficha | https://huggingface.co/Joyjeetsingh/rwm-reproduction |
| Este repositorio (`rwm-robot-level`) | Artefactos de auditoría sobre RWM | ventanas de 8 pasos | Apache 2.0 | https://huggingface.co/Joyjeetsingh/rwm-robot-level |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni admite instrucciones en lenguaje natural; cualquier uso conversacional es inadecuado.
- Las políticas se probaron solo en MuJoCo, no en hardware real ni en el simulador Isaac Lab de los autores; el comportamiento en el robot físico no está validado.
- El estudio es independiente y no está afiliado, respaldado ni revisado por los autores originales, el Robotic Systems Lab ni ETH Zurich.
- Los resultados son negativos o inconcluyentes respecto a la pregunta central: las métricas de predicción no ordenan fiablemente la calidad de las políticas, y 13 de 18 versiones fallaron la regla preregistrada.
- El modelo liberado por los autores y sus datos no se redistribuyen; el repositorio de código los descarga y verifica, por lo que la reproducibilidad depende de su disponibilidad externa.
- Los `.pt` son pickles de PyTorch: deben verificarse contra `MANIFEST.json` (tamaño y SHA-2) antes de cargarlos, por riesgo de integridad.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática por no aplicar a este tipo de artefacto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base de los autores y la descripción del ANYmal D (BSD 3-Clause) tienen sus propias condiciones que deben respetarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Joyjeetsingh/rwm-robot-level
- Código, preregistros y resultados del estudio: https://github.com/joyjeet-singh/rwm-robot-level
- Reproducción del modelo de dinámica de RWM: https://github.com/joyjeet-singh/rwm
- Checkpoints de la reproducción: https://huggingface.co/Joyjeetsingh/rwm-reproduction
- Código y modelo originales de los autores: https://github.com/leggedrobotics/robotic_world_model_lite
- Paper RWM: https://arxiv.org/abs/2501.10100
- Paper RWM-U: https://arxiv.org/abs/2504.16680
- Paper de auditoría: https://arxiv.org/abs/2611.23118
