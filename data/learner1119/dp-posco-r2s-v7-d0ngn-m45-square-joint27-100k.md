# learner1119/dp-posco-r2s-v7-d0ngn-m45-square-joint27-100k

## Resumen

`learner1119/dp-posco-r2s-v7-d0ngn-m45-square-joint27-100k` es una política de robótica de una sola tarea entrenada con Diffusion Policy sobre el framework LeRobot 0.4.4. El autor es el usuario de Hugging Face `learner1119`, y el modelo forma parte de una "escalera de datos" experimental denominada POSCO v7, orientada a la manipulación de un objeto concreto: un saggar cuadrado (bandeja refractaria) que debe trasladarse con el brazo y la mano derechos hasta una bandeja situada a la derecha.

No es un modelo de lenguaje: es un checkpoint de política visuomotora que mapea observaciones (dos cámaras renderizadas en MuJoCo más el estado articular) a acciones de control articular absolutas. El estado y la acción cubren 27 articulaciones (7 del brazo derecho y 20 de la mano derecha), con horizonte de predicción de 32 pasos y un total de 100.000 pasos de entrenamiento ejecutados en una NVIDIA B200.

Su relevancia es acotada pero clara para la comunidad de aprendizaje por imitación: documenta una receta reproducible (dataset sintético con excursiones etiquetadas, modelo real2sim en MuJoCo, cuantización de estado/acción a [-1, 1] y entrenamiento con AdamW y decaimiento coseno) y publica los pesos junto con las estadísticas de normalización, lo que permite reproducir la inferencia sin acceso al pipeline original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4), 2 observaciones, horizonte 32 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política visuomotora; horizonte de acción de 32 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint `model.pt` en precisión de entrenamiento) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint-<step>/model.pt con pesos y estadísticas) |

## Arquitectura y entrenamiento

El modelo sigue la formulación de Diffusion Policy: una red generativa de difusión que predice secuencias de acciones futuras condicionadas por observaciones visuales y de estado. La configuración declarada incluye 2 observaciones (cámara de cabeza y cámara de muñeca derecha, renders de MuJoCo a resolución 192 x 336), un horizonte de 32 pasos y estado/acción normalizados al rango [-1, 1]. El espacio de acción es `joint27`: 7 articulaciones del brazo derecho más 20 de la mano derecha, expresadas como objetivos articulares absolutos.

El entrenamiento se realizó durante 100.000 pasos con AdamW (learning rate 1e-4, scheduler coseno), tamaño de lote 32 y semilla 42, con checkpoints cada 50.000 pasos, sobre una única NVIDIA B200. Los datos provienen del conjunto `posco_r2s_v7_d0ngn_m45_square_joint27`, que combina 45 disposiciones reales (las que sobrevivieron a los siete conjuntos de la escalera) con 6 excursiones sintéticas de hasta 0,075 rad etiquetadas de forma que la trayectoria retorna al camino base (estilo DART, como en D5), evitando excursiones en la ventana de 0,5 s alrededor de los eventos de cierre y apertura. El simulador es un modelo real2sim de MuJoCo con la pantalla derecha como muro de colisión y un saggar de 400 g.

## Capacidades

- Control visuomotor de una única tarea: llevar el saggar cuadrado con el brazo y la mano derechos hasta la bandeja derecha.
- Predicción de secuencias de acciones articulares absolutas de 27 dimensiones (brazo derecho 7 + mano derecha 20) con horizonte de 32 pasos.
- Condicionamiento multimodal: cámara de cabeza y cámara de muñeca derecha, ambas renderizadas en MuJoCo a 192 x 336.
- Generalización a 45 disposiciones reales de la escena dentro de la tarea entrenada.
- Robustez ante perturbaciones articulares sintéticas de hasta 0,075 rad introducidas mediante etiquetas de retorno al camino base.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, visión general ni capacidades multilingües: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Evaluación de recetas de aumento de datos en imitación: el checkpoint permite medir el efecto de las 6 excursiones DART sobre la tasa de éxito en las 45 disposiciones, comparándolo con los modelos de la misma escalera POSCO v7 sin aumentación.
- Reproducción de experimentos real2sim: al publicarse `model.pt` con pesos y estadísticas, se puede reejecutar la política en el mismo modelo MuJoCo (pantalla derecha como muro, saggar de 400 g) y verificar los resultados del autor sin reentrenar.
- Base para ajuste fino en tareas de manipulación con mano articulada: el espacio `joint27` (brazo de 7 + mano de 20) sirve como inicialización para tareas que compartan morfología y espacio de acción.
- Estudio de normalización de estado/acción: el rango [-1, 1] y las estadísticas embebidas en el checkpoint son un punto de partida para comparar esquemas de escalado en políticas de difusión.
- Benchmark interno de infraestructura: con 100.000 pasos y lote 32 sobre una B200, el modelo sirve para calibrar tiempos de entrenamiento y throughput de Diffusion Policy en LeRobot 0.4.4.
- Docencia y prototipado en robótica: ejemplo autocontenido de pipeline completo (dataset sintético, real2sim, entrenamiento y checkpoint) para cursos de aprendizaje por imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 1,1 GB, lo que da una cota superior aproximada del peso del checkpoint (pesos más estadísticas); la VRAM real depende del número de parámetros de la red de difusión, que no se declara.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200; no se especifica hardware de inferencia.
- GPU de consumo: no disponible. Con un checkpoint de ~1 GB es plausible que quepa en GPU de consumo, pero no hay dato confirmado.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas) y el script de entrenamiento/inferencia `posco_act_task_train.py` citado en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Horizonte / contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-r2s-v7-d0ngn-m45-square-joint27-100k | Diffusion Policy (LeRobot 0.4.4) | no disponible | horizonte 32 | no disponible | Hugging Face, repo de 1,1 GB |
| Otros modelos de la escalera POSCO v7 (D5, etc.) | Diffusion Policy | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Diffusion Policy original (Chi et al.) | Diffusion Policy | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Tarea única: la política está entrenada exclusivamente para trasladar el saggar cuadrado con el brazo y la mano derechos a la bandeja derecha; no generaliza a otros objetos, brazos ni disposiciones fuera de las 45 incluidas.
- Entorno simulado: las observaciones son renders de MuJoCo (modelo real2sim), por lo que el rendimiento en hardware real no está documentado y puede degradarse por diferencias de calibración, iluminación o dinámica.
- Dominio de estado/acción restringido: solo cubre `joint27` (brazo derecho 7 + mano derecha 20); no controla el brazo izquierdo ni la base.
- Datos limitados: 45 disposiciones reales más 6 excursiones sintéticas de hasta 0,075 rad; la cobertura de perturbaciones es pequeña y acotada en magnitud.
- Licencia no disponible: no se declara licencia, por lo que el uso comercial no está autorizado de forma explícita y requiere contactar con el autor.
- Sin métricas publicadas: no hay tasas de éxito, benchmarks ni curvas de entrenamiento en la información disponible, lo que impide evaluar la calidad del checkpoint.
- Riesgo de sobreajuste al simulador: al entrenarse sobre renders de MuJoCo con un modelo real2sim concreto, la transferencia a otros simuladores o a la realidad no está verificada.
- Repositorio sin descargas ni likes y con fecha de creación muy reciente: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0ngn-m45-square-joint27-100k
- Script de entrenamiento citado en la model card: `posco_act_task_train.py` (no se proporciona URL)
- LeRobot 0.4.4: no se proporciona URL en la información disponible
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
