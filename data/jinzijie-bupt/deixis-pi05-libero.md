# jinzijie-bupt/deixis-pi05-libero

## Resumen

Deixis pi0.5 LIBERO es una política de manipulación robótica condicionada por puntos (point-conditioned policy) derivada del modelo π0.5 de Physical Intelligence y entrenada para el entorno de simulación LIBERO. La desarrolla el grupo de investigación liderado por Zijie Jin (usuario jinzijie-bupt en Hugging Face) y se publica junto al artículo "Deixis: Following Counterfactual Robot Instructions through Two Points" (arXiv:2612.46275).

El modelo resuelve un problema concreto: ejecutar instrucciones robóticas en las que el objeto a recoger y el destino se indican mediante marcadores visuales superpuestos en la imagen de cámara (discos de colores), en lugar de depender únicamente de una instrucción textual. Para ello combina un modelo visión-lenguaje-acción (VLA) de arquitectura basada en PaliGemma con un puntero externo que "lee" la instrucción y marca los puntos en la vista frontal. El checkpoint aquí publicado corresponde a la semilla 0 del entrenamiento y está pensado para emparejarse con los checkpoints `deixis-pointer-base` y `deixis-pointer-negation`.

Con 3.616.757.520 parámetros en pesos safetensors (3,35B actualizados en el fine-tuning) y un repositorio de 7,2 GB, el modelo es relevante porque demuestra que un VLA grande y preentrenado puede adaptarse a instrucciones contrafactuales mediante condicionamiento por puntos con un coste de fine-tuning moderado (3.000 pasos), sin reentrenar desde cero. Su licencia Gemma y su dependencia de la calibración de cámara condicionan su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivado de π0.5 / PaliGemma, con condicionamiento por puntos |
| Parametros totales | 3.616.757.520 (metadatos del Hub); 3,35B actualizados en el fine-tuning |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bf16 para entrenamiento; no se indican cuantizaciones oficiales) |
| Idiomas soportados | en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (PyTorch, librería pytorch) |

## Arquitectura y entrenamiento

El modelo es una política VLA derivada de π0.5, el modelo de Physical Intelligence basado en PaliGemma, adaptada al entorno LIBERO. La entrada son dos imágenes RGB (vista frontal y vista de muñeca) junto con el estado del robot; la salida es una secuencia de comandos para el efector final y acciones de agarre. El modelo está condicionado por puntos: un puntero externo marca en la vista frontal el objeto a recoger (disco magenta) y el destino (disco cian), con radios de 28, 32 y 40 píxeles según el rol, y se le presenta además un recorte ampliado de 64 píxeles escalado a 224. La vista de muñeca se muestra en gris hasta que el disco del gripper se superpone al objetivo. El prompt de texto es fijo (`pick up the marked object and place it on the marked target`), por lo que el modelo sigue los puntos marcados y no la instrucción textual.

El entrenamiento parte del checkpoint oficial OpenPI LIBERO (`gs://openpi-assets/checkpoints/pi05_libero/`) convertido a PyTorch y hace fine-tuning completo de 3,35B parámetros durante 3.000 pasos, con AdamW (β = (0,9; 0,95)), recorte de gradiente a 1,0, batch efectivo 32, microbatch 4 y precisión bf16. El optimizador aplica 300 pasos de calentamiento y luego decae la tasa de aprendizaje de 5e-5 al 10 % con un calendario coseno. Los datos de entrenamiento combinan LIBERO-Spatial (peso 0,32), LIBERO-Object (0,24), un subconjunto de LIBERO-90 (0,15), escenas relacionales de cuencos de LIBERO-90 (0,12) y 300 demostraciones guionizadas adicionales en disposiciones aleatorizadas (0,20). El entrenamiento utiliza predicciones cacheadas del puntero.

## Capacidades

- Generación de comandos de efector final y acciones de agarre a partir de entrada multimodal (RGB frontal, RGB de muñeca y estado del robot).
- Condicionamiento por puntos: el objeto y el destino se especifican mediante marcadores visuales en lugar de texto.
- Ejecución en dos cámaras con control de visibilidad de la vista de muñeca (gating) según la superposición del gripper con el objetivo.
- Seguimiento de instrucciones contrafactuales, bien variando el objeto (CF-Spatial, CF-Object), bien con instrucciones negadas cuando se empareja con el puntero de negación.
- Generación de secuencias de 10 acciones por chunk, ejecutando las 5 primeras y solicitando un chunk nuevo.
- Capacidad de fine-tuning desde un VLA preentrenado, lo que permite adaptaciones específicas de tarea.
- No se reportan capacidades de tool calling, agentes multi-paso, matemáticas, código ni diálogo multilingüe (el único idioma declarado es inglés).

## Casos de uso

- Investigación en políticas VLA: reproducción de los resultados del artículo sobre LIBERO-Spatial, LIBERO-Object, CF-Spatial, CF-Object y la prueba de negación, usando el puntero correspondiente.
- Evaluación de seguimiento de instrucciones contrafactuales: emparejado con `deixis-pointer-negation` permite medir cómo responde el modelo cuando la instrucción contradice el marcado, escenario 92/108 (85,2 %) en la tercera partición.
- Benchmarking de métodos de condicionamiento por puntos: permite comparar contra el checkpoint π0.5 base de OpenPI y contra variantes con prompt textual.
- Simulación de tareas de pick-and-place relacionales: las escenas de cuencos de LIBERO-90 aprendidas durante el entrenamiento permiten validar comportamientos relacionales en simulación antes de transferir los scripts al robot.
- Generación de datos de entrenamiento/imitación: las 300 demostraciones guionizadas añadidas muestran una receta para expandir políticas con datos sintéticos y pueden usarse como plantilla en nuevos entornos LIBERO.
- Integración en pipelines de evaluación automatizados: el servidor `serve_pi05.py` expone la política por HTTP (puerto 8000) y el script `eval_libero_cf.py` lanza trabajos por lotes desde un fichero JSON de jobs.
- Referencia para adaptar VLA open source a cámaras calibradas en laboratorio, usando el parche de fine-tuning de 3.000 pasos como plantilla.

## Benchmarks y rendimiento

Resultados reportados en la model card para LIBERO. Cada canal de la tabla compara la ejecución de la semilla 0 de la política (emparejada con semilla 0 del puntero) y el resultado agrupado (pooled) del artículo (tres semillas de política y, para CF-Spatial, CF-Object y negación, tres semillas de puntero). Recuento: episodios exitosos sobre el total.

| Prueba | Política semilla 0 | Agrupado |
|---|---:|---:|
| Instrucción original (Spatial) | 144/150 (96,0 %) | 422/450 (93,8 %) |
| CF-Spatial | 98/150 (65,3 %) | 829/1.350 (61,4 %) |
| CF-Object | 65/150 (43,3 %) | 485/1.350 (35,9 %) |
| Negación, tercer conjunto | 92/108 (85,2 %) | 780/972 (80,2 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 3,616 mil millones de parámetros, una inferencia en bf16 requiere del orden de 7-8 GB solo para pesos, más memoria para imágenes y búferes de activación (estimación orientativa no confirmada por la model card).
- GPU recomendadas: no disponibles en la información; el entrenamiento declara batch efectivo 32, microbatch 4 y bf16, lo que es coherente con GPU de centro de datos (A100/H100) pero no se especifican modelos concretos.
- Cabe en GPU consumer: probablemente en tarjetas con 16 GB o más en bf16 para inferencia, pero no hay confirmación en los datos.
- Opciones de despliegue: el repositorio oficial propone `scripts/serve_pi05.py` para servicio por HTTP en el puerto 8000 y `scripts/eval_libero_cf.py` para evaluación por lotes. No se documentan vLLM, llama.cpp, Ollama ni TGI (formato safetensors, no GGUF).
- Latencia y throughput estimados: no disponibles en la información.
- Requisito adicional: calibración correcta de la cámara frontal y, en inferencia, un proceso separado (`--pointer-python`) para el modelo puntero.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Spatial / CF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis pi0.5 LIBERO (seed 0) | 3,62B | no disponible | 96,0 % Spatial / 65,3 % CF-Spatial / 43,3 % CF-Object | Gemma | Hugging Face (pytorch) |
| π0.5 LIBERO de OpenPI | no disponible | no disponible | no disponible | no disponible | GitHub (Physical-Intelligence/openpi) |
| Deixis pointer-base | no disponible | no disponible | dependiente del par con la política | no disponible | Hugging Face (jinzijie-bupt/deixis-pointer-base) |
| Deixis pointer-negation | no disponible | no disponible | dependiente del par con la política | no disponible | Hugging Face (jinzijie-bupt/deixis-pointer-negation) |

No se dispone de otros VLA comparables con datos publicados en la información proporcionada.

## Limitaciones y advertencias

- El simulador varía el objeto objetivo pero mantiene fijo el destino dentro de cada conjunto de prueba, por lo que la generalización a destinos cambiantes no está evaluada.
- El modelo no accede de forma independiente a la instrucción textual: si el puntero marca el objeto equivocado, la política sigue el marcado y no detecta el error.
- Requiere una cámara frontal calibrada de forma precisa.
- Solo tiene soporte para el idioma inglés.
- El entrenamiento y la evaluación se realizan en simulación (LIBERO); no hay evidencia de transferencia a robots reales en la información disponible.
- Licencia Gemma: uso comercial permitido bajo los Gemma Terms of Use, con las obligaciones y restricciones de uso de dichos términos; conviene revisar el texto antes de desplegar en producción.
- Repo creado en diciembre de 2026 con 29 descargas: comunidad muy reducida y poca validación independiente.
- No se proporcionan cuantizaciones, contextos ni guía de memoria de GPU; la planificación de despliegue requiere caracterizar los recursos en la propia infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-pi05-libero
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Puntero base: https://huggingface.co/jinzijie-bupt/deixis-pointer-base
- Puntero de negación: https://huggingface.co/jinzijie-bupt/deixis-pointer-negation
- Repositorio de código: https://github.com/jinzijie-bupt/Deixis
- Artículo: https://arxiv.org/abs/2612.46275
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- Checkpoint base π0.5 LIBERO: https://github.com/Physical-Intelligence/openpi/blob/main/examples/libero/README.md
- Términos de Gemma: https://ai.google.dev/gemma/terms
