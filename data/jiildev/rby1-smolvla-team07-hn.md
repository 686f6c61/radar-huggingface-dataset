# jiildev/rby1-smolvla-team07-hn

## Resumen

rby1-smolvla-team07-hn es un modelo de visión-lenguaje-acción (VLA) para robótica, resultado del ajuste fino de `lerobot/smolvla_base` sobre 500 demostraciones oracle (50 por tarea) de las diez tareas T1–T10 del robot RB-Y1 en el simulador Isaac Sim, dentro del repositorio de curso `lightwheel_rby1_transfer`. Lo publica el usuario jiildev como entrega final del equipo 07, y el repositorio contiene únicamente la carpeta `pretrained_model` del checkpoint final (100.000 pasos), sin estado de optimizador ni de entrenamiento.

El modelo resuelve el problema de mapear observaciones visuales y estado del robot a secuencias de acciones de control, es decir, políticas de manipulación entrenadas por imitación. Su relevancia es acotada: es un artefacto de curso con 4 descargas y 0 likes, útil como referencia reproducible de un pipeline SmolVLA completo y como ejemplo de las técnicas de ingeniería aplicadas (ventana foveal por tarea y readout ridge de posición de objeto) más que como modelo de propósito general.

Con 450.046.176 parámetros y un tamaño de repo de 0,9 GB, se distribuye en safetensors bajo licencia Apache 2.0 y se ejecuta con la librería LeRobot. La evaluación reportada por el autor alcanza un 95,5 ± 0,3 % de éxito frente al 57,1 ± 0,5 % de la línea base con los ajustes del manual del curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción, flow matching sobre acciones); no se detalla la topología interna en la información disponible |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; no se documentan capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (junto con config.json, policy_* y ficheros auxiliares) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base` y se ajusta con `lerobot-train` durante 100.000 pasos, batch de 16, learning rate 1e-4 y semilla 1000. El entrenamiento usa 500 demostraciones oracle (50 por cada una de las diez tareas T1–T10) recogidas en Isaac Sim sobre el robot RB-Y1. La generación de acciones emplea flow sampling por chunks, con la particularidad de que la inferencia configurada en `eval_options.json` arranca el muestreo desde ceros (`noise: zero`), en lugar de ruido gaussiano.

Dos innovaciones de ingeniería acompañan al checkpoint. La primera es una ventana foveal por tarea (`fovea_windows.json`): se recorta la imagen de la cámara frontal según la tarea y se redimensiona a 480 × 480, añadiéndose como cuarta imagen de entrada. La segunda es un readout ridge (`object_readout.npz`) que estima la posición del objeto a partir de los tokens de visión congelados del primer frame frontal y se concatena al estado del robot de 16 dimensiones, resultando en un estado de 20 números. El evaluador del equipo (`eval_smolvla_r2.sh`) es obligatorio porque la política espera esa cuarta imagen y el estado de 20 dimensiones.

## Capacidades

- Generación de acciones de control robótico a partir de observaciones visuales y estado proprioceptivo, en el dominio específico de las tareas T1–T10 de RB-Y1.
- Procesamiento de cuatro imágenes de entrada (incluida la ventana foveal de 480 × 480) y un vector de estado de 20 dimensiones.
- Predicción de chunks de acciones mediante flow matching, con 50 pasos de acción configurados en la evaluación (`--n-action-steps 50`).
- Ejecución de diez tareas simuladas distintas dentro del entorno Isaac Sim del repositorio de curso.
- No se documentan capacidades de tool calling, razonamiento multi-paso, diálogo multilingüe, visión general, audio ni modo thinking.

## Casos de uso

- Reproducción de resultados de investigación: ejecutar el script `eval_smolvla_r2.sh` con los pesos publicados permite replicar el 95,5 % de éxito reportado sobre las semillas públicas 100000–100049, sirviendo como referencia para comparar políticas VLA en RB-Y1.
- Línea base para ajuste fino en nuevas tareas: al ser un checkpoint SmolVLA ya entrenado en diez tareas de manipulación, puede servir de inicialización para transferir a tareas adicionales del mismo robot con menos demostraciones.
- Estudio de técnicas de aumento de observación: la ventana foveal por tarea y el readout ridge de posición de objeto son componentes reutilizables en otros pipelines VLA que necesiten inyectar información espacial sin reentrenar el codificador visual.
- Docencia y prácticas de robótica simulada: el repositorio de curso y el checkpoint permiten montar un laboratorio completo de imitación en Isaac Sim con requisitos de VRAM moderados (5.993 MiB en evaluación).
- Validación de pipelines de evaluación: el evaluador del equipo y las opciones de muestreo (`noise: zero`) documentan un protocolo reproducible de 500 episodios por ejecución, útil para comparar variantes de política.
- Prototipado de control de robot bimanual simulado: las diez tareas cubren manipulación sobre RB-Y1, por lo que el modelo puede integrarse en bucles de simulación para probar políticas antes de un despliegue en hardware.

## Benchmarks y rendimiento

| Modelo | Configuración | Éxito (media ± desv. típica) | Episodios |
|---|---|---|---|
| rby1-smolvla-team07-hn | 100.000 pasos, noise zero, 50 action steps | 95,5 ± 0,3 % | 500 por ejecución, 3 ejecuciones (479, 478, 475 éxitos) |
| Línea base del curso | 25.000 pasos, ajustes del manual | 57,1 ± 0,5 % | 500 por ejecución, 3 ejecuciones (282, 288, 286 éxitos) |

La evaluación usa las semillas públicas 100000–100049, con 50 episodios por tarea y 500 por ejecución. El pico de VRAM medido con nvidia-smi es de 8.924 MiB en entrenamiento y 5.993 MiB en evaluación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable en un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: 5.993 MiB de pico medido en evaluación (aproximadamente 6 GB), según nvidia-smi reportado por el autor.
- VRAM estimada para entrenamiento: 8.924 MiB de pico medido, con batch 16 y 100.000 pasos.
- GPU recomendadas: no se especifican modelos concretos; los picos medidos caben en GPUs de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y con holgura en RTX 4070, RTX 4080, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, según los picos de VRAM reportados, siempre que se disponga de al menos 6 GB para evaluación y 9 GB para entrenamiento.
- Opciones de despliegue: la librería LeRobot con el script de evaluación del equipo (`eval_smolvla_r2.sh`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rby1-smolvla-team07-hn | 450 M | no disponible | 95,5 ± 0,3 % en T1–T10 (RB-Y1, Isaac Sim) | Apache 2.0 | Hugging Face, 4 descargas |
| lerobot/smolvla_base | no disponible en la información proporcionada | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face (modelo base) |
| Línea base del curso (25.000 pasos) | misma familia SmolVLA | no disponible | 57,1 ± 0,5 % en T1–T10 | no disponible | no publicada como checkpoint en esta información |

La comparación con alternativas externas de la misma categoría (por ejemplo, otras políticas VLA como OpenVLA o π0) no está disponible en la información proporcionada, y no se han incluido datos de esos modelos para no inventar cifras.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo se ha evaluado en las diez tareas T1–T10 de RB-Y1 en Isaac Sim; no hay evidencia de generalización a otras tareas, objetos, robots o entornos reales.
- Dependencia del evaluador del equipo: requiere `eval_smolvla_r2.sh`, una cuarta imagen (ventana foveal) y un estado de 20 dimensiones; no funciona con el pipeline estándar de LeRobot sin esos componentes.
- Los ficheros auxiliares (`fovea_windows.json`, `object_readout.npz`, `eval_options.json`) son específicos de estas tareas y deben copiarse junto con los pesos; su ausencia invalida la inferencia.
- El muestreo de acciones con `noise: zero` es una elección de inferencia del autor; no se documenta su comportamiento con otros esquemas de ruido.
- Riesgo de sobreajuste a las 500 demostraciones oracle y a las condiciones del simulador; no se reportan evaluaciones en hardware real (sim-to-real).
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación en el sentido de modelos de lenguaje, al no ser un modelo generativo de texto.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en esta información.
- El repositorio solo contiene la carpeta `pretrained_model`; no hay estado de optimizador, por lo que no es posible reanudar el entrenamiento exactamente desde el checkpoint.
- Métricas reportadas por el propio autor, sin revisión independiente; la desviación típica se calcula sobre tres ejecuciones, lo que limita la significación estadística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jiildev/rby1-smolvla-team07-hn
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Repositorio de código y receta de datos: https://github.com/Jiil-dev/lightwheel_rby1_transfer (sección "팀 07 제출" del README)
