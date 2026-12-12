# appssy3/connectailab-rl-solo-build-H-v4-Humanoid

## Resumen

connectailab-rl-solo-build-H-v4-Humanoid es una política de control continuo entrenada con aprendizaje por refuerzo (PPO) sobre el entorno Humanoid-v5 de MuJoCo. No es un modelo de lenguaje: es un agente que aprende a caminar bípedamente y que se distribuye como pesos de red neuronal en PyTorch. Lo publica el autor `appssy3` en el marco del proyecto divulgativo CONNECT AI LAB / SOLO BUILD-H, orientado a enseñar entrenamiento por refuerzo paso a paso.

El modelo representa la cuarta iteración de una saga (v1 a v4) en la que el autor ha ido ajustando la función de recompensa para pasar de una política que solo se mantenía en pie a una que realiza una marcha cruzada natural. Según la model card, se entrenó sobre unos 1,5 millones de pasos acumulados y alcanza una velocidad media de avance de 1,19 m/s, equivalente a unos 5,2 km/h.

Su relevancia es fundamentalmente didáctica y de referencia: sirve como ejemplo reproducible de un pipeline PPO con recompensas personalizadas para un entorno de control continuo de alta dimensionalidad (observaciones y acciones del humanoides de MuJoCo). No está pensado como componente de producción ni como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política entrenada con PPO (aprendizaje por refuerzo); topología exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch sin cuantizar) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`pytorch` como librería; safetensors/pickle no confirmado) |

## Arquitectura y entrenamiento

La política se entrena con Proximal Policy Optimization (PPO) sobre el entorno `Humanoid-v5` de MuJoCo, un problema clásico de control continuo con un cuerpo humanoide articulado. La model card no detalla la topología de la red (número de capas, unidades, activaciones) ni el tamaño del espacio de observación/acción, por lo que esos datos figuran como no disponibles. El artefacto publicado es la política entrenada, no un modelo generativo.

La innovación declarada está en el diseño de la recompensa: frente a las versiones v1 y v2, que se limitaban a mantenerse erguidas, la v4 aplica una recompensa de avance multiplicada por cuatro, una reducción del 80 % en la penalización de par (torque) y una recompensa de ritmo con objetivo de 1,5 m/s. Según la propia card, esto produce una marcha cruzada natural con ampliación de zancada. No se documentan detalles sobre inicialización, número de entornos paralelos, hiperparámetros de PPO ni semillas.

## Capacidades

- Control continuo de un humanoide bípedo en MuJoCo: genera acciones articulares para caminar hacia delante.
- Marcha cruzada natural con zancada ampliada (estado "Natural Walker" según el autor).
- Velocidad media de avance de 1,19 m/s y pico de supervivencia de 130 pasos.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües, de visión, audio ni generación de texto.
- No incorpora modo de razonamiento ni etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el modelo como referencia resuelta para explicar el ciclo entrenamiento-evaluación de PPO sobre Humanoid-v5 y comparar curvas de aprendizaje entre versiones.
- Estudio de diseño de recompensas: analizar cómo el cambio de pesos (avance x4, penalización de par -80 %, recompensa de ritmo) transforma una política estática en una marcha dinámica.
- Reproducción de experimentos: cargar los pesos en PyTorch y ejecutar rollouts en MuJoCo para medir velocidad, recompensa y supervivencia de forma independiente.
- Base para ajuste fino o continuación del entrenamiento: partir de esta política como inicialización en lugar de empezar desde cero, reduciendo el coste de cómputo.
- Evaluación comparativa de entornos: emplear el agente como línea base frente a otras políticas sobre Humanoid-v5 en pruebas de robustez o perturbaciones.
- Material de divulgación: integrar los replays del modelo en vídeos o tutoriales del proyecto SOLO BUILD-H para ilustrar el progreso v1-v4.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Velocidad media de avance | 1,19 m/s |
| Recompensa media personalizada | 1016,9 |
| Pasos de supervivencia medios | 109,0 pasos |
| Pasos de supervivencia máximos | 130,0 pasos |
| Entorno | Humanoid-v5 (MuJoCo) |

Progresión declarada entre versiones:

| Version | Pasos acumulados | Velocidad media |
|---|---|---|
| v1 | 100.000 | 0,20 m/s |
| v2 | 400.000 | 0,35 m/s |
| v3 | 1.000.000 | 0,85 m/s |
| v4 | 1.500.000 | 1,19 m/s |

No se han publicado comparaciones con otras políticas de referencia (por ejemplo, PPO estándar de Stable-Baselines3) en la información disponible.

## Requisitos de hardware

- VRAM estimada: mínima; al tratarse de una política de control de pequeño tamaño (no se publica el número de parámetros), es probable que quepa en cualquier GPU consumer, aunque el dato exacto no está disponible.
- GPU recomendadas: no disponible; para inferencia basta con CPU en la mayoría de casos, y para reentrenamiento se recomienda una GPU con soporte CUDA (RTX 3060 o superior) por la carga de simulación MuJoCo.
- GPU consumer: presumiblemente compatible con cualquier GPU moderna; sin confirmación oficial.
- Despliegue: PyTorch para carga de pesos y MuJoCo para la simulación del entorno; no aplican vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Velocidad media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-solo-build-H-v4-Humanoid | Política PPO | Humanoid-v5 | 1,19 m/s | no disponible | Hugging Face |
| Política PPO de referencia (Stable-Baselines3) | Política PPO | Humanoid-v5 | no disponible en la información | MIT (SB3) | GitHub |
| Políticas de la literatura (p. ej. SAC/TD3 sobre Humanoid) | Política RL | Humanoid-v5 | no disponible en la información | variable | Papers/repos |

No se dispone de datos de rendimiento de alternativas en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Resultados no verificados: las métricas de la model card están marcadas como `verified: false`; deben tomarse como declaraciones del autor.
- Especificidad del entorno: la política está entrenada para Humanoid-v5 de MuJoCo; no se garantiza su transferencia a otros simuladores o a un robot físico.
- Falta de documentación técnica: no se detallan arquitectura de red, hiperparámetros de PPO, semillas ni composición del entrenamiento, lo que dificulta la reproducibilidad.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier uso en producción.
- Sesgos y alucinación: no aplican en el sentido de un modelo de lenguaje, pero sí existe riesgo de sobreajuste al entorno de entrenamiento y de comportamientos frágiles ante perturbaciones no vistas.
- Sin soporte de idioma ni de contexto: no es un modelo de texto; cualquier expectativa de generación de lenguaje es inaplicable.
- Proyecto divulgativo: el modelo forma parte de una serie didáctica, no de un producto validado para aplicaciones críticas.

## Enlaces

- Hugging Face: https://huggingface.co/appssy3/connectailab-rl-solo-build-H-v4-Humanoid
- Replay de la marcha: https://huggingface.co/appssy3/connectailab-rl-solo-build-H-v4-Humanoid/resolve/main/replay.mp4
- Hub del desarrollador (SOLO BUILD-H): https://appssy3-art.github.io/solo-build-studio/
- Canal de YouTube: https://www.youtube.com/@solobuild.studio
