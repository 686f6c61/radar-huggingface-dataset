# Myungkyu/rldx_b2d_ur5_rh56dfx_3_b128_60k

## Resumen

rldx_b2d_ur5_rh56dfx_3_b128_60k es un modelo de visión-lenguaje-acción (VLA) para robótica, desarrollado por el usuario Myungkyu como ajuste fino del modelo base RLWRLD/RLDX-1-PT. Se trata de un *baseline* "vanilla" (sin modificaciones arquitectónicas adicionales) entrenado sobre el conjunto de datos Bench2Dex/teleopdata, en concreto sobre el escenario ur5_rh56dfx_3, que combina un brazo robótico UR5 con una mano diestra RH56DFX y demos de replay-generalization. El modelo resuelve el problema de mapear observaciones visuales y estado propioceptivo a acciones de control de un robot, es decir, la política de imitación típica de los sistemas VLA.

El modelo cuenta con aproximadamente 6.900 millones de parámetros (6.912.896.320 según los pesos en safetensors), con un tamaño de repositorio de 13,8 GB, lo que sugiere pesos en precisión de 16 bits. Hereda la arquitectura de RLDX-1-PT, que procesa tres vistas de cámara (cabeza y dos muñecas), una instrucción de tarea en lenguaje natural y un estado articular de 14 dimensiones, y produce objetivos articulares absolutos de 14 dimensiones. Es relevante como referencia reproducible para comparar métodos de ajuste fino en manipulación diestra, y por su carácter de *baseline* explícito dentro del ecosistema Bench2Dex.

El modelo está orientado a la investigación en robótica y no a producción general: la información pública es escasa (sin licencia declarada, sin idiomas especificados, sin benchmarks publicados en la model card) y su pipeline en Hugging Face es "robotics". Aun así, su configuración concreta (horizonte de acción de 50, enmascarado de ruido en dimensiones de padding, dropout de estado de 0,5) ofrece un punto de partida útil para quien quiera reproducir o superar un baseline en tareas de manipulación con mano diestra.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RLDX-1 (modelo de visión-lenguaje-acción, VLA); video length 4 / stride 2, tres vistas de cámara, horizonte de acción 50 |
| Parámetros totales | 6.912.896.320 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del backbone RLDX-1-PT, un VLA que combina un codificador visual (tres vistas: cabeza, muñeca izquierda y muñeca derecha) con un tokenizador de instrucciones de tarea y una cabeza de acción que predice 14 dimensiones de objetivos articulares absolutos. La configuración de entrenamiento usa video con longitud 4 y stride 2, y un horizonte de acción de 50. El ajuste fino se realizó con enmascarado de ruido en dimensiones de padding (action_noise_mask_dim=24) y dropout de estado de 0,5, técnicas orientadas a mejorar la robustez frente a dimensiones no informativas y a evitar el sobreajuste al estado propioceptivo.

El entrenamiento se llevó a cabo con batch de 128 durante 60.000 pasos, sobre el conjunto Bench2Dex/teleopdata en el escenario ur5_rh56dfx_3 (demos de replay-generalization, 4 vistas, orden articular canónico del registro). El código utilizado corresponde a RLWRLD/RLDX en el parche myungkyu/jitter-patch (commit 21f674b4). El checkpoint final no incluye el estado del optimizador. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de acciones de control robótico: predice 14 objetivos articulares absolutos a partir de imágenes y estado.
- Percepción visual multivista: procesa imagen de cabeza y de ambas muñecas de forma conjunta.
- Comprensión de instrucciones en lenguaje natural: condiciona la política a la instrucción de tarea.
- Fusión de estado propioceptivo: integra un vector de estado articular de 14 dimensiones con las observaciones visuales.
- Manipulación diestra: diseñado para el conjunto UR5 + mano RH56DFX, con control de dedos y brazo.
- Generalización de replay: entrenado con demos de replay-generalization del escenario ur5_rh56dfx_3.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): visión sí; thinking mode y audio no disponibles.

## Casos de uso

- Reproducción de un baseline en manipulación diestra: sirve como referencia cuantitativa para comparar nuevos métodos de ajuste fino sobre el mismo escenario ur5_rh56dfx_3, usando el mismo dataset y configuración de entrenamiento.
- Investigación en políticas VLA con múltiples vistas: permite estudiar cómo influye la combinación de cámara de cabeza y muñecas en el rendimiento de la política, al estar entrenado explícitamente con tres vistas.
- Estudio de robustez con dropout de estado: el modelo incorpora dropout de estado de 0,5, lo que lo hace adecuado para analizar la dependencia de la política respecto al estado propioceptivo en entornos simulados.
- Evaluación de enmascarado de ruido en dimensiones de padding: su configuración con action_noise_mask_dim=24 lo convierte en un caso de estudio para técnicas de enmascarado en espacios de acción con dimensiones no utilizadas.
- Ajuste fino posterior con nuevos datos de teleoperación: al ser un checkpoint final sin estado del optimizador, puede reutilizarse como inicialización para experimentos con datasets adicionales de Bench2Dex.
- Docencia y divulgación en robótica: útil para ilustrar el flujo completo de un VLA (observación visual, instrucción, estado y acción) en un escenario concreto y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 6.912.896.320 parámetros, en FP16 se requieren aproximadamente 13,8 GB solo para los pesos, más memoria para activaciones y buffers de vídeo; en cuantización de 8 bits se estiman unos 7 GB y en 4 bits unos 3,5 GB, aunque estos valores son estimaciones y no datos publicados.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar viabilidad en GPUs de 24 GB o más (por ejemplo, RTX 4090, A100, H100), pero no hay confirmación del autor.
- ¿Cabe en GPU de consumo? Probablemente en RTX 4090 (24 GB) en FP16, y en GPUs de 8-12 GB solo con cuantización agresiva; no confirmado.
- Opciones de despliegue: no disponible. El pipeline es "robotics" y el código de referencia es RLWRLD/RLDX; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rldx_b2d_ur5_rh56dfx_3_b128_60k | 6.912.896.320 | no disponible | no disponible | no disponible | Hugging Face (35 descargas) |
| RLWRLD/RLDX-1-PT (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros baselines de Bench2Dex | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse solo con teleoperación del escenario ur5_rh56dfx_3, la política puede sobreajustarse a esa configuración de robot, cámaras y distribución de tareas.
- Riesgo de alucinación: en un modelo de acción, el equivalente es la generación de trayectorias inválidas o inseguras; no hay evaluación publicada de seguridad.
- Limitaciones de contexto o idioma: no se especifican idiomas ni longitud de contexto; la instrucción de tarea se procesa mediante el tokenizador del modelo base, sin datos sobre cobertura lingüística.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; se recomienda contactar con el autor antes de cualquier despliegue productivo.
- Caveat de producción: es un baseline de investigación, con 35 descargas y 1 like; no hay garantías de soporte, mantenimiento ni reproducibilidad completa (el checkpoint no incluye estado del optimizador).
- Dependencia del código: requiere el repositorio RLWRLD/RLDX y el parche myungkyu/jitter-patch (commit 21f674b4), lo que añade fragilidad en la reproducibilidad.
- Datos de entrenamiento limitados a un escenario: no se documenta el volumen de datos ni la diversidad de tareas, lo que dificulta evaluar su generalización fuera de Bench2Dex.

## Enlaces

- Hugging Face: https://huggingface.co/Myungkyu/rldx_b2d_ur5_rh56dfx_3_b128_60k
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1-PT
- Dataset: https://huggingface.co/datasets/Bench2Dex/teleopdata
- Código: https://github.com/RLWRLD/RLDX (referenciado en la model card como RLWRLD/RLDX)
- Parche: myungkyu/jitter-patch, commit 21f674b4 (referenciado en la model card; no se proporciona URL directa)
