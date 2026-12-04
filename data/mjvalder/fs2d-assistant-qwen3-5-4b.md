# mjvalder/fs2d-assistant-qwen3.5-4b

## Resumen

fs2d-assistant:qwen3.5-4b es un ajuste fino (fine-tune) de Qwen/Qwen3.5-4B desarrollado por el usuario mjvalder para actuar como asistente dentro de la interfaz gráfica de FrictionSim2D, una aplicación que configura simulaciones de fricción de materiales bidimensionales mediante LAMMPS. El modelo no es un chat de propósito general: está entrenado para invocar las herramientas propias de la GUI (configurar ejecuciones AFM y sheet-on-sheet, barridos de parámetros, localizar estructuras y potenciales, consultar bases de datos de materiales, resumir y graficar resultados) y para proponer cambios que siempre esperan confirmación del usuario, sin escribir ficheros ni lanzar trabajos por sí mismo.

Se trata de la versión v6 del modelo de 4B, con 4.326.350.848 parámetros reales según los pesos en safetensors, distribuida principalmente como GGUF Q4_K_M (2,8 GB) para su uso con Ollama. La arquitectura subyacente es la del modelo base Qwen3.5-4B, sobre el que se aplicó un LoRA de rango 16 entrenado con Unsloth sobre 8124 conversaciones sintéticas generadas ejecutando las herramientas reales de la GUI.

Su relevancia radica en que demuestra un patrón de especialización vertical: un modelo pequeño (4B) ajustado con datos sintéticos de alta calidad y un esquema de herramientas fijo supera ampliamente al modelo base sin ajustar en la tarea concreta (93,2 % frente a 67,1 % de pass@1 en el conjunto de evaluación del propio autor), con una latencia mediana de 1,6 s por turno en una RTX A4000. La licencia Apache-2.0 facilita su reutilización e integración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B); ajuste mediante LoRA fusionado |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 16k tokens (configurado en el Modelfile de Ollama) |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (model.gguf); repo de 5,6 GB con Modelfile y manifest.json |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se obtiene mediante un ajuste LoRA con rango 16, alpha 32, tasa de aprendizaje 2e-4, una época y batch de 1 con 8 pasos de acumulación, entrenado con Unsloth. El conjunto de datos consta de 8124 conversaciones sintéticas (datos p10-r + p11) con el modo de razonamiento (thinking) desactivado. Las conversaciones se generaron ejecutando las herramientas reales de la GUI de FrictionSim2D; las peticiones de usuario y las respuestas finales fueron redactadas por Qwen3-14B (Apache-2.0). Aproximadamente una de cada nueve conversaciones incluye una llamada a herramienta inválida seguida del error devuelto por la herramienta y la llamada corregida, aunque la función de pérdida cubre únicamente los turnos del asistente y nunca las llamadas inválidas. Se eliminaron las peticiones parecidas al conjunto de evaluación para evitar contaminación.

El entrenamiento utilizó exactamente el mismo system prompt que envía la aplicación y la lista de herramientas renderizada tal como la produce Ollama. Este detalle es crítico: el autor advierte que usar `ollama pull hf.co/...` construiría la plantilla de chat a partir del GGUF, lo que no coincide con la forma en que se entrenó el modelo; por ello se debe emplear el Modelfile incluido, que fija el renderizador y parser integrados `qwen3.5` de Ollama, temperatura 0 y contexto de 16k. El repositorio incluye un manifest.json con el modelo base, el hash del esquema de herramientas para el que se entrenó (`06dce8f045182397`) y el sha256 de los pesos, que la GUI verifica.

## Capacidades

- Invocación de herramientas (tool calling) específicas de la GUI de FrictionSim2D: configuración de ejecuciones AFM y sheet-on-sheet, barridos de parámetros, búsqueda de estructuras y potenciales, consulta de bases de datos de materiales, resumen y generación de gráficas.
- Generación de propuestas de cambio que requieren confirmación del usuario; el modelo no escribe ficheros ni ejecuta trabajos.
- Recuperación de errores de llamada a herramienta: se entrenó con ejemplos de llamada inválida, error devuelto y llamada corregida.
- Conocimiento de dominio limitado a materiales bidimensionales y tribología (fricción simulada con LAMMPS).
- Respuestas de aclaración: el conjunto de evaluación incluye un grupo de peticiones que el modelo debe devolver preguntando en lugar de actuar.
- Modo de razonamiento (thinking) desactivado durante el entrenamiento.
- Capacidades multilingües: no disponibles; el modelo solo declara inglés.
- No es un modelo de chat de propósito general; requiere el system prompt y las definiciones de herramientas de la aplicación.

## Casos de uso

- Asistente integrado en la GUI de FrictionSim2D: el modelo interpreta la petición del investigador y propone la configuración de una simulación de fricción (por ejemplo, un barrido AFM) llamando a las herramientas de la aplicación, que el usuario revisa y confirma antes de ejecutar.
- Configuración de barridos de parámetros: traduce instrucciones en lenguaje natural sobre rangos y valores de parámetros en llamadas a las herramientas de barrido, evitando la edición manual de ficheros de entrada de LAMMPS.
- Búsqueda de estructuras y potenciales interatómicos: consulta las herramientas de localización de estructuras y potenciales disponibles en la aplicación y devuelve al usuario las opciones encontradas.
- Consulta de bases de datos de materiales: utiliza la herramienta de consulta de materiales para recuperar propiedades de materiales bidimensionales relevantes para la simulación propuesta.
- Resumen y visualización de resultados: invoca las herramientas de resumen y de generación de gráficas para presentar los resultados de una ejecución previa dentro de la GUI.
- Manejo guiado de errores: cuando una llamada a herramienta falla, el modelo lee el mensaje de error y propone una llamada corregida, lo que reduce la fricción en flujos de configuración complejos.
- Despliegue local en estaciones de trabajo de laboratorio: al ejecutarse con Ollama sobre un GGUF Q4_K_M de 2,8 GB, permite usar el asistente sin conexión ni coste de API en equipos con GPU de gama media, como la RTX A4000 empleada en la evaluación.

## Benchmarks y rendimiento

Evaluación del asistente de FrictionSim2D: 78 peticiones guionizadas en diez grupos (configuración, análisis, conocimiento de dominio, base de datos de materiales, materiales, espacio de trabajo, rechazos, parámetros, barridos y peticiones que deben devolverse como pregunta), puntuadas automáticamente según el estado final que dejan, tres ejecuciones por petición, en una NVIDIA RTX A4000.

| Modelo | pass@1 (73 peticiones núcleo) | Todas las ejecuciones | Tiempo mediano por turno |
|---|---|---|---|
| fs2d-assistant v6 (este modelo) | 93,2 % | 219/234 | 1,6 s |
| versión anterior v3, misma versión de la app | 93,2 % | 213/234 | 1,5 s |
| Qwen/Qwen3.5-4B sin ajustar (mismo prompt, medido para v3) | 67,1 % | no disponible | no disponible |

Las cinco peticiones añadidas después del conjunto núcleo (cuatro tipos nuevos de gráfica y una pantalla de carpetas) pasan en todas las ejecuciones con v6; con v3 fallaban dos de las cinco. Las peticiones largas y multiparte (por ejemplo, una pantalla AFM de 156 materiales con 14 ajustes en un solo mensaje) no se volvieron a medir para v6; en v3 el modelo preguntaba en lugar de proponer, y el autor recomienda usar un modelo alojado o dividir ese tipo de peticiones. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con la cuantización Q4_K_M publicada (2,8 GB de pesos) más la caché KV para 16k de contexto.
- GPU recomendadas: la evaluación se realizó en una NVIDIA RTX A4000; cualquier GPU con al menos 8 GB de VRAM debería acomodar el modelo con contexto completo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 8 GB, RTX 4060, RTX 4070); con GPUs de 6 GB puede requerir reducir el contexto.
- Opciones de despliegue: Ollama 0.40.7 o superior es el método previsto, usando el Modelfile incluido; el formato GGUF permite también llama.cpp. Otros motores (vLLM, TGI) no están documentados en la información disponible.
- Latencia y throughput: tiempo mediano de 1,6 s por turno en una RTX A4000 según la evaluación del autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fs2d-assistant:qwen3.5-4b (v6) | 4,33B | 16k (configurado) | 93,2 % pass@1 en la evaluación de FrictionSim2D | Apache-2.0 | GGUF en Hugging Face, uso con Ollama |
| Qwen/Qwen3.5-4B (base sin ajustar) | 4B | no disponible | 67,1 % pass@1 con el mismo prompt | Apache-2.0 | Hugging Face |
| fs2d-assistant v3 (versión anterior) | 4B | no disponible | 93,2 % pass@1, 213/234 en todas las ejecuciones | Apache-2.0 | versión previa del mismo repositorio |

No se dispone de información sobre otros asistentes especializados comparables en el ámbito de simulación de materiales.

## Limitaciones y advertencias

- No es un modelo de chat de propósito general: fuera del system prompt y del esquema de herramientas de FrictionSim2D su comportamiento no está garantizado.
- El esquema de herramientas está fijado por el hash `06dce8f045182397`; si la aplicación cambia las definiciones de herramientas, el modelo puede degradarse y la GUI lo detectará mediante el manifest.
- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Sesgos conocidos: no documentados en la información disponible, más allá de los inherentes a los datos sintéticos generados por Qwen3-14B.
- Riesgo de alucinación en conocimiento de dominio y en la selección de parámetros de simulación; el diseño de la aplicación mitiga el impacto porque toda propuesta requiere confirmación del usuario y el modelo no ejecuta acciones por sí mismo.
- Peticiones largas y multiparte (muchos materiales y ajustes en un solo mensaje) no están resueltas: en la versión v3 el modelo preguntaba en lugar de proponer, y no se ha vuelto a medir en v6.
- El uso de `ollama pull hf.co/...` produce una plantilla de chat incorrecta; es obligatorio crear el modelo con el Modelfile incluido.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mjvalder/fs2d-assistant-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de FrictionSim2D: https://github.com/mjvalder/FrictionSim2D
