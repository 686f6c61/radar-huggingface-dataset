# briskVLA/student_8L_early_ffn_fused

## Resumen

briskVLA/student_8L_early_ffn_fused es un checkpoint de tipo "student" derivado por destilación del modelo lerobot/smolvla_libero, un modelo de visión-lenguaje-acción (VLA) orientado a control robótico. Lo desarrolla el usuario briskVLA (vinculado a Carnegie Mellon University según la URL del run de W&B) y su propósito es reducir el coste computacional del experto de acciones de SmolVLA manteniendo el comportamiento del profesor sobre el benchmark LIBERO. Se trata, por tanto, de un modelo de investigación para manipulación robótica, no de un modelo de lenguaje general.

La arquitectura subyacente es SmolVLA (familia lerobot), un VLA que combina un codificador visual, un modelo de lenguaje y un experto de acciones. En este checkpoint se ha recortado la profundidad del experto de acciones a 8 capas (de ahí el sufijo 8L), se ha fijado el layout canónico "early" y se ha aplicado fusión de FFN, con un ancho de FFN de 4096 y 84,51 M de parámetros en el experto. El total de parámetros del checkpoint es de 436.313.056 (unos 436 M), con un repositorio de 1,8 GB en formato safetensors.

Su relevancia es acotada pero clara: los VLA pequeños y destilados son clave para desplegar políticas de manipulación en hardware con recursos limitados y con requisitos de latencia estrictos. El modelo se publica con un pipeline de evaluación y destilación reproducible sobre LIBERO, lo que lo hace útil como punto de partida para compresión adicional (por ejemplo, de 8L a 4L). No obstante, la información pública es escasa: no se declaran licencia, idiomas ni benchmarks de éxito en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción) con experto de acciones reducido a 8 capas, layout "early" y fusión de FFN |
| Parametros totales | 436.313.056 (aprox. 436 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Rol | student (destilado del teacher lerobot/smolvla_libero) |
| Capas del experto | 8 ([0, 1, 2, 3, 4, 5, 6, 7]) |
| Ancho de FFN del experto | 4096 |
| Parametros del experto | 84,51 M |
| Modelo base | lerobot/smolvla_libero (commit a24f1f380461) |
| Libreria | lerobot |
| Tamano del repo | 1,8 GB |

## Arquitectura y entrenamiento

El modelo es un VLA de la familia SmolVLA implementado sobre la librería lerobot. La arquitectura completa combina percepción visual, instrucción en lenguaje natural y un experto de acciones que genera trayectorias de control. En este checkpoint concreto, el experto de acciones se ha reducido a 8 capas, se ha adoptado el layout canónico "early" y se ha aplicado fusión de FFN con ancho 4096, lo que deja el experto en 84,51 M de parámetros. El resto de parámetros del sistema (codificador visual y componentes de lenguaje) completan los 436 M totales.

El entrenamiento es una destilación desde el profesor lerobot/smolvla_libero, ejecutada durante 5000 pasos con batch de 8. La función de pérdida combina pesos de velocidad (1,0), hidden (0,1), output (1,0) y ground truth (0,0), con un mapa hidden de tipo "same_depth". El mejor valor de validación de chunk_mse_teacher fue 0,1829 en el paso 4000, con un chunk_mse_gt de 0,2087 en ese mismo punto. El run de entrenamiento está registrado en W&B (625bf8ee). La model card documenta además comandos para continuar la destilación y para comprimir aún más el modelo (por ejemplo, de 8L a 4L agrupando capas y fusionando FFN).

## Capacidades

- Control robótico de manipulación: genera acciones (comandos de efector final o articulaciones) condicionadas por observaciones visuales e instrucciones en lenguaje natural, sobre el benchmark LIBERO.
- Percepción visual integrada: procesa imágenes del entorno como entrada para producir políticas de actuación.
- Seguimiento de instrucciones: acepta descripciones en lenguaje natural de la tarea a ejecutar.
- Destilación y compresión: sirve como punto de partida para destilar a estudiantes más pequeños (por ejemplo, 8L a 4L) mediante los scripts incluidos.
- Evaluación reproducible: incluye comandos para evaluar en LIBERO con K=10 y K=1, y para medir latencia.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, matemáticas ni generación de texto libre; no es un modelo de propósito general.

## Casos de uso

- Investigación en manipulación robótica sobre LIBERO: usar el checkpoint como política student para comparar éxito y latencia frente al profesor smolvla_libero en las tareas del benchmark, con los scripts de evaluación incluidos.
- Destilación adicional y compresión de modelos: emplear el comando build_student.py para reducir de 8L a 4L y estudiar la degradación de chunk_mse y de tasa de éxito, aprovechando que el checkpoint ya está en formato student.
- Despliegue en hardware con recursos limitados: al tener solo 436 M de parámetros y 1,8 GB de pesos, es candidato para inferencia en GPUs de gama media o en plataformas embebidas con aceleración, midiendo latencia con latency.py.
- Estudio de latencia y throughput en tiempo real: el script de latencia permite caracterizar el coste por paso de control, relevante para bucles de control robótico con restricciones temporales.
- Reproducibilidad de experimentos de destilación: el run de W&B y los hiperparámetros documentados permiten replicar el entrenamiento y comparar variantes de layout y fusión de FFN.
- Base para fine-tuning específico de tarea: partir del student destilado y ajustar en un conjunto reducido de demostraciones para una tarea concreta, reduciendo el coste frente a entrenar desde el profesor.

## Benchmarks y rendimiento

La model card no publica tasas de éxito en LIBERO ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), que además no aplican a un VLA. Los únicos datos numéricos disponibles son métricas de destilación:

| Metrica | Valor |
|---|---|
| Best val chunk_mse_teacher | 0,1829 (paso 4000) |
| Val chunk_mse_gt en el mejor punto | 0,2087 |
| Pasos de entrenamiento | 5000 |
| Batch | 8 |

No se han publicado resultados de benchmarks de éxito en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 436 M de parámetros y pesos safetensors de 1,8 GB, la inferencia en precisión completa requeriría del orden de 2-3 GB de VRAM, y menos con cuantización (no documentada).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPUs consumer como RTX 3060/4060 o superiores, así como en A100/H100 para evaluación a gran escala.
- Cabe en GPU consumer: probablemente sí, dado el tamaño, aunque no hay confirmación oficial ni requisitos declarados.
- Opciones de despliegue: la librería lerobot es la vía documentada (scripts run_eval.sh y latency.py); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son el entorno natural para un VLA.
- Latencia y throughput: no disponibles; la model card incluye un script para medirlos, pero no publica resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| briskVLA/student_8L_early_ffn_fused | 436 M (experto 84,51 M) | no disponible | VLA para LIBERO | no disponible | Hugging Face |
| lerobot/smolvla_libero (profesor) | no disponible | no disponible | VLA para LIBERO | no disponible | Hugging Face |
| Otras variantes de briskVLA (p. ej. 4L) | no disponible | no disponible | VLA para LIBERO | no disponible | Hugging Face (referenciadas en la model card) |

La comparación cuantitativa con alternativas no es posible con la información disponible, ya que no se publican tasas de éxito ni latencias comparadas.

## Limitaciones y advertencias

- Ámbito restringido: es un modelo de control robótico para LIBERO, no un modelo de lenguaje general; no debe usarse para generación de texto, código o razonamiento.
- Licencia no declarada: no se especifica licencia, por lo que el uso comercial es incierto y requiere contactar con el autor.
- Idiomas no declarados: se desconoce el soporte multilingüe de las instrucciones.
- Riesgo de degradación por destilación: el student puede divergir del profesor en estados no cubiertos por el dataset; el chunk_mse_gt de 0,2087 frente al de profesor indica un error residual no nulo.
- Sin benchmarks de éxito publicados: no hay evidencia pública de tasa de éxito en LIBERO, solo métricas de destilación.
- Sesgos y alucinaciones: no evaluados; en un VLA, el fallo se manifiesta como acciones incorrectas o inseguras, no como texto inventado, con riesgo físico en entornos reales.
- Generalización limitada: entrenado sobre LIBERO, por lo que el rendimiento fuera de esa distribución no está garantizado.
- Repositorio pequeño y reciente: 44 descargas y 0 likes en el momento de la consulta, sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/briskVLA/student_8L_early_ffn_fused
- Modelo base (profesor): https://huggingface.co/lerobot/smolvla_libero
- Run de entrenamiento en W&B: https://wandb.ai/djonnala-carnegie-mellon-university/briskVLA/runs/625bf8ee
- Librería lerobot: https://github.com/huggingface/lerobot
