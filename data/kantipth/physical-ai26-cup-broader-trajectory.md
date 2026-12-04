# kantipTH/physical-ai26-cup-broader-trajectory

## Resumen

`physical-ai26-cup-broader-trajectory` es un checkpoint de política robótica publicado por kantipTH (Kan Tippayamontri) como proyecto del curso Physical AI. No es un modelo de lenguaje ni un transformer generativo: es un regresor de trayectorias basado en regresión ridge que controla un brazo Franka Panda para la tarea de apilar vasos. A partir de dos centroides de vaso extraídos de la imagen de la cámara de muñeca y del ángulo medido de la séptima articulación, predice una secuencia de 595 pasos con siete objetivos de brazo y un comando de pinza.

El modelo se entrenó sobre 26 demostraciones guionizadas del dataset `kantipTH/physical-ai26-cup-broader` mediante aprendizaje por imitación. La política mantiene la pose inicial del brazo durante 30 pasos de control antes de planificar la trayectoria, que después ejecuta en bucle abierto. En el evaluador público del curso con semilla 42 apiló 19 de 24 vasos, con 9/10 dentro de la cobertura de poses verificada y 10/14 fuera de ella.

Su relevancia es acotada y experimental: sirve como referencia reproducible de un pipeline de imitación de bajo coste (sin redes profundas, sin RL) y como ejemplo de hasta dónde llega un controlador de lazo abierto con una parametrización mínima. El repositorio ocupa 0,0 GB y declara 28.592 parámetros en safetensors, coherente con la naturaleza lineal del ajuste.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión ridge sobre características de imagen (centroides de vaso) y ángulo articular; salida de trayectoria de 595 pasos |
| Parametros totales | 28.592 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; horizonte de planificación de 595 pasos de control) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión original) |
| Idiomas soportados | Inglés (documentación y etiquetas); la tarea no es lingüística |
| Licencia | No disponible |
| Formato de pesos | safetensors (cinco ficheros de checkpoint que deben mantenerse juntos) |

## Arquitectura y entrenamiento

La política no usa una red neuronal profunda. Ajusta una regresión ridge que mapea un vector de entrada reducido (dos centroides de vaso obtenidos de la imagen nativa de la cámara de muñeca y el ángulo medido de la séptima articulación) a una secuencia fija de 595 pasos que contiene siete objetivos de brazo y un comando de pinza. Antes de emitir la planificación, el controlador mantiene la pose inicial durante 30 pasos de control, lo que da tiempo a estabilizar la observación.

El entrenamiento se realizó por aprendizaje por imitación sobre 26 demostraciones guionizadas del dataset `kantipTH/physical-ai26-cup-broader`. No se documenta el número de tokens ni una composición de dataset en el sentido habitual, ni se menciona RLHF, DPO ni ninguna fase de ajuste por refuerzo. La innovación técnica destacable es la simplicidad: reducir la percepción a dos centroides y un ángulo, y la acción a una trayectoria predecida de lazo abierto, lo que abarata el entrenamiento pero limita la robustez ante variaciones de calibración, iluminación o cronología de las demostraciones.

## Capacidades

- Predicción de trayectorias de brazo de 7 grados de libertad más comando de pinza para apilar vasos.
- Percepción mínima basada en dos centroides de vaso extraídos de la imagen de muñeca.
- Uso del ángulo de la séptima articulación como señal de estado.
- Retención de pose inicial durante 30 pasos de control antes de planificar.
- Ejecución en lazo abierto de una secuencia de 595 pasos.
- Integración con el simulador anfitrión del fork del curso mediante el tipo de política `lerobot-cuptrajectory`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de resultados del curso Physical AI: cargar el checkpoint con el fork indicado y ejecutar `scripts/rollout.py` con semilla 42 para verificar los 19/24 vasos apilados y comparar con la variante estrecha (5/24).
- Línea base de imitación de bajo coste: usar la regresión ridge como referencia mínima frente a políticas neuronales en tareas de manipulación con pocas demostraciones.
- Estudio de sensibilidad a la cobertura de poses: comparar el rendimiento 9/10 dentro de la cobertura verificada frente al 10/14 fuera de ella para caracterizar el dominio de validez.
- Docencia de robótica de manipulación: ilustrar el ciclo percepción mínima, planificación de trayectoria y ejecución en lazo abierto con un brazo Franka Panda simulado.
- Pruebas de integración de políticas en LeRobot: validar el registro de un tipo de política personalizado (`lerobot-cuptrajectory`) en el ecosistema lerobot.
- Análisis de fallos en lazo abierto: reproducir los casos en que la trayectoria falla en el agarre o libera un vaso inclinado para documentar los modos de error.
- Evaluación comparativa de datasets: contrastar el dataset ampliado `physical-ai26-cup-broader` con la colección original más estrecha usando la misma arquitectura.

## Benchmarks y rendimiento

| Evaluador | Métrica | Resultado |
|---|---|---|
| Evaluador público del curso, semilla 42 | Vasos apilados | 19/24 |
| Evaluador público del curso, semilla 42 | Dentro de cobertura de poses verificada | 9/10 |
| Evaluador público del curso, semilla 42 | Fuera de cobertura de poses verificada | 10/14 |
| Misma arquitectura, dataset original más estrecho | Vasos apilados | 5/24 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 28.592 parámetros el checkpoint cabe holgadamente en cualquier GPU, pero el coste real lo determina el simulador anfitrión, no el modelo.
- GPU recomendadas: el comando de evaluación del autor usa `--device cuda`; una GPU consumer moderna (RTX 3060 o superior) es suficiente para el simulador en modo headless.
- Cabe en GPU consumer: sí, con cualquier GPU con soporte CUDA; el cuello de botella es el renderizado del simulador con cámaras habilitadas.
- Opciones de despliegue: simulador del fork del curso con LeRobot y el tipo de política `lerobot-cuptrajectory`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el autor reporta 3 entornos en paralelo (`--num_envs 3`) y 24 rondas de evaluación, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| physical-ai26-cup-broader-trajectory | Regresión ridge para trayectorias | 28.592 | 595 pasos de control | No disponible | Hugging Face, 0 descargas |
| Variante con dataset estrecho (misma arquitectura) | Regresión ridge para trayectorias | No disponible | 595 pasos de control | No disponible | Referenciada en la model card, 5/24 vasos |
| Políticas neuronales de imitación en LeRobot (p. ej. ACT, Diffusion Policy) | Redes profundas de imitación | No disponible en esta ficha | No disponible | No disponible | Ecosistema lerobot |

No se dispone de datos de benchmarks comparables con políticas neuronales estándar en la información proporcionada; la única comparación cuantitativa publicada es frente a la variante entrenada con el dataset estrecho.

## Limitaciones y advertencias

- Asume un vaso azul y un vaso rosa; no generaliza a otras combinaciones de color u objetos.
- Requiere calibración de cámara fija y una cronología de demostraciones alineada.
- La trayectoria es de lazo abierto: puede fallar un agarre o liberar un vaso inclinado sin corregir.
- El rendimiento cae fuera de la cobertura de poses verificada (10/14 frente a 9/10).
- Entrenada con solo 26 demostraciones guionizadas, lo que limita la variabilidad cubierta.
- Solo documentada en inglés y sin licencia declarada; el uso comercial no está autorizado explícitamente y debe consultarse con el autor.
- Repositorio con 0 descargas y 0 likes: sin validación externa independiente.
- Los cinco ficheros del checkpoint deben mantenerse juntos; el modelo depende de una revisión concreta (`cd9993144a711d4f2da3bc4afcff51d4911301b3`).
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí de planificar trayectorias inválidas ante observaciones fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kantipTH/physical-ai26-cup-broader-trajectory
- Dataset de entrenamiento: https://huggingface.co/datasets/kantipTH/physical-ai26-cup-broader
- Fork del proyecto del curso: https://github.com/kantippayamontri/physical-ai26-course-project/tree/19d4862c92d734a5ca9296309241613f907d663e
- Script de política: `scripts/cup_trajectory.py` (en el fork anterior)
- Script de evaluación: `scripts/rollout.py` (en el fork anterior)
