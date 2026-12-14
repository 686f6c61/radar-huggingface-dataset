# kiara-bfh/TeaMate_ACT_teabags

## Resumen

TeaMate_ACT_teabags es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y publicada en el Hub mediante la librería LeRobot de Hugging Face. El modelo aprende a partir de datos de teleoperación y predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error acumulado y suele elevar las tasas de éxito en tareas de manipulación. Está desarrollado por el usuario kiara-bfh y resuelve una tarea concreta: coger una bolsita de té de una ranura ocupada de un soporte y colocarla en una taza.

Se trata de un modelo de robótica de pequeño tamaño, con 51.668.614 parámetros en total y un repositorio de 0,2 GB, entrenado sobre 51 episodios y 43.277 fotogramas a 30 FPS. Consume el estado del robot (vector de 6 dimensiones) y dos cámaras (superior y de muñeca, 480x640) y produce un vector de acción de 6 dimensiones. No es un modelo de lenguaje: no procesa texto ni dispone de ventana de contexto en el sentido habitual, por lo que su relevancia es acotada a la robótica de manipulación y a la reproducción de políticas entrenadas con LeRobot.

Su interés radica en ser un ejemplo reproducible de extremo a extremo del flujo de imitación de LeRobot: dataset público, configuración de entrenamiento documentada y comandos de despliegue listos para usar con el robot `so_follower`. La licencia Apache 2.0 facilita su reutilización y adaptación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT), transformer con codificador visual y decodificador de acciones |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la tarea se especifica en el prompt de rollout) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT descrita en el artículo arXiv 2304.13705: un transformer que combina observaciones visuales (dos cámaras RGB de 480x640) y propioceptivas (estado de 6 dimensiones) para predecir secuencias de acciones de 6 dimensiones. La innovación principal de ACT es la predicción de chunks de acciones, que mitiga el problema de la acumulación de errores en políticas de imitación paso a paso y permite comportamientos más suaves y robustos.

El entrenamiento se realizó con LeRobot 0.6.2 durante 100.000 pasos, con batch size de 8, optimizador AdamW, learning rate de 1e-05 y semilla 1000. El dataset de origen, kiara-bfh/TeaMate_teabags_01_20261211_113941, contiene 51 episodios y 43.277 fotogramas a 30 FPS de una única tarea de manipulación. No se documenta el uso de RLHF, DPO ni datos sintéticos; es aprendizaje por imitación supervisado a partir de teleoperación.

## Capacidades

- Manipulación robótica de una sola tarea: coger una bolsita de té de una ranura ocupada y colocarla en una taza.
- Percepción visual multimodal mediante dos cámaras (superior y de muñeca) a 480x640 y 30 FPS.
- Uso de estado propioceptivo del robot (vector de 6 dimensiones) como entrada adicional.
- Predicción de chunks de acciones de 6 dimensiones para control continuo.
- Integración con el robot `so_follower` y el ecosistema LeRobot (rollout y entrenamiento por CLI).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües.

## Casos de uso

- Automatización de una celda de preparación de té: la política ejecuta la secuencia completa de coger la bolsita y depositarla en la taza, adecuada para demostrar flujos de manipulación de precisión en laboratorio.
- Reproducción y validación de políticas ACT: sirve como referencia reproducible para comparar configuraciones de entrenamiento (pasos, batch, learning rate) en LeRobot.
- Base para fine-tuning en tareas análogas: al estar entrenada con 51 episodios, puede adaptarse a tareas de pick-and-place con objetos pequeños y ranuras ajustadas.
- Docencia y formación en imitación robótica: el par dataset + política permite mostrar el ciclo completo de teleoperación, entrenamiento y despliegue con hardware asequible tipo SO-100/SO-101.
- Pruebas de robustez visual: al depender de dos cámaras, permite evaluar el impacto de cambios de iluminación, oclusiones o posiciones de cámara en la tasa de éxito.
- Integración en pipelines de investigación: el formato safetensors y la CLI de LeRobot facilitan su inclusión en scripts automatizados de evaluación en robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros, los pesos en FP32 ocupan aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3060, RTX 4090, A100, H100); el cuello de botella real es el bucle de control del robot y la captura de cámaras, no el modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia, aunque la latencia de control a 30 FPS puede requerir GPU.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) con el robot `so_follower`; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; dependen del hardware del robot, las cámaras y la GPU de control.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TeaMate_ACT_teabags | 51,7 M | Pick-and-place de bolsita de té | no aplica | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas ACT genéricas de LeRobot | variable | Manipulación diversa | no aplica | Apache 2.0 | Hugging Face |
| Políticas Diffusion Policy | variable | Manipulación visomotora | no aplica | variable | Hugging Face / repos académicos |

No se dispone de datos de rendimiento comparables publicados para esta política concreta, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenada para una única tarea y un único tipo de robot (`so_follower`); no generaliza a otras tareas ni a otros robots sin reentrenamiento o fine-tuning.
- Solo 51 episodios de entrenamiento, lo que puede limitar la robustez ante variaciones de posición, iluminación o distractores.
- No hay resultados de evaluación publicados; se desconoce la tasa de éxito real en el robot.
- Depende de dos cámaras con nombres y disposición concretos (`top` y `wrist`); un montaje distinto invalida la política.
- No procesa lenguaje natural ni tiene capacidades de razonamiento, tool calling o agentes.
- Riesgo de sobreajuste al entorno de grabación y de fallos ante objetos o ranuras distintas a las del dataset.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía alguna sobre el comportamiento del modelo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiara-bfh/TeaMate_ACT_teabags
- Dataset de entrenamiento: https://huggingface.co/datasets/kiara-bfh/TeaMate_teabags_01_20261211_113941
- Artículo ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=kiara-bfh/TeaMate_teabags_01_20261211_113941
