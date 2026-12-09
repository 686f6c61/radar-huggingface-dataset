# Hsiang-Lin/fil-square-dp-abs-v1

## Resumen

Diffusion Policy para la tarea Square de robomimic, desarrollada por Hsiang-Lin dentro de su portafolio de aprendizaje por imitación `franka-imitation-learning`. El modelo controla un brazo Franka Panda simulado que debe recoger una tuerca cuadrada y colocarla sobre una clavija, a partir de imágenes RGB y propiocepción. Se entrenó con 180 demostraciones de humano experto (proficient-human) del conjunto Square de robomimic.

La particularidad frente a su modelo hermano `fil-square-dp-v1` es la representación de acciones: predice objetivos absolutos del efector final (posición 3-D más rotación en 6-D más apertura de pinza) en lugar de desplazamientos relativos. Esta decisión (D15 del proyecto) sigue la preferencia del artículo original de Diffusion Policy por el control de posición, y el autor reporta una mejora de 14 puntos porcentuales en éxito cerrado frente al modelo de acciones delta, aunque sin significación estadística a n=50.

Se trata de un modelo de investigación acotado: una sola semilla de entrenamiento, evaluación únicamente en simulación y un checkpoint seleccionado (tag `160000`) con pesos EMA. Su relevancia es metodológica, como referencia reproducible de un pipeline LeRobot 0.7.0 completo (dataset, entrenamiento en RTX 4090 y evaluación cerrada), no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (DDPM) con U-Net de difusión y codificador visual ResNet18 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; 2 pasos de observación y 16 acciones predichas por inferencia |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada ni salida de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint LeRobot: `pretrained_model_ema`, `pretrained_model`, `training_state`) |

## Arquitectura y entrenamiento

Diffusion Policy condicional: una U-Net de difusión (dimensiones de bajada 512/1024/2048) que genera secuencias de acciones condicionadas por observaciones visuales y de estado. El codificador visual es un ResNet18 entrenado desde cero con GroupNorm, con recorte aleatorio de 76×76 durante el entrenamiento. Se emplean 100 pasos de difusión DDPM tanto en entrenamiento como en inferencia, con EMA de decaimiento máximo 0.9999. Las entradas son dos cámaras (`agentview` y `eye_in_hand`) a 84×84×3 y un vector de estado de 9 dimensiones (posición del efector, cuaternión xyzw y posiciones de las articulaciones de la pinza). La salida son 10 dimensiones de acción absoluta en el marco del mundo.

El entrenamiento usó 180 episodios del dataset `square-ph-image84-abs` (estadísticas de normalización calculadas solo sobre el split de entrenamiento, imágenes idénticas a `square-ph-image84`). Optimización con batch 64, tasa de aprendizaje 1e-4 constante tras 500 pasos de calentamiento, 200.000 actualizaciones y semilla 0. Se ejecutó en una RTX 4090 de RunPod en unas 3 horas y 40 minutos, con LeRobot 0.7.0. El checkpoint seleccionado es el tag `160000` (commit `b147036074327336abfdc798118cdf34493f322e`), usando pesos EMA.

## Capacidades

- Generación de trayectorias de acción para manipulación robótica: predice 16 acciones y ejecuta 8 por inferencia, a 20 Hz.
- Control de posición absoluta del efector final: posición 3-D, rotación 6-D (primeras dos filas de la matriz de rotación) y apertura de pinza −1/1.
- Percepción visual multimodal: dos vistas RGB (vista de agente y cámara en la muñeca) más propiocepción.
- Aprendizaje por imitación puro: no requiere recompensa ni entorno interactivo durante el entrenamiento.
- Ejecución cerrada en robosuite 1.5.1 / MuJoCo 3.2.7 con el controlador OSC configurado en `input_type=absolute`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de política motora, no un modelo de lenguaje.

## Casos de uso

- Reproducción de resultados de Diffusion Policy: permite verificar el pipeline completo de LeRobot 0.7.0 sobre la tarea Square y comparar con la referencia del artículo (0,92 de éxito medio en los últimos 10 checkpoints).
- Estudio de representaciones de acción: sirve como base para comparar control absoluto frente a delta bajo idéntico dataset y arquitectura, con el análisis McNemar ya documentado.
- Punto de partida para fine-tuning en manipulación de precisión: la tarea de insertar una tuerca en una clavija exige alineación fina, útil como inicialización para tareas de ensamblaje simuladas.
- Evaluación de infraestructura de entrenamiento: el run report y el contenedor fijado por digest permiten auditar costes y tiempos (3 h 40 min en una RTX 4090) para planificar experimentos propios.
- Docencia y divulgación: ejemplo completo y trazable de aprendizaje por imitación con difusión, desde la construcción del dataset hasta la métrica con intervalo de Wilson.
- Benchmark interno de políticas: el intervalo 84–98% (47/50, semilla 1) sirve como línea base contra la que medir variantes de arquitectura o de datos.

## Benchmarks y rendimiento

Evaluación cerrada en robosuite 1.5.1 / MuJoCo 3.2.7: horizonte de 400 pasos a 20 Hz, 8 acciones ejecutadas por predicción, DDPM con 100 pasos de denoising, 50 episodios por semilla con estados iniciales idénticos para todas las políticas.

| Evaluación | Éxitos | Intervalo de Wilson 95% |
|---|---|---|
| Selección, semilla de reset 0 (paso 160k) | 44/50 | 76–94% |
| Informe, semilla de reset 1 (usada una vez) | 47/50 | 84–98% |

Curva de selección con EMA en semilla 0: 41, 42, 43, 44, 42 y 44 éxitos en 40k, 80k, 120k, 160k, 200k y 160k respectivamente según el model card. Comparación pre-registrada con el modelo de acciones delta (semilla 1, emparejada): 10 frente a 3 episodios discordantes, McNemar exacto p = 0,092; diferencia emparejada de +14 puntos porcentuales (IC 95% de Newcombe de −0,3 a +28). El artículo de Diffusion Policy reporta 0,92 para Square visual ph con control de posición, valor contenido en el intervalo obtenido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 27,8 GB, pero incluye estado del optimizador y pesos no EMA. Los pesos EMA de un U-Net con ResNet18 son sustancialmente menores.
- GPU de entrenamiento: RTX 4090 (RunPod Secure Cloud) con AMD Ryzen 9 7950X, 3 h 40 min para 200.000 actualizaciones.
- GPU recomendadas para inferencia: cualquier GPU consumer con suficiente VRAM para el U-Net de difusión; una RTX 4090 es holgada. No se documentan requisitos mínimos.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3090/4090 y tarjetas de gama alta similares; sin cifras oficiales de VRAM.
- Despliegue: LeRobot 0.7.0 como librería principal; la evaluación se realiza con `jobs/eval_square_policy.sh dpabs` del repositorio del proyecto, que lee el modo de acción del config del checkpoint y ajusta el controlador.
- Latencia y throughput: no disponibles; la inferencia usa 100 pasos DDPM, lo que condiciona la latencia por predicción.

## Comparativa con modelos similares

| Modelo | Tarea | Representación de acción | Éxito reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hsiang-Lin/fil-square-dp-abs-v1` | robomimic Square ph | Absoluta (10-D) | 47/50 (84–98%) | MIT | Hugging Face |
| `Hsiang-Lin/fil-square-dp-v1` | robomimic Square ph | Delta (7-D) | Inferior, +14 pp de diferencia emparejada | MIT | Hugging Face |
| Diffusion Policy original (referencia del artículo) | robomimic Square ph visual, control de posición | Posición | 0,92 (media de últimos 10 checkpoints) | no disponible en la información | Paper |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Una sola semilla de entrenamiento; los éxitos provienen de 50 episodios por semilla, con intervalos amplios.
- Evaluado únicamente en la tarea Square ph, en simulación y con el evaluador del repositorio del proyecto.
- El checkpoint se eligió sobre la semilla de reset 0; la semilla 1 es la única estimación no sesgada.
- Las acciones absolutas exigen el controlador OSC con `input_type=absolute` y la conversión de rotación 6-D a eje-ángulo (`franka_il.abs_actions.rot6d_to_abs7`); con el controlador delta por defecto la política falla sin emitir error.
- El dataset de entrenamiento es privado por restricciones de redistribución de robomimic; debe reconstruirse desde los ficheros públicos siguiendo el README del proyecto.
- No hay datos sobre sesgos, alucinación ni comportamiento fuera de distribución más allá del dominio simulado de Square.
- La licencia MIT permite uso comercial, pero el modelo no está validado en robots reales ni fuera de la simulación descrita.
- No se publican requisitos de VRAM, latencia ni variantes cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hsiang-Lin/fil-square-dp-abs-v1
- Repositorio del proyecto: https://github.com/Hsiang-LinC/franka-imitation-learning
- Instrucciones para reproducir los datasets: https://github.com/Hsiang-LinC/franka-imitation-learning#reproduce-the-datasets
- Run report: `Hsiang-Lin/fil-square-act-runs`, ruta `runpod/dp-cnss0ibjrhk13s`
- Dataset de entrenamiento: `Hsiang-Lin/square-ph-image84-abs`, rama `train`, commit `e121c62baa83d1c342e6d58a2832f5afbea38a72`
