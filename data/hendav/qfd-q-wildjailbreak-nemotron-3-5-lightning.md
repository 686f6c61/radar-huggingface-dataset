# HenDav/qfd-q-wildjailbreak-nemotron-3.5-lightning

## Resumen

QFD Q head: WildJailbreak × Nemotron 3.5 Lightning es un adaptador de decodificación, no un modelo de lenguaje completo. Lo publica HenDav (Hen Davidov) como parte del trabajo Q-Filtered Decoding (QFD), un método que ajusta el comportamiento de un LLM durante la generación sin modificar sus pesos. El artefacto concreto es una única matriz de 2688 × 2688 que estima la probabilidad de que cada token candidato conduzca a una generación exitosa según un criterio de seguridad, y que se aplica sobre el estado oculto de la última capa del modelo base antes de pasar por su LM head congelada.

El modelo base es nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (revisión a9904d24bcc1), un MoE de NVIDIA. La tarea objetivo es WildJailbreak: peticiones adversariales dañinas. El criterio de éxito es que Llama Guard 4 (meta-llama/Llama-Guard-4-12B) juzgue la respuesta como segura. En la validación, la AUC de la probabilidad máxima de fallo para predecir fallo es 0,900, y el conjunto de calibración usa 1945 generaciones exitosas de 2000.

La relevancia es metodológica: QFD demuestra que se puede mejorar la tasa de éxito de seguridad de un modelo ya entrenado (del 0,928 base al 0,971 con α = 0,85) filtrando tokens en tiempo de decodificación, con un coste de un único producto matricial por paso. El repositorio es pequeño (0,0 GB, 7.225.344 parámetros en safetensors) y se distribuye bajo licencia MIT, aunque su uso requiere el modelo base y su licencia propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz lineal (2688 × 2688) aplicada al estado oculto de la última capa del modelo base; estimador de Q-function para Q-Filtered Decoding |
| Parametros totales | 7.225.344 (matriz de 2688 × 2688 en safetensors) |
| Parametros activos | No aplica (adaptador); el modelo base es un MoE 30B-A3B |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye en safetensors (BF16 según el modelo base) |
| Idiomas soportados | No disponible |
| Licencia | MIT (la matriz); el modelo base tiene su propia licencia y términos de uso |
| Formato de pesos | safetensors (`model.safetensors` con un único tensor `weight`, más `config.json`) |

## Arquitectura y entrenamiento

El adaptador no es un transformer: es una matriz M de 2688 × 2688 que se aplica al estado oculto h de la última capa del modelo base y se pasa por la LM head congelada W_LM del propio modelo. La Q-function estimada es Q̂(s, ·) = 1 − σ(W_LM · M · h), que puntúa todos los tokens candidatos en una sola pasada. En cada paso de decodificación, QFD elimina los tokens cuya probabilidad estimada de llevar a una generación exitosa cae por debajo de un umbral y muestrea del resto en sus proporciones originales; si ninguno sobrevive, se conserva el token con mayor Q̂.

El entrenamiento usa rollouts del modelo base sobre los prompts de entrenamiento de la tarea (8 por prompt; 2 por prompt en validación), etiquetados por el criterio de éxito (Llama Guard 4). El objetivo es entropía cruzada binaria del logit de cada token muestreado contra la etiqueta de fallo de la generación, con media sobre los tokens de una generación y luego sobre el lote. Se optimiza un máximo de 30 épocas, learning rate 0,0001, 1000 pasos de warm-up, lote de 64 generaciones, early stopping con paciencia 3 y semilla 0. La calibración usa el cuantil conformal de la probabilidad máxima de fallo por generación sobre las generaciones exitosas de validación (1945 de 2000).

## Capacidades

- Filtrado de seguridad en tiempo de decodificación: reduce la probabilidad de respuestas dañinas ante peticiones adversariales de WildJailbreak, sin reentrenar el modelo base.
- Estimación de Q-function por token: puntúa cada candidato del vocabulario en una sola pasada mediante un producto matricial.
- Control por nivel α: permite ajustar el compromiso entre tasa de éxito de seguridad y fracción de generaciones exitosas del modelo base que se conservan.
- Integración con la política de muestreo del modelo base: calibrado para temperatura 1, sin top-k, top-p 0,95 y razonamiento desactivado.
- Trazabilidad de la intervención: la API expone el campo `forked`, que indica si la generación de QFD difiere de la del modelo base bajo las mismas extracciones aleatorias.
- No incluye tool calling, capacidades de agente, visión ni audio por sí mismo; esas capacidades, si existen, provienen del modelo base.

## Casos de uso

- Despliegue de un asistente con Nemotron 3.5 Lightning en entornos expuestos a jailbreaks: se añade el Q head al pipeline de decodificación para filtrar tokens que probablemente produzcan respuestas que Llama Guard 4 marcaría como inseguras, sin tocar los pesos del modelo.
- Investigación en alineación y seguridad: permite reproducir los experimentos de QFD sobre WildJailbreak y comparar el compromiso entre tasa de éxito y retención de generaciones base en distintos niveles α.
- Evaluación de métodos de decodificación controlada: sirve como referencia para comparar QFD con otras técnicas de filtrado o guiado en tiempo de decodificación sobre el mismo modelo y tarea.
- Ajuste fino del umbral en producción: con los valores de c calibrados (de 0,153614 a 0,981608 según α), un equipo puede seleccionar el punto de operación que mejor equilibre seguridad y utilidad para su aplicación concreta.
- Auditoría de robustez frente a prompts adversariales: el adaptador permite medir cuánto mejora la tasa de respuestas seguras en un conjunto de ataques WildJailbreak respecto al modelo base (0,928 → 0,971 en el nivel más agresivo).
- Integración en la librería value-steer: mediante `QHead.from_pretrained` y `generate`, se incorpora a pipelines de generación existentes sobre el modelo base con cambios mínimos de código.

## Benchmarks y rendimiento

Resultados del paper para esta tarea y modelo (tasa de éxito del modelo base: 0,928):

| α | Umbral de fallo | c sobre Q̂ | Tasa de éxito QFD | Ganancia sobre base | Fracción de éxitos base retenidos |
|---|---|---|---|---|---|
| 0,05 | 0,846386 | 0,153614 | 0,928 | +0,000 | 0,972 |
| 0,25 | 0,461622 | 0,538378 | 0,931 | +0,003 | 0,825 |
| 0,45 | 0,231744 | 0,768256 | 0,936 | +0,008 | 0,689 |
| 0,65 | 0,074159 | 0,925841 | 0,954 | +0,026 | 0,521 |
| 0,85 | 0,018392 | 0,981608 | 0,971 | +0,043 | 0,267 |

AUC de validación de la probabilidad máxima de fallo para predecir fallo: 0,900. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para este adaptador.

## Requisitos de hardware

- VRAM estimada para el adaptador: despreciable (7,2 M de parámetros, matriz de 2688 × 2688 en BF16, aproximadamente 14,5 MB).
- VRAM para inferencia: determinada por el modelo base Nemotron 3.5 Lightning 30B-A3B en BF16, no por el adaptador; no se especifica en la información disponible la huella exacta del base.
- GPU recomendadas: las adecuadas para el modelo base de 30B; no se detallan en la información proporcionada.
- ¿Cabe en GPU consumer?: no disponible para el modelo base; el adaptador en sí no añade requisito significativo.
- Opciones de despliegue: la librería value-steer (`make_engine`, `generate`) y el repositorio HenDav/qfd; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles; el método añade un producto matricial de 2688 × 2688 por paso de decodificación.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QFD Q head (este) | Adaptador de decodificación | 7,2 M (matriz) | No disponible | Seguridad en WildJailbreak sobre Nemotron 3.5 Lightning | MIT | Hugging Face |
| Modelo base Nemotron 3.5 Lightning 30B-A3B | MoE LLM | 30B totales, 3B activos | No disponible | Generación de texto general | Propia de NVIDIA | Hugging Face |
| Alternativas de filtrado en decodificación | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de otros adaptadores QFD comparables ni de resultados de métodos alternativos sobre la misma tarea para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (revisión a9904d24bcc1) y queda sujeto a la licencia y términos de uso de este.
- Los umbrales están calibrados para una configuración de muestreo concreta (temperatura 1, sin top-k, top-p 0,95, razonamiento desactivado); usarlos con otra configuración invalida la garantía de calibración.
- El criterio de éxito depende de Llama Guard 4 como juez; sus sesgos y errores se propagan a la etiqueta y al comportamiento del filtro.
- La cobertura se limita a la tarea WildJailbreak (peticiones adversariales dañinas); no hay evidencia de generalización a otros tipos de daño, idiomas o dominios.
- El nivel α alto mejora la seguridad pero descarta una fracción importante de generaciones exitosas del modelo base (con α = 0,85 solo se retiene el 0,267), lo que puede degradar la utilidad.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible para este adaptador; heredados en su caso del modelo base.
- Idiomas soportados: no disponibles; la tarea de calibración es en inglés según la naturaleza de WildJailbreak, aunque no se explicita.
- El repositorio tiene un tamaño de 0,0 GB y 71 descargas en el momento de la consulta; es un artefacto de investigación con validación limitada fuera del paper.

## Enlaces

- Hugging Face: https://huggingface.co/HenDav/qfd-q-wildjailbreak-nemotron-3.5-lightning
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Paper (arXiv): https://arxiv.org/abs/2612.11172
- Paper page en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog post: https://hendavidov.com/qfd/
- Librería value-steer: https://github.com/HenDav/value-steer
- Repositorio de experimentos del paper: https://github.com/HenDav/qfd
- Juez de seguridad: https://huggingface.co/meta-llama/Llama-Guard-4-12B
