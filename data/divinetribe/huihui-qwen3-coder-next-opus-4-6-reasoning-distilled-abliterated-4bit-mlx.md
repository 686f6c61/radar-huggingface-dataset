# divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx

## Resumen

Este repositorio contiene una conversión a MLX en cuantización de 4 bits del modelo `huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated`, un Qwen3-Coder-Next de 80.000 millones de parámetros con arquitectura MoE (unos 3.000 millones activos) al que se destilaron trazas de razonamiento de Claude Opus 4.6 y que posteriormente fue sometido a un proceso de *abliteration* (eliminación de direcciones de rechazo). El autor del repositorio, divinetribe, publica esta conversión con las etiquetas `deprecated`, `do-not-use` y `cautionary-tale`, y advierte explícitamente de que no debe utilizarse en tareas reales de programación.

La relevancia de esta ficha es negativa: constituye un caso documentado de cómo la combinación de destilación de razonamiento sobre un modelo de código y *abliteration* degrada de forma severa la capacidad de convergencia. En las pruebas publicadas por el propio autor, el modelo falla en tareas de generación de código de un solo disparo y en tareas agénticas, quedando por detrás de un coder convencional mucho más pequeño. El repositorio ocupa 44,9 GB y acumula 441 descargas y 1 *like*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según la model card del modelo base Qwen3-Coder-Next |
| Parametros totales | 80.000 millones (80B) según la model card |
| Parametros activos | 3.000 millones (A3B) según la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en formato MLX (conversión del autor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (4-bit); no se indica si el repo incluye también safetensors sin cuantizar |

## Arquitectura y entrenamiento

El modelo base es un Qwen3-Coder-Next con arquitectura MoE de 80B parámetros totales y 3B activos por token, lo que en teoría permite un coste de inferencia cercano al de un modelo de 3B. Sobre esa base, huihui-ai aplicó una destilación de razonamiento a partir de trazas de Claude Opus 4.6 (el nombre del repositorio indica "Reasoning-Distilled") y después un proceso de *abliteration* para retirar las direcciones de rechazo del espacio de activaciones. divinetribe realizó la conversión a MLX 4-bit para ejecución en Apple Silicon.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). La única información de entrenamiento disponible es la que aparece en el nombre del modelo: destilación de razonamiento de Opus 4.6 y *abliteration*. El autor señala que la destilación de razonamiento sobre un coder produce "lo peor de ambos mundos": el modelo no logra detener el razonamiento para converger en una respuesta.

## Capacidades

- Generación de texto y código: formalmente soportada, pero con fallos documentados en tareas de un solo disparo (juegos, calculadora, reloj analógico, parser de expresiones).
- Razonamiento en modo *thinking*: el modelo emite etiquetas think y monólogos de planificación; en las pruebas del autor, en varias tareas agotó el presupuesto de tokens sin cerrar el bloque de razonamiento ni producir código.
- Tool calling / function calling: en la tarea agéntica documentada, el modelo llamó a cero herramientas y no escribió ningún archivo, limitándose a declarar "DONE".
- Agentes y razonamiento multi-paso: no operativo según las pruebas publicadas; el autor lo describe como incapaz de converger.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: *abliteration* (eliminación de rechazos) y destilación de razonamiento de Opus 4.6; no se documentan visión, audio ni otras modalidades.

## Casos de uso

- Documentación de casos de fallo en investigación sobre destilación de razonamiento: el repositorio sirve como ejemplo reproducible de cómo la destilación de trazas de razonamiento sobre un modelo de código puede degradar la convergencia; útil para estudiar el fenómeno, no para producción.
- Evaluación comparativa de cuantizaciones MLX: permite medir el impacto de la cuantización 4-bit en un MoE de 80B con 3B activos en Apple Silicon, aunque el autor ya documenta que el modelo base destilado es defectuoso.
- Estudio de *abliteration*: el modelo permite analizar cómo la eliminación de direcciones de rechazo interactúa con la destilación de razonamiento y con la calidad de generación de código.
- Referencia en guías de selección de modelos locales: el autor lo incluye como "fighter" en el proyecto Claude Code Local y en el leaderboard Agent-12, donde se compara con otros modelos locales en tareas agénticas juzgadas por el sistema de archivos.
- Pruebas de infraestructura de inferencia MLX: el tamaño del repo (44,9 GB) y el formato MLX lo hacen útil para validar pipelines de carga y servido en Apple Silicon, independientemente de la calidad del modelo.
- Formación y advertencia comunitaria: el autor lo mantiene publicado explícitamente como "cautionary tale" para que otros desarrolladores no repitan la descarga de 42 GB sin evaluar antes el modelo.

No se recomienda ningún caso de uso en producción: el propio autor indica que "no funciona para tareas reales de programación" y recomienda usar en su lugar `Qwen3-Coder-30B-A3B-Instruct`.

## Benchmarks y rendimiento

El autor publica una comparativa directa contra Qwen3-Coder-30B en la misma máquina (Apple Silicon, MLX) y con los mismos prompts:

| Tarea | Qwen3-Coder-30B | Este modelo (80B reasoning) |
|---|---|---|
| Juego de asteroides (HTML en un solo disparo) | Juego funcional | Monólogo de planificación; no produjo el juego |
| Juego de la serpiente | Correcto en 14 s | Correcto pero 8 veces más lento y con unas 7 veces más tokens |
| Calculadora | Limpio y completo | 56 KB y alcanzó el límite de tokens sin terminar |
| Reloj analógico | Funcional | 56 KB y alcanzó el límite de tokens sin terminar |
| Parser de expresiones difícil (18 tests ocultos, sin `eval()`) | 16/18 | 0/18; no produjo código, solo un bloque think sin cerrar |
| Tarea agéntica (escribir código, ejecutarlo, corregir hasta pasar tests, con herramientas) | Completada | Cero llamadas a herramientas, cero archivos escritos, solo "DONE" |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 44,9 GB en cuantización MLX 4-bit; el autor menciona una descarga de 42 GB. En Apple Silicon, la memoria unificada necesaria sería del orden de 45-50 GB para cargar los pesos, más margen para el contexto (estimación no confirmada por el autor).
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (series M con memoria unificada amplia). No se documentan requisitos para GPU NVIDIA.
- ¿Cabe en GPU de consumo? En GPUs NVIDIA de consumo (RTX 4090, 24 GB) no cabría en 4-bit sin *offloading*; en Apple Silicon, solo en configuraciones con 64 GB o más de memoria unificada (estimación).
- Opciones de despliegue: el autor lo integra en Claude Code Local, un servidor MLX nativo con API compatible con Anthropic para Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta que en el juego de la serpiente fue 8 veces más lento y usó unas 7 veces más tokens que Qwen3-Coder-30B para el mismo resultado. No hay cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en pruebas del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated 4bit MLX) | 80B totales / 3B activos | no disponible | Falla en 5 de 6 tareas; 0/18 en parser | apache-2.0 | Hugging Face (MLX) |
| Qwen3-Coder-30B-A3B-Instruct | 30B totales / 3B activos (según nomenclatura) | no disponible | Gana las 6 tareas de la comparativa | no disponible en la información | Recomendado por el autor |
| Qwen3-Coder-Next (base) | 80B totales / 3B activos | no disponible | No evaluado en la información | no disponible en la información | Base del modelo destilado |
| Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated (sin cuantizar) | 80B totales / 3B activos | no disponible | No evaluado en la información | apache-2.0 (según este repo) | Hugging Face (repo de huihui-ai) |

La conclusión del autor es que el coder convencional de 30B supera al modelo destilado de 80B en velocidad, finalización y razonamiento difícil.

## Limitaciones y advertencias

- Modelo marcado como `deprecated` y `do-not-use` por su propio autor; no debe emplearse en producción ni en tareas reales de programación.
- Incapacidad documentada de converger: en tareas de un solo disparo sobre-genera y agota el presupuesto de tokens antes de terminar la respuesta.
- Falla en modo agéntico: no invoca herramientas, no escribe archivos y declara tareas como completadas sin ejecutarlas.
- En la prueba de parser de expresiones obtuvo 0/18 frente a 16/18 del coder de 30B.
- El proceso de *abliteration* elimina las direcciones de rechazo, lo que puede aumentar la probabilidad de contenido no deseado o de respuestas sin salvaguardas; no se documentan evaluaciones de seguridad.
- La destilación de razonamiento de Opus 4.6 introduce trazas de un modelo propietario; no se detalla la procedencia ni los términos de uso de esos datos.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto.
- La licencia declarada es apache-2.0, pero el modelo base y el proceso de destilación pueden tener condiciones adicionales no reflejadas en este repositorio.
- El tamaño del repositorio (44,9 GB) implica un coste de descarga y almacenamiento elevado para un modelo que el autor desaconseja.
- El recuento de parámetros no está verificado en este repositorio; las cifras de 80B y 3B activos provienen de la model card del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Patrocinio del autor: https://github.com/sponsors/nicedreamzapp
- Software del autor: https://nicedreamzwholesale.com/software/
