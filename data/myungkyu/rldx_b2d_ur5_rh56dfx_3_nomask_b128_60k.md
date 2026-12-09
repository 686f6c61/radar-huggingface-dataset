# Myungkyu/rldx_b2d_ur5_rh56dfx_3_nomask_b128_60k

## Resumen

rldx_b2d_ur5_rh56dfx_3_nomask_b128_60k es un modelo de visión-lenguaje-acción (VLA) para robótica, desarrollado por el usuario Myungkyu como una ablación del modelo base RLWRLD/RLDX-1-PT. Se trata de un fine-tuning orientado al conjunto de datos Bench2Dex, concretamente a la configuración ur5_rh56dfx_3 (brazo UR5 con pinza RH56DFX), y su propósito es servir como línea base reproducible para experimentos de generalización en manipulación robótica a partir de demostraciones de teleoperación.

El modelo recibe tres vistas de cámara (cabeza y dos muñecas), un estado articular de 14 dimensiones y una instrucción de tarea en lenguaje natural, y produce como salida 14 objetivos articulares absolutos. Su interés radica en que documenta una ablación concreta: se ha entrenado sin máscara de ruido en las dimensiones de padding de la acción (action_noise_mask_dim=0) y con un dropout de estado de 0,5, lo que permite aislar el efecto de esa decisión de diseño frente a otras variantes del mismo backbone.

Con 6.912.896.320 parámetros (aproximadamente 6,9 mil millones) y un repositorio de 13,8 GB en safetensors, el modelo se apoya en la arquitectura RLDX-1-PT, que procesa vídeo con longitud 4 y stride 2 y predice horizontes de acción de 50 pasos. Es un artefacto de investigación más que un modelo listo para producción: no declara licencia, no publica benchmarks y su uso previsto es la experimentación en entornos simulados o de laboratorio con el hardware robótico específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RLDX-1-PT (vision-lenguaje-accion; video longitud 4 / stride 2, tres vistas de camara, horizonte de accion 50) |
| Parametros totales | 6.912.896.320 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone RLDX-1-PT, un VLA que combina un codificador visual multi-vista con un modelo de lenguaje y un cabezal de predicción de acciones. La configuración de entrada procesa secuencias de vídeo de longitud 4 con stride 2 y tres cámaras (cabeza, muñeca izquierda y muñeca derecha), junto con un vector de estado articular de 14 dimensiones y la instrucción de tarea en texto. La salida es un horizonte de acción de 50 pasos que se materializa en 14 objetivos articulares absolutos por paso.

El fine-tuning se realizó sobre el subconjunto Bench2Dex/teleopdata en la configuración ur5_rh56dfx_3, que combina un UR5 con la pinza RH56DFX y utiliza demostraciones de replay-generalization con cuatro vistas y orden articular canónico del registro. El entrenamiento empleó un optimizador con batch de 128 durante 60.000 pasos, sin máscara de ruido en las dimensiones de padding de la acción (action_noise_mask_dim=0) y con un dropout de estado de 0,5. El checkpoint publicado es el final y no incluye el estado del optimizador. El código de referencia corresponde al repositorio RLWRLD/RLDX en la rama myungkyu/jitter-patch, commit 21f674b4; las configuraciones referencian el backbone y el tokenizador por su identificador de hub.

## Capacidades

- Generación de trayectorias de acción robótica: predice 14 objetivos articulares absolutos a lo largo de un horizonte de 50 pasos a partir de observaciones visuales y estado articular.
- Fusión multi-vista: integra simultáneamente imágenes de cámara de cabeza y de ambas muñecas para construir la representación del entorno.
- Condicionamiento por instrucción en lenguaje natural: la tarea a ejecutar se especifica mediante texto, lo que permite reutilizar el mismo modelo para distintas habilidades sin reentrenar.
- Control de brazo y pinza: el vector de 14 dimensiones cubre la articulación del UR5 y los grados de libertad de la pinza RH56DFX.
- Generalización a partir de demostraciones de teleoperación: entrenado sobre datos de replay-generalization, está pensado para evaluar la transferencia a variaciones de la tarea.
- Capacidad de ablación controlada: al desactivar la máscara de ruido en dimensiones de padding, permite comparar directamente con variantes que sí la aplican.
- No se documentan capacidades de tool calling, razonamiento multi-paso en texto, visión general, audio ni modo de pensamiento; el alcance es exclusivamente el control robótico.

## Casos de uso

- Investigación en manipulación con UR5: el modelo sirve como línea base para medir el efecto de la máscara de ruido en dimensiones de padding sobre la tasa de éxito en tareas de Bench2Dex, comparando con variantes del mismo backbone.
- Replicación de experimentos de VLA: al estar entrenado con un pipeline reproducible (código, commit y dataset identificados), permite a otros grupos reproducir el entrenamiento y verificar resultados.
- Evaluación de generalización a nuevas configuraciones de cámara: al usar cuatro vistas en el registro canónico, se puede probar su robustez ante cambios de punto de vista en el entorno de laboratorio.
- Control de pinza multi-dedo: la salida de 14 dimensiones incluye los grados de libertad de la pinza RH56DFX, lo que permite estudiar agarres finos en tareas de precisión.
- Estudio de dropout de estado: con un dropout de 0,5 durante el entrenamiento, el modelo es un candidato para analizar la robustez ante observaciones de estado parcialmente ausentes o ruidosas.
- Base para fine-tuning en tareas específicas: al ser un checkpoint final sin estado del optimizador, puede reutilizarse como inicialización para adaptaciones a otras tareas o entornos con el mismo hardware.
- Docencia y formación en robótica: sirve como ejemplo completo de un pipeline VLA con dataset, código y pesos publicados para cursos avanzados de aprendizaje por imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 6,9 mil millones de parámetros, una estimación orientativa en precisión de 16 bits situaría el peso de los parámetros en torno a 13-14 GB, pero el modelo incluye además codificadores visuales y cabezales de acción cuyo consumo no se detalla.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar GPUs de 24 GB o más (RTX 4090, A100, H100), pero no hay datos oficiales.
- Cabe en GPU de consumo: no confirmado; el tamaño del repositorio (13,8 GB) sugiere que una GPU con 24 GB podría alojar los pesos, aunque el margen para activaciones y procesamiento de vídeo multi-vista es incierto.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de robótica con cabezal de acción, el despliegue previsible sería mediante el código de RLWRLD/RLDX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rldx_b2d_ur5_rh56dfx_3_nomask_b128_60k | 6,9 mil millones | no disponible | VLA para UR5 + RH56DFX | no disponible | Hugging Face |
| RLWRLD/RLDX-1-PT | no disponible | no disponible | VLA base | no disponible | Hugging Face |
| Otras variantes de ablación del mismo backbone | no disponible | no disponible | VLA para Bench2Dex | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial, redistribución ni atribución; debe contactarse con el autor antes de cualquier uso productivo.
- Sesgos desconocidos: no hay documentación sobre la composición demográfica, geográfica o de condiciones de captura del dataset Bench2Dex/teleopdata, por lo que no puede evaluarse el sesgo de generalización.
- Riesgo de alucinación en acciones: como todo modelo generativo de acciones, puede producir trayectorias plausibles pero incorrectas; en robótica esto se traduce en colisiones o fallos físicos, por lo que requiere supervisión y límites de seguridad.
- Especialización estrecha: entrenado únicamente para la configuración ur5_rh56dfx_3, no se espera que funcione con otro brazo, pinza o disposición de cámaras.
- Ausencia de benchmarks: no hay métricas publicadas de tasa de éxito, lo que impide evaluar su calidad frente a alternativas.
- Checkpoint sin estado del optimizador: reanudar el entrenamiento exactamente desde este punto no es posible; solo sirve como inicialización.
- Idiomas no declarados: la instrucción de tarea es texto, pero no se especifica qué lenguas maneja el tokenizador ni si el entrenamiento incluyó instrucciones multilingües.
- Fecha de creación futura en los metadatos (2026): conviene verificar la procedencia y vigencia del artefacto antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Myungkyu/rldx_b2d_ur5_rh56dfx_3_nomask_b128_60k
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1-PT
- Dataset: https://huggingface.co/datasets/Bench2Dex/teleopdata
- Código de referencia: https://github.com/RLWRLD/RLDX (rama myungkyu/jitter-patch, commit 21f674b4)
