# jinzijie-bupt/deixis-baseline-xvla-libero

## Resumen

Deixis baseline X-VLA para LIBERO es un modelo de vision-language-action (VLA) desarrollado por jinzijie-bupt, pensado como línea base de comparación en el benchmark de robótica LIBERO. Se trata de un ajuste fino completo del checkpoint 2toINF/X-VLA-Libero que recibe la instrucción de la tarea de forma literal, sin mecanismos de desambiguación por puntero (deixis), y predice comandos de efector final y acciones de pinza en el marco absoluto. El modelo resuelve el problema de ejecutar instrucciones robóticas a partir de observaciones visuales (imágenes RGB frontales y de muñeca) y el estado del robot, sirviendo como referencia experimental para medir la contribución de técnicas de seguimiento de instrucciones contrafactuales.

Con 879,7 millones de parámetros y un repositorio de 3,5 GB, es un modelo de escala ~0,9B adecuado para investigación en manipulación robótica mediante simulación. Su relevancia actual radica en que forma parte del estudio Deixis (arXiv:2612.46275), que evalúa cómo los modelos VLA responden a instrucciones contrafactuales donde el objeto objetivo cambia pero el destino permanece fijo. La model card reporta resultados detallados en LIBERO-Spatial, LIBERO-Object y conjuntos contrafactuales, lo que lo convierte en una referencia útil para investigadores que necesitan un punto de partida reproducible (semilla 0) con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (X-VLA), transformer multimodal con backbone vision-language y cabeza de predicción de acciones; requiere `trust_remote_code` (`custom_code`) |
| Parametros totales | 879.738.545 (~0,9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF ni int8/int4) |
| Idiomas soportados | inglés (instrucciones) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (biblioteca pytorch) |

## Arquitectura y entrenamiento

El modelo es un VLA de la familia X-VLA que toma como entrada dos imágenes RGB (cámara frontal y de muñeca) más el estado del robot, junto con la instrucción textual de la tarea, y produce una secuencia de comandos de efector final y acciones de pinza en el marco absoluto. La salida se ejecuta por chunks mediante el controlador del benchmark LIBERO. El checkpoint parte de 2toINF/X-VLA-Libero y se somete a ajuste fino completo actualizando 0,9B parámetros durante 3.000 pasos con AdamW (β = (0,9, 0,95)), clipping de gradiente a 1,0 y tamaño de batch efectivo 32.

El entrenamiento utiliza LIBERO-Spatial, LIBERO-Object, un subconjunto de LIBERO-90 y escenas relacionales de cuenco de LIBERO-90, con pesos de muestreo de 0,32, 0,24, 0,15 y 0,12 respectivamente. Se aplica un calentamiento de 300 pasos y un decaimiento coseno del learning rate desde 1e-4 hasta el 10% de ese valor; el backbone vision-language usa 0,1 veces la tasa pico. El cálculo se realiza en bf16 con pesos maestros en fp32. La innovación principal del trabajo Deixis es el estudio de instrucciones contrafactuales con dos puntos (objeto y destino); este checkpoint es la línea base sin puntero que procesa la instrucción tal cual.

## Capacidades

- Generación de acciones robóticas a partir de instrucciones en lenguaje natural y observaciones RGB (cámara frontal y de muñeca).
- Predicción de comandos de efector final y acciones de pinza en el marco absoluto, ejecutables por el controlador de LIBERO.
- Seguimiento de instrucciones de manipulación en entornos simulados LIBERO (Spatial, Object, subconjunto de LIBERO-90 y escenas relacionales).
- Procesamiento conjunto de estado del robot e imágenes, sin preprocesamiento dependiente de punteros.
- Capacidad de ejecución por chunks de acciones.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio o modo de razonamiento explícito; el modelo está especializado en control robótico.

## Casos de uso

- Evaluación reproducible de líneas base en robótica simulada: sirve como referencia semilla 0 en experimentos LIBERO para comparar políticas VLA frente a variantes con desambiguación de instrucciones.
- Investigación en seguimiento de instrucciones contrafactuales: permite medir la degradación de la política cuando cambia el objeto objetivo manteniendo el destino, tal como reporta el paper Deixis.
- Desarrollo de pipelines de evaluación automatizada en LIBERO: el checkpoint se integra con `scripts/eval_libero_cf.py` para lanzar trabajos de evaluación masiva sobre conjuntos de tareas y registrar tasas de éxito.
- Estudio de generalización en manipulación: el ajuste sobre LIBERO-Spatial, LIBERO-Object y subconjuntos de LIBERO-90 permite analizar transferencia entre dominios de tareas.
- Base para ajuste fino posterior: al ser Apache-2.0 y estar en safetensors con pytorch, puede reentrenarse sobre datos propios de manipulación manteniendo la interfaz X-VLA.
- Análisis de fallos en políticas VLA: la tabla de resultados (por ejemplo, 0% en CF-Object y negación) facilita estudiar modos de fallo cuando la instrucción cambia sin cambiar la trayectoria motora aprendida.
- Docencia e investigación en robótica: como modelo de ~0,9B con licencia permisiva, es adecuado para prácticas de evaluación en simulación sin costes de licencia.

## Benchmarks y rendimiento

| Test | Policy seed 0 | Pooled (3 semillas) |
| --- | ---: | ---: |
| Original spatial | 145/150 (96,7%) | 433/450 (96,2%) |
| CF-Spatial | 12/150 (8,0%) | 32/450 (7,1%) |
| CF-Object | 0/150 (0,0%) | 0/450 (0,0%) |
| Negation, tercer conjunto | 0/108 (0,0%) | 1/324 (0,3%) |

Los recuentos corresponden a episodios exitosos sobre el total de episodios de cada test; el paper agrega tres semillas de política en la columna "Pooled".

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2-3 GB en bf16 para pesos de ~0,9B, más memoria para activaciones y el entorno de simulación LIBERO; no se documenta un valor oficial.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, una GPU con ≥8 GB de VRAM debería ser suficiente para la política, pero la simulación LIBERO puede requerir recursos adicionales.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos (p. ej., RTX 3090/4090), aunque no está confirmado en la documentación.
- Opciones de despliegue: interfaz X-VLA con dependencias de LIBERO del repositorio https://github.com/jinzijie-bupt/Deixis; carga con `pytorch` y `trust_remote_code`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son orientadas a LLM de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jinzijie-bupt/deixis-baseline-xvla-libero | 0,9B | no disponible | 96,7% LIBERO-Spatial (seed 0); 8,0% CF-Spatial; 0% CF-Object | Apache-2.0 | Hugging Face |
| 2toINF/X-VLA-Libero (modelo base) | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Otras políticas LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El simulador varía el objeto objetivo mientras el destino permanece fijo en cada conjunto de test; cambiar solo la instrucción a menudo no altera la trayectoria motora aprendida (bajo rendimiento en CF-Spatial, CF-Object y negación).
- Riesgo de alucinación no evaluado en el sentido de texto; el riesgo principal es ejecutar la acción motora aprendida aunque la instrucción haya cambiado.
- Soporte idiomático limitado a inglés en las instrucciones.
- No hay información sobre sesgos, longitud de contexto ni cuantizaciones; no asumir comportamiento fuera de LIBERO.
- Requiere `custom_code` y `trust_remote_code`: revisar el código antes de cargar en entornos de producción.
- Los activos del simulador y las demostraciones originales del robot se distribuyen por separado; la evaluación completa no se puede reproducir solo con el checkpoint.
- Licencia Apache-2.0 permite uso comercial, pero el modelo está orientado a investigación en simulación; validar en entornos reales antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-baseline-xvla-libero
- Modelo base: https://huggingface.co/2toINF/X-VLA-Libero
- Repositorio de código Deixis: https://github.com/jinzijie-bupt/Deixis
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Paper: https://arxiv.org/abs/2612.46275
