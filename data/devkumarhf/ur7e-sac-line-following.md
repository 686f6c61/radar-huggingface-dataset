# devkumarhf/ur7e-sac-line-following

## Resumen

UR7e SAC Line Following es una política de control entrenada con Soft Actor-Critic (SAC) para un entorno cinemático de seguimiento de línea con un brazo robótico de seis ejes etiquetado como UR7e. Lo desarrolla Dev Kumar y se publica como un checkpoint congelado: no se ha realizado entrenamiento nuevo para esta release, sino que se empaqueta un modelo ya entrenado (1.900.000 pasos según los metadatos) junto con un actor portable en NumPy, los ficheros completos del entorno, una evaluación con semillas fijas frente a un controlador clásico (DLS) y un laboratorio interactivo en el navegador.

El modelo resuelve un problema acotado y bien definido: dado un vector de 29 observaciones en coma flotante de 32 bits (ángulos articulares normalizados, posición del efector final, progreso del cursor, fase de aproximación o seguimiento, objetivo actual y cinco puntos de anticipación), produce 6 incrementos articulares normalizados en el rango [-1, 1] que se escalan a ±0,05 radianes por paso de entorno. No es un modelo de lenguaje ni un transformer generativo: es una política de aprendizaje por refuerzo con una red de dos capas de 512 unidades ReLU.

Su relevancia es práctica para quien trabaja en robótica y control: ofrece un artefacto reproducible y auditable, con evaluación estricta de completitud, paridad de exportación verificada (diferencia máxima de acción inferior a 0,000004 sobre 343 observaciones) y la posibilidad de ejecutar inferencia en CPU sin PyTorch. Es un ejemplo útil de empaquetado riguroso de un checkpoint de RL, más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected (MLP) de 2 capas de 512 unidades con activación ReLU, entrenada con Soft Actor-Critic (SAC) |
| Parametros totales | no disponible (no se declara el recuento exacto; la topología es 29 → 512 → 512 → 6) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; entrada fija de 29 observaciones) |
| Tipos de cuantizacion | no disponible; exportación a NumPy float32 (`actor.npz`) y checkpoint original de Stable-Baselines3 |
| Idiomas soportados | en (la model card está en inglés; el modelo no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.npz` (actor NumPy portable) y checkpoint de Stable-Baselines3 (`.zip`) |
| Entradas / salidas | 29 observaciones float32 → 6 incrementos articulares normalizados (±1 → ±0,05 rad/paso) |
| Pasos de entrenamiento | 1.900.000 (según metadatos del checkpoint) |
| Librería | stable-baselines3 |
| Pipeline | reinforcement-learning |

## Arquitectura y entrenamiento

La política es un actor determinista extraído de un agente SAC. La red tiene dos capas ocultas de 512 unidades con ReLU y produce 6 salidas continuas normalizadas. El entrenamiento se realizó en un entorno cinemático propio del autor (posición únicamente, sin dinámica), durante 1.900.000 pasos, según los metadatos del checkpoint. No se ha realizado entrenamiento adicional para esta release: el checkpoint se congela y se reempaqueta.

La innovación principal de esta publicación no está en el algoritmo sino en la ingeniería de reproducibilidad: se exporta el actor a NumPy (`actor.npz`, cargado con `allow_pickle=False`) para permitir inferencia en CPU sin PyTorch ni deserialización de metadatos de entrenamiento; se incluyen los ficheros de entorno; se define una métrica de "completitud estricta" que exige terminar en fase de seguimiento, alcanzar el cursor final y que el punto final real quede a menos de 25 mm, sin error de seguimiento superior a 60 mm; y se documenta la paridad entre el actor exportado y la política determinista original. El entorno usa observaciones con ángulos articulares normalizados por el límite positivo de cada junta; el actor no normaliza coordenadas cartesianas.

## Capacidades

- Generación de acciones de control continuo para un brazo de seis ejes en un entorno cinemático de seguimiento de línea.
- Seguimiento de trayectorias definidas por cinco puntos de anticipación más un objetivo actual.
- Gestión de dos fases explícitas: aproximación y seguimiento.
- Robustez limitada frente a ruido gaussiano independiente en sensores (posición en metros y ángulo en radianes).
- Inferencia determinista (media de la acción) en CPU pura con NumPy, sin dependencia de PyTorch.
- Evaluación reproducible con semillas fijas y manifiesto de test.
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo ni modalidades de visión o audio.

## Casos de uso

- Evaluación de referencia de algoritmos de RL: sirve como política congelada y suite de test fija (100 trayectorias, cinco formas, tres condiciones de ruido) para comparar nuevos controladores contra un baseline SAC reproducible.
- Docencia de aprendizaje por refuerzo en robótica: el laboratorio interactivo en el navegador y el actor NumPy permiten que estudiantes inspeccionen el comportamiento de una política SAC sin instalar PyTorch ni GPU.
- Prototipado de controladores clásicos: la comparación medida frente a DLS (damping 0,02, ganancia 0,8) ofrece un punto de partida para ajustar controladores analíticos en el mismo entorno cinemático.
- Investigación en sim-to-real: como banco de pruebas de un pipeline cinemático antes de añadir dinámica, torque o fuerzas de contacto, aunque sin transferencia validada a hardware.
- Integración en pipelines de CI para robótica: los scripts `export_actor.py`, `test_release.py` y `evaluate.py` con hilos BLAS fijados a 1 permiten verificar regresiones de una política de control de forma determinista en CPU.
- Análisis de robustez frente a ruido sensorial: las condiciones σ = 0, 2 y 5 mm/mrad permiten estudiar la degradación de la tasa de completitud y del error RMS de seguimiento.
- Auditoría de artefactos de RL: el manifiesto de test, el CSV de episodios y el JSON de resumen sirven como plantilla para publicar checkpoints auditables en lugar de solo pesos.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index están vacíos (`results: []`). Sin embargo, la model card incluye una evaluación medida que se reproduce a continuación tal cual, con la advertencia de que las condiciones reutilizan las mismas 100 trayectorias y no son 600 episodios independientes.

| Ruido sensorial σ | Controlador | Completitud estricta | RMS medio de seguimiento (mm) |
|---|---|---:|---:|
| 0 mm / mrad | SAC | 93/100 | 5,21 |
| 0 mm / mrad | DLS | 90/100 | 2,38 |
| 2 mm / mrad | SAC | 92/100 | 5,75 |
| 2 mm / mrad | DLS | 89/100 | 3,55 |
| 5 mm / mrad | SAC | 89/100 | 7,56 |
| 5 mm / mrad | DLS | 87/100 | 6,50 |

El autor señala que la tasa de completitud de SAC es ligeramente superior en esta suite fija, mientras que DLS obtiene menor error de seguimiento, y que el experimento no establece superioridad estadística, optimalidad de ninguno de los dos métodos ni rendimiento en robot físico. La cifra histórica del 97 % del repositorio original usa una evaluación distinta y no se sustituye por estos resultados.

## Requisitos de hardware

- Inferencia en CPU: el actor NumPy (`actor.npz` más `policy.py`) funciona sin GPU y sin PyTorch; el autor recomienda fijar `OPENBLAS_NUM_THREADS=1` y `OMP_NUM_THREADS=1` para reproducibilidad.
- VRAM estimada: no aplica para el actor NumPy; para cargar el checkpoint original con Stable-Baselines3 se requiere PyTorch, pero el modelo es minúsculo (dos capas de 512) y cabe en cualquier GPU consumer, incluida una GTX 1050 o superior.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente. El benchmark medido se ejecutó íntegramente en CPU.
- Opciones de despliegue: NumPy puro (recomendado para inferencia), Stable-Baselines3 con `checkpoint.load_model()` para el artefacto original, y el Space interactivo UR7e Policy Lab en Hugging Face.
- Latencia y throughput: el `summary.json` incluye tiempos de inferencia de esta ejecución en CPU, pero el autor advierte que describen esa corrida concreta y no constituyen una garantía de tasa de control para un robot real.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UR7e SAC Line Following | Política SAC (MLP 2×512) | 29 obs → 6 acciones | no aplica | MIT | Hugging Face, NumPy + SB3 |
| Controlador DLS (referencia en la model card) | Control clásico analítico | mismas observaciones | no aplica | no disponible | incluido en la evaluación del repo |
| Otras políticas SAC para robótica | SAC sobre MLP o CNN | variable | no aplica | variable | no disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otras políticas SAC publicadas en la información proporcionada. La única comparación cuantitativa disponible es frente al controlador DLS incluido en la propia evaluación.

## Limitaciones y advertencias

- Es una política cinemática de solo posición: no modela dinámica, torque, fuerzas de contacto, orientación de herramienta, colisiones ni seguridad en tiempo real.
- No hay transferencia sim-to-real validada; el URDF por defecto no está calibrado para un robot concreto.
- El actor exportado es la media determinista de la acción; no reproduce el muestreo estocástico de SAC ni permite reanudar el entrenamiento por sí solo.
- El ruido sensorial del benchmark es una perturbación ilustrativa, no un modelo calibrado de ruido de hardware.
- La evaluación reutiliza 100 trayectorias en tres condiciones; no son 600 episodios independientes, y los intervalos de Wilson son ilustrativos, no incertidumbre entre semillas de entrenamiento.
- El historial de semillas de las trayectorias de entrenamiento originales no está disponible, por lo que no se puede certificar la disjunción exacta entre entrenamiento y test.
- El checkpoint original de Stable-Baselines3 contiene metadatos de Python serializados; para inferencia segura se recomienda el actor NumPy con `allow_pickle=False`.
- La bandera `completed` del repositorio original es insuficiente para evaluación (una parada por estancamiento puede marcarla como verdadera); debe usarse la métrica de completitud estricta.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías de idoneidad para producción ni para control de hardware real.
- Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje); el riesgo equivalente es la extrapolación fuera de la distribución de trayectorias y condiciones de ruido evaluadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devkumarhf/ur7e-sac-line-following
- Laboratorio interactivo (Space): https://huggingface.co/spaces/devkumarhf/UR7e-Policy-Lab
- Repositorio fuente (UR7e Reinforcement Learning Suite): https://github.com/devkumar-projects/UR7e-Reinforcement-Learning-Suite
- Commit de origen: `fbba2e4ef768219b7f925c091ff027d025883500`
- Benchmark experimental en Kaggle: https://www.kaggle.com/code/devkumarkaggle/ur7e-sac-vs-dls-reproducible-policy-benchmark
