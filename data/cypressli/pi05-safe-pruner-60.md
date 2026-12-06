# CypressLI/pi05-safe-pruner-60

## Resumen

pi05-safe-pruner-60 es una adaptación del modelo de robótica π0.5 (pi05) a la que se ha aplicado SAFE-Pruner, una técnica de poda de tokens visuales en tiempo de inferencia, con una ratio configurada del 60 %. El modelo lo publica el usuario CypressLI en Hugging Face y deriva del checkpoint maple0617/pi05-robot32-30k (revisión 5b4dab1e938b1f1b8b8e51564860c1b9929c3c3d), un modelo de política robótica de tipo vision-language-action (VLA).

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo entrenado desde cero, sino de un paquete de despliegue que aplica poda sobre los tokens visuales en el momento de la inferencia. El propio autor aclara que la ratio configurada (60 %) no equivale a la ratio de poda realizada de forma agregada entre capas, y que no se reduce el tamaño de los tensores de pesos almacenados. El repositorio ocupa 12,5 GB e incluye un ZIP con checkpoint, estadísticas de normalización, tokenizador, código de inferencia, configuración y registros de verificación.

El modelo está pensado para control robótico a partir de entradas RGB de tres cámaras (cabeza, muñeca izquierda y muñeca derecha), con batch de inferencia 1, chunks de acción de 50 pasos y 10 pasos de denoising. La validación publicada se limita a replay offline de demostraciones reales y comprobaciones de consistencia del paquete, sin evidencia de éxito en bucle cerrado sobre un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (VLA) basada en π0.5, con poda de tokens visuales SAFE-Pruner en inferencia |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se remite a las licencias del checkpoint upstream conservadas en el ZIP) |
| Formato de pesos | checkpoint dentro de un ZIP (pi05_safe_pruner_60.zip); formato de tensores no especificado |
| Modelo base | maple0617/pi05-robot32-30k (revision 5b4dab1e938b1f1b8b8e51564860c1b9929c3c3d) |
| Ratio de poda configurada | 60 % (no equivale a la ratio realizada entre capas) |
| Entradas | RGB de camara de cabeza, muñeca izquierda y muñeca derecha |
| Batch de inferencia | 1 |
| Chunk de accion | 50 pasos |
| Pasos de denoising | 10 |
| Tamano del repositorio | 12,5 GB (archivo: 12.454.269.064 bytes) |
| SHA-256 del archivo | e9b6e297933694642e3bb832780bd7fc2835d60ee59d1b3a70833ad2f7fb190e |

## Arquitectura y entrenamiento

La arquitectura subyacente es π0.5, un modelo de política robótica de tipo vision-language-action que combina un codificador visual con un modelo de lenguaje y un cabezal de acciones con denoising iterativo (10 pasos en esta configuración). Sobre esa base, SAFE-Pruner introduce poda de tokens visuales en tiempo de inferencia: se descartan tokens de las imágenes de entrada antes de procesarlos, reduciendo el coste computacional del codificador visual sin modificar los pesos almacenados.

No se ha realizado un entrenamiento adicional para esta publicación. El autor indica explícitamente que la poda se aplica en inferencia y que no se trata de un checkpoint entrenado por separado ni de una reducción de los tensores de pesos guardados. Por tanto, no hay información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en esta adaptación; esos datos corresponderían al checkpoint base maple0617/pi05-robot32-30k, no disponibles en la información proporcionada. La innovación técnica destacable es precisamente el mecanismo de poda selectiva de tokens visuales con una ratio configurable (60 % en esta variante), manteniendo las convenciones de entrada y de coordenadas de acción del checkpoint original.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales de tres cámaras (cabeza, muñeca izquierda y muñeca derecha).
- Control de manipulación con chunks de acción de 50 pasos y 10 pasos de denoising.
- Poda de tokens visuales en inferencia con ratio configurada del 60 %, orientada a reducir el coste del codificador visual.
- Inferencia offline por lotes (batch 1) mediante el script incluido `scripts/infer_npz.py`, con entrada y salida en formato NPZ.
- Verificación de integridad del paquete mediante `scripts/verify_package.py` y `SHA256SUMS`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso genérico, multilingüismo ni modos de pensamiento en la información disponible.

## Casos de uso

- Replay offline de demostraciones reales: el paquete incluye `examples/input.npz` y permite ejecutar inferencia sin enviar comandos a un robot físico, útil para validar la pipeline antes de conectar un controlador.
- Evaluación de técnicas de poda de tokens visuales: investigadores pueden comparar la variante al 60 % con el checkpoint base para medir el impacto de la poda en la calidad de las acciones generadas.
- Prototipado de políticas VLA en laboratorio: sirve como punto de partida para experimentos de manipulación con tres cámaras, respetando las convenciones de entrada y acción del checkpoint original.
- Integración en pipelines de investigación con control de versiones: el ZIP incluye configuración, tokenizador y estadísticas de normalización, lo que facilita la reproducibilidad de experimentos.
- Análisis de compromiso precisión-coste: al aplicar poda en inferencia sin reentrenar, permite estudiar si la reducción de tokens visuales mantiene la calidad de las predicciones en tareas concretas.
- Despliegue controlado en banco de pruebas: tras leer `README_先读我.txt`, puede conectarse a un controlador en un entorno supervisado, aunque la validación publicada no demuestra éxito en bucle cerrado físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona registros de validación sobre replay offline de demostraciones reales y comprobaciones de consistencia del paquete, sin métricas numéricas de éxito de tarea ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 12,5 GB, lo que da una cota inferior orientativa del espacio necesario para cargar el checkpoint, pero no se especifica el consumo real en GPU.
- GPU recomendadas: no disponible. El script de ejemplo usa `CUDA_VISIBLE_DEVICES=0`, lo que implica una única GPU, pero no se indica modelo concreto.
- Cabe en GPU de consumo: no confirmado. Dado el tamaño del paquete (12,5 GB) y la ausencia de datos de cuantización, no puede afirmarse que quepa en tarjetas de 16 GB o 24 GB sin verificación empírica.
- Opciones de despliegue: el paquete proporciona su propio entorno con `requirements.lock.txt`, `scripts/verify_package.py` y `scripts/infer_npz.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para un modelo de política robótica de este tipo.
- Latencia y throughput: no disponibles. Solo se conoce batch 1, chunk de 50 pasos y 10 pasos de denoising, sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Poda | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-safe-pruner-60 | no disponible | no disponible | 60 % configurado (inferencia) | no disponible | Hugging Face, 0 descargas |
| maple0617/pi05-robot32-30k (base) | no disponible | no disponible | sin poda | no disponible | Hugging Face |
| π0.5 original (upstream) | no disponible | no disponible | no aplica | no disponible | no disponible en la informacion |

La comparación se limita al linaje directo del modelo, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas de la misma categoría (políticas VLA para manipulación robótica). Cualquier comparación cuantitativa con otros modelos VLA requeriría benchmarks que no se han publicado.

## Limitaciones y advertencias

- La ratio de poda configurada (60 %) no es la ratio realizada de forma agregada entre capas; el autor lo advierte explícitamente.
- La poda se aplica en inferencia y no reduce el tamaño de los pesos almacenados, por lo que el ahorro de memoria es limitado y el coste computacional se reduce solo en la parte visual.
- La validación se restringe a replay offline de demostraciones reales y comprobaciones de consistencia del paquete; no hay evidencia de éxito en tareas físicas en bucle cerrado.
- No es una release oficial del método SAFE-Pruner ni del checkpoint upstream; es una adaptación de despliegue de un tercero.
- La licencia no está disponible en la información proporcionada; el autor remite a las licencias y avisos del checkpoint upstream conservados dentro del ZIP. Es imprescindible revisarlos antes de cualquier uso comercial.
- El modelo está orientado a robótica y no a generación de texto general; no se documentan capacidades multilingües, de código ni de razonamiento simbólico.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; en un modelo de política robótica el riesgo se traduce en acciones incorrectas o inseguras.
- Antes de conectar un controlador físico debe leerse `README_先读我.txt`; el ejemplo incluido no envía comandos a ningún robot.
- El repositorio tiene 0 descargas y 0 likes, lo que implica ausencia de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CypressLI/pi05-safe-pruner-60
- Checkpoint base: https://huggingface.co/maple0617/pi05-robot32-30k
- Paquete de descarga: https://huggingface.co/CypressLI/pi05-safe-pruner-60/blob/main/pi05_safe_pruner_60.zip
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
