# Hsiang-Lin/fil-square-dp-v1

## Resumen

`fil-square-dp-v1` es una política de imitación basada en Diffusion Policy, publicada por Hsiang-Lin dentro de su portafolio de aprendizaje `franka-imitation-learning`. No es un modelo de lenguaje, sino un controlador robótico entrenado para resolver la tarea Square de robomimic: un brazo Franka Panda simulado debe coger una tuerca cuadrada y colocarla sobre una clavija. El modelo consume dos cámaras RGB de 84×84 píxeles y un vector de propiocepción de 9 dimensiones, y emite comandos delta de efector final de 7 dimensiones.

La relevancia es acotada pero clara para quien investiga imitación robótica: se publican pesos EMA de un checkpoint concreto (tag `160000`), junto con la curva de selección, el protocolo de evaluación cerrada y una comparación estadística frente a la variante de acciones absolutas. El resultado declarado es 40/50 episodios exitosos en la semilla de test (intervalo de Wilson al 95 %: 67–89 %), con 39/50 en la semilla de selección.

El modelo se entrenó sobre 180 demostraciones de humano experto (ph) y se distribuye bajo licencia MIT, con un repositorio de 27,8 GB que incluye pesos EMA, pesos no EMA y estado del optimizador. Está pensado exclusivamente para inferencia en simulación con robosuite y MuJoCo, no para un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (DDPM) con U-Net y codificador visual ResNet18 desde cero con GroupNorm |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizontes de 2 observaciones, 16 acciones predichas y 8 ejecutadas |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo robótico, sin entrada ni salida de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoints con `pretrained_model_ema`, `pretrained_model` y `training_state`) |

## Arquitectura y entrenamiento

La arquitectura es una Diffusion Policy estándar en LeRobot 0.7.0: una U-Net de difusión con dimensiones de bajada 512/1024/2048, condicionada por observaciones visuales y de propiocepción. El codificador visual es un ResNet18 entrenado desde cero con GroupNorm, y se aplica un recorte aleatorio de 76×76 sobre las imágenes de 84×84. El proceso de difusión usa DDPM con 100 pasos tanto en entrenamiento como en inferencia, con pesos EMA (decaimiento máximo 0,9999). La predicción es de acciones delta del efector final (posición 3, eje-ángulo 3, pinza −1/1), con horizonte de predicción de 16 acciones y ejecución de 8.

El entrenamiento usó 180 episodios de la rama `train` del dataset `Hsiang-Lin/square-ph-image84`, derivado de los datos públicos de robomimic Square ph (el dataset original no permite redistribución, por lo que debe reconstruirse). Se optimizó con batch 64, tasa de aprendizaje 1e-4 constante tras 500 pasos de calentamiento, durante 200 000 actualizaciones, con semilla 0, en una RTX 4090 de RunPod durante unas 3 h 40 min. No se reporta RLHF ni DPO, al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Control robótico de manipulación: coger una tuerca cuadrada y colocarla sobre una clavija en el entorno simulado robosuite.
- Percepción visual multimodal: procesa dos vistas RGB (`agentview` y `eye_in_hand`) de 84×84×3 junto con propiocepción de 9 dimensiones.
- Predicción de acciones delta de efector final en el espacio OSC_POSE de robosuite.
- Ejecución de políticas de difusión con DDPM (100 pasos) y, de forma exploratoria, DDIM (10 y 5 pasos).
- No soporta tool calling, function calling, agentes multi-paso, texto, visión general, audio ni razonamiento simbólico.

## Casos de uso

- Evaluación de referencia en imitación robótica: sirve como baseline reproducible para comparar variantes de Diffusion Policy en la tarea Square, con protocolo de 50 episodios por semilla y estados iniciales idénticos.
- Estudio de representación de acciones: al existir la variante `fil-square-dp-abs-v1` con acciones absolutas, permite analizar empíricamente la diferencia entre control de posición y control delta en la misma tarea.
- Investigación sobre eficiencia de muestreo en difusión: los resultados exploratorios con DDIM (10 pasos: 40/50; 5 pasos: 39/50) frente a DDPM 100 permiten estudiar el compromiso entre latencia y éxito.
- Reproducción de experimentos: el repositorio incluye el script `jobs/eval_square_policy.sh` y la configuración de entrenamiento, lo que facilita replicar el pipeline en LeRobot.
- Docencia y formación en robótica: un caso cerrado, con métricas y limitaciones explícitas, útil para enseñar evaluación de políticas de imitación en simulación.
- Punto de partida para fine-tuning: los pesos EMA y el estado del optimizador permiten continuar el entrenamiento en tareas de manipulación relacionadas con robosuite.

## Benchmarks y rendimiento

Evaluación cerrada en robosuite 1.5.1 / MuJoCo 3.2.7, horizonte de 400 pasos a 20 Hz, 8 acciones ejecutadas por predicción, DDPM con 100 pasos de denoising y 50 episodios por semilla con estados iniciales idénticos.

| Evaluacion | Exitos | Wilson 95 % |
|---|---|---|
| Seleccion, semilla 0 (paso 160k) | 39/50 | 65–87 % |
| Test, semilla 1 (usada una vez) | 40/50 | 67–89 % |

Curva de selección con EMA en semilla 0: 33, 39, 35, 39 y 37 éxitos en 40k, 80k, 120k, 160k y 200k respectivamente; el empate entre 80k y 160k se resolvió a favor del checkpoint posterior. Resultados exploratorios con DDIM en semilla 0: 40/50 con 10 pasos y 39/50 con 5 pasos. En CPU, un episodio tardó una mediana de 31 s con DDIM 10 y 25 s con DDIM 5, frente a 121 s con DDPM 100.

Comparación con la variante de acciones absolutas: 47/50 en semilla 1; el test pareado arroja 10 frente a 3 episodios discordantes, con McNemar exacto p = 0,092, consistente con la preferencia del paper de Diffusion Policy por el control de posición, pero no significativo con n = 50.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 27,8 GB porque incluye pesos EMA, pesos no EMA y estado del optimizador, no porque la inferencia requiera esa memoria.
- GPU recomendadas: el entrenamiento se realizó en una RTX 4090; para inferencia en simulación basta con una GPU consumer moderna, aunque no se especifica el mínimo.
- Cabe en GPU consumer: sí, previsiblemente en RTX 4090 y tarjetas similares; no se detalla el umbral exacto.
- Opciones de despliegue: LeRobot 0.7.0 con `jobs/eval_square_policy.sh`, robosuite 1.5.1 y MuJoCo 3.2.7; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: en CPU, mediana de 121 s por episodio con DDPM 100, 31 s con DDIM 10 y 25 s con DDIM 5; no se reportan cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fil-square-dp-v1` (este) | no disponible | no aplica | 40/50 en semilla 1 (67–89 %) | MIT | Hugging Face |
| `fil-square-dp-abs-v1` | no disponible | no aplica | 47/50 en semilla 1 | MIT (según el autor) | Hugging Face |
| Diffusion Policy original (referencia) | no disponible | no aplica | no disponible en esta ficha | MIT (código) | Repositorio público |

La comparación principal es con la variante de acciones absolutas del mismo autor, que supera numéricamente a este modelo pero sin significación estadística (p = 0,092). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Un único seed de entrenamiento; los intervalos de confianza de las tasas de éxito son amplios con 50 episodios por semilla.
- Evaluado exclusivamente en la tarea Square ph, en simulación y con el evaluador del repositorio del proyecto; no hay validación en robot físico.
- El checkpoint se eligió con la semilla 0; la semilla 1 es la única estimación no sesgada.
- DDPM con 100 pasos es lento en CPU; los resultados con DDIM son exploratorios y no forman parte de la evaluación principal.
- El dataset de entrenamiento es privado por restricciones de redistribución de robomimic; debe reconstruirse siguiendo el README del proyecto.
- Riesgo de sobreajuste al entorno simulado y a los estados iniciales de evaluación; no se reportan análisis de sesgos ni de robustez ante perturbaciones.
- Aunque la licencia es MIT, el uso comercial en robótica real requeriría validación adicional fuera del alcance de esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Hsiang-Lin/fil-square-dp-v1
- Repositorio del proyecto: https://github.com/Hsiang-LinC/franka-imitation-learning
- Instrucciones para reproducir los datasets: https://github.com/Hsiang-LinC/franka-imitation-learning#reproduce-the-datasets
- Dataset de entrenamiento (privado): `Hsiang-Lin/square-ph-image84`
- Informe de ejecución: `Hsiang-Lin/fil-square-act-runs`, ruta `runpod/dp-s5lioava3nnb8h`
- Contenedor de software: `ghcr.io/hsiang-linc/franka-il-lerobot-square@sha256:c15771e77b6332985f20a2f1f421cfa6700fce29d37ea739a8d6d7975316aa81`
