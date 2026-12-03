# camel-ai/opd_rl-qwen3-8b-think-grpo-material-best-step370

## Resumen

opd_rl-qwen3-8b-think-grpo-material-best-step370 es un checkpoint de investigación derivado de Qwen/Qwen3-8B, publicado por el equipo de camel-ai. No se trata de un lanzamiento de modelo afinado para producción, sino de una pieza de un estudio empírico sobre si la autodestilación con información privilegiada en el prompt del profesor (SDPO) degrada a un modelo de razonamiento en dominios distintos de los de entrenamiento en comparación con GRPO. Este checkpoint concreto es la rama de control entrenada con GRPO sobre el dominio Material de SciKnowEval, en su paso 370 de 400, seleccionado por ser el de mejor validación en su propio dominio.

El modelo parte de Qwen3-8B con el modo de razonamiento activado y se entrena con GRPO usando únicamente la recompensa de respuesta correcta, con 8 respuestas por pregunta y una tasa de aprendizaje de 1e-6. El conjunto de datos son preguntas de opción múltiple de nivel 3 del dominio Material de SciKnowEval, en orden fijo y 32 preguntas por paso. La relevancia del checkpoint es metodológica: documenta con precisión cómo el ajuste por RL sobre un dominio concreto mejora la precisión en ese dominio (75,9 % frente al 65,8 % del modelo sin entrenar) mientras degrada ligeramente el rendimiento en los otros tres dominios evaluados.

Con 8.190.735.360 parámetros, licencia Apache 2.0 y pesos en safetensors, el modelo es reutilizable como referencia experimental y como punto de partida para reproducir el estudio. No se han publicado especificaciones de longitud de contexto ni de idiomas en la información disponible; se heredan las del modelo base Qwen3-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B); no se detalla en la model card |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por aprendizaje por refuerzo de Qwen3-8B, un transformer decoder-only denso de 8,19 mil millones de parámetros. El entrenamiento emplea GRPO (Group Relative Policy Optimization) con recompensa basada únicamente en la corrección de la respuesta, 8 respuestas muestreadas por pregunta y una tasa de aprendizaje de 1e-6. El conjunto de entrenamiento son preguntas de opción múltiple de nivel 3 del dominio Material de SciKnowEval, presentadas en orden fijo a razón de 32 preguntas por paso; el checkpoint publicado corresponde al paso 370 de 400, elegido por su mejor puntuación de validación en el dominio propio.

La infraestructura de entrenamiento es verl, sobre el fork de xinhua del código lasgroup/SDPO (commit 3175342). El estudio del que forma parte este checkpoint compara SDPO (autodestilación con información privilegiada en el prompt del profesor) con GRPO en dominios no entrenados. Los prompts de evaluación son los de SciKnowEval: un mensaje de sistema que solicita bloques de razonamiento y de respuesta, la pregunta con opciones A–D y la instrucción de razonar paso a paso. No se documentan innovaciones arquitectónicas propias; la contribución es el protocolo de entrenamiento y evaluación.

## Capacidades

- Generación de texto y razonamiento paso a paso con modo de pensamiento activado (etiquetas think de Qwen3).
- Respuesta a preguntas de opción múltiple de dominio científico, específicamente en el área de Material, donde fue entrenado.
- Razonamiento científico general en física, química y biología, aunque con rendimiento inferior al modelo base según las evaluaciones publicadas.
- Formato de salida estructurado en bloques de razonamiento y respuesta, según el prompt de sistema de SciKnowEval.
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del repositorio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües específicas en la información disponible.

## Casos de uso

- Reproducción de experimentos de RL sobre modelos de razonamiento: sirve como checkpoint de referencia GRPO para comparar contra variantes SDPO en el mismo dominio y protocolo de evaluación.
- Análisis de olvido catastrófico y regresión entre dominios: permite medir cómo el ajuste en Material afecta a física, química y biología con las mismas preguntas y parámetros de muestreo.
- Evaluación de metodologías de recompensa: al usar solo la recompensa de respuesta, es útil para estudiar la estabilidad del entrenamiento GRPO con 8 muestras por pregunta y lr 1e-6.
- Investigación sobre longitud de razonamiento: el estudio documenta que las variantes SDPO generan respuestas 4–10 veces más cortas; este checkpoint GRPO sirve de contraste para analizar la extensión de las cadenas de razonamiento.
- Docencia y formación en RL para LLM: como checkpoint intermedio (paso 370 de 400) con métricas publicadas, es material didáctico para ilustrar curvas de entrenamiento y selección de checkpoints.
- Validación de pipelines de evaluación científica: las cuatro particiones de SciKnowEval con 16 muestras por pregunta, temperatura 0,6 y top-p 0,95 permiten comprobar la implementación de un harness de evaluación.
- Base para experimentos posteriores de ajuste: al estar bajo Apache 2.0 y en safetensors, puede recargarse con transformers y continuar el entrenamiento o aplicar técnicas de alineación adicionales.

## Benchmarks y rendimiento

Precisión (%) en las cuatro particiones de test de SciKnowEval, 16 muestras por pregunta, temperatura 0,6, top-p 0,95 y hasta 16.384 tokens nuevos:

| Particion | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 68,0 | 71,3 |
| Chemistry | 50,5 | 52,9 |
| Material | 75,9 | 65,8 |
| Biology | 31,5 | 33,6 |

En el dominio propio (Material), la mejora es de +10,1 puntos [+5,8, +14,8] con intervalo de confianza del 95 % sobre preguntas. El hallazgo del experimento al que pertenece el checkpoint indica que, con el modo de pensamiento activado, SDPO entrenado en Chemistry o Material queda 33–37 puntos por debajo de GRPO en las particiones de Physics y Material en el paso 400, ya en su mejor paso de dominio propio, y sus respuestas son 4–10 veces más cortas, mencionando en casi todos los casos una solución "original" que solo vio el profesor.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16,4 GB solo para pesos, más memoria para el contexto y las cachés KV; con 16.384 tokens nuevos de generación el consumo adicional es significativo.
- Cuantización a 8 bits: aproximadamente 8–9 GB de pesos; a 4 bits, en torno a 4–5 GB, aunque no se documentan cuantizaciones oficiales publicadas para este checkpoint.
- GPU recomendadas: A100 40/80 GB o H100 para bfloat16 sin cuantizar con contexto largo; RTX 4090 (24 GB) puede alojar los pesos en bfloat16 pero con margen limitado para contextos extensos.
- Cabe en GPU de consumo con cuantización: RTX 4090, RTX 3090 (24 GB) y, en 4 bits, tarjetas de 8–12 GB con holgura reducida.
- Opciones de despliegue: transformers (carga documentada con `AutoModelForCausalLM` y `torch_dtype="bfloat16"`), text-generation-inference y endpoints compatibles según los tags; no se confirma compatibilidad con vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Material (SciKnowEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-think-grpo-material-best-step370 | 8,19 B | No disponible | 75,9 % | Apache 2.0 | Hugging Face (checkpoint de investigacion) |
| Qwen/Qwen3-8B (sin entrenar) | 8,19 B | No disponible en esta ficha | 65,8 % | Apache 2.0 | Hugging Face (modelo base) |
| Variantes SDPO del mismo estudio (Chemistry o Material) | 8,19 B | No disponible | 33–37 puntos por debajo de GRPO en Physics y Material en el paso 400 | Apache 2.0 | Hugging Face (checkpoints del estudio) |

La comparación con modelos de otras familias del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación de una sola ejecución, no un lanzamiento ajustado: el propio autor lo describe como material para análisis, no para uso en producción.
- Regresión en dominios no entrenados: Physics 68,0 frente a 71,3, Chemistry 50,5 frente a 52,9 y Biology 31,5 frente a 33,6 respecto al modelo sin entrenar.
- Rendimiento bajo en Biology (31,5 %) incluso en el modelo base, lo que limita su uso en tareas biológicas.
- Riesgo de alucinación inherente a los modelos de razonamiento; no se han publicado evaluaciones de veracidad ni de calibración.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan los del modelo base Qwen3-8B.
- Idiomas soportados no declarados en la model card; el entrenamiento se realizó sobre preguntas en inglés de SciKnowEval, por lo que el rendimiento en castellano no está verificado.
- Longitud de contexto no especificada en la información disponible; la evaluación usa hasta 16.384 tokens nuevos de generación, pero no se confirma la ventana máxima.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint experimental no se recomienda su despliegue en producción sin una evaluación propia.
- Dependencia del formato de prompt de SciKnowEval (bloques de razonamiento y respuesta, opciones A–D): fuera de ese formato el comportamiento no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-think-grpo-material-best-step370
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto en GitHub: `camel-ai/opd_rl` (ruta `experiments/cross-dataset-regression/cross-domain-thinking-model/`, con `results/checkpoints.md`)
- Dataset con salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Código de entrenamiento: verl y fork de xinhua de lasgroup/SDPO (commit 3175342); no se proporciona URL directa en la información disponible.
- Paper de SciKnowEval: no disponible en la información proporcionada.
