# aimeri/Qwen3.5-4B-Unloop-MLX-4bit

## Resumen

Qwen3.5-4B-Unloop-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo occ-ai/Qwen3.5-4B-Unloop, que a su vez es un ajuste fino por DPO de Qwen/Qwen3.5-4B orientado a reducir el razonamiento en bucle (looped thinking). El modelo lo publica el usuario aimeri y esta pensado para ejecucion local en Apple Silicon mediante la libreria MLX. Con 4.205.751.296 parametros, se posiciona en la gama de modelos compactos de proposito general.

La relevancia de esta build es doble: por un lado, empaqueta el ajuste fino Unloop en un formato cuantizado de 4 bits con quantizacion afin y tamano de grupo 64, lo que reduce el repositorio a 2,4 GB; por otro, elimina la torre de vision y la cabeza de prediccion multi-token (MTP), dejando un modelo exclusivamente de texto optimizado para inferencia en macOS.

Se trata de una publicacion reciente (diciembre de 2026) sin descargas ni likes registrados, y el autor delega explicitamente en las model cards de Qwen y del ajuste fino original para los detalles de entrenamiento, evaluaciones y limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), pesos en MLX |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afin, group size 64, en todas las capas Linear y Embedding |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, un unico model.safetensors) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,2 mil millones de parametros. Sobre el se aplico un ajuste fino por DPO (Direct Preference Optimization) que da lugar a occ-ai/Qwen3.5-4B-Unloop, cuyo objetivo declarado es reducir el pensamiento en bucle. Esta publicacion concreta no aporta detalles adicionales sobre el dataset de entrenamiento, el numero de tokens ni la composicion de los datos de preferencia; el autor remite a las model cards originales.

El proceso de cuantizacion se realizo cargando el checkpoint bf16 con mlx-swift-lm, que aplica las correcciones propias de Qwen3.5 (disposicion de conv1d y offsets de normalizacion de +1) y descarta los pesos de MTP y de vision. Posteriormente se aplico la funcion `quantize` de MLXNN con cuantizacion afin de 4 bits y group size 64, guardando el resultado en un unico archivo safetensors. Los tensores en float32 distintos de `A_log` se almacenaron como bfloat16, igual que en la build de mlx-community. La verificacion frente a mlx-community/Qwen3.5-4B-4bit confirma los mismos 924 tensores de texto con dtypes y formas identicas, y una correlacion minima de 0,9997 con el modelo base tras la desquantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation).
- Razonamiento y respuesta conversacional, heredados de Qwen3.5-4B.
- Reduccion del razonamiento en bucle gracias al ajuste fino DPO Unloop.
- Generacion de codigo y matematicas: capacidad esperable del modelo base, aunque no verificada en esta build.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Multilingue: no disponible; el tokenizer incluye los tokens especiales de audio de Qwen, pero el modelo es solo texto.
- Vision: no incluida (la torre de vision fue descartada en la cuantizacion).
- Prediccion multi-token (MTP): no incluida.

## Casos de uso

- Asistentes conversacionales locales en macOS: el formato MLX y el tamano de 2,4 GB permiten ejecutar el modelo en un Mac con Apple Silicon usando mlx-swift-lm, sin depender de servicios en la nube.
- Prototipado rapido de chatbots: la licencia Apache 2.0 y el bajo requisito de memoria facilitan iterar sobre productos conversacionales en equipos de desarrollo con hardware de consumo.
- Reduccion de bucles de razonamiento: al ser un ajuste fino DPO orientado a evitar el pensamiento repetitivo, encaja en tareas donde el modelo base tiende a divagar, como resumenes o respuestas directas.
- Generacion de texto en aplicaciones de escritorio para macOS: integrable mediante mlx-swift-lm en apps nativas que requieran inferencia on-device con privacidad de datos.
- Filtrado y clasificacion de texto: el modelo puede emplearse para tareas de etiquetado o extraccion sobre lotes de documentos en local, dado su tamano contenido.
- Educacion e investigacion: sirve como banco de pruebas para estudiar el efecto del DPO anti-bucle y de la cuantizacion de 4 bits en MLX sobre un modelo de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de MMLU, HumanEval, GSM8K ni similares, y remite a las evaluaciones de las model cards de Qwen y del ajuste fino original.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 2,4 GB, por lo que la inferencia en 4 bits requiere del orden de 3-4 GB de memoria, aunque no se ha publicado una cifra oficial.
- GPU recomendadas: Apple Silicon (serie M) es el objetivo, dado el formato MLX; no se documenta soporte para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se confirma compatibilidad con GPU discretas NVIDIA o AMD.
- Opciones de despliegue: mlx-swift-lm (probado por el autor en macOS) y el ecosistema MLX (mlx-lm) en general; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX y no GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aimeri/Qwen3.5-4B-Unloop-MLX-4bit | 4,2 B | no disponible | 4 bits MLX | Apache 2.0 | Hugging Face |
| mlx-community/Qwen3.5-4B-4bit | 4,2 B | no disponible | 4 bits MLX | Apache 2.0 | Hugging Face |
| occ-ai/Qwen3.5-4B-Unloop | 4,2 B | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | 4,2 B | no disponible | bf16 | Apache 2.0 | Hugging Face |

La diferencia principal frente a mlx-community/Qwen3.5-4B-4bit es el ajuste fino anti-bucle y la ausencia de pesos de vision. Frente al modelo Unloop en bf16, esta build reduce el peso a 2,4 GB a costa de la precision de 4 bits.

## Limitaciones y advertencias

- Modelo solo texto: no incluye vision ni MTP, por lo que no puede procesar imagenes ni aprovechar la prediccion multi-token.
- No se han publicado evaluaciones propias de esta cuantizacion; el rendimiento real puede diferir del modelo en bf16.
- La cuantizacion de 4 bits introduce perdida de precision, aunque la correlacion con el modelo base es de al menos 0,9997.
- Riesgo de alucinacion inherente a los modelos de 4B, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en esta publicacion; se remite a las model cards de Qwen.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingue.
- Longitud de contexto: no disponible; conviene verificarla antes de usos con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de las licencias del modelo base y del ajuste fino.
- Compatibilidad limitada al ecosistema MLX; no hay pesos GGUF ni soporte documentado para otros runtimes.
- Publicacion sin descargas ni validacion de la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/aimeri/Qwen3.5-4B-Unloop-MLX-4bit
- Modelo base del ajuste fino: https://huggingface.co/occ-ai/Qwen3.5-4B-Unloop
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Build de referencia en MLX: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
