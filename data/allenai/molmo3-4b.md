# allenai/Molmo3-4B

## Resumen

Molmo3-4B es un modelo vision-lenguaje (VLM) completamente abierto desarrollado por el Allen Institute for AI (Ai2), disenado especificamente para comprension espacial y 3D, grounding y razonamiento encarnado (embodied reasoning). Combina la percepcion geometrica, el grounding 2D y 3D, el razonamiento espacial y las capacidades de imagen, video y multiples imagenes heredadas de Molmo2 en un unico modelo de aproximadamente 4.876 millones de parametros. Se construye sobre el modelo de lenguaje Qwen/Qwen3-4B-Instruct-2507 y el codificador visual google/siglip2-so400m-patch14-384.

El modelo destaca por estimar propiedades 3D de bajo nivel (campo de vision de camara, profundidad metrica en un punto, normales de superficie y puntos correspondientes entre vistas), realizar grounding en 2D y 3D mediante expresiones de referencia libres, y razonar sobre el espacio y las acciones con affordances, instrucciones paso a paso ancladas en puntos y trayectorias. Todo ello bajo licencia Apache 2.0, lo que lo hace especialmente relevante para investigacion y despliegue comercial en robotica, vision por computador e interfaces multimodales.

Frente a otros VLM que escriben coordenadas como texto, Molmo3 emplea cabezas separadas para pointing y segmentacion, lo que mejora la precision del grounding. Esta variante de 4B es la mas ligera de la familia (existe tambien una de 8B) y esta pensada para entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje multimodal: codificador visual SigLIP2-so400m-patch14-384 + LLM Qwen3-4B-Instruct-2507, con cabezas dedicadas de pointing y segmentacion |
| Parametros totales | 4.876.182.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; repo de 19,5 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Molmo3-4B es un modelo multimodal que combina un codificador visual SigLIP2 (so400m, patch14, resolucion 384) con el modelo de lenguaje Qwen3-4B-Instruct-2507 como backbone de razonamiento y generacion de texto. A diferencia de los VLM que representan coordenadas como texto, incorpora cabezas de salida separadas para pointing y segmentacion, que emiten identificadores de localizacion procesados posteriormente por el procesador para devolver puntos en pixeles, mascaras de segmentacion, cajas 3D, profundidad y normales de superficie.

El modelo se entrena sobre conjuntos de datos publicos de terceros y un conjunto de nuevos datasets que Ai2 ha anunciado que publicara. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. La integracion nativa en Transformers (version 5.26 o superior) y el soporte de vLLM mediante el repositorio allenai/molmo3-vllm facilitan su despliegue en produccion.

## Capacidades

- Estimacion de propiedades 3D de bajo nivel: campo de vision de camara, profundidad metrica en un punto, normales de superficie y puntos correspondientes entre vistas.
- Grounding 2D y 3D: puntos, mascaras de segmentacion, puntos con profundidad o normal de superficie, y cajas delimitadoras 3D a partir de expresiones de referencia libres.
- Razonamiento espacial y sobre acciones: affordance pointing, instrucciones paso a paso ancladas en puntos y direcciones de movimiento (DoPoints), trayectorias y QA espacial y encarnado.
- Comprension de imagenes, videos y multiples imagenes: QA, captioning, conteo, video pointing y tracking.
- Conversacion multimodal multi-turno.
- Salida estructurada de grounding mediante cabezas dedicadas (no como texto).
- Soporte de video con metadatos de resolucion para devolver coordenadas en pixeles.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Robotica y manipulacion: el modelo puede generar affordance points y trayectorias ancladas en la imagen para guiar el agarre o el movimiento de un brazo robotico, gracias a su capacidad de razonamiento espacial y embodied QA.
- Reconstruccion 3D y fotogrametria asistida: estimacion de profundidad metrica, normales de superficie y puntos correspondientes entre vistas para tareas de SLAM o generacion de mallas.
- Anotacion automatica de datasets: grounding 2D y 3D con mascaras de segmentacion y cajas delimitadoras a partir de descripciones en lenguaje natural, reduciendo el trabajo manual en pipelines de etiquetado.
- Realidad aumentada e inspeccion industrial: localizacion de objetos y superficies en imagenes con profundidad y normales para superponer informacion o detectar defectos en entornos fisicos.
- Analisis de video con tracking: seguimiento de objetos y pointing en video para vigilancia, deportes o analisis de trafico, usando la capacidad de video pointing y tracking.
- Asistentes de accesibilidad: descripcion espacial detallada de escenas (posiciones, distancias, orientaciones) para personas con discapacidad visual, apoyandose en QA espacial y captioning.
- Automatizacion de tareas de e-commerce: extraccion de atributos geometricos de productos (dimensiones estimadas, orientacion) a partir de imagenes multiples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (4,876 mil millones de parametros) se requieren aproximadamente 10-12 GB solo para los pesos, mas el overhead del codificador visual y las activaciones; en la practica se recomienda al menos 16 GB de VRAM.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia comoda en bfloat16. En GPUs con 16 GB puede ser necesario cuantizar o usar descarga por capas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 4080 (16 GB) con cuantizacion, aunque la model card no documenta cuantizaciones oficiales.
- Opciones de despliegue: Transformers (version 5.26 o superior) de forma nativa; vLLM mediante el repositorio allenai/molmo3-vllm. No se documentan integraciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo3-4B | 4,876 mil millones | no disponible | VLM espacial y 3D con cabezas de grounding | Apache 2.0 | Hugging Face |
| Molmo3-8B | no disponible | no disponible | VLM espacial y 3D, variante mayor de la misma familia | Apache 2.0 | Hugging Face |
| Molmo2 | no disponible | no disponible | VLM general de imagen, video y multiples imagenes | no disponible | Hugging Face |

Los datos de rendimiento comparativo entre estas variantes no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles de forma oficial; el rendimiento en otros idiomas no esta garantizado.
- La model card no detalla la longitud de contexto soportada, lo que dificulta planificar conversaciones o videos largos.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en estimaciones de profundidad o coordenadas 3D en escenas ambiguas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o robustez.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo se entrena con datasets de terceros cuyas condiciones pueden imponer restricciones adicionales; conviene revisar las licencias de los datos subyacentes.
- Requiere Transformers 5.26 o superior; con versiones anteriores es necesario usar `trust_remote_code=True` y una revision concreta del repositorio.
- El soporte de vLLM depende de un repositorio especifico (allenai/molmo3-vllm), lo que puede limitar la portabilidad a otros motores de inferencia.
- La precision del grounding depende de la resolucion de entrada y de los metadatos de tamano de imagen o video proporcionados al procesador.

## Enlaces

- Hugging Face: https://huggingface.co/allenai/Molmo3-4B
- Paper: https://allenai.org/papers/molmo3
- Blog: https://allenai.org/blog/molmo3
- Codigo: https://github.com/allenai/molmo3
- vLLM: https://github.com/allenai/molmo3-vllm
- Demo: https://playground.allenai.org/?model=molmo3-8b
- Coleccion de modelos: https://huggingface.co/collections/allenai/molmo3
- Variante 8B: https://huggingface.co/allenai/Molmo3-8B
- Coleccion Molmo2: https://huggingface.co/collections/allenai/molmo2
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
