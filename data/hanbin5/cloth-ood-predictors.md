# hanbin5/cloth-ood-predictors

## Resumen

`hanbin5/cloth-ood-predictors` es un archivo de pesos y registros de entrenamiento de predictores DINO-WM (world models basados en representaciones DINOv2) evaluados bajo distribuciones fuera de dominio (*out-of-distribution*, OOD) en el banco de simulación Cloth Move de ACWM-Phys. Lo publica el usuario hanbin5 y no es un modelo de lenguaje conversacional, sino una colección de checkpoints y logs de experimentos de dinámica de telas: el predictor se entrena con un rango de tamaños de tela y se prueba con tamaños fuera de ese rango para estudiar su generalización.

Los experimentos cubren varias variantes: *few-shot* OOD con k = 1, 2, 4, 8, 16, 25 episodios de los tamaños nuevos añadidos al entrenamiento (`ood_kshot`), entrenamiento con telas más pequeñas o más grandes y su control (`ood_small`, `ood_large`), distintos objetivos de predicción —absoluto, diferencia, transporte y transporte con penalización (`predparam`)— y la sustitución del predictor ViT por un operador neuronal de Fourier o por convoluciones locales (`predfno`). También se incluyen pruebas pequeñas solo con logs sobre PhyWorld.

Su relevancia es metodológica: ofrece un conjunto reproducible (con `SHA256SUMS` de verificación) para analizar hasta qué punto un world model aprendido en un rango de geometrías transfiere a otras, qué cantidad de datos OOD compensa el salto y cómo cambia el resultado según el objetivo de predicción o la familia de predictor. El repositorio ocupa aproximadamente 1.0 GB y no incluye los *token caches*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model DINO-WM: encoder de latentes DINOv2 y predictor ViT autoregresivo (variantes con operador neuronal de Fourier y convolución local en `predfno`) |
| Parametros totales | No disponibles |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto de lenguaje; el horizonte de predicción viene definido por las ventanas de los experimentos y no se detalla) |
| Tipos de cuantizacion | No disponibles; se distribuyen pesos del último epoch sin cuantizar |
| Idiomas soportados | No aplica (modelo de visión y dinámica, sin capacidad de lenguaje) |
| Licencia | No disponible en el repositorio; el código base DINO-WM es MIT y los datos ACWM-Phys y PhyWorld son CC BY 4.0 |
| Formato de pesos | Checkpoints de framework de deep learning (no se indica formato concreto; no se menciona safetensors ni GGUF) |

## Arquitectura y entrenamiento

La base es DINO-WM (Zhou et al.), un world model que codifica observaciones visuales con representaciones latentes congeladas de DINOv2 y aprende un predictor en ese espacio latente que anticipa estados futuros a partir de estados pasados y de las acciones correspondientes. Sobre esta base, los experimentos publicados contrastan tres diseños de predictor: la ViT por defecto, un operador neuronal de Fourier y una convolución local, así como cuatro formulaciones de salida: estado absoluto, diferencia entre estados, transporte y transporte con penalización.

Los datos de entrenamiento y evaluación proceden de Cloth Move (conjunto de simulación de manipulación de telas de ACWM-Phys, campaña de octubre y noviembre de 2026) y, en menor medida, de PhyWorld. El diseño experimental contrapone un rango de tamaños de tela al entrenamiento frente a tamaños fuera de ese rango, con un eje de *few-shot* (k = 1, 2, 4, 8, 16, 25, algunos con segunda semilla) y un eje de desplazamiento de dominio (`ood_small`, `ood_large` con su control). No se informa del número de tokens o épocas, de la composición exacta del conjunto ni de si se empleó alguna forma de ajuste por preferencias; tampoco se describe decodificación especulativa ni atención lineal.

## Capacidades

- Predicción de estados futuros de una tela deformable a partir de observaciones visuales y acciones, en el espacio latente de DINO-WM.
- Evaluación de generalización OOD a tamaños de tela no vistos, con barrido de datos adicionales (*few-shot*) desde 1 hasta 25 episodios.
- Comparación de objetivos de predicción: absoluto, diferencia, transporte y transporte con penalización (`predparam`).
- Comparación de familias de predictor: ViT, operador neuronal de Fourier y convolución local (`predfno`, con epochs 5 y 10 conservados aparte del último).
- Experimentos auxiliares sobre PhyWorld (transporte con inercia, campo de PhyWorld, predictor ortogonal), únicamente con logs.
- Capacidad de lenguaje: no aplica. Tool calling, function calling, razonamiento multi-paso y modo *thinking*: no disponibles, el modelo no es de lenguaje.
- Capacidades multilingües: no aplica.

## Casos de uso

- Estudio de generalización de world models: reutilizar los checkpoints de `runs/ood/kshot` para trazar la curva de rendimiento frente a k = 1, 2, 4, 8, 16, 25 episodios OOD y determinar cuántos ejemplos nuevos son necesarios antes de que el predictor deje de degradarse.
- Diagnóstico de dominio en datos de simulación: comparar `ood_small` y `ood_large` con su control para aislar si la caída de error proviene del cambio de escala de la tela o de la reducción de diversidad de entrenamiento.
- Selección de objetivo de predicción: comparar los checkpoints de `predparam` para decidir si conviene predecir estado absoluto, diferencia, transporte o transporte penalizado en una tarea de manipulación de tela.
- Arquitectura de predictor en backends de simulación: evaluar los checkpoints de `predfno` (ViT frente a FNO y convolución local) como base para un modelo de dinámica de bajo coste en tareas textiles.
- Reproducción y verificación: usar `SHA256SUMS` para comprobar la integridad de los 1.0 GB de pesos y logs antes de reiniciar experimentos con el fork de DINO-WM indicado en la model card.
- Planificación con modelos de mundo en robótica textil: los checkpoints, entrenados sobre negociaciones de telas, sirven como componente de dinámica en un bucle de planificación por rollouts en simulación.
- Línea base para experimentos propios: constituyen una referencia de resultados OOD publicada y trazable, útil para comparar nuevos diseños de predictor sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe únicamente la estructura de directorios y las condiciones de los experimentos, sin cifras de error, métricas ni comparaciones numéricas; en el repositorio se mencionan epochs concretos solo para los checkpoints de `predfno` (5 y 10, además del último).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño exacto de los parámetros no figura en la información proporcionada y el repo de 1.0 GB agrupa pesos de múltiples ejecuciones, no un único checkpoint.
- GPU recomendadas: no disponibles. Al estar basados en DINOv2 y ViT, requieren GPU con soporte para operaciones de transformer visual; no se indican modelos concretos.
- Cabe en GPU de consumo: no se especifica; no puede determinarse sin conocer el número de parámetros del predictor y del encoder.
- Opciones de despliegue: no se ha documentado despliegue con vLLM, llama.cpp, Ollama ni TGI. El código de referencia es DINO-WM (MIT) y su fork en el repositorio `jongmin-s-multicore/thread0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hanbin5/cloth-ood-predictors | World model DINO-WM para dinámica de telas (checkpoints OOD) | No disponible | No aplica | No disponible (solo checkpoints y logs) | No disponible (base MIT, datos CC BY 4.0) | Hugging Face, 0 descargas, 0 likes |
| DINO-WM (gaoyuezhou/dino_wm) | World model base, representaciones DINOv2 + predictor ViT | No disponible | No aplica | No disponible en la información | MIT | Repositorio GitHub público |
| Fork `jongmin-s-multicore/thread0` | Código modificado de DINO-WM usado para estos experimentos | No disponible | No aplica | No disponible | No disponible | Repositorio GitHub público |
| Modelos de dinámica alternativos (FNO, convolución local en `predfno`) | Predictores sustitutivos dentro del mismo repo | No disponible | No aplica | No disponible | No disponible | Incluidos en este repositorio |

## Limitaciones y advertencias

- El repositorio es un archivo de trabajo finalizado y no mantenido, según declara el propio autor; no debe esperarse soporte ni actualizaciones.
- No se incluyen los *token caches*, por lo que reproducir exactamente el entrenamiento exige regenerarlos.
- No hay licencia declarada para este repositorio: la licencia MIT de DINO-WM y la CC BY 4.0 de los datos son las de los componentes de origen, no necesariamente la de los pesos publicados. Cualquier uso comercial exige verificar la situación con el autor.
- Los resultados están restringidos a datos sintéticos de simulación (Cloth Move de ACWM-Phys y PhyWorld); no hay evidencia en la información disponible de transferencia a telas reales.
- Algunos textos fueron anonimizados (rutas, direcciones privadas, nombres de máquina y cuentas), lo que puede dificultar la reproducción literal de las rutas de entrenamiento.
- Sesgos conocidos: no disponibles, aunque el entrenamiento con un rango acotado de tamaños de tela introduce por diseño un sesgo de distribución que es precisamente el objeto del estudio.
- Riesgo de alucinación en sentido lingüístico: no aplica; el riesgo análogo es la deriva del rollout en predicciones de dinámica de horizonte largo, no cuantificada en la información disponible.
- Limitaciones de contexto o de idioma: no aplica; no es un modelo de lenguaje ni multilingüe.
- Las pruebas sobre PhyWorld (`transport_inertia`, `phyworld_field`, `orth_predictor`) solo aportan logs, sin pesos, por lo que no son reutilizables para inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hanbin5/cloth-ood-predictors
- Código base DINO-WM: https://github.com/gaoyuezhou/dino_wm (MIT)
- Fork de código usado: https://github.com/jongmin-s-multicore/thread0
- Conjunto de datos ACWM-Phys: https://huggingface.co/datasets/t1an/ACWM-Phys (CC BY 4.0)
- Conjunto de datos PhyWorld: https://huggingface.co/datasets/magicr/phyworld (CC BY 4.0)
