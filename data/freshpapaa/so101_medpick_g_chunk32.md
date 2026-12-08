# freshpapaa/so101_medpick_G_chunk32

## Resumen

so101_medpick_G_chunk32 es una política de imitación robótica publicada por el usuario freshpapaa en Hugging Face, entrenada con LeRobot 0.6.0 sobre la arquitectura GR00T N1.7 de NVIDIA. No se trata de un modelo de lenguaje generalista, sino de un controlador visuomotor especializado que consume el estado articular de un robot SO-101 (6 dimensiones) junto con dos cámaras (mesa y muñeca, 480x640) y produce comandos de acción de 6 dimensiones. El modelo está pensado para una tarea concreta de manipulación farmacéutica: trasladar envases de medicamentos de una bandeja azul a una bandeja gris.

La relevancia de esta ficha es doble. Por un lado, documenta un caso real de fine-tuning de un modelo fundacional de robótica (GR00T N1.7) sobre un dataset local de 2.433 episodios y 791.337 fotogramas a 30 FPS, lo que ilustra el flujo actual de adaptación de políticas generales a tareas específicas. Por otro, permite evaluar los límites prácticos de este tipo de artefactos: licencia Apache 2.0, pesos en safetensors de 12,6 GB, 3.144.016.000 parámetros totales y ausencia total de resultados de evaluación publicados.

El modelo se distribuye a través de la librería lerobot, con pipeline declarado como robotics, y está etiquetado con los identificadores groot, lerobot y robotics. Su fecha de creación (2026-12-08) y la ausencia de descargas o likes indican que se trata de un artefacto reciente y sin validación comunitaria. Las tareas de entrenamiento están descritas en chino tradicional y corresponden a cinco variantes de extracción de productos farmacéuticos concretos (Andsodhcd, 精神好, 淡安眼藥水, 埃康眼液, 金妮雅) desde la bandeja azul a la gris.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (backbone Cosmos-Reason2/Qwen3-VL + transformer de acciones con flow matching) |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política visuomotora, no modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (las tareas de entrenamiento están en chino tradicional) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 12,6 GB) |

## Arquitectura y entrenamiento

La política se construye sobre GR00T N1.7, el modelo fundacional abierto de NVIDIA para razonamiento y habilidades de robots humanoides. La arquitectura combina un backbone vision-language Cosmos-Reason2/Qwen3-VL, que procesa las dos imágenes de cámara y la instrucción de tarea, con un transformer de acciones basado en flow matching que genera las trayectorias condicionadas por visión, lenguaje y propiocepción. La entrada de estado es un vector de 6 dimensiones correspondiente a las articulaciones del seguidor SO-101, y la salida es un vector de acción también de 6 dimensiones. Las cámaras se denominan table y wrist, ambas a 480x640 píxeles y 3 canales.

El entrenamiento se realizó con LeRobot 0.6.0 sobre un dataset local (local/train) de 2.433 episodios y 791.337 fotogramas a 30 FPS, con 5.000 pasos, batch size de 64, optimizador AdamW, learning rate de 1e-4 y semilla 42. No se documenta el uso de RLHF, DPO ni un proceso de alineación adicional; se trata de aprendizaje por imitación supervisado sobre demostraciones teleoperadas. El sufijo chunk32 del nombre sugiere una ventana de predicción de acciones de 32 pasos, aunque este dato no se confirma explícitamente en la model card. No se especifica la composición exacta del dataset más allá de las cinco tareas farmacéuticas enumeradas.

## Capacidades

- Control visuomotor de un robot SO-101 (so_follower) con 6 grados de libertad a partir de dos cámaras y el estado articular.
- Ejecución de tareas de pick-and-place específicas: extracción de envases farmacéuticos de una bandeja azul y depósito en una bandeja gris.
- Condicionamiento por instrucción de lenguaje: la tarea se pasa como cadena de texto (en chino tradicional en el ejemplo de la model card).
- Predicción de acciones en bloques (chunk32), orientada a reducir la frecuencia de inferencia y suavizar trayectorias.
- Integración con el ecosistema LeRobot mediante los comandos lerobot-rollout y lerobot-train.
- No se documentan capacidades de tool calling, razonamiento multi-paso, generación de texto, matemáticas, visión general, audio ni modo thinking; es una política de control, no un asistente conversacional.

## Casos de uso

- Automatización de farmacia hospitalaria: el modelo puede ejecutar la transferencia de envases concretos entre bandejas en un puesto de dispensación, aprovechando que fue entrenado exactamente sobre esas cinco tareas y con las cámaras table y wrist.
- Banco de pruebas de imitación robótica: sirve como referencia para validar el pipeline LeRobot 0.6.0 con GR00T N1.7, comparando el rendimiento de un fine-tuning de 5.000 pasos frente a políticas desde cero.
- Investigación en manipulación con SO-101: al ser un robot de bajo coste ampliamente replicado, la política permite reproducir experimentos de pick-and-place con dos cámaras y estado de 6 dimensiones en laboratorios con presupuesto limitado.
- Generación de datos sintéticos y aumentación: las trayectorias predichas pueden usarse para prellenar episodios y reducir el coste de teleoperación en tareas farmacéuticas similares.
- Docencia en aprendizaje por imitación: el repositorio incluye comandos completos de rollout y entrenamiento, lo que facilita usarlo como ejemplo práctico en cursos de robótica.
- Base para fine-tuning en logística de pequeño formato: la arquitectura GR00T admite reentrenamiento con nuevos datasets locales para transferir la habilidad de pick-and-place a otros objetos y bandejas.
- Evaluación de robustez ante cambios de iluminación o posición: al no haber métricas publicadas, el modelo es útil como caso de estudio para medir la degradación de políticas visuomotoras fuera de distribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y que la tabla de éxito por tarea está vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 12,6 GB en safetensors, por lo que la carga en precisión completa requiere al menos ese espacio, más overhead de activaciones y del backbone vision-language.
- GPU recomendadas: no disponible en la model card. Por el tamaño del backbone (3.144 millones de parámetros) y el uso de dos cámaras a 480x640, se requiere una GPU con al menos 16-24 GB de VRAM para inferencia en FP16, aunque este dato no está confirmado por el autor.
- ¿Cabe en GPU de consumo? No confirmado. Una RTX 4090 (24 GB) podría alojar los pesos en FP16, pero no hay validación publicada.
- Opciones de despliegue: LeRobot (lerobot-rollout con strategy.type=base) sobre CUDA; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control robótico.
- Latencia y throughput: no disponibles. La ventana chunk32 sugiere predicción en bloques, pero no se publican cifras de frecuencia de control efectiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101_medpick_G_chunk32 (este) | 3.144.016.000 | no aplica | sin evaluación publicada | Apache 2.0 | Hugging Face, 0 descargas |
| Políticas ACT de LeRobot | no disponible | no aplica | variable por tarea | Apache 2.0 | Hugging Face / GitHub |
| Políticas Diffusion Policy | no disponible | no aplica | variable por tarea | MIT / Apache 2.0 | Hugging Face / GitHub |
| GR00T N1.7 base (NVIDIA) | no disponible en la información | no aplica | benchmarks publicados por NVIDIA fuera de esta ficha | Apache 2.0 | GitHub Isaac-GR00T |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada; la comparación se limita a licencia, disponibilidad y naturaleza del artefacto.

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay tasa de éxito, número de ensayos ni condiciones de prueba, por lo que no puede afirmarse que la política funcione en un robot real.
- Especialización extrema: entrenada solo para cinco tareas farmacéuticas concretas con objetos y bandejas específicos; no generaliza a otros objetos, posiciones ni entornos sin reentrenamiento.
- Dataset local no verificable: el repositorio local/train no es un dataset público estándar, lo que impide auditar la calidad, diversidad y posibles sesgos de las demostraciones.
- Riesgo de sobreajuste: 5.000 pasos con batch 64 sobre 2.433 episodios puede no cubrir variaciones de iluminación, oclusiones o distracciones; no se documenta aumentación de datos.
- Idiomas: las instrucciones de tarea están en chino tradicional; no se declaran idiomas soportados y no hay evidencia de robustez ante instrucciones en castellano u otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de GR00T N1.7 conviene revisar las condiciones del modelo base de NVIDIA y de LeRobot antes de desplegar en producción.
- Sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; el artefacto es reciente y no ha sido replicado por terceros.
- Requisitos de hardware no documentados: no se especifican GPU mínimas, latencia ni throughput, lo que dificulta planificar un despliegue en tiempo real.
- Riesgo de alucinación en el sentido robótico: la política puede generar trayectorias plausibles pero incorrectas ante escenas fuera de distribución, sin mecanismo de verificación interno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freshpapaa/so101_medpick_G_chunk32
- Dataset de entrenamiento: https://huggingface.co/datasets/local/train
- Repositorio GR00T de NVIDIA: https://github.com/NVIDIA/Isaac-GR00T
- LeRobot en GitHub: https://github.com/huggingface/lerobot
- Guía LeRobot para GR00T: https://huggingface.co/docs/lerobot/main/en/groot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de datasets de LeRobot: https://huggingface.co/spaces/lerobot/visualize_dataset?path=local/train
