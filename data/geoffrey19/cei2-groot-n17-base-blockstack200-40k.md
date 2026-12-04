# Geoffrey19/cei2-groot-n17-base-blockstack200-40k

## Resumen

El modelo `Geoffrey19/cei2-groot-n17-base-blockstack200-40k` es un ajuste fino completo (full fine-tune) de GR00T N1.7 de NVIDIA, un modelo fundacional de vision-lenguaje-accion (VLA) para robotica. El autor, Geoffrey19, lo ha entrenado a partir del checkpoint base `nvidia/GR00T-N1.7-3B` sobre 200 episodios reales de teleoperacion de una tarea de apilamiento de bloques, ejecutada con un brazo UR7e de seis ejes y una mano Inspire de seis actuadores. El modelo resultante tiene 3.144.016.000 parametros y se distribuye en formato safetensors con pesos en float32, ocupando un repositorio de 12,6 GB.

La tarea aprendida es concreta: apilar los bloques de los lados izquierdo y derecho de la mesa sobre el bloque central, uno por uno. El modelo recibe una imagen RGB exterior de 640x480 y un estado de 12 dimensiones (6 articulaciones del brazo en radianes y 6 actuadores de la mano normalizados entre 0 y 1), y produce trozos de 16 pasos de acciones relativas al estado actual. Es un modelo de imitacion pura, sin evaluacion de exito de tarea publicada y sin particion de validacion.

Su relevancia es acotada pero clara: demuestra el flujo de post-entrenamiento de GR00T N1.7 sobre un embodiment nuevo (`NEW_EMBODIMENT`) con datos reales de un robot concreto, y sirve como referencia reproducible para quien quiera adaptar el modelo fundacional a su propio hardware. La licencia NVIDIA limita el uso a investigacion y evaluacion no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo VLA de NVIDIA; detalles internos de la arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 3.144.016.000 (1.030 tensores) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en float32) |
| Idiomas soportados | no disponible (modelo de robotica; la instruccion de tarea es texto en ingles) |
| Licencia | NVIDIA License (`nvidia-license`), uso limitado a investigacion y evaluacion no comerciales |
| Formato de pesos | safetensors (3 fragmentos: `model-0000{1,2,3}-of-00003.safetensors`), float32 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de GR00T N1.7, un modelo fundacional de vision-lenguaje-accion orientado a control robotico. El entrenamiento parte del checkpoint base `nvidia/GR00T-N1.7-3B` y ajusta todas las partes: `--tune-llm --tune-visual`, el proyector y la cabeza de accion. La formulacion de la politica es de flow matching, y las acciones se predicen como trozos de 16 pasos de objetivos articulares relativos al estado actual (`RELATIVE`, `NON_EEF`), tanto para el brazo como para la mano. La normalizacion usa percentiles q01/q99 mapeados a -1/+1 y recortados, con estadisticas por paso para los 16 desplazamientos de cada trozo.

Los datos son 200 episodios reales de teleoperacion (46.531 fotogramas a 15 Hz, entre 145 y 371 fotogramas por episodio, 15,5 s de media) de la tarea de apilamiento de bloques, con una unica camara RGB exterior de 640x480. Se seleccionaron 200 de 215 episodios por calidad tecnica. El ajuste se hizo durante 40.000 pasos con batch 32 en una sola GPU, tasa de aprendizaje maxima de 2e-5 tras 1.000 pasos de calentamiento (2,5 %) y decaimiento coseno hasta cero, con weight decay 1e-5 y precision mixta bfloat16 sobre pesos float32. La perdida media de entrenamiento (objetivo de flow matching) cayo de 1,0475 en los primeros 100 pasos a 0,0124 en la ventana 39.000-40.000; el autor advierte que son ajustes a los episodios de entrenamiento, no medidas de calidad de la politica.

## Capacidades

- Generacion de acciones de control robotico: produce comandos de 12 dimensiones (6 articulaciones del UR7e en radianes y 6 actuadores de la mano Inspire normalizados) en trozos de 16 pasos.
- Condicionamiento por instruccion de tarea en lenguaje natural: la instruccion usada es "Stack the blocks from the left and right sides of the table onto the middle block one by one".
- Percepcion visual: procesa una imagen RGB exterior de 640x480.
- Imitacion de una tarea especifica de manipulacion (apilamiento de bloques) aprendida de demostraciones reales.
- Integracion con el ecosistema LeRobot y la libreria `gr00t`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo de razonamiento, vision adicional, audio): no disponible.

## Casos de uso

- Investigacion en imitacion robotica: reproducir el flujo de post-entrenamiento de GR00T N1.7 sobre un embodiment nuevo con 200 episodios reales y una sola GPU, como referencia metodologica para adaptar el modelo fundacional a otro hardware.
- Benchmark de apilamiento de bloques: usar la politica como linea base en tareas de manipulacion de mesa con brazo de 6 ejes y mano de 6 actuadores, comparando con otros ajustes de los mismos datos (por ejemplo, el modelo entrenado desde el mid-training CEI o el basado en pi05).
- Estudio de normalizacion y representacion de acciones: el repositorio incluye `statistics.json`, `joint_order.json` y la configuracion de modalidad resuelta, lo que permite analizar como afectan la normalizacion por percentiles y los trozos relativos al rendimiento.
- Docencia y demostraciones de VLA: servir de ejemplo completo y documentado de como se define un `NEW_EMBODIMENT` con campos `arm[0:6]` y `hand[6:12]`, video `exterior_1` y anotacion de tarea.
- Evaluacion de transferencia entre checkpoints: comparar la perdida de entrenamiento y el comportamiento de la politica partiendo del base frente a partir de un mid-training especifico, con los datos de `trainer_state.json`.
- Prototipado de politicas de mano articulada: el modelo aprende comandos normalizados de seis actuadores de la mano Inspire, util para estudiar el control de prension en tareas de apilamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta evaluacion: los 200 episodios se usaron integramente para entrenamiento, no hay particion de validacion y el resultado de tarea de cada episodio figura como `not_assessed`. La unica metrica publicada es la perdida media de entrenamiento por ventanas de pasos:

| Pasos | GR00T desde base | GR00T desde mid-training CEI |
|---|---|---|
| 0-100 | 1,0475 | 0,1714 |
| 9.900-10.000 | 0,0402 | 0,0274 |
| 19.000-20.000 | 0,0247 | 0,0163 |
| 29.900-30.000 | 0,0147 | 0,0103 |
| 39.000-40.000 | 0,0124 | 0,0089 |

Estos valores son ajustes a los episodios de entrenamiento y no miden la calidad de la politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 3,14 B parametros, los pesos en float32 ocupan unos 12,6 GB; en bfloat16 serian aproximadamente 6,3 GB, y en cuantizaciones de 8 y 4 bits, del orden de 3,2 GB y 1,6 GB respectivamente (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: el entrenamiento se hizo en una sola GPU con precision mixta bfloat16; el autor no especifica el modelo. Para inferencia se puede considerar cualquier GPU con al menos 16 GB de VRAM en bfloat16, aunque no hay datos confirmados.
- Cabe en GPU de consumo: probablemente si en tarjetas de 24 GB (RTX 3090, RTX 4090) con pesos en bfloat16 o cuantizados, aunque no esta verificado.
- Opciones de despliegue: la libreria indicada es `gr00t` (ecosistema Isaac-GR00T de NVIDIA) e integracion con LeRobot. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de robotica de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Geoffrey19/cei2-groot-n17-base-blockstack200-40k` | 3,14 B | no disponible | 40k pasos desde GR00T N1.7 base, 200 episodios | NVIDIA License (no comercial) | Hugging Face, 24 descargas |
| `Geoffrey19/cei2-groot-n17-ur7e-inspirehand-112h-blockstack200-40k` | no disponible | no disponible | 40k pasos desde el mid-training CEI UR7e + Inspire, mismos 200 episodios | no disponible | Hugging Face |
| `Geoffrey19/cei2-pi05-base-blockstack200-fp32` | no disponible | no disponible | pi05 desde pi05 base, mismos 200 episodios | no disponible | Hugging Face |
| `nvidia/GR00T-N1.7-3B` (modelo base) | 3 B | no disponible | modelo fundacional de NVIDIA | NVIDIA License | Hugging Face |

No hay datos de rendimiento comparativo entre estos modelos en la informacion disponible; la comparacion se limita a origen, datos y licencia.

## Limitaciones y advertencias

- Sin evaluacion de calidad: no hay particion de validacion ni medida de exito de tarea; todos los episodios se usaron para entrenamiento y el resultado figura como `not_assessed`. La perdida de entrenamiento no es un indicador de rendimiento real.
- Tarea unica y muy especifica: solo se ha entrenado para apilar bloques en una configuracion concreta de mesa, brazo UR7e y mano Inspire; no se espera generalizacion a otras tareas ni objetos.
- Desajuste de la mano: los 6 valores de la mano no corresponden al conjunto de 12 articulaciones del modelo robotico `ur7e_inspirehand` del CEI; una politica entrenada solo con renders de ese modelo no se puede accionar con estos valores sin un mapeo. No se aplica reordenacion.
- Dependencia del orden de articulaciones: el orden grabado es el orden del modelo (`joint_order.json`); reordenar las dimensiones invalida la politica.
- Ambiguedad en la instruccion de la tarea: la tarea de bloques y la de pan se grabaron en una misma carpeta de tarea cuya instruccion almacenada es la del pan; los autores fijaron la instruccion de bloques tras revisar horas de sesion y fotogramas, lo que introduce un riesgo de etiquetado.
- Licencia restrictiva: la NVIDIA License limita el uso a investigacion y evaluacion no comerciales; no se permite uso comercial sin autorizacion.
- Riesgo de alucinacion y sesgos: no disponible; al ser un modelo de control robotico, el riesgo relevante es la ejecucion de acciones incorrectas o inseguras, no la generacion de texto.
- Idiomas y contexto: no disponibles; la unica entrada textual documentada es una instruccion en ingles.
- Repositorio de bajo uso (24 descargas, 0 likes): no hay evidencia de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Geoffrey19/cei2-groot-n17-base-blockstack200-40k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Repositorio Isaac-GR00T de NVIDIA: https://github.com/NVIDIA/Isaac-GR00T
- Modelo hermano desde mid-training CEI: https://huggingface.co/Geoffrey19/cei2-groot-n17-ur7e-inspirehand-112h-blockstack200-40k
- Modelo hermano basado en pi05: https://huggingface.co/Geoffrey19/cei2-pi05-base-blockstack200-fp32
