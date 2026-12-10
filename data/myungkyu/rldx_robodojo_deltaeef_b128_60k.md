# Myungkyu/rldx_robodojo_deltaeef_b128_60k

## Resumen

rldx_robodojo_deltaeef_b128_60k es un ajuste fino (fine-tuning) del modelo de visión-lenguaje-acción RLDX-1-PT, desarrollado por el usuario Myungkyu y publicado en Hugging Face. Se trata de un baseline "vanilla" entrenado sobre el conjunto de datos RoboDojo, un benchmark de simulación robótica con 35 tareas y 100 episodios por tarea, empleando un robot dual ARX X5 y el formato oficial de exportación LeRobot. El modelo resuelve el problema de mapear observaciones visuales e instrucciones en lenguaje natural a acciones de control motor de 14 dimensiones.

El modelo parte del backbone RLDX-1-PT (un VLA preentrenado) y lo especializa para el escenario de co-entrenamiento de RoboDojo. Con 6.912.896.320 parámetros (aproximadamente 6,9 mil millones) y un tamaño de repositorio de 13,8 GB en safetensors, se posiciona como un modelo de tamaño medio para robótica, viable en GPUs de gama alta pero no trivial en hardware de consumo. Su relevancia radica en servir como referencia reproducible para comparar futuros métodos sobre el mismo benchmark.

La información pública disponible es escasa: la model card es muy concisa, no declara licencia ni idiomas soportados, y no se han publicado resultados de benchmarks en la información proporcionada. Aun así, la ficha recoge todos los detalles técnicos que el autor sí documenta: arquitectura, configuración de entrenamiento, entradas y salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RLDX-1 (vision-lenguaje-accion, VLA) sobre backbone RLDX-1-PT; video length 4, stride 2, tres vistas de cámara, horizonte de acción 50 |
| Parametros totales | 6.912.896.320 (aproximadamente 6,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantización declarada) |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan como texto; no se declara cobertura lingüística) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un VLA basado en la arquitectura RLDX-1-PT. Procesa tres flujos visuales (cámara de cabeza y cámaras de muñeca izquierda y derecha), un estado articular de 14 dimensiones y la instrucción de tarea en lenguaje natural. La configuración de vídeo emplea longitud 4 con stride 2, y el modelo predice un horizonte de acción de 50 pasos, emitiendo como salida 14 objetivos articulares absolutos. El ajuste fino incorpora enmascaramiento de ruido en la dimensión de relleno (action_noise_mask_dim=14) y dropout de estado de 0,5.

El entrenamiento se realizó con el optimizador en lotes de 128 durante 60.000 pasos, partiendo de RLWRLD/RLDX-1-PT. El conjunto de datos es RoboDojo (35 tareas x 100 episodios, robot dual ARX X5, exportación oficial LeRobot). El checkpoint publicado es el final y no incluye el estado del optimizador. El código de entrenamiento corresponde a RLWRLD/RLDX con el parche myungkyu/jitter-patch (commit 21f674b4). No se documentan el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO.

## Capacidades

- Control robótico por imitación: genera trayectorias de 14 articulaciones a partir de imágenes e instrucciones.
- Percepción multi-cámara: integra simultáneamente vista de cabeza y dos vistas de muñeca.
- Condicionamiento por lenguaje natural: ejecuta tareas descritas mediante instrucciones de texto.
- Predicción de horizonte largo: emite secuencias de acción de hasta 50 pasos por inferencia.
- Fusión estado-visión-lenguaje: combina estado articular de 14 dimensiones con observaciones visuales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión general, audio): no disponible; la visión está restringida a las cámaras del robot.

## Casos de uso

- Benchmark de referencia en RoboDojo: sirve como baseline "vanilla" para comparar nuevos métodos de VLA sobre las mismas 35 tareas, garantizando una línea base reproducible con el mismo dataset y configuración de entrenamiento.
- Manipulación bimanual en simulación: el modelo controla un robot dual ARX X5 con 14 articulaciones, adecuado para tareas que requieren coordinación de dos brazos en entornos simulados.
- Investigación en imitación multi-cámara: permite estudiar cómo influyen las vistas de muñeca frente a la vista de cabeza en el rendimiento de políticas visomotoras.
- Evaluación de robustez ante ruido y dropout: la configuración con enmascaramiento de ruido y dropout de estado facilita experimentos sobre generalización ante observaciones degradadas.
- Prototipado de políticas de horizonte largo: el horizonte de acción de 50 pasos permite probar control predictivo y ejecución de secuencias largas sin re-planificación frecuente.
- Reproducción de experimentos: al referenciar el backbone y el tokenizer por hub id y documentar el commit del código, facilita la replicación de resultados por parte de otros grupos.
- Transferencia a robots reales (con cautela): como punto de partida para ajuste fino adicional en hardware físico, aunque requiere validación previa en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 6,9 mil millones de parámetros en safetensors (precisión nativa, probablemente bf16/fp16), se requieren aproximadamente 14 GB solo para los pesos; sumando activaciones y buffers de vídeo multi-cámara, se estima un mínimo de 20-24 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en precisión reducida.
- GPU de consumo: cabe en RTX 4090 con cuantización o precisión reducida; en GPUs de 12-16 GB requeriría cuantización agresiva no documentada por el autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de robótica con entradas multimodales y salidas de acción, el despliegue típico sería mediante el código RLWRLD/RLDX y el ecosistema LeRobot.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rldx_robodojo_deltaeef_b128_60k | 6,9 mil millones | no disponible | no disponible | no disponible | Hugging Face |
| RLWRLD/RLDX-1-PT (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros VLA de robótica (p. ej. OpenVLA, RT-2) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificables en la información proporcionada; la comparativa con alternativas concretas queda pendiente de benchmarks publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo con RoboDojo (simulación, robot ARX X5), el modelo puede no generalizar a otras morfologías o entornos reales.
- Riesgo de alucinación: en un VLA se traduce en acciones plausibles pero incorrectas; sin validación en simulación o con supervisión, no debe usarse en robots reales.
- Limitaciones de contexto o idioma: no se declara cobertura lingüística ni longitud de contexto; las instrucciones de tarea deben seguir el formato del dataset.
- Restricciones de licencia: la licencia no está disponible, por lo que se desconoce si se permite uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Caveat de producción: el checkpoint no incluye el estado del optimizador, lo que limita la reanudación exacta del entrenamiento.
- Dependencia del código: requiere el repositorio RLWRLD/RLDX y el parche myungkyu/jitter-patch (commit 21f674b4) para reproducir el pipeline.
- Escaso soporte comunitario: 25 descargas y 0 likes en el momento de la consulta, sin issues ni documentación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Myungkyu/rldx_robodojo_deltaeef_b128_60k
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1-PT
- Dataset RoboDojo: https://huggingface.co/datasets/RoboDojo-Benchmark/RoboDojo
- Código RLWRLD/RLDX: no disponible como enlace directo en la información proporcionada
- Parche jitter-patch (commit 21f674b4): no disponible como enlace directo en la información proporcionada
