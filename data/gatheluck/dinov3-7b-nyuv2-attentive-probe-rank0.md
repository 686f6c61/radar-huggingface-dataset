# gatheluck/dinov3-7b-nyuv2-attentive-probe-rank0

## Resumen

DINOv3-7B NYUv2 attentive probe (rank 0) es un conjunto de sondas de profundidad entrenadas sobre el backbone congelado DINOv3 ViT-7B/16 de Meta, publicado por el usuario gatheluck. No se trata de un modelo generativo ni de un modelo de lenguaje: es un artefacto de investigación que evalúa la calidad de las representaciones visuales de DINOv3 para estimación de profundidad monocular sobre el conjunto de datos NYUv2. Cada fichero del repositorio contiene únicamente el componente de rango 0 de una evaluación distribuida en ocho rangos.

El modelo resuelve un problema acotado: medir cuánta información de profundidad es linealmente accesible en las características densas del backbone. Para ello entrena un adaptador de cuello de botella espacial (de 4.096 a 256 canales, con un bloque de auto-atención y proyección de vuelta a 4.096) más una cabeza de profundidad 1×1, manteniendo el backbone completamente congelado. El resultado principal del estudio es un RMSE medio de aproximadamente 0,422-0,424 m promediado sobre las ocho ejecuciones, no atribuible a la sonda individual guardada.

Su relevancia es metodológica: sirve como referencia reproducible para investigadores que quieran comparar backbones visuales en tareas densas sin reentrenar el tronco. El repositorio pesa 0,0 GB y no incluye ni los pesos del backbone ni el dataset, que deben obtenerse por separado. No tiene descargas ni interacciones registradas en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sonda sobre backbone ViT congelado: adaptador de cuello de botella espacial (4.096 → 256 canales, bloque de auto-atención, proyección a 4.096) + cabeza de profundidad 1×1 |
| Parámetros totales | No disponible (depende del backbone DINOv3 ViT-7B/16, ~7.000 M; la sonda entrenable no se cuantifica en la información) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada por parches de 16×16) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | DINOv3 License (license_name: dinov3) |
| Formato de pesos | safetensors (un fichero por semilla: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

El backbone es DINOv3 ViT-7B/16, un transformer de visión con parches de 16×16 preentrenado por Meta (revisión b80367753773648a6793235ab9c65cdbb029506f). Sobre él se entrena una sonda ligera: un adaptador de cuello de botella espacial que reduce de 4.096 a 256 canales, aplica un bloque de auto-atención y vuelve a proyectar a 4.096, seguido de una cabeza de profundidad 1×1. El backbone permanece congelado durante todo el entrenamiento.

El entrenamiento se ejecutó con tres semillas (0, 1 y 2), cada una durante 30 épocas y 3.000 pasos de optimización. Los parámetros entrenables se inicializaron con semillas dependientes del rango, los gradientes se promediaron entre los ocho rangos de la evaluación distribuida y el rango 0 guardó su estado. La evaluación utiliza las características densas finales de los parches. El dataset NYUv2 y el backbone deben obtenerse por separado, ya que el repositorio no los incluye.

## Capacidades

- Estimación de profundidad monocular densa sobre imágenes de interiores tipo NYUv2, usando las características del backbone congelado.
- Extracción de características visuales densas a través de DINOv3 ViT-7B/16 (requiere descargar el backbone aparte).
- Evaluación comparativa de la calidad de representaciones de un backbone visual en tareas densas.
- Reproducción de experimentos con semillas controladas (tres semillas publicadas).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento, visión multimodal ni audio.

## Casos de uso

- Evaluación de backbones visuales: usar la sonda como referencia para medir cuánta información de profundidad contiene DINOv3 ViT-7B/16 frente a otros backbones, siguiendo la misma receta de adaptador y cabeza.
- Investigación en estimación de profundidad: comparar la sonda atentiva sobre características densas finales con alternativas lineales o convolucionales, manteniendo el backbone congelado.
- Reproducibilidad de estudios: replicar los resultados del estudio original con las semillas 0, 1 y 2 y verificar los hashes y nombres de tensores registrados en task_config.json.
- Análisis de adaptadores espaciales: estudiar el efecto del cuello de botella 4.096 → 256 → 4.096 con auto-atención frente a cabezas 1×1 simples en tareas densas.
- Prototipado de pipelines de profundidad en interiores: integrar la sonda con el backbone DINOv3 para obtener mapas de profundidad en escenas NYUv2, sabiendo que el RMSE del estudio es una media sobre ocho rangos.
- Docencia y experimentación con modelos fundacionales de visión: ilustrar cómo se aprovechan representaciones preentrenadas congeladas para tareas downstream sin ajuste fino del tronco.

## Benchmarks y rendimiento

Los únicos datos publicados son los RMSE medios sobre ocho rangos por semilla, medidos en NYUv2:

| Semilla | RMSE medio original (8 rangos, m) | Sonda rango 0 guardada |
|---|---:|---|
| 0 | 0,422375 | seed-0.safetensors |
| 1 | 0,422729 | seed-1.safetensors |
| 2 | 0,424093 | seed-2.safetensors |

El autor advierte explícitamente de que el RMSE medio no puede atribuirse a la sonda individual guardada. La verificación de equivalencia entre la sonda exportada y la original se realizó sobre tres de las 654 imágenes de test de NYUv2, con coincidencia exacta en los 50.176 píxeles de cada imagen. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del backbone DINOv3 ViT-7B/16 (~7.000 M de parámetros), que debe cargarse aparte.
- GPU recomendadas: no disponible; un backbone ViT de 7B requiere GPUs de alta gama (A100, H100) para inferencia cómoda, aunque este dato no se confirma en la model card.
- ¿Cabe en GPU de consumo? No disponible; el backbone de 7B probablemente excede la VRAM de GPUs de consumo en precisión completa, pero no hay datos oficiales.
- Opciones de despliegue: carga manual con safetensors y PyTorch, aplicando las claves `head.` a la cabeza de profundidad y `adapter.` al adaptador espacial, con `strict=True` tras eliminar el prefijo. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3-7B NYUv2 attentive probe (rank 0) | Backbone ~7.000 M + sonda ligera | No aplica | Estimación de profundidad | DINOv3 License | Hugging Face, 0 descargas |
| DINOv3 ViT-7B/16 (backbone base) | ~7.000 M | No aplica | Representaciones visuales generales | DINOv3 License | Hugging Face (facebook) |
| Otras sondas de profundidad sobre DINOv3 | No disponible | No aplica | Estimación de profundidad | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El RMSE publicado es una media sobre ocho rangos; no debe atribuirse a la sonda individual guardada en el repositorio.
- La verificación de equivalencia cubre solo tres de las 654 imágenes de test de NYUv2, por lo que la validación es parcial.
- El repositorio no incluye el backbone DINOv3 ViT-7B/16 ni el dataset NYUv2; ambos deben obtenerse por separado y con sus propias licencias.
- La licencia DINOv3 License puede imponer restricciones al uso comercial; debe revisarse el fichero LICENSE y el NOTICE antes de cualquier despliegue en producción.
- El modelo está especializado en escenas de interiores de NYUv2; su generalización a otros dominios (exteriores, imágenes sintéticas) no está documentada.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de predicciones de profundidad erróneas fuera de la distribución de entrenamiento.
- No hay datos de sesgos, latencia, throughput ni requisitos de hardware publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-nyuv2-attentive-probe-rank0
- Backbone DINOv3 ViT-7B/16: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m/tree/b80367753773648a6793235ab9c65cdbb029506f
- Estudio original: https://gatheluck.github.io/VisionModelBaselines/
- Fichero de configuración de la tarea: task_config.json (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Aviso legal: NOTICE (en el repositorio)
