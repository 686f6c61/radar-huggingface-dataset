# jinzijie-bupt/deixis-xvla-vlabench

## Resumen

Deixis X-VLA VLABench es una política de visión-lenguaje-acción (VLA) orientada a robótica manipulativa y condicionada por puntos (point-conditioned), desarrollada por jinzijie-bupt. El modelo se presenta como el checkpoint "seed-0" de X-VLA entrenado sobre el benchmark VLABench, pensado para ejecutar instrucciones de tareas manipulativas siguiendo puntos espaciales proyectados en la vista de cámara en lugar de depender únicamente del texto de la instrucción.

Su planteamiento es relevante porque desacopla la comprensión lingüística de la instrucción (que aporta un modelo "pointer" separado) de la ejecución motora (que asume esta política), lo que permite seguir directivas contrafactuales en las que la instrucción cambia respecto a la trayectoria demostrada. El modelo se inicializa desde 2toINF/X-VLA-VLABench y se ajusta con 5.000 demostraciones oficiales de VLABench, actualizando aproximadamente 0,9 mil millones de parámetros mediante fine-tuning completo.

Con un total de parámetros del orden de 879 millones según los metadatos del Hub, un tamaño de repositorio de 3,5 GB y licencia Apache-2.0, el modelo está dirigido a investigación y despliegue en entornos de simulación robótica más que a producción general. La documentación disponible cubre sus entradas (segunda cámara, cámara frontal, cámara de muñeca y estado del robot), sus salidas (comandos del efector final y acciones de pinza) y los resultados obtenidos en VLABench.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Visión-lenguaje-acción (VLA) basada en X-VLA, condicionada por puntos; backbone VLM de 2toINF/X-VLA-VLABench (no se detalla el tipo exacto de transformer en la información disponible) |
| Parametros totales | 879.738.545 (≈ 0,9 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no detalla cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo es una política VLA de tipo X-VLA que toma como entrada tres vistas de cámara (segunda cámara, cámara frontal y cámara de muñeca; el orden indicado por el autor es segunda, frontal y muñeca), el estado del robot y una instrucción de tarea fija con puntos de referencia proyectados en la vista de cámara. La condicionalidad por puntos proviene del modelo pointer asociado (deixis-pointer-vlabench), cuya predicción se obtiene en el primer fotograma frontal y se mantiene durante todo el episodio. La política decodifica una secuencia de comandos del efector final y acciones de pinza, y el autor advierte de que las traslaciones relativas deben restaurarse antes de ejecutar el chunk.

El entrenamiento parte de 2toINF/X-VLA-VLABench y utilizza 5.000 demostraciones oficiales de VLABench, con predicciones del pointer cacheadas. El autor indica que esta política omite los warps de aproximación de LIBERO y las características extra de puntos presentes en el modelo base. El fine-tuning completo actualiza 0,9 B de parámetros durante 6.000 pasos con AdamW (β = (0,9; 0,95)), recorte de gradiente de 1,0 y tamaño de lote efectivo de 32. Tras 300 pasos de calentamiento, la tasa de aprendizaje parte de 1e-4 y decae con un plan coseno hasta el 10 % de ese valor. Se acumulan dos lotes de 16, se emplea 0,1 veces la tasa máxima para el backbone de visión-lenguaje y se calcula en bf16 con pesos maestros en fp32.

## Capacidades

- Control robótico de manipulación guiado por puntos: genera secuencias de comandos del efector final y acciones de pinza a partir de imágenes de cámara y estado del robot.
- Seguimiento de instrucciones de tarea mediante condicionalidad por puntos: el texto define la categoría de objeto y el destino de cada primitiva, mientras la política sigue los puntos proyectados.
- Ejecución de primitivas manipulativas en simulación: el autor sitúa el alcance de las pruebas en cinco primitivas simuladas.
- Manejo de tareas de solo agarre (pick-only) y de agarre con destino: para tareas de solo pick, la política vuelve al marco del robot tras cerrar la pinza.
- Tareas contrafactuales: el diseño permite ejecutar instrucciones distintas de las de la trayectoria demostrada.
- Capacidad lingüística: el autor indica que el pointer lee la instrucción de la tarea y que la política utiliza un prompt fijo.
- Tool calling / function calling: no disponible.
- Modo "thinking": no disponible.
- Visión de múltiples cámaras: segunda cámara, frontal y de muñeca.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Investigación en aprendizaje por imitación condicionado por instrucciones: usar el checkpoint como política de referencia en VLABench para medir la brecha entre tareas originales y contrafactuales, aprovechando que el autor publica tasas de éxito por tarea y por semilla.
- Evaluación reproducible de políticas VLA: desplegar el modelo junto con el pointer y el script `scripts/eval_vlabench.py` para generar tablas comparativas entre políticas (por ejemplo, frente a π0.5) sobre los mismos estados del simulador.
- Desarrollo de pipelines de evaluación en robótica simulada: integrar el checkpoint en un flujo de trabajo con entornos separados de Python para pointer y política, tal como describe el repositorio Deixis, y generar registros de episodios de evaluación.
- Pruebas de tareas de solo agarre: emplear la configuración pick-only del modelo para validar el retorno al marco del robot tras cerrar la pinza en escenarios de selección de objetos.
- Estudio de robustez ante instrucciones relacionales: usar el modelo para analizar el comportamiento en instrucciones relacionales, donde el autor señala que tanto esta política como π0.5 completan menos tareas.
- Generación de trayectorias de efector final para post-procesado: extraer los chunks de acciones y restaurar las traslaciones relativas para alimentar simuladores o pipelines de planificación de bajo nivel.
- Reproducción de resultados de artículo: replicar las cifras de 33/100 en tareas originales y 26/300 en contrafactuales con la semilla 0 publicada.

## Benchmarks y rendimiento

| Prueba | Política (semilla 0) | Agregado (tres semillas) |
|---|---:|---:|
| Tarea original | 33/100 (33,0 %) | 118/300 (39,3 %) |
| Tarea contrafactual | 26/300 (8,7 %) | 103/900 (11,4 %) |
| Primer agarre correcto (contrafactual) | 82/300 (27,3 %) | 257/900 (28,6 %) |

Los recuentos corresponden a episodios exitosos sobre el total de episodios de cada prueba, salvo la tasa de primer agarre. El artículo agrega tres semillas de política. Las instrucciones originales y contrafactuales emplean conjuntos de estados distintos, y los errores del simulador cuentan como fallos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 879.738.545 parámetros, una estimación aproximada es de unos 1,8 GB en fp16/bf16 para los pesos, más la memoria de los codificadores de visión y de las tres cámaras, que no se detalla.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible; no se han publicado requisitos de VRAM ni pruebas de despliegue.
- Opciones de despliegue: descarga mediante la CLI de Hugging Face (`hf download jinzijie-bupt/deixis-xvla-vlabench --local-dir checkpoints/deixis-xvla-vlabench`) y ejecución con `scripts/eval_vlabench.py` y el pointer `jinzijie-bupt/deixis-pointer-vlabench` dentro del repositorio Deixis, con entornos Python separados para pointer y política.
- Latencia y throughput: no disponibles.
- Nota de ejecución: el autor exige adherencia al orden de cámaras de VLABench y a las transformaciones de acción de X-VLA (segunda cámara primero, después frontal y muñeca).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento VLABench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis X-VLA VLABench (este modelo) | ≈ 0,9 B | No disponible | Original 33,0 %; contrafactual 8,7 % (semilla 0) | Apache-2.0 | Hugging Face (jinzijie-bupt/deixis-xvla-vlabench) |
| 2toINF/X-VLA-VLABench (modelo base) | No disponible | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face |
| π0.5 (citado en la documentación) | No disponible | No disponible | El autor indica que solo π0.5 completa más tareas contrafactuales en conjunto | No disponible en la información proporcionada | No disponible en la información proporcionada |

Caveat: la documentación indica que, con Deixis, solo π0.5 completa más tareas contrafactuales en total y que X-VLA pierde éxito en las instrucciones originales; no se aportan cifras detalladas de π0.5 ni del modelo base.

## Limitaciones y advertencias

- Riesgo de alucinación y errores de percepción: no documentado de forma específica; los errores del simulador se contabilizan como fallos en las métricas publicadas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Alcance limitado: las pruebas cubren cinco primitivas simuladas y el modelo está entrenado y evaluado sobre VLABench; no se documenta generalización fuera de ese entorno.
- Dependencia del pointer: la política asume instrucción fija y un prompt que nombra la categoría de objeto y el destino de cada primitiva; el pointer debe ejecutarse en el primer fotograma frontal y sus predicciones se mantienen durante todo el episodio.
- Fallos tras un agarre correcto: el propio autor señala que un primer agarre correcto puede terminar en fracaso (tasa de primer agarre correcto del 27,3 % en contrafactuales frente a 8,7 % de éxito total en esa prueba).
- Degradación en instrucciones relacionales: tanto esta política como π0.5 completan menos tareas con instrucciones relacionales; además, esta política pierde éxito en instrucciones originales respecto al modelo X-VLA base.
- Idioma: soporte exclusivo de inglés.
- Contexto y cuantizaciones: no se documentan, por lo que no hay garantía de comportamiento en secuencias largas ni de precisión reducida.
- Licencia: Apache-2.0 permite uso comercial, pero los activos del simulador y las demostraciones originales del robot se distribuyen por separado, con sus propias condiciones.
- Reproducción: requiere respetar el orden de cámaras de VLABench, las transformaciones de acción de X-VLA y restaurar las traslaciones relativas antes de ejecutar cada chunk.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-xvla-vlabench
- Pointer asociado: https://huggingface.co/jinzijie-bupt/deixis-pointer-vlabench
- Modelo base: https://huggingface.co/2toINF/X-VLA-VLABench
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Repositorio de código: https://github.com/jinzijie-bupt/Deixis
- Artículo: https://arxiv.org/abs/2612.46275
