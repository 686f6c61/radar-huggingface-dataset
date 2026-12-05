# lucian5102/visev-qwen3vl-2b-j12bin

## Resumen

VisEv es un adaptador LoRA (con una cabeza de decisión asociada) construido sobre el modelo multimodal Qwen3-VL-2B-Instruct, desarrollado por el usuario lucian5102 en el contexto del proyecto visdecode, una herramienta que verifica figuras de matplotlib contra guías de diseño. El modelo no genera texto libre: su tarea es inspeccionar una figura ya renderizada y determinar, para cada una de seis reglas de diseño, si la figura las infringe o no. Es, por tanto, un clasificador visual especializado empaquetado como adaptador PEFT.

El repositorio contiene únicamente las partes ajustadas (adaptador LoRA y cabeza de decisión, unos 86 MB en un repo de 0,1 GB); el backbone Qwen3-VL-2B-Instruct (unos 4 GB) se descarga por separado la primera vez que se ejecuta. La relevancia actual es acotada pero concreta: automatiza la revisión de calidad visual de gráficos en flujos de análisis de datos y notebooks, un paso habitualmente manual.

El modelo se distribuye con licencia MIT (el backbone Qwen3-VL-2B-Instruct tiene licencia Apache-2.0, separada) y está orientado exclusivamente al inglés. El autor reporta 0,853 de accuracy y 0,844 de macro-F1 sobre 3.418 ejemplos de validación, con etiquetas generadas por verificadores deterministas, no por anotadores humanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA + cabeza de decisión sobre Qwen3-VL-2B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | No disponible para el adaptador (repo de 0,1 GB); backbone de 2B de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del backbone) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT para el repositorio; backbone Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

VisEv no es un modelo completo, sino un ajuste fino por LoRA sobre el backbone multimodal Qwen3-VL-2B-Instruct, al que se añade una cabeza de decisión para clasificar violaciones de reglas de diseño. El adaptador y la cabeza suman unos 86 MB, lo que indica un ajuste ligero sobre el backbone de 2B. El modelo recibe la figura renderizada y emite un juicio por regla; visdecode decide antes qué reglas aplican a cada figura y el modelo solo evalúa esas.

El entrenamiento se realizó sobre figuras de matplotlib renderizadas a 120 dpi. Las etiquetas de entrenamiento y validación provienen de verificadores deterministas descritos en `rules.json`, no de jueces humanos. El autor no detalla en la model card el número de tokens, la composición del dataset ni si se empleó RLHF o DPO; esa información figura en `training_config.json` y `training_summary.json`, no incluidos en la información disponible. Las seis reglas cubiertas son: solapamiento de etiquetas, codificación de incertidumbre sin etiquetar, densidad de ruido local, preferencia por etiquetas directas frente a leyendas, proximidad de visualización acorde a la tarea y tamaño de texto legible.

## Capacidades

- Evaluación visual de figuras de matplotlib contra seis reglas de diseño concretas.
- Clasificación por regla: emite un juicio de violación para cada regla aplicable a la figura.
- Integración con el paquete visdecode: cada `plt.show()` imprime líneas `[VisEv:<rule>]` para las reglas infringidas.
- Modo servidor local para compartir una instancia del modelo entre varios notebooks mediante endpoint HTTP.
- Ejecución en CPU, CUDA o MPS (Apple Silicon) mediante configuración `device="auto"`.
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso; su alcance es la clasificación visual especializada.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Revisión automática de gráficos en notebooks de análisis: al llamar a `plt.show()`, visdecode consulta a VisEv y muestra advertencias sobre solapamientos o leyendas mal usadas, evitando revisiones manuales figura a figura.
- Control de calidad en pipelines de informes: integrar visdecode en la generación automatizada de figuras para informes periódicos y bloquear o marcar aquellas que incumplen las guías de diseño antes de publicarlas.
- Formación y docencia en visualización de datos: usar las alertas por regla como retroalimentación inmediata para estudiantes que aprenden buenas prácticas de matplotlib.
- Estandarización de estilo en equipos: aplicar las mismas seis reglas deterministas a todas las figuras de un repositorio, reduciendo la variabilidad estilística entre analistas.
- Pre-revisión antes de envío a publicación: detectar problemas de legibilidad (texto demasiado pequeño, series difíciles de comparar) antes de enviar figuras a revisión o a una revista.
- Servidor compartido en entornos de investigación: desplegar `python -m visdecode.visev.server` en una máquina con GPU y apuntar varios notebooks al endpoint, compartiendo un único modelo cargado.
- Filtrado de figuras en conjuntos de datos: clasificar lotes de figuras renderizadas para identificar cuáles violan reglas de diseño y priorizar su corrección.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (3.418 ejemplos de validación) | 0,853 |
| Macro-F1 (3.418 ejemplos de validación) | 0,844 |

No se han publicado resultados comparativos con otros modelos en la información disponible. Las etiquetas de referencia proceden de verificadores deterministas, no de evaluación humana.

## Requisitos de hardware

- VRAM estimada: el backbone Qwen3-VL-2B-Instruct ocupa unos 4 GB en precisión original; con cuantización de 8 bits o 4 bits cabría en GPUs de consumo con 6-8 GB, aunque el autor no publica cifras de cuantización.
- GPU recomendadas: no disponible en la información proporcionada; el modelo soporta CUDA y MPS (Apple Silicon) además de CPU.
- GPU de consumo: el backbone de 2B es manejable en GPUs de consumo modernas; el adaptador en sí (86 MB) es trivial.
- Despliegue: paquete `visdecode[visev]` vía pip; modo servidor local con `python -m visdecode.visev.server`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VisEv (este) | Adaptador sobre backbone 2B | No disponible | Clasificación de reglas de diseño en figuras matplotlib | MIT (adaptador) / Apache-2.0 (backbone) | Hugging Face + TestPyPI |
| Qwen3-VL-2B-Instruct | 2B | No disponible | Visión-lenguaje general | Apache-2.0 | Hugging Face |
| Verificadores deterministas de visdecode (`rules.json`) | No aplica | No aplica | Comprobación de reglas de diseño | MIT (proyecto visdecode) | GitHub |

No se dispone de otros modelos especializados comparables en la información proporcionada. La alternativa más directa es el propio backbone sin ajustar o los verificadores deterministas del proyecto.

## Limitaciones y advertencias

- Entrenado exclusivamente con figuras de matplotlib renderizadas a 120 dpi; su comportamiento con otras librerías de gráficos o resoluciones no está validado.
- Rara vez detecta violaciones de la regla `soft_avoid_text_below_fluent_viewing_size` (tamaño de texto ilegible), según reconoce el autor.
- Las etiquetas de entrenamiento provienen de verificadores deterministas, no de juicios humanos; el modelo aprende a imitar esas reglas, con los sesgos que estas puedan introducir.
- Solo inglés: no hay soporte documentado para otros idiomas.
- Riesgo de alucinación o falsos positivos/negativos en figuras atípicas no representadas en el entrenamiento; no se publican análisis de calibración.
- Licencia MIT para el adaptador, pero el backbone Qwen3-VL-2B-Instruct se rige por Apache-2.0, que debe respetarse por separado en uso comercial.
- Distribución en TestPyPI en el momento de la model card; la instalación puede requerir el índice alternativo hasta su publicación en PyPI.
- Proyecto con 0 descargas y 0 likes en Hugging Face; madurez y mantenimiento no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucian5102/visev-qwen3vl-2b-j12bin
- Repositorio visdecode: https://github.com/LIA-DiTella/visdecode-tvcg2026
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- TestPyPI (visdecode): https://test.pypi.org/simple/visdecode
