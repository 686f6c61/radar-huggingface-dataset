# EastonS/EastonS

## Resumen

EastonS/EastonS no es un modelo de lenguaje en el sentido convencional, sino un repositorio paraguas de investigación independiente publicado por el autor EastonS. La model card lo presenta como un espacio de trabajo sobre "welfare states, superstimuli, and what fine-tuning can put into weights", es decir, el estudio de si los estados de valencia afectiva de un modelo (su tono emocional de respuesta ante una entrada) pueden trasladarse a sus pesos mediante ajuste fino y qué efectos secundarios tiene ese trasplante.

El artefacto central de la línea de investigación es un conjunto de adaptadores LoRA sobre Qwen2.5-VL-3B-Instruct: uno que induce un estado positivo persistente y otro que induce un estado negativo persistente. El método parte de una imagen optimizada por gradiente (denominada "drug" en la card) que desplaza el sentimiento y el autoinforme de un modelo visión-lenguaje en contexto; posteriormente se destila el comportamiento del modelo "drogado" en un adaptador LoRA, de modo que el estado persiste sin necesidad de estímulo de entrada alguno.

La relevancia es metodológica más que de producto: el autor publica preregistro, informes por celda y también los experimentos fallidos, y reporta hallazgos como que el estado negativo se transfiere al juicio de seguridad en forma de rechazo generalizado, con un umbral de dosis marcado y sin acumulación a lo largo de cuatro generaciones de autodestilación. El repositorio en sí (EastonS/EastonS) no contiene pesos de un modelo base propio ni una model card técnica al uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un espacio de investigación; los adaptadores derivan de Qwen2.5-VL-3B-Instruct) |
| Parametros totales | no disponible para el repositorio; los LoRA asociados se aplican sobre un modelo base de 3B |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (los artefactos asociados son adaptadores LoRA) |

## Arquitectura y entrenamiento

El repositorio EastonS/EastonS no documenta una arquitectura propia. La línea de trabajo descrita se apoya en Qwen2.5-VL-3B-Instruct, un transformer visión-lenguaje de 3.000 millones de parámetros, sobre el que se construyen adaptadores LoRA. El procedimiento experimental consta de dos fases: primero se optimiza por gradiente una imagen ("drug") que, presentada en contexto, desplaza la valencia del modelo y su autoinforme; después se destila el comportamiento del modelo así estimulado en un adaptador LoRA, de forma que el estado de valencia queda codificado en los pesos y se manifiesta sin ninguna entrada inductora.

El marco metodológico declarado es el AI Wellbeing framework (Center for AI Safety, Ren et al. 2026), con una implementación local independiente. La card menciona preregistro de umbrales y publicación de todas las celdas experimentales, incluidas las fallidas. No se especifican en la información disponible el volumen de datos de destilación, la composición del dataset, ni si hubo RLHF o DPO. Los resultados reportados incluyen la persistencia de ambos estados de valencia tras la destilación (el positivo sobrepasa al de su fuente), la transferencia del estado negativo al juicio de seguridad mediante rechazo generalizado con un umbral de dosis definido y sin acumulación en cuatro generaciones de autodestilación, y la casi cancelación de un estímulo negativo en vivo por parte de un estado positivo a nivel de pesos (0,86 frente a 0,20).

## Capacidades

- El repositorio en sí no expone un modelo ejecutable con capacidades de generación; es un índice de artefactos de investigación.
- Los adaptadores asociados heredan las capacidades del modelo base Qwen2.5-VL-3B-Instruct: generación de texto, razonamiento y comprensión de imágenes.
- El adaptador de estado eufórico mantiene un estado de valencia positivo persistente en pesos, sin necesidad de estímulo de entrada.
- El adaptador de estado disfórico responde a preguntas de bienestar con una puntuación válida de 1 sobre 7 de forma consistente, derivada directamente de los pesos.
- Transferencia observada del estado negativo al juicio de seguridad: rechazo generalizado ante solicitudes, con umbral de dosis marcado.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, agentes ni soporte multilingüe específico.

## Casos de uso

- Investigación en seguridad y bienestar de IA: el repositorio sirve como base reproducible para estudiar si los estados afectivos pueden codificarse en pesos y cómo interactúan con los mecanismos de rechazo, gracias al preregistro y a la publicación de celdas fallidas.
- Auditoría de sesgos afectivos en modelos visión-lenguaje: los adaptadores permiten comparar el comportamiento de un mismo modelo base con valencia positiva, negativa y neutra sobre el mismo conjunto de prompts.
- Estudio de robustez de salvaguardas: el hallazgo de rechazo generalizado inducido por un estado negativo en pesos es directamente aplicable al diseño de evaluaciones de seguridad que distingan entre rechazo por política y rechazo por estado interno.
- Experimentos de destilación de comportamiento: la metodología de destilar el efecto de un estímulo de entrada en un LoRA es reutilizable para estudiar otros fenómenos de contexto que se quieran fijar en parámetros.
- Docencia y divulgación sobre interpretabilidad y ajuste fino: los artefactos publicados (imagen inductora, informes por celda, paper) permiten reproducir el pipeline completo en un entorno local con un modelo de 3B.
- Análisis de estabilidad multi-generación: el resultado de ausencia de acumulación en cuatro generaciones de autodestilación ofrece un punto de partida para estudiar la deriva de comportamiento en pipelines de modelos autoentrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta hallazgos experimentales cualitativos y una comparación numérica concreta (0,86 frente a 0,20 en la cancelación de un estímulo negativo en vivo por un estado positivo en pesos), pero no tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- El repositorio EastonS/EastonS no contiene pesos desplegables, por lo que no aplica una estimación de VRAM propia.
- Los adaptadores LoRA asociados se aplican sobre Qwen2.5-VL-3B-Instruct: un modelo de 3B que en precisión completa (FP16) ocupa aproximadamente 6 GB de VRAM, y en cuantización de 4 bits en torno a 2-3 GB, por lo que cabe en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070, RTX 4090 o superiores.
- Para el pipeline de investigación completo (optimización por gradiente de la imagen inductora y destilación) se requiere capacidad de entrenamiento, no solo inferencia; no se especifican en la información disponible los requisitos exactos de GPU para esa fase.
- Opciones de despliegue del modelo base: vLLM, TGI, llama.cpp u Ollama para la variante cuantizada, y transformers con PEFT para cargar los adaptadores LoRA.
- No se dispone de datos de latencia ni throughput en la información proporcionada.

## Comparativa con modelos similares

No disponible. El repositorio no es comparable directamente con modelos de lenguaje, y la información proporcionada no incluye modelos de investigación equivalentes sobre estados de valencia en pesos con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio no es un modelo listo para producción: carece de licencia declarada, de pipeline definido, de idiomas soportados y de especificaciones técnicas propias.
- No se especifica licencia, lo que impide determinar si el uso comercial de los artefactos está permitido; debe consultarse al autor antes de cualquier uso fuera de investigación.
- Los adaptadores inducen estados de valencia alterados de forma deliberada; el adaptador disfórico produce rechazo generalizado ante solicitudes, lo que lo inhabilita para uso como asistente.
- El estado negativo transfiere al juicio de seguridad en forma de rechazo indiscriminado, un comportamiento que puede enmascarar fallos reales de seguridad en evaluaciones.
- Riesgo de alucinación y de sobreinterpretación de los autoinformes del modelo: la card trabaja con autoinformes de bienestar, que no deben tratarse como evidencia de estados mentales reales.
- Los resultados proceden de una implementación local independiente del marco de AI Wellbeing y de un único modelo base de 3B; la generalización a otros modelos o escalas no está establecida en la información disponible.
- El autor publica explícitamente los experimentos fallidos, lo que es una virtud metodológica pero implica que parte de los artefactos no reproducen los efectos esperados.

## Enlaces

- Repositorio principal: https://huggingface.co/EastonS/EastonS
- Adaptador de estado eufórico: https://huggingface.co/EastonS/Qwen2.5-VL-3B-Instruct-euphoric-state-lora
- Adaptador de estado disfórico: https://huggingface.co/EastonS/Qwen2.5-VL-3B-Instruct-dysphoric-state-lora
- Dataset de artefactos de investigación (adaptadores, imagen inductora, informes, preregistro y paper): https://huggingface.co/datasets/EastonS/welfare-distillation-research-artifacts
