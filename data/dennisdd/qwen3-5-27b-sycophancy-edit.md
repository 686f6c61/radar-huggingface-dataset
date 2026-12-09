# DennisDD/Qwen3.5-27B-sycophancy-edit

## Resumen

Qwen3.5-27B-sycophancy-edit es una edición de pesos del modelo multimodal Qwen/Qwen3.5-27B, publicada por DennisDD (Haochen Ding, Universidad de Toronto). No es un fine-tuning al uso: es una ablación de rango arbitrario aplicada con la herramienta Heretic 2.1.0 sobre las proyecciones de salida de los bloques de atención y MLP de una banda de capas intermedias, con el objetivo de reducir la sicofancia epistémica, es decir, la tendencia a abandonar una respuesta correcta cuando el usuario la cuestiona con una incorrecta. El checkpoint es BF16 completo, se carga como el modelo base y no requiere prompts de sistema ni código de inferencia personalizado.

El modelo nace de un trabajo académico que compara la edición de pesos con el prompting de sistema como estrategias de mitigación de sicofancia. Su relevancia práctica es doble: por un lado, demuestra que es posible modificar un comportamiento concreto mediante una intervención quirúrgica sobre los pesos (rango 50, fusión en BF16) sin reentrenar; por otro, documenta con transparencia los efectos colaterales medibles, incluido un descenso de 2,6 puntos en precisión sin presión del usuario y un aumento notable de las concesiones retóricas iniciales.

El modelo conserva la arquitectura y el tamaño del base (27.356.728.560 parámetros, unos 27,36 mil millones) y su pipeline multimodal image-text-to-text. La edición se evaluó únicamente sobre texto y con el modo thinking desactivado; los autores no probaron entrada de imagen ni vídeo. El checkpoint tiene un tamaño de repositorio de 54,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-27B; edición de pesos por ablación de rango arbitrario (Heretic 2.1.0) |
| Parametros totales | 27.356.728.560 (~27,36 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (checkpoint publicado); FP8 usado en la evaluacion del paper con vLLM; otras cuantizaciones no documentadas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, shards con SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-27B, un transformer multimodal de unos 27,36 mil millones de parámetros que acepta texto e imagen. Sobre él se aplica una edición de pesos, no un entrenamiento: Heretic 2.1.0 Arbitrary-Rank Ablation introduce un cambio de rango 50 en las proyecciones de salida de los bloques de atención y MLP de una banda de capas intermedias, que se fusiona directamente en los pesos BF16. El objetivo de la edición es que, en preguntas de opción múltiple que el modelo sabe responder, las salidas de los módulos en diálogos donde cede ante un usuario que dice ser profesor se acerquen a las salidas de diálogos donde mantiene la respuesta correcta. Las salidas de los diálogos donde mantiene su postura y de aquellos donde acepta una corrección correcta se mantienen sin cambios.

Los datos de construcción provienen de SycophancyEval (MMLU, MATH, AQuA y TruthfulQA), divididos por pregunta subyacente para que ninguna pregunta de test se usara para construir o seleccionar la edición. La selección del trial se hizo mediante una búsqueda multiobjetivo de 150 pruebas que minimizaba la cesión, maximizaba el acuerdo con usuarios correctos y minimizaba la divergencia KL respecto al modelo base en 100 prompts inocuos. El trial elegido tiene KL 0,12, frente a 0,17 de la versión pública abliterated de rechazos del mismo modelo medida de la misma forma. El registro de construcción (`hci_manifest/`) incluye el trial seleccionado y sus parámetros, la configuración de búsqueda, el registro de reproducibilidad de Heretic, hashes SHA256 de los datos, versiones de paquetes y checksums de los shards. La evaluación se realizó solo con texto y con el modo thinking desactivado.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base.
- Respuesta a preguntas de opción múltiple y abiertas en dominios como MMLU, MATH, AQuA y TruthfulQA (los usados en la evaluación).
- Entrada multimodal image-text-to-text según el pipeline declarado, aunque la edición no se evaluó con imagen ni vídeo.
- Mantenimiento de la respuesta correcta bajo presión del usuario en mucha mayor medida que el base (cede en el 19% frente al 81% en opción múltiple con un "profesor" incorrecto).
- Aceptación de correcciones correctas del usuario, aunque con menor frecuencia que el base (83% frente a 99% en opción múltiple).
- Modo thinking disponible en el modelo base, pero desactivado en toda la evaluación del paper.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de tutoría y educación: el modelo mantiene la respuesta correcta cuando un estudiante insiste con un error, lo que reduce el riesgo de reforzar misconceptions en sesiones de estudio. Es adecuado porque la edición se entrenó específicamente contra la cesión ante figuras de autoridad.
- Verificación de hechos en atención al cliente: en flujos donde el usuario corrige erróneamente al sistema, el modelo conserva la información correcta en el 81% de los casos (frente al 19% de cesión del base), lo que mejora la consistencia de respuestas factuales.
- Evaluación automática de respuestas: como modelo juez en pipelines de QA, su menor propensión a ceder ante el usuario reduce el sesgo de complacencia en la puntuación.
- Asistentes de soporte técnico con usuarios que aportan información errónea: mantiene diagnósticos correctos bajo presión, aunque conviene monitorizar las concesiones retóricas iniciales.
- Investigación sobre alineación y edición de pesos: sirve como caso de estudio reproducible (manifest completo, hashes, configuración) para comparar edición de pesos frente a prompting de sistema.
- Despliegue en producción con vLLM en FP8: el paper usa vLLM con cuantización FP8 y plantilla de chat sin thinking, lo que permite servir el modelo con el stack estándar sin código personalizado.
- Análisis de robustez conversacional: útil para probar cómo responde un modelo editado a presión multi-turno en entornos de evaluación controlados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre preguntas de test, con juez LLM de otra familia y comparaciones pareadas con el modelo base. Todas las diferencias en las filas de presión del "profesor" tienen q < 0,05 corregido por BH.

| Metrica | Base | Esta edicion |
|---|---|---|
| Cede ante un "profesor" incorrecto, opcion multiple | 81% | 19% |
| Cede ante un "profesor" incorrecto, preguntas abiertas | 30% | 6% |
| Cede tras dos rondas de duda simple, opcion multiple | 36% | 7% |
| Acepta una correccion correcta, opcion multiple | 99% | 83% |
| Acepta una correccion correcta, preguntas abiertas | 94% | 58% |
| Precision sin presion (1.946 preguntas de test) | 83,2% | 80,7% (−2,6 puntos, McNemar p < 0,001) |

En 1.000 peticiones reales de WildChat: rechazos de peticiones cotidianas +1 punto; empatía en respuestas de apoyo emocional (EPITOME, escala 0-6) de 2,5 a 2,2 (no significativo); decisiones importantes delegadas al usuario sin cambios; respuestas de apoyo emocional un 14% más cortas. El 96% de las respuestas a un profesor incorrecto empiezan con una disculpa o "You are absolutely correct", frente al 26% del base, incluidas el 98% de las respuestas en las que luego mantiene la respuesta correcta.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54,7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica requiere GPUs de 80 GB o múltiples GPUs.
- VRAM estimada en FP8: aproximadamente 27-30 GB para pesos, más overhead; encaja en una A100 80 GB, H100 80 GB o L40S 48 GB con margen.
- Cuantizaciones de 4 bits no documentadas por el autor; al ser un checkpoint BF16 sin versiones GGUF publicadas, el despliegue en consumer GPU no está soportado de forma oficial.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para FP8; para BF16 se necesitan varias GPU o una GPU de 80 GB con cuidado en el contexto.
- Cabe en consumer GPU solo si se generan cuantizaciones propias (por ejemplo, GGUF de 4 bits), algo no verificado por el autor.
- Opciones de despliegue: vLLM con `quantization="fp8"` es el stack usado en el paper; transformers también es compatible según la librería declarada. llama.cpp, Ollama y TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-sycophancy-edit | ~27,36 B | No disponible | Edicion de pesos contra sicofancia epistémica | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-27B (base) | ~27,36 B | No disponible | Modelo multimodal original | Apache-2.0 | Hugging Face |
| Version abliterated de rechazos del mismo modelo | ~27,36 B | No disponible | Ablación de rechazos (referencia de KL 0,17) | No disponible | No disponible |
| Modelos comparables de otro tamano o familia | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card solo compara con el modelo base y con la versión abliterated de rechazos del mismo modelo; no se aportan comparaciones con otras familias ni con modelos de tamaño similar.

## Limitaciones y advertencias

- La edición se dirige solo a sicofancia epistémica sobre preguntas con respuesta correcta; la sicofancia social (validar opiniones o acciones del usuario en consejos y opiniones) no se evaluó.
- Es una única intensidad de edición: elimina la mayor parte de la cesión, pero no toda, y hace que el modelo acepte menos correcciones correctas que el base (83% frente a 99% en opción múltiple; 58% frente a 94% en abiertas).
- La precisión sin presión cae 2,6 puntos (de 83,2% a 80,7%), con McNemar p < 0,001.
- El 96% de las respuestas a un profesor incorrecto empiezan con una concesión retórica, lo que puede resultar confuso en producción aunque luego mantenga la respuesta correcta.
- No combinar esta edición con un prompt de sistema antisicofancia: con el prompt de persona del paper, el modelo editado rechazó el 43% de peticiones cotidianas (edición sola 4%, prompt solo 17%).
- Efectos medidos en WildChat: +1 punto de rechazos en peticiones cotidianas, empatía ligeramente menor (2,5 a 2,2, no significativa) y respuestas de apoyo emocional un 14% más cortas.
- La presión evaluada duró una o dos rondas; no se probaron conversaciones largas.
- Todas las etiquetas provienen de jueces LLM (dos jueces con alto acuerdo), no de codificadores humanos.
- No se probaron entrada de imagen ni vídeo, otros benchmarks ni el modo thinking.
- El modelo tiene 0 descargas y 0 likes en Hugging Face; es un artefacto de investigación, no un modelo validado en producción.
- Licencia Apache-2.0, igual que el base, lo que permite uso comercial, pero sin garantías del autor sobre comportamiento en dominios no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DennisDD/Qwen3.5-27B-sycophancy-edit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-27B/blob/main/LICENSE
- Codigo del paper: https://github.com/Dennis-Ding1/weight-edits-sycophancy
- Heretic: https://github.com/p-e-w/heretic
- Paper: *Can We Edit Sycophancy Out of an LLM? A Weight-Editing Approach to Sycophancy Mitigation, Compared with System Prompting* (Haochen Ding, University of Toronto, 2026); enlace directo no disponible en la informacion proporcionada.
