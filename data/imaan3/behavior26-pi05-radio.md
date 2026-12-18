# imaan3/behavior26-pi05-radio

## Resumen

behavior26-pi05-radio es un checkpoint de política robótica basado en π₀.₅ (pi0.5) de openpi, desarrollado por Imaan Soltanalipour y Jeffrey Le (sin afiliación institucional) para la tarea única `turning_on_radio` del robot Galaxea R1Pro, presentado al 2026 BEHAVIOR-1K Challenge en la categoría estándar. Se trata de un modelo visión-lenguaje-acción (VLA) que combina un backbone de visión-lenguaje con un experto de acciones entrenado mediante flow matching para generar trayectorias motoras a partir de observaciones visuales y un prompt textual (el nombre de la tarea).

El modelo parte del checkpoint `pi05_b1k` liberado por los organizadores del reto y se ajusta finamente durante 6.000 pasos (batch 32, semilla 42) sobre las 200 demostraciones de `turning_on_radio` del conjunto del challenge, manteniendo congelado el backbone visión-lenguaje. La contribución técnica principal es una cabeza auxiliar de progreso (una capa lineal sobre los tokens medios del experto de acciones, entrenada con entropía cruzada binaria contra una etiqueta de progreso de objetivo, con peso λ = 0,15), que no se utiliza en inferencia.

Su relevancia es limitada y muy específica: es un artefacto de competición para una única tarea robótica, con una tasa de éxito del 45 % en las instancias públicas de test (9/20), y el propio autor documenta que la cabeza de progreso no aportó una mejora medible frente al control sin ella. El repositorio ocupa 6,2 GB y requiere el fork parcheado de openpi del autor para cargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA π₀.₅ (openpi): backbone vision-lenguaje tipo PaliGemma + experto de acciones con decodificador de flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato orbax, entrenados/inferidos en bfloat16) |
| Idiomas soportados | no disponible (el prompt es el nombre de la tarea en inglés: `turning_on_radio`) |
| Licencia | Gemma Terms of Use (derivado de PaliGemma); código del autor MIT, openpi Apache-2.0 |
| Formato de pesos | orbax (`params/` únicamente, sin estado del optimizador); imagen Docker `wimaan3/behavior26-policy:armB-5999` |
| Tamano del repositorio | 6,2 GB |
| Tarea | `turning_on_radio` (robot Galaxea R1Pro, BEHAVIOR-1K) |
| Libreria | openpi (requiere fork parcheado del autor) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π₀.₅ de openpi: un backbone de visión-lenguaje (derivado de PaliGemma, de ahí la licencia Gemma) que procesa observaciones visuales y el prompt textual, acoplado a un experto de acciones que genera comandos motores mediante un decodificador de flow matching. Sobre esa base, el autor añade una cabeza auxiliar de progreso: una capa lineal aplicada sobre el promedio (mean-pooling) de los tokens del experto de acciones, entrenada con entropía cruzada binaria frente a una etiqueta de progreso de objetivo con peso de pérdida λ = 0,15. Esta cabeza solo interviene durante el entrenamiento; en inferencia las acciones provienen del decodificador de flow matching sin modificar.

El ajuste fino se realizó durante 6.000 pasos con batch 32 y semilla 42 sobre las 200 demostraciones de `turning_on_radio` del dataset del challenge, con el backbone visión-lenguaje congelado (configuración `pi05_b1k_frozen_vlm_progress`). Las estadísticas de normalización son las del checkpoint original (`assets/turning_on_radio/norm_stats.json`). No se dispone de información sobre el número total de tokens de entrenamiento del modelo base ni sobre la composición del dataset original de π₀.₅.

## Capacidades

- Generación de acciones robóticas (política motora) para el robot Galaxea R1Pro en la tarea `turning_on_radio`.
- Condicionamiento por prompt textual: la instrucción es el nombre de la tarea (`turning_on_radio`).
- Percepción visual integrada mediante el backbone visión-lenguaje de π₀.₅.
- Decodificación de trayectorias mediante flow matching.
- Cabeza auxiliar de estimación de progreso de objetivo (solo en entrenamiento; no se usa en inferencia).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes ni generación de texto o código.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación en el BEHAVIOR-1K Challenge: el modelo se sirve en el puerto 8000 mediante `scripts/b1k/serve_b1k.py` y se conecta al evaluador oficial del challenge para medir la tasa de éxito en la tarea `turning_on_radio`.
- Reproducción de resultados de competición: permite replicar la entrada enviada (9/20 en las instancias públicas 301–320) usando la imagen Docker `wimaan3/behavior26-policy:armB-5999` con `docker run --gpus all -p 8000:8000`.
- Investigación en aprendizaje por imitación con VLA: sirve como punto de partida para estudiar ajuste fino con backbone congelado sobre pocas demostraciones (200 episodios) en tareas de manipulación de largo horizonte.
- Estudio de cabezas auxiliares de progreso: el diseño de la cabeza lineal sobre tokens del experto de acciones puede reutilizarse como línea base para experimentos de predicción de progreso en políticas robóticas.
- Despliegue en robot real o simulado Galaxea R1Pro: el servidor openpi expone la política por red, lo que permite integrarla con el entorno de simulación BEHAVIOR-1K o con el stack del robot.
- Referencia para comparativas A/B: el par de checkpoints (con y sin cabeza de progreso) documentado en el informe técnico permite reproducir el análisis estadístico de significancia (diferencia emparejada +0,019, IC 95 % [−0,091, +0,128], p = 0,73).

## Benchmarks y rendimiento

| Evaluación | Éxitos |
|---|---|
| Instancias públicas de test 301–320, 1 rollout cada una (entrada enviada) | 9 / 20 (45 %) |
| Instancias de entrenamiento 10–36, 4 rollouts cada una | 40 / 108 (37,0 %) |
| Mismo ajuste fino sin cabeza de progreso (control), instancias 10–36 | 38 / 108 (35,2 %) |

La diferencia A/B emparejada es de +0,019 (IC 95 % [−0,091, +0,128], p = 0,73), por lo que la cabeza de progreso no produjo una diferencia medible en esta tarea. El control también obtuvo 9/20 en 301–320. Solo se intentó una de las 100 tareas del challenge, de modo que la puntuación global del challenge es aproximadamente 0,0045.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB de memoria de GPU.
- GPU recomendadas: cualquier GPU con soporte de bfloat16 (Ampere o posterior); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs con soporte bfloat16 y al menos ~6 GB de VRAM (por ejemplo, RTX 30/40 series); no se detallan modelos concretos.
- Opciones de despliegue: servidor openpi (`scripts/b1k/serve_b1k.py`) sobre el fork parcheado de openpi en el commit `0cc8e355f7bac0976db1cc3139b1ff0379feea60`, o imagen Docker `wimaan3/behavior26-policy:armB-5999@sha256:84f7bd76d2edc28eeb88c4a16dd119d7c6fd3d5de55d77b85a46bd3ba904a73e`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Resultado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| behavior26-pi05-radio | VLA π₀.₅ fine-tuned | `turning_on_radio` (R1Pro) | 9/20 en test público 301–320; 40/108 en train 10–36 | Gemma Terms of Use | Hugging Face + Docker |
| Checkpoint `pi05_b1k` de los organizadores | VLA π₀.₅ base | Múltiples tareas BEHAVIOR-1K | no disponible | Gemma Terms of Use (derivado de PaliGemma) | Liberado por los organizadores del challenge |
| Control sin cabeza de progreso | VLA π₀.₅ fine-tuned | `turning_on_radio` (R1Pro) | 9/20 en test público; 38/108 en train 10–36 | Gemma Terms of Use | Reproducible desde el repo del autor |

No se dispone de datos de otros modelos competidores del challenge para comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (`turning_on_radio`) y un único robot (Galaxea R1Pro); no generaliza a otras tareas del challenge.
- La tasa de éxito es baja (45 % en test público, 37 % en instancias de entrenamiento), insuficiente para uso en producción.
- La cabeza de progreso añadida no mostró mejora estadísticamente significativa frente al control (p = 0,73).
- Requiere un fork parcheado de openpi, porque los pesos incluyen parámetros de la cabeza de progreso que el openpi estándar no reconoce; sin el parche la carga falla.
- Los pesos son un derivado de Gemma y están sujetos a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; el uso comercial está condicionado por dichos términos.
- Riesgo de alucinación en el sentido de acciones incorrectas o inseguras: no se documentan mecanismos de seguridad ni de parada de emergencia.
- No se dispone de información sobre sesgos, cobertura idiomática ni comportamiento fuera de la distribución de las demostraciones de entrenamiento.
- Solo se intentó 1 de las 100 tareas del challenge, con una puntuación global estimada de ~0,0045.
- El repositorio pesa 6,2 GB y solo contiene `params/`; no incluye estado del optimizador ni logs de entrenamiento en Hugging Face (estos están en el repositorio de GitHub).

## Enlaces

- Hugging Face: https://huggingface.co/imaan3/behavior26-pi05-radio
- Código, configuraciones y logs de entrenamiento: https://github.com/wimaan3/behavior26
- Informe técnico: `report/behavior26_report.pdf` en el repositorio de GitHub
- Imagen Docker: `wimaan3/behavior26-policy:armB-5999@sha256:84f7bd76d2edc28eeb88c4a16dd119d7c6fd3d5de55d77b85a46bd3ba904a73e`
- openpi (framework): https://github.com/wensi-ai/openpi (commit `0cc8e355f7bac0976db1cc3139b1ff0379feea60`)
- BEHAVIOR-1K Challenge 2026: https://behavior.stanford.edu/challenge/index.html
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
