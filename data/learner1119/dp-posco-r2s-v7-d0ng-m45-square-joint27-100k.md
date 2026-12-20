# learner1119/dp-posco-r2s-v7-d0ng-m45-square-joint27-100k

## Resumen

`learner1119/dp-posco-r2s-v7-d0ng-m45-square-joint27-100k` es una política de imitación de una sola tarea entrenada con Diffusion Policy sobre la librería LeRobot 0.4.4. El modelo aprende a manipular un saggar cuadrado (400 g) llevándolo con el brazo y la mano derechos hasta la bandeja derecha, en un entorno simulado en MuJoCo que actúa como gemelo digital de un montaje real (real2sim). El autor lo publica bajo el identificador `learner1119` y el repositorio ocupa 1,1 GB, lo que corresponde a los pesos del checkpoint junto con las estadísticas de normalización.

No es un modelo de lenguaje ni un modelo fundacional multimodal: es un controlador de robótica que mapea observaciones (imágenes de cámara de cabeza y muñeca derecha más estado articular) a objetivos absolutos de articulación. La acción tiene 27 dimensiones: 7 del brazo derecho y 20 de la mano derecha. El horizonte de predicción es de 32 pasos y las imágenes se procesan a 192 x 336 píxeles.

Su relevancia es acotada pero clara para quien trabaje en manipulación robótica: documenta un pipeline completo de entrenamiento real2sim con currículo de datos (la "escalera v7" del conjunto POSCO), 45 layouts reales y 100.000 pasos de entrenamiento en una NVIDIA B200 con semilla 42. Sirve como referencia reproducible de Diffusion Policy aplicada a una tarea de pick-and-place con mano articulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (horizonte de predicción de 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch) en `checkpoint-<step>/model.pt`, con pesos y estadísticas |

## Arquitectura y entrenamiento

El modelo sigue el esquema Diffusion Policy implementado en LeRobot 0.4.4: una política generativa que produce trayectorias de acción mediante difusión condicionada por observaciones. Recibe dos observaciones (cámara de cabeza y cámara de muñeca derecha, renderizadas en MuJoCo) y el estado articular, todo normalizado al rango [-1, 1], y emite objetivos absolutos de articulación de 27 dimensiones con un horizonte de 32 pasos. Las imágenes de entrada tienen resolución 192 x 336.

El entrenamiento se realizó durante 100.000 pasos con AdamW, tasa de aprendizaje 1e-4 con decaimiento coseno, batch de 32 y semilla 42, guardando un checkpoint cada 50.000 pasos en una única NVIDIA B200. Los datos provienen del conjunto `posco_r2s_v7_d0ng_m45_square_joint27`, que combina D0N con un componente GRP de DG (sigma 0,15 rad, escala temporal de 1 s, banda cercana de 2,5 a 0,5 s antes del cierre, con anclas desplazadas a la línea temporal de D0N) y 45 layouts reales que se conservaron en los siete conjuntos de la escalera. El simulador MuJoCo modela el saggar de 400 g y trata la pantalla derecha como pared de colisión. No se documenta el número de demostraciones ni el total de transiciones.

## Capacidades

- Control de manipulación de una sola tarea: transportar un saggar cuadrado con brazo y mano derechos hasta la bandeja derecha.
- Predicción de trayectorias de acción de 27 dimensiones (7 articulaciones de brazo más 20 de mano) como objetivos absolutos de articulación.
- Condicionamiento multimodal por visión: cámara de cabeza y cámara de muñeca derecha a 192 x 336.
- Horizonte de planificación de 32 pasos con normalización de estado y acción a [-1, 1].
- Integración con el ecosistema LeRobot 0.4.4 para carga, evaluación y despliegue.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Transferencia real2sim de una tarea de pick-and-place: el modelo se entrena sobre renders de MuJoCo con el saggar de 400 g y la pared de colisión de la pantalla derecha, y se evalúa después en el montaje físico para medir la brecha sim-to-real en una tarea acotada.
- Generación de datos sintéticos de manipulación: al ser una política entrenada sobre 45 layouts reales, puede ejecutarse en bucle en el simulador para producir trayectorias adicionales y ampliar el conjunto de entrenamiento de la escalera POSCO v7.
- Evaluación comparativa de currículos de datos: el identificador refleja la variante D0NG (D0N más GRP de DG con sigma 0,15 rad y escala de 1 s), por lo que sirve para comparar frente a otras variantes de la escalera manteniendo arquitectura y presupuesto de entrenamiento constantes.
- Control de mano articulada de 20 grados de libertad: las 20 dimensiones de mano dentro del vector de 27 permiten estudiar el cierre y la sujeción del saggar con una banda temporal concreta (2,5 a 0,5 s antes del cierre).
- Referencia reproducible de entrenamiento: semilla fija (42), hiperparámetros explícitos y checkpoints cada 50.000 pasos permiten reproducir el entrenamiento en una sola GPU de gama alta.
- Prototipado de políticas de imitación en investigación académica: Diffusion Policy con horizonte 32 y observaciones duales de cámara es una configuración estándar para validar pipelines de LeRobot antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,1 GB, lo que da una cota superior del espacio en disco de los pesos, pero no se especifica el desglose entre pesos y estadísticas.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200 durante 100.000 pasos. Para inferencia no se documentan requisitos; por el tamaño del repositorio (1,1 GB) es razonable esperar que quepa en GPU de consumo, aunque no hay confirmación del autor.
- Cabe en consumer GPU: no disponible de forma explícita.
- Opciones de despliegue: LeRobot 0.4.4 (`posco_act_task_train.py` como script de entrenamiento asociado) y MuJoCo para el entorno simulado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-r2s-v7-d0ng-m45-square-joint27-100k | Diffusion Policy (LeRobot 0.4.4) | no disponible | horizonte 32 pasos | no disponible | Hugging Face, 0 descargas |
| Otras variantes de la escalera POSCO v7 | Diffusion Policy | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Diffusion Policy original (Chi et al.) | Diffusion Policy | no disponible | no disponible | no disponible | paper público; no se aportan datos comparativos |

No se dispone de métricas de rendimiento ni de especificaciones de parámetros de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otros objetos, bandejas ni configuraciones de brazo distintas de las entrenadas.
- Dependencia fuerte del simulador: las observaciones son renders de MuJoCo con un modelo real2sim concreto (saggar de 400 g, pantalla derecha como pared de colisión); el rendimiento en el mundo real no está cuantificado.
- Licencia no especificada: no se indica licencia en la model card ni en los metadatos, por lo que el uso comercial queda sin autorización explícita.
- Cero descargas y cero likes: no hay evidencia pública de validación externa ni de reproducibilidad por terceros.
- Sin datos de parámetros, VRAM, latencia ni benchmarks: cualquier estimación de coste de despliegue es especulativa.
- El conjunto de datos se limita a 45 layouts reales, lo que restringe la cobertura de variaciones de posición y orientación del saggar.
- Riesgo de sobreajuste al currículo D0NG concreto (sigma 0,15 rad, escala 1 s, banda 2,5-0,5 s antes del cierre); no se documenta ablación frente a otras variantes.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, razonamiento ni multilingüismo.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0ng-m45-square-joint27-100k
- Script de entrenamiento citado en la model card: `posco_act_task_train.py` (no se proporciona URL)
- LeRobot 0.4.4: no se proporciona URL en la información disponible
- MuJoCo: no se proporciona URL en la información disponible
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
