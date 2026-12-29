# jinzijie-bupt/deixis-xvla-vlabench

## Resumen

Deixis X-VLA es una política visión-lenguaje-acción (VLA) orientada a robótica, publicada por jinzijie-bupt como punto de partida con semilla 0 para el benchmark VLABench. Parte del modelo base 2toINF/X-VLA-VLABench y se ha ajustado con 5.000 demostraciones oficiales de VLABench para ejecutar instrucciones de manipulación siguiendo puntos de referencia (deixis) proyectados sobre la vista de cámara, en lugar de depender exclusivamente del texto de la instrucción.

El modelo resuelve el problema de seguir instrucciones contrafactuales en robótica manipulativa: un puntero externo lee la instrucción y marca el objeto o destino activo, y la política convierte esa señal en comandos de efector final y acciones de pinza. Con 879.738.545 parámetros (0,9 B) y pesos en safetensors, está pensado para fine-tuning completo e inferencia en entornos de simulación robótica con requisitos de hardware moderados.

Su relevancia actual radica en que aborda la brecha entre instrucciones lingüísticas y percepción espacial en políticas VLA, un área activa de investigación en 2026. Los resultados publicados muestran 33,0 % de éxito en tareas originales y 8,7 % en contrafactuales (semilla 0), lo que lo sitúa como una referencia útil para evaluar mejoras en condicionamiento por puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformer, condicionada por puntos (point-conditioning); heredada de X-VLA |
| Parametros totales | 879.738.545 (aproximadamente 0,9 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos publicados en safetensors (bf16 durante el entrenamiento) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch, custom_code) |

## Arquitectura y entrenamiento

La política emplea la arquitectura X-VLA con condicionamiento por puntos: recibe tres vistas de cámara (segunda cámara, frontal y muñeca) junto con el estado del robot, y genera secuencias de comandos para el efector final y la pinza. A diferencia del enfoque estándar, utiliza un prompt fijo y sigue los puntos proyectados desde la vista de cámara; un puntero separado (deixis-pointer-vlabench) lee la instrucción en el primer fotograma frontal y sus predicciones se mantienen durante todo el episodio. El modelo omite las deformaciones de enfoque de LIBERO y las características de puntos extra presentes en variantes anteriores.

El entrenamiento parte de 2toINF/X-VLA-VLABench y utiliza 5.000 demostraciones oficiales de VLABench con predicciones del puntero cacheadas. El fine-tuning completo actualiza los 0,9 B de parámetros durante 6.000 pasos con AdamW (β = (0,9, 0,95)), recorte de gradiente de 1,0 y tamaño de lote efectivo de 32. Tras 300 pasos de calentamiento, la tasa de aprendizaje decae de 1e-4 al 10 % con un calendario coseno. Se acumulan dos lotes de 16, se aplica 0,1 veces la tasa pico al backbone visión-lenguaje y se computa en bf16 con pesos maestros en fp32.

## Capacidades

- Generación de comandos de efector final y acciones de pinza a partir de observaciones multimodales (tres cámaras más estado del robot).
- Condicionamiento por puntos (deixis): seguimiento de un punto activo proyectado en la vista de cámara, con cambio de punto tras cerrar la pinza o al pasar al destino.
- Ejecución de primitivas de manipulación en VLABench (incluidas tareas de solo agarre, condimento y selección de bebida).
- Interpretación de instrucciones de categoría de objeto y destino mediante el puntero externo, con prompt fijo en la política.
- Razonamiento multi-paso dentro de un episodio (cambio de origen de acción tras el cierre de pinza).
- Capacidades multilingües limitadas: solo inglés.
- No se documenta soporte de tool calling, agentes conversacionales ni modalidades de audio o vídeo.

## Casos de uso

- Evaluación de políticas VLA en benchmarks robóticos: el modelo actúa como baseline reproducible (semilla 0) para comparar métodos de condicionamiento por puntos en VLABench.
- Investigación en instrucciones contrafactuales: permite medir cuánto mejora el éxito al seguir instrucciones que contradicen la disposición esperada de objetos, usando el puntero para desambiguar.
- Fine-tuning con demostraciones propias: al ser un checkpoint Apache-2.0 de 0,9 B, sirve como inicialización para entrenar políticas en nuevas tareas de manipulación con 5.000 demostraciones o menos.
- Desarrollo de sistemas de manipulación con tres cámaras: integración en pipelines robóticos que ya dispongan de segunda cámara, frontal y de muñeca y necesiten comandos de efector final.
- Pruebas de realimentación puntero-política: el modelo se ejecuta junto a dejixis-pointer-vlabench para validar la cadena completa instrucción-punto-acción antes de transferir a hardware real.
- Análisis de errores en agarre: los resultados de primer agarre correcto (27,3 % en contrafactual) sirven para estudiar por qué agarres correctos terminan en fallo, útil en diseño de controladores de pinza.
- Validación de entornos de simulación: se usa para detectar errores del simulador, que en la evaluación publicada cuentan como fallos y pueden sesgar métricas.

## Benchmarks y rendimiento

| Test | Política semilla 0 | Agrupado (medias de 3 semillas) |
|---|---:|---:|
| Tarea original | 33/100 (33,0 %) | 118/300 (39,3 %) |
| Tarea contrafactual | 26/300 (8,7 %) | 103/900 (11,4 %) |
| Primer agarre correcto, contrafactual | 82/300 (27,3 %) | 257/900 (28,6 %) |

Los conteos representan episodios exitosos sobre el total de cada test, salvo en la tasa de primer agarre. La evaluación agrupada recopila tres semillas de política. Las instrucciones originales y contrafactuales emplean conjuntos de estados separados. Los errores del simulador se cuentan como fallos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 0,9 B de parámetros, alrededor de 2 GB en bf16 para pesos, más memoria para las tres cámaras y búferes de acciones; la cifra exacta no está documentada.
- GPU recomendadas: no disponible de forma explícita; por tamaño, una RTX 4090 (24 GB) o superiores (A100, H100) cubren con holgura inferencia y fine-tuning.
- ¿Cabe en GPU de consumo? Sí, los 0,9 B permiten ejecución en GPUs de consumo con 8-16 GB, aunque la memoria de las tres vistas de cámara y el bucle de simulación VLABench añaden carga no cuantificada.
- Opciones de despliegue: el repositorio Deixis distribuye scripts de evaluación VLABench con entornos Python separados para puntero y política; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento se realizó en bf16, lo que sugiere un requisito mínimo de GPU con soporte bf16 para reproducir el ajuste.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en VLABench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis X-VLA (este modelo) | 0,9 B | No disponible | 33,0 % original; 8,7 % contrafactual (semilla 0) | Apache-2.0 | Hugging Face (jinzijie-bupt) |
| 2toINF/X-VLA-VLABench (modelo base) | No disponible | No disponible | No disponible en la información | No disponible | Hugging Face |
| π0.5 (según la comparación del artículo) | No disponible | No disponible | Supera a X-VLA en tareas contrafactuales globales | No disponible | No disponible |

La model card indica que, con Deixis, solo π0.5 completa más tareas contrafactuales en conjunto, mientras que X-VLA pierde éxito en las instrucciones originales y ambas políticas completan menos tareas con instrucciones relacionales. No se detallan más cifras comparativas.

## Limitaciones y advertencias

- El test cubre únicamente cinco primitivas de simulación; la generalización a tareas reales no está evaluada.
- El éxito en el primer agarre (27,3 % en contrafactual) no garantiza completar la tarea: agarres correctos pueden terminar en fallo.
- Bajo rendimiento en instrucciones relacionales en comparación con instrucciones directas, según la propia model card.
- Riesgo de alucinación de puntos: las predicciones del puntero se fijan en el primer fotograma y se mantienen durante el episodio, por lo que un error inicial no se corrige.
- Dependencia de un componente externo (deixis-pointer-vlabench) y de la proyección y transformaciones de cámara específicas de X-VLA; cambios en el orden de cámaras (segunda, frontal, muñeca) rompen la inferencia.
- Solo inglés; sin soporte declarado de otros idiomas.
- Licencia Apache-2.0 permite uso comercial de los pesos, pero los recursos del simulador VLABench y las demostraciones originales se distribuyen por separado con sus propias condiciones.
- Los errores del simulador cuentan como fallos, lo que puede infravalorar el rendimiento real de la política.
- Modelo reciente (creado el 29 de diciembre de 2026) con 0 descargas y 0 likes: no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-xvla-vlabench
- Modelo base: https://huggingface.co/2toINF/X-VLA-VLABench
- Puntero de VLABench: https://huggingface.co/jinzijie-bupt/deixis-pointer-vlabench
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Repositorio de código Deixis: https://github.com/jinzijie-bupt/Deixis
- Cita: Jin et al., "Deixis: Following Counterfactual Robot Instructions through Two Points", arXiv preprint, 2026 (enlace del paper no disponible)
