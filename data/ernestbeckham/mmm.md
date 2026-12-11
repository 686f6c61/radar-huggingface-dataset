# ErnestBeckham/MMM

## Resumen

MMM (siglas del identificador del repositorio) es un checkpoint de investigación publicado por el usuario ErnestBeckham en Hugging Face. No es un modelo de lenguaje: es un modelo de espacio de estados (state space model) orientado a animación de personajes en tiempo real, construido sobre una columna vertebral Mamba. Su función es predecir la siguiente pose de un personaje a partir de una petición de joystick, su propia pose anterior y `k` poses candidatas recuperadas de una base de datos de motion matching.

El modelo tiene 1.833.625 parámetros, 4 capas Mamba, dimensión de modelo 256 y estado 16. Trabaja con poses de 151 dimensiones y un joystick de 12 dimensiones, y produce 153 dimensiones de salida (pose más contactos). Se trata de un checkpoint de fase 1, preentrenado sobre mocap, y el propio autor advierte de que no es usable de forma autónoma.

La relevancia de esta publicación es metodológica más que práctica: explora la combinación de recuperación (retrieval) con un modelo de espacio de estados para animación, y reporta explícitamente una ganancia de recuperación nula en el régimen que importa (free running). Es, por tanto, un artefacto de investigación útil para reproducir y auditar el experimento, no un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MambaBackbone (state space model), 4 capas |
| Parametros totales | 1.833.625 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (metadatos JSON embebidos en la cabecera) |

Parámetros arquitectónicos adicionales: `d_model` 256, `d_state` 16, `d_conv` 4, `d_inner` 512, `head` full, `pose_dim` 151, `joystick_dim` 12, `n_candidates` 4, `input_dim` 163, `output_dim` 153, `predict_contacts` True, `use_retrieval` False.

## Arquitectura y entrenamiento

El modelo es un MambaBackbone de 4 capas que recibe como entrada una concatenación de la petición de joystick (12 dimensiones), la pose anterior y las poses candidatas recuperadas de la base de datos. La anchura de entrada es 163 y la de salida 153, con predicción de contactos. El checkpoint se entrenó durante 56 épocas; la mejor validación se alcanzó en la época 55 con una pérdida de 0,2243 (entrenamiento 0,2827), y la última época registró 0,2816 en entrenamiento y 0,2262 en validación. La pérdida de entrenamiento inicial fue 1,1842 y la de validación 0,5915.

La base de datos de motion matching contra la que se entrenó tiene fingerprint `eb460d0093b66709`, 962.891 filas (fotogramas), anchura de pose 151, tiempo de fotograma 0,016666666666666666 s (60 Hz) y 77 clips, construidos a partir de LaFAN1. Dicha base de datos no se distribuye con el checkpoint y debe reconstruirse con `scripts/build_databases.py`, verificando que el fingerprint coincide. El autor documenta la procedencia de las matemáticas de rotación (validación cruzada con `quat.py` de GenoViewPython, MIT, Copyright 2024 Daniel Holden, hasta 1e-9), el spring damper según Holden (*Spring-It-On*), la inertialización según Bollo (GDC 2018) y las rotaciones 6D según Zhou et al. (CVPR 2019). Learned Motion Matching (Holden et al., SIGGRAPH 2020) se cita como antecedente y línea base, no como arquitectura de este trabajo.

## Capacidades

- Predicción de la siguiente pose de un personaje a partir de una señal de joystick y de la pose previa.
- Recuperación e incorporación de `k` poses candidatas (4 candidatas) procedentes de una base de motion matching.
- Predicción de contactos (`predict_contacts` activado).
- Inferencia en tiempo real a 60 Hz, coherente con el tiempo de fotograma de la base de datos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Reproducción de experimentos de investigación: reconstruir la base de datos con el fingerprint indicado y ejecutar el checkpoint para auditar la ganancia de recuperación reportada.
- Estudio de arquitecturas Mamba aplicadas a animación: el modelo sirve como referencia mínima (1,8 M de parámetros) para comparar con baselines de motion matching clásico o Learned Motion Matching.
- Evaluación de pipelines de retrieval en animación: permite medir empíricamente el efecto de las poses candidatas bajo teacher forcing y free running.
- Prototipado de controladores de personaje en un entorno de desarrollo propio, siempre que se disponga de la base de datos exacta y se acepte que el checkpoint es de fase 1.
- Docencia y divulgación: ejemplo compacto de integración de matemáticas de rotaciones 6D, spring damper e inertialización en un modelo aprendido.
- Validación de infraestructura de despliegue con safetensors: el checkpoint incluye arquitectura, configuración y pesos de pérdida calibrados en la cabecera de metadatos, lo que facilita la carga sin pickle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido habitual (MMLU, HumanEval, GSM8K). El autor reporta únicamente pérdidas de entrenamiento y validación, y una métrica propia de ganancia de recuperación:

| Régimen | Con retrieval | Sin retrieval | Ganancia |
|---|---|---|---|
| Teacher forced | 0,2243 | 0,2243 | +0,0000 |
| Free running | 0,7945 | 0,7945 | +0,0000 |

El autor explica que bajo teacher forcing copiar la pose anterior puntúa 2,29 frente a 16,24 de copiar el candidato más cercano, por lo que el modelo ignora correctamente el retrieval en ese régimen. En free running, la ganancia reportada es también nula, lo que indica que el retrieval no aporta mejora medible en este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas de MB, dado el tamaño de 1,8 M de parámetros; no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se especifican modelos concretos en la información disponible.
- Cabe en GPU consumer: sí, con amplio margen, aunque no se detalla una lista de modelos compatibles.
- Opciones de despliegue: carga mediante `safetensors` con `safe_open` (framework PyTorch); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: el modelo opera a 60 Hz según el tiempo de fotograma de la base de datos, pero no se publican cifras de latencia ni throughput medidos.

## Comparativa con modelos similares

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada. Como referencias conceptuales, el autor cita Learned Motion Matching (Holden et al., SIGGRAPH 2020) como antecedente y línea base, pero no se ofrecen métricas comparadas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MMM (este checkpoint) | 1.833.625 | no disponible | MIT | Hugging Face, requiere reconstruir la base de datos |
| Learned Motion Matching (Holden et al., 2020) | no disponible | no disponible | no disponible | paper, sin checkpoint asociado en esta información |
| Motion matching clásico | no aplica (basado en base de datos) | no aplica | no disponible | implementaciones diversas, no comparadas aquí |

## Limitaciones y advertencias

- El modelo no es usable de forma autónoma: las poses recuperadas son parte obligatoria de la entrada. Sin la base de datos, el 371 % de la anchura de entrada se rellena con ceros y el movimiento resultante es incorrecto.
- La base de datos de motion matching no se distribuye; debe reconstruirse y el fingerprint `eb460d0093b66709` debe coincidir, o las poses recuperadas estarán en un espacio distinto del aprendido.
- Es un checkpoint de fase 1 (preentrenado sobre mocap), sin las fases posteriores de entrenamiento.
- La ganancia de recuperación reportada es nula tanto en teacher forcing como en free running, por lo que el beneficio del componente de retrieval no está demostrado en este checkpoint.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas porque no es un modelo de lenguaje.
- La licencia MIT permite uso comercial, pero la ausencia de la base de datos y el estado de fase 1 hacen desaconsejable su uso en producción sin trabajo adicional.
- El campo `use_retrieval` figura como `False` en la configuración publicada, lo que conviene verificar antes de asumir que el retrieval está activo en la inferencia.
- No se han publicado datos de cuantización, contexto ni idiomas; cualquier uso que dependa de esos parámetros carece de soporte documental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ErnestBeckham/MMM
- Repositorio fuente y `NOTICE.md`: no disponible en la información proporcionada
- Script de reconstrucción de bases de datos (`scripts/build_databases.py`): referenciado en la model card, sin URL directa disponible
- Learned Motion Matching (Holden et al., SIGGRAPH 2020): no disponible en la información proporcionada
- Spring-It-On (Holden): no disponible en la información proporcionada
- Inertialization (Bollo, GDC 2018): no disponible en la información proporcionada
- Rotaciones 6D (Zhou et al., CVPR 2019): no disponible en la información proporcionada
- GenoViewPython `quat.py` (MIT, Daniel Holden): no disponible en la información proporcionada
