# MxN0620/AutoVLA-NAVSIM-Frequency

## Resumen

AutoVLA-NAVSIM-Frequency es un conjunto de dos checkpoints de investigacion derivados de Qwen2.5-VL-3B-Instruct mediante ajuste fino supervisado (SFT) sobre el benchmark NAVSIM de conduccion autonoma. Lo publica el usuario MxN0620 en Hugging Face y aplica la arquitectura AutoVLA, desarrollada por el UCLA Mobility Lab, que convierte un modelo vision-lenguaje en un planificador de trayectorias para vehiculos autonomos.

El modelo resuelve el problema de la planificacion de movimiento end-to-end a partir de observaciones multimodales (imagenes de camaras y estado del vehiculo), emitiendo trayectorias futuras en lugar de texto libre. La particularidad de esta publicacion es que ofrece dos variantes entrenadas con distinta frecuencia de anclaje temporal: 2 Hz (25 epocas, paso de optimizador 80.700) y 10 Hz (5 epocas, paso 69.480), ambas con tamano de lote 32.

Es relevante porque permite estudiar como afecta la frecuencia de muestreo de las anclas de trayectoria al rendimiento del planificador sobre NAVSIM, un benchmark de referencia en conduccion autonoma. El modelo base aporta 3.000 millones de parametros y capacidad de vision-lenguaje, pero la licencia Qwen Research restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AutoVLA sobre transformer vision-lenguaje Qwen2.5-VL (modelo base Qwen2.5-VL-3B-Instruct) |
| Parametros totales | 3.000 millones (aproximado, segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en precision original, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (uso no comercial) |
| Formato de pesos | PyTorch checkpoint (`final-model-only.ckpt`, `state_dict`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer vision-lenguaje que procesa imagenes y texto, y le aplica la arquitectura AutoVLA del UCLA Mobility Lab. AutoVLA adapta la salida del modelo para producir trayectorias de conduccion, de modo que el ajuste fino transforma la generacion de lenguaje en prediccion de movimiento. El entrenamiento se realizo con ajuste fino supervisado "answer-only" sobre el dataset NAVSIM, es decir, optimizando unicamente las respuestas objetivo.

Se publican dos checkpoints diferenciados por la frecuencia de las anclas de trayectoria: uno a 2 Hz (25 epocas, 80.700 pasos de optimizador) y otro a 10 Hz (5 epocas, 69.480 pasos), ambos con lote de 32. El checkpoint de 2 Hz conserva los 825 tensores del checkpoint final de entrenamiento con sus tipos de datos y valores exactos; el de 10 Hz es el artefacto original usado para inferencia en NAVTEST. Cada directorio incluye un `weights-manifest.json` con longitudes en bytes y digests SHA-256 para verificacion de integridad. No se documentan en la informacion disponible detalles sobre volumen de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Planificacion de trayectorias de conduccion autonoma a partir de observaciones multimodales sobre el entorno NAVSIM.
- Procesamiento vision-lenguaje heredado de Qwen2.5-VL-3B-Instruct (comprension de imagenes y texto).
- Prediccion de movimiento a dos frecuencias de anclaje distintas (2 Hz y 10 Hz).
- Inferencia en NAVTEST segun el flujo del checkpoint de 10 Hz.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en planificacion end-to-end: utilizar los checkpoints para reproducir o extender experimentos de AutoVLA sobre NAVSIM y comparar el efecto de la frecuencia de anclaje (2 Hz frente a 10 Hz) en la calidad de las trayectorias.
- Estudio de frecuencia de muestreo: analizar como 25 epocas a 2 Hz frente a 5 epocas a 10 Hz afectan a la suavidad y precision de las trayectorias predichas, aprovechando que ambos checkpoints comparten inicializacion.
- Base para ablaciones academicas: emplear el modelo como punto de partida para experimentos de ajuste fino con otras frecuencias, tamanos de lote o esquemas de supervision sobre NAVSIM.
- Evaluacion comparativa de arquitecturas VLA: contrastar AutoVLA con otros planificadores vision-lenguaje en el mismo benchmark, ya que el checkpoint es compatible con el codigo de UCLA Mobility Lab.
- Docencia y formacion: usar el modelo como ejemplo practico de adaptacion de un VLM general a una tarea de control y planificacion en robotica y automocion.
- Verificacion de integridad de pesos: servir como referencia para practicas de publicacion reproducible gracias a los manifiestos con digests SHA-256 incluidos en cada directorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 29,9 GB e incluye dos checkpoints; un unico checkpoint de 3.000 millones de parametros en precision de 16 bits requiere aproximadamente 6-7 GB de VRAM, mas memoria para el codificador visual y los estados de inferencia.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia de un checkpoint en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 12-24 GB de VRAM para un solo checkpoint en FP16; no se han publicado versiones cuantizadas.
- Opciones de despliegue: carga mediante PyTorch (`torch.load` con `weights_only=True` y `map_location="cpu"`) e instanciacion del modelo AutoVLA NAVSIM correspondiente; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoVLA-NAVSIM-Frequency (este) | ~3.000 M | no disponible | Planificacion en NAVSIM | qwen-research (no comercial) | Hugging Face, checkpoints PyTorch |
| Qwen2.5-VL-3B-Instruct (base) | ~3.000 M | no disponible | Vision-lenguaje general | qwen-research | Hugging Face, safetensors |
| AutoVLA (implementacion original, UCLA Mobility Lab) | no disponible | no disponible | Planificacion en conduccion autonoma | licencia academica del repositorio | GitHub |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso a fines no comerciales; cualquier despliegue comercial requiere autorizacion de Qwen.
- El modelo esta entrenado exclusivamente sobre NAVSIM y no se ha validado en entornos reales de conduccion; no debe usarse en vehiculos sin validacion adicional.
- Riesgo de alucinacion y de trayectorias fisicamente inviables inherente a los modelos generativos; requiere comprobaciones de seguridad en cualquier pipeline.
- No se documentan sesgos conocidos, cobertura idiomatica ni limitaciones de contexto en la informacion disponible.
- Los checkpoints son artefactos de investigacion con cero descargas y sin validacion externa; la carga exige coincidencia estricta de claves con el modelo AutoVLA NAVSIM correspondiente.
- El uso del codigo AutoVLA esta sujeto ademas a la licencia de software academico del UCLA Mobility Lab.
- No se ofrecen versiones cuantizadas ni integracion con frameworks de servicio estandar, lo que complica el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MxN0620/AutoVLA-NAVSIM-Frequency
- Modelo base Qwen2.5-VL-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio AutoVLA (UCLA Mobility Lab): https://github.com/ucla-mobility/AutoVLA
- Licencia de software AutoVLA: https://github.com/ucla-mobility/AutoVLA/blob/main/LICENSE
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/66285546d2b821cf421d4f5eb2576359d3770cd3/LICENSE
