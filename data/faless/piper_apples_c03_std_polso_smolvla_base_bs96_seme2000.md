# Faless/piper_apples_c03_std_polso_smolvla_base_bs96_seme2000

## Resumen

El modelo `Faless/piper_apples_c03_std_polso_smolvla_base_bs96_seme2000` es una política visiomotor (vision-language-action, VLA) compacta derivada de SmolVLA y ajustada mediante aprendizaje por imitación para una tarea robótica concreta: coger manzanas rojas de una en una y depositarlas en una cesta verde. Lo desarrolla el usuario Faless y se distribuye a través de Hugging Face con la librería LeRobot, el ecosistema de Hugging Face para robótica y aprendizaje por imitación.

El modelo parte de `Faless/smolvla_base_adapted` y se ha entrenado sobre el dataset `Faless/piper_apples_v7m_deposito_regolare_c03`, compuesto por 619 episodios y 1.050.896 fotogramas a 30 FPS. La política consume el estado del robot (vector de 8 dimensiones) y dos cámaras RGB de 256x256 píxeles, y produce un vector de acción de 7 dimensiones. Con 450.046.176 parámetros y un repositorio de 1,8 GB, está pensada para ejecutarse en hardware de consumo, en línea con la filosofía de SmolVLA.

Su relevancia es acotada pero clara: es un ejemplo reproducible de ajuste fino de un VLA pequeño para manipulación robótica real con el robot Piper, útil para quienes trabajan en imitación de bajo coste y quieren una referencia completa de configuración de entrenamiento (44.000 pasos, batch 96, AdamW, learning rate 1e-4, semilla 2000). No es un modelo de propósito general ni un LLM conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), transformer multimodal con fusión de estado, imágenes y lenguaje |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de control; ventana temporal no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción de tarea en inglés en el dataset de entrenamiento) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |
| Librería | lerobot 0.6.2 |
| Modelo base | Faless/smolvla_base_adapted |
| Tipo de robot | piper_full |
| Cámaras | ego, front (dos vistas RGB de 256x256) |
| Entrada de estado | observation.state, shape (8,) |
| Salida de acción | action, shape (7,) |
| Dataset de entrenamiento | Faless/piper_apples_v7m_deposito_regolare_c03 (619 episodios, 1.050.896 frames, 30 FPS) |
| Tarea | "Pick the red apples one by one and place them into the green basket" |
| Descargas | 11 |
| Tamaño del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

SmolVLA es un modelo visión-lenguaje-acción compacto que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones, y que fusiona además el estado propioceptivo del robot como tokens adicionales. La política aquí publicada sigue ese esquema: recibe dos imágenes de 256x256 (`ego` y `front`), un vector de estado de 8 dimensiones y una instrucción en lenguaje natural, y emite una acción de 7 dimensiones por paso de control. El modelo base, `Faless/smolvla_base_adapted`, actúa como punto de partida y ya incorpora una adaptación previa del SmolVLA original.

El ajuste fino se realizó con LeRobot 0.6.2 mediante aprendizaje por imitación supervisado sobre 619 episodios teleoperados (1.050.896 fotogramas a 30 FPS) de la tarea de recogida de manzanas. La configuración reportada es de 44.000 pasos de entrenamiento, batch size 96, optimizador AdamW, learning rate 1e-4 y semilla 2000. No se documenta en la información disponible el uso de RLHF, DPO ni otras etapas de alineación, ni detalles sobre aumentos de datos o composición exacta del dataset más allá de la tarea y las cifras de episodios y fotogramas.

## Capacidades

- Control robótico de manipulación: genera acciones de 7 dimensiones (típicamente 6 grados de libertad más pinza) para el robot Piper en la tarea de recogida y depósito de manzanas.
- Percepción visual multimodal: procesa simultáneamente dos cámaras RGB (`ego` y `front`) de 256x256 píxeles.
- Condicionamiento por lenguaje: acepta una instrucción textual de tarea ("Pick the red apples one by one and place them into the green basket") que guía la política.
- Fusión de estado propioceptivo: integra un vector de estado de 8 dimensiones junto con las observaciones visuales.
- Ejecución en bucle cerrado: pensada para rollout continuo en robot real mediante `lerobot-rollout` con `--strategy.type=base`.
- Despliegue en hardware de consumo: el tamaño del modelo (450 M de parámetros, 1,8 GB) permite inferencia en GPU de gama consumer, según la filosofía de SmolVLA.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento conversacional: no es un LLM de propósito general, es una política de control.
- Capacidades multilingües: no documentadas; la instrucción de entrenamiento está en inglés.

## Casos de uso

- Recogida automatizada de fruta en entorno controlado: el modelo ejecuta la secuencia de coger manzanas rojas y depositarlas en una cesta verde, adecuado para líneas de clasificación o demostradores de laboratorio con el robot Piper.
- Reproducción de referencia para ajuste fino de SmolVLA: sirve como plantilla completa (dataset, hiperparámetros, comando `lerobot-train`) para entrenar políticas propias sobre el mismo modelo base `Faless/smolvla_base_adapted`.
- Benchmark de imitación de bajo coste: al ser una política compacta de 450 M de parámetros, permite medir tasas de éxito en manipulación con hardware asequible y comparar configuraciones de entrenamiento (batch, semilla, pasos).
- Investigación en aprendizaje por imitación: útil para estudiar sensibilidad a la semilla (aquí semilla 2000), al tamaño de batch (96) y al número de pasos (44.000) en tareas de pick-and-place.
- Prototipado de células robóticas de pick-and-place: la estructura entrada-salida (estado 8D, dos cámaras, acción 7D) se puede reutilizar para tareas análogas de recogida y depósito cambiando el dataset de ajuste fino.
- Demostraciones y docencia en robótica: el flujo `lerobot-rollout` con `--duration=60` permite ejecutar la política durante un minuto en un robot Piper real para validar la integración de hardware, cámaras y calibración.
- Evaluación de robustez visual: al depender de dos cámaras fijas, es un caso práctico para probar cómo afectan cambios de iluminación, posición de objetos o distractores al éxito de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política ("No evaluation results have been provided for this policy yet") y deja la tabla de evaluación (tarea, ensayos, éxitos, tasa de éxito) sin rellenar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros y pesos en safetensors (1,8 GB de repositorio), una estimación razonable en FP32 ronda los 1,8 GB de pesos más overhead de activaciones y dos flujos de cámara a 256x256, lo que sugiere que cabe holgadamente en GPUs consumer de 8 GB o más.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer moderna (RTX 3060/4060 en adelante) debería ser suficiente. El comando de entrenamiento de la model card usa `--policy.device=cuda`.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPUs con 8 GB o más de VRAM, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para reentrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política VLA de control.
- Latencia y throughput estimados: no disponibles. El control opera a 30 FPS según el dataset de entrenamiento, pero no se reporta la latencia real de inferencia en el robot.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faless/piper_apples_c03_std_polso_smolvla_base_bs96_seme2000 | 450 M | no disponible | Pick-and-place de manzanas con robot Piper | no disponible | Hugging Face (11 descargas) |
| SmolVLA (modelo original, paper 2506.01844) | no disponible en la información | no disponible | VLA generalista compacto para robótica | no disponible | Hugging Face / paper |
| Faless/smolvla_base_adapted | no disponible | no disponible | Modelo base adaptado del que deriva esta política | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables (tasas de éxito, latencia) para establecer una comparación cuantitativa con alternativas. La comparación se limita a parámetros, tarea y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada únicamente para la tarea "Pick the red apples one by one and place them into the green basket" con el robot Piper; no generaliza a otras tareas, objetos o robots sin reentrenamiento.
- Ausencia de evaluación: no hay resultados de éxito publicados, por lo que se desconoce su fiabilidad real en producción.
- Licencia no especificada: la model card indica "More Information Needed", lo que impide confirmar si el uso comercial está permitido. No debe usarse en producción comercial sin aclarar la licencia.
- Dependencia de hardware concreto: requiere el robot `piper_full`, dos cámaras con los nombres `ego` y `front`, y calibración específica; los índices de cámara y el puerto del robot son propios de cada máquina.
- Riesgo de sobreajuste al dataset: 619 episodios de una sola tarea y un único entorno sugieren poca robustez ante cambios de iluminación, posiciones de objetos o distractores.
- Idiomas: la instrucción de tarea está en inglés y no se documenta soporte multilingüe.
- Sin datos de sesgos, alucinación o cuantización: no disponibles en la información proporcionada; al ser una política de control, el riesgo relevante es el fallo físico de manipulación, no la alucinación textual.
- Dependencia de la versión de LeRobot: entrenado con LeRobot 0.6.2; versiones distintas pueden requerir ajustes en los comandos de rollout o entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Faless/piper_apples_c03_std_polso_smolvla_base_bs96_seme2000
- Modelo base: https://huggingface.co/Faless/smolvla_base_adapted
- Dataset de entrenamiento: https://huggingface.co/datasets/Faless/piper_apples_v7m_deposito_regolare_c03
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Faless/piper_apples_v7m_deposito_regolare_c03
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
