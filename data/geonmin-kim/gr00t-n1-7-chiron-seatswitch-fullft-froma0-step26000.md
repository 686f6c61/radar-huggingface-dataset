# geonmin-kim/GR00T-N1.7-chiron-seatswitch-fullft-fromA0-step26000

## Resumen

GR00T-N1.7-chiron-seatswitch-fullft-fromA0-step26000 es un checkpoint de robótica derivado de nvidia/GR00T-N1.7-3B, un modelo visión-lenguaje-acción (VLA) de 3.144 millones de parámetros desarrollado originalmente por NVIDIA. El autor, geonmin-kim, ha realizado un ajuste fino completo (todos los parámetros, incluidos el codificador visual, el modelo de lenguaje y la cabeza de acción) sobre un conjunto de datos propio de demostraciones de manipulación de un interruptor de asiento de vehículo, recogido con un brazo Duco GCR7.

El modelo resuelve un problema muy concreto: predecir la posición donde debe pulsarse un interruptor de asiento a partir de imágenes de muñeca (color y profundidad), el estado articular de seis articulaciones y una instrucción en lenguaje natural. No ejecuta el empuje físico; genera etiquetas de 15 campos (posición de pulsación relativa al punto de mira, eje del interruptor, dirección, velocidad, límite de fuerza, timeout y switch objetivo) que un controlador separado utiliza para actuar.

Es relevante como ejemplo de adaptación de un VLA generalista a una tarea de precisión mediante ajuste fino completo con datos limitados (1.016 episodios, de los cuales 102 quedan en hold-out). El entrenamiento se realizó en 8 GPU NVIDIA B300 durante unas 3 horas, partiendo de un checkpoint previo con el VLM congelado y continuando con todos los parámetros durante 26.000 pasos adicionales. La licencia derivada es la NVIDIA Open Model License.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) basada en GR00T N1.7; incluye codificador visual, modelo de lenguaje y cabeza de acción con flow-matching |
| Parámetros totales | 3.144.016.000 (3.144 M) |
| Parámetros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors sin cuantización declarada) |
| Idiomas soportados | no disponible (las instrucciones del dataset están en coreano, pero no se declara cobertura multilingüe) |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors (model.safetensors), con config.json y preprocesadores LeRobot |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7-3B: un VLA que combina un codificador visual, un modelo de lenguaje y una cabeza de acción entrenada con flow-matching. El ajuste fino es completo: se actualizan los 3.144 M de parámetros (codificador visual, modelo de lenguaje y cabeza de acción) sobre el embodiment `new_embodiment`. El punto de partida es un checkpoint previo entrenado 13.000 pasos con el VLM congelado (geonmin-kim/GR00T-N1.7-chiron-seatswitch-frozenVLM-step13000), sobre el que se realizan 26.000 pasos adicionales con batch 64 (8 GPU × 8), learning rate 3e-5 con scheduler cosine y warmup del 5 %, y dropout de estado articular de 0,2. La normalización es min-max q01·q99, y la columna de posición de pulsación se calcula con cuatro muestras por fotograma según `stats.json`.

Los datos provienen del dataset geonmin-kim/chiron-seat-switch-duco-gcr7, con 1.016 episodios de los que 102 se reservan para hold-out (10 % por tarea, estratificado por fecha de grabación, seed 0). La entrada combina imagen de color de muñeca, imagen de profundidad de 3 canales, seis posiciones articulares e instrucción textual; en las etapas 2 y 3 se recortan parches de 0,2 m y 0,1 m alrededor del punto de mira y se remuestrean a 640×480. La salida son 15 campos repetidos a lo largo de un chunk de 40 pasos. El entrenamiento se ejecutó en 8 NVIDIA B300 durante aproximadamente 3 horas.

## Capacidades

- Predicción de posición de pulsación sobre un interruptor de asiento a partir de imagen de color y profundidad de muñeca.
- Estimación del eje del interruptor, dirección de actuación, velocidad, límite de fuerza y timeout.
- Selección del switch objetivo entre cinco candidatos.
- Procesamiento de instrucciones en lenguaje natural (en coreano en el dataset de entrenamiento).
- Fusión de modalidades: visión RGB, profundidad, estado articular de 6 articulaciones y texto.
- Generación de chunks de acción de 40 pasos con valores repetidos para estabilidad.
- No incluye tool calling ni function calling.
- No se declaran capacidades de agente multi-paso ni modo de razonamiento explícito.
- No se declaran capacidades de audio.

## Casos de uso

- Automatización de pruebas de interruptores en líneas de montaje: el modelo predice el punto exacto de pulsación a partir de la cámara de muñeca y el estado articular, y un controlador separado ejecuta el empuje; adecuado porque la salida incluye límite de fuerza y timeout para operar con seguridad.
- Robótica de asistencia en entornos de fabricación: integrado en un brazo Duco GCR7, permite que un operario indique en lenguaje natural qué interruptor accionar y el modelo calcule la geometría de la pulsación.
- Investigación en adaptación de VLA a tareas de precisión: sirve como referencia de ajuste fino completo sobre GR00T N1.7 con un dataset pequeño (1.016 episodios), útil para estudiar sobreajuste y curvas de validación.
- Generación de etiquetas sintéticas para entrenamiento de controladores: las 15 columnas de salida pueden usarse como supervisión para entrenar políticas de control de bajo nivel.
- Prototipado de pipelines LeRobot: el checkpoint incluye preprocesadores y postprocesadores LeRobot, lo que facilita integrarlo en flujos existentes de la librería.
- Evaluación de robustez multimodal: al combinar profundidad, color y estado articular, permite estudiar la contribución de cada modalidad en tareas de localización fina.
- Docencia y demostraciones de VLA: el repositorio incluye `preview.jpg` con ejemplos por etapa y código de procesamiento (`chiron_data.py`, `prep.py`, `train.py`), lo que facilita reproducir el flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un modelo de robótica. El autor proporciona la pérdida de validación (flow-matching) sobre el hold-out a lo largo del entrenamiento:

| Paso | Pérdida de validación (hold-out) |
|---|---|
| 1000 | 0,0253 |
| 2000 | 0,0222 |
| 3000 | 0,0220 |
| 4000 | 0,0215 |
| 5000 | 0,0241 |
| 6000 | 0,0225 |
| 7000 | 0,0241 |
| 8000 | 0,0249 |
| 9000 | 0,0239 |
| 10000 | 0,0256 |
| 11000 | 0,0254 |
| 12000 | 0,0259 |
| 13000 | 0,0265 |
| 14000 | 0,0279 |
| 15000 | 0,0291 |
| 16000 | 0,0285 |
| 17000 | 0,0297 |
| 18000 | 0,0320 |
| 19000 | 0,0328 |
| 20000 | 0,0353 |
| 21000 | 0,0363 |
| 22000 | 0,0375 |
| 23000 | 0,0386 |
| 24000 | 0,0384 |
| 25000 | 0,0387 |
| 26000 | 0,0387 |

La pérdida mínima se alcanza en el paso 4000 (0,0215) y a partir de ahí aumenta de forma sostenida hasta 0,0387 en el paso 26000, lo que indica sobreajuste. El autor indica que la métrica de error de posición de pulsación (mm) y la tasa de acierto del switch objetivo en inferencia de 3 etapas aún no se han medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 3.144 M de parámetros en fp16, los pesos ocupan aproximadamente 6,3 GB; en fp32, unos 12,6 GB (tamaño del repo). A ello hay que sumar memoria para el codificador visual, los buffers de preprocesado y el estado de inferencia.
- GPU recomendadas: el entrenamiento se realizó en 8 NVIDIA B300. Para inferencia, se puede considerar A100, H100 o GPUs con al menos 16-24 GB de VRAM, aunque no hay cifras oficiales.
- GPU de consumo: probablemente cabe en RTX 4090 (24 GB) en fp16, pero no se ha verificado ni documentado.
- Opciones de despliegue: LeRobot (librería declarada), con preprocesadores y postprocesadores incluidos. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-chiron-seatswitch-fullft-fromA0-step26000 | 3.144 M | no disponible | VLA para pulsación de interruptor de asiento | NVIDIA Open Model License | Hugging Face (geonmin-kim) |
| nvidia/GR00T-N1.7-3B | 3.144 M (base) | no disponible | VLA generalista | NVIDIA Open Model License | Hugging Face (NVIDIA) |
| geonmin-kim/GR00T-N1.7-chiron-seatswitch-frozenVLM-step13000 | 3.144 M | no disponible | VLA con VLM congelado para la misma tarea | NVIDIA Open Model License | Hugging Face (geonmin-kim) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sobreajuste evidente: la pérdida de validación aumenta desde el paso 4000 hasta el 26000, por lo que el checkpoint final puede no ser el mejor para generalización.
- No se han medido métricas de éxito en inferencia (error en mm ni tasa de acierto del switch), lo que impide validar su utilidad real en producción.
- El modelo solo predice etiquetas; no ejecuta el empuje. Requiere un controlador externo para la actuación física.
- Entrenado con un dataset específico de un brazo Duco GCR7 y un entorno concreto; probablemente no generaliza a otras configuraciones sin reentrenamiento.
- Idiomas: las instrucciones del dataset están en coreano; no se declara soporte multilingüe.
- Licencia NVIDIA Open Model License: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar (no es Apache 2.0 ni MIT).
- Riesgo de alucinación en la selección del switch objetivo y en la estimación de fuerza o timeout, especialmente fuera de la distribución de entrenamiento.
- Sin datos de benchmarks estándar ni de latencia, lo que dificulta comparar su rendimiento con alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geonmin-kim/GR00T-N1.7-chiron-seatswitch-fullft-fromA0-step26000
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Checkpoint previo con VLM congelado: https://huggingface.co/geonmin-kim/GR00T-N1.7-chiron-seatswitch-frozenVLM-step13000
- Dataset de entrenamiento: https://huggingface.co/datasets/geonmin-kim/chiron-seat-switch-duco-gcr7
