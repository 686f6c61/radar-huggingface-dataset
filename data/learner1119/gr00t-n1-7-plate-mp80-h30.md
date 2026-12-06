# learner1119/gr00t-n1.7-plate-mp80-h30

## Resumen

gr00t-n1.7-plate-mp80-h30 es un fine-tune del modelo fundacional de robótica GR00T N1.7 de NVIDIA (variante de 3B parámetros), publicado por el usuario learner1119 en Hugging Face. El modelo se ha especializado en una tarea concreta de manipulación robótica: mover un plato desde una estantería de almacenamiento (rack) hasta una balda (shelf) en el entorno de la tarea FFW SH5. No es un modelo de lenguaje generalista, sino una política visuomotora que traduce observaciones multimodales (imágenes de cámaras y estado de las articulaciones) en acciones de control del robot.

El entrenamiento se realizó sobre 80 episodios generados mediante planificación de movimiento (motion planning, MP), de los cuales 8 quedaron reservados como conjunto de validación, dejando 72 episodios efectivos para el ajuste fino. Se aplicó un esquema de congelación del codificador visual y del VLM del backbone, entrenando únicamente las capas de acción con un action chunk de 30 pasos, batch de 32 y learning rate de 1e-4 con calentamiento y decaimiento coseno durante 10.000 pasos.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación de un autor individual, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y con dependencias de rutas de servidor en su configuración. Resulta útil como ejemplo de fine-tuning de GR00T N1.7 para una tarea de pick-and-place concreta, pero no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (backbone VLM Cosmos-Reason2-2B + cabezas de acción; política visuomotora) |
| Parametros totales | 3B (según el nombre del modelo base nvidia/GR00T-N1.7-3B; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje general) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 27,8 GB |
| Action chunk | 30 pasos |
| Espacio de estado/acción | Brazo derecho (7), mano derecha (20), cabeza (2); posiciones articulares absolutas |
| Cámaras de entrada | cam_head, cam_wrist_right |
| Etiqueta de embodiment | NEW_EMBODIMENT |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7 de NVIDIA, una política fundacional para robots compuesta por un backbone de visión-lenguaje (en esta configuración, Cosmos-Reason2-2B) y un módulo de generación de acciones. En este fine-tune se congelaron tanto el VLM como el codificador visual, de modo que el ajuste se concentró en las capas responsables de mapear las representaciones del backbone a comandos motores. La configuración de modalidades se define en `gr00t_ffw_sh5_plate_h30_config.py` y en un `modality.json` que debe colocarse en el directorio `meta/` del dataset.

El entrenamiento utilizó 72 de los 80 episodios disponibles (los episodios 1, 3, 5, 20, 23, 38, 47 y 62 se reservaron para validación), todos ellos generados mediante planificación de movimiento. Los hiperparámetros fueron: batch de 32, learning rate de 1e-4 con warmup del 5 % y decaimiento coseno, 10.000 pasos y action chunk de 30. Los checkpoints publicados contienen solo los pesos del modelo, sin el estado del optimizador. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de los episodios citados, ni si hubo etapas de RLHF o DPO (poco habituales en políticas robóticas).

## Capacidades

- Ejecución de una tarea de manipulación concreta: trasladar un plato desde un rack hasta una balda, con control del brazo derecho, la mano derecha y la cabeza.
- Generación de trayectorias de acción en forma de chunks de 30 pasos, lo que permite un control relativamente suave frente a políticas paso a paso.
- Procesamiento multimodal de dos cámaras (cabeza y muñeca derecha) junto con el estado articular absoluto del robot.
- Control de una mano diestra de 20 grados de libertad, lo que implica capacidad de agarre fino.
- Adaptación a un embodiment específico mediante la etiqueta NEW_EMBODIMENT.
- No se documentan capacidades de tool calling, razonamiento multi-paso en lenguaje, multilingüismo, visión general, audio ni modo de pensamiento, ya que no es un modelo de propósito general.

## Casos de uso

- Automatización de pick-and-place en almacén: el modelo puede ejecutar el ciclo completo de recogida de un plato desde un rack y su colocación en una balda, aprovechando el chunk de 30 acciones para mantener movimientos continuos.
- Investigación en fine-tuning de políticas fundacionales: sirve como referencia reproducible de cómo congelar el VLM y el codificador visual de GR00T N1.7 y entrenar solo las cabezas de acción con un dataset pequeño (72 episodios).
- Generación de datos sintéticos con planificación de movimiento: el pipeline MP empleado puede replicarse para crear nuevos episodios de la misma tarea y evaluar la transferencia del modelo.
- Evaluación de robustez ante variaciones de posición: al disponer de un conjunto de validación con episodios reservados, permite medir la generalización a trayectorias no vistas.
- Prototipado en laboratorio de robots con mano de 20 DoF: útil para equipos que trabajen con plataformas similares y quieran partir de un checkpoint ya ajustado a una tarea de manipulación diestra.
- Docencia y demostraciones de robótica basada en aprendizaje: el modelo ilustra el flujo completo desde la definición de modalidades hasta el despliegue de una política visuomotora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 27,8 GB en safetensors; en precisión completa (probablemente bf16/fp16 para un modelo de 3B más cabezas) se requiere del orden de 28-30 GB de VRAM, aunque no se especifica la precisión exacta de los pesos.
- GPU recomendadas: A100 (40/80 GB), H100 o L40S para inferencia sin cuantizar; una RTX 4090 (24 GB) podría quedarse justa en precisión completa y requeriría cuantización o descarga parcial.
- Cabe en GPU de consumo: probablemente solo con cuantización o en GPUs de 24 GB o más, aunque no se documentan recetas de cuantización para este checkpoint.
- Opciones de despliegue: al ser una política GR00T, el despliegue típico pasa por el stack de NVIDIA Isaac GR00T y el runtime correspondiente; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-plate-mp80-h30 | 3B (base) | no disponible | Manipulación: plato rack→balda | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Política fundacional general | según NVIDIA (no verificada aquí) | Hugging Face |
| Otras políticas de manipulación (p. ej. RT-2, OpenVLA) | no disponible en esta ficha | no disponible | Manipulación general | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. El modelo base GR00T N1.7 de NVIDIA es el referente directo; este fine-tune se diferencia por su especialización en una única tarea y por el uso de un dataset pequeño generado con planificación de movimiento.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo está entrenado para la tarea de mover un plato del rack a la balda; no se espera que generalice a otras tareas sin reentrenamiento.
- Dataset reducido: 72 episodios de entrenamiento, todos generados por planificación de movimiento, lo que puede limitar la diversidad y la robustez ante condiciones reales.
- Dependencia de rutas de servidor: `config.json` y `processor_config.json` referencian el backbone mediante una ruta local (`/workspace/hf_models/nvidia/Cosmos-Reason2-2B`); es necesario sustituirla por `nvidia/Cosmos-Reason2-2B` o por una copia local para poder cargar el modelo.
- Licencia no declarada: no se especifican términos de uso comercial, por lo que no debe asumirse permiso para producción.
- Sin métricas de rendimiento: no hay tasas de éxito ni evaluaciones publicadas, lo que impide valorar su calidad objetiva.
- Riesgo de alucinación motora: como toda política aprendida, puede generar acciones incorrectas o inseguras fuera de la distribución de entrenamiento; requiere supervisión y paradas de seguridad en un robot real.
- Sesgos: no documentados; al entrenarse con datos sintéticos de una tarea concreta, puede heredar sesgos del planificador de movimiento y del entorno de simulación.
- Sin soporte declarado de idiomas ni de texto general: no debe usarse como modelo de lenguaje.
- Artefacto de investigación: cero descargas y cero likes en el momento de la consulta, sin mantenimiento conocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-plate-mp80-h30
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
