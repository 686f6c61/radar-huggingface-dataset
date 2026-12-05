# beita6969/BaseRSI-27B

## Resumen

BaseRSI-27B es un modelo vision-lenguaje (image-text-to-text) desarrollado por el usuario beita6969 a partir de Qwen/Qwen3.8-27B. No se trata de un reentrenamiento ni de un ajuste fino convencional: según la model card, es el resultado de aplicar dos ediciones "libres de entrenamiento" (training-free) descritas en el artículo *BaseRSI: Recursive Self-Improvement of a Base Vision-Language Model via Training-Free Harness Internalization*. Es decir, se parte de los pesos del modelo base y se modifican sin un ciclo de entrenamiento con descenso de gradiente, con el objetivo de internalizar un "arnés" (harness) de razonamiento recursivo.

El modelo conserva la arquitectura y el tamaño del base: 27.780.100.848 parámetros (unos 27,8 mil millones), pesos en safetensors y un repositorio de 55,6 GB. La pipeline declarada es image-text-to-text, por lo que mantiene capacidades multimodales de entrada (imagen y texto), y la librería de referencia es transformers con la clase AutoModelForImageTextToText.

Su relevancia radica en la propuesta metodológica: demostrar que se puede mejorar el comportamiento de razonamiento de un VLM sin reentrenar, mediante ediciones sobre los pesos o el arnés de inferencia. La licencia es Apache-2.0, igual que el modelo base, lo que facilita su uso comercial, aunque la información publicada sobre benchmarks, datos de entrenamiento y detalles de las ediciones es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (heredada de Qwen3.8-27B; familia qwen3_5 según tags) |
| Parametros totales | 27.780.100.848 (~27,8 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.8-27B |
| Dataset asociado | beita6969/BaseRSI-Dataset (conjuntos de evaluación) |
| Tamano del repositorio | 55,6 GB |
| Descargas / likes | 468 / 6 |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3.8-27B, un transformer multimodal de unos 27,8 mil millones de parámetros que acepta entradas de imagen y texto y genera texto. Los tags de Hugging Face lo etiquetan como `qwen3_5`, lo que sugiere una variante de la familia Qwen3. No se dispone de detalles publicados sobre número de capas, dimensión oculta, cabezas de atención ni mecanismo de visión (por ejemplo, tipo de encoder visual o resolución de imagen soportada).

El punto diferencial es el método de obtención: según la model card, BaseRSI-27B es Qwen3.8-27B "después de las dos ediciones libres de entrenamiento" del artículo BaseRSI. Esto implica que no hay un corpus de entrenamiento supervisado ni una fase de RLHF/DPO documentada en la información disponible; las modificaciones se aplican sin optimización de pesos por gradiente. El dataset beita6969/BaseRSI-Dataset se presenta como conjunto de evaluación, no como datos de entrenamiento. No se especifican el número de tokens, la composición del dataset ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.) más allá de la internalización del arnés recursivo propuesta en el paper.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta imágenes y texto y produce respuestas en lenguaje natural.
- Razonamiento recursivo o multi-paso: el método BaseRSI busca internalizar un arnés de auto-mejora recursiva, orientado a tareas que requieren varios pasos de razonamiento.
- Procesamiento de imágenes: pipeline image-text-to-text, con processor propio para preprocesar entradas visuales.
- Conversación multi-turno: tag `conversational` y template de chat heredado del modelo base.
- Compatibilidad con endpoints: tag `endpoints_compatible`, lo que facilita el despliegue en infraestructura de inferencia estándar.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Tool calling / function calling: no disponible en la información publicada.
- Modo thinking explícito, audio u otras modalidades: no disponible.

## Casos de uso

- Investigación en auto-mejora sin entrenamiento: usar el modelo como banco de pruebas para replicar o analizar las ediciones del paper BaseRSI y comparar con el Qwen3.8-27B original en tareas de razonamiento.
- Evaluación de razonamiento multimodal: emplear el dataset beita6969/BaseRSI-Dataset para medir la ganancia atribuida a la internalización del arnés frente al modelo base, con el mismo processor y template de chat.
- Asistentes sobre documentos con imágenes: el modelo puede recibir capturas, diagramas o páginas escaneadas junto con preguntas en inglés, aprovechando su naturaleza image-text-to-text.
- Prototipado de agentes de razonamiento multi-paso: su orientación a razonamiento recursivo lo hace adecuado para pipelines experimentales donde se encadenan pasos de análisis sobre entradas visuales y textuales.
- Generación de descripciones y respuestas sobre contenido visual: por ejemplo, explicar gráficos o figuras en un contexto de investigación, siempre en inglés y con verificación humana.
- Base para experimentos de edición de pesos: al ser Apache-2.0 y mantener el formato safetensors, sirve para estudiar técnicas training-free sobre un VLM de ~27,8 B sin partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas multimodales, y el dataset asociado se describe como conjunto de evaluación sin resultados reportados en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 55-56 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 28-30 GB de pesos, más overhead; requiere GPU de 40-48 GB para margen cómodo.
- VRAM estimada en cuantización de 4 bits: en torno a 14-16 GB de pesos; podría caber en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con contexto limitado, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para fp16/bf16; L40S/A6000 para 8 bits; RTX 4090/3090 solo en 4 bits y con contexto reducido.
- Cabe en consumer GPU: únicamente con cuantizaciones agresivas (4 bits) y aceptando posibles degradaciones; no hay GGUF publicado por el autor.
- Opciones de despliegue: transformers con AutoModelForImageTextToText y AutoProcessor (soporte oficial declarado); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible, aunque el tag endpoints_compatible sugiere compatibilidad con infraestructura de endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| BaseRSI-27B | ~27,8 B | no disponible | imagen + texto | apache-2.0 | Ediciones training-free sobre Qwen3.8-27B; solo inglés |
| Qwen/Qwen3.8-27B | ~27,8 B (mismo base) | no disponible | imagen + texto | apache-2.0 (según base) | Modelo original sin las ediciones BaseRSI |
| Alternativas de ~27-30 B con vision | no disponible | no disponible | imagen + texto | variable | No se dispone de datos verificables en la información proporcionada |

La comparación más directa y fiable es con el propio modelo base Qwen3.8-27B, del que BaseRSI-27B hereda arquitectura, tokenizador y processor. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otras familias.

## Limitaciones y advertencias

- Idiomas: el modelo declara únicamente inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Datos de evaluación escasos: no hay benchmarks publicados, por lo que no se puede verificar la mejora atribuida al método BaseRSI.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; en tareas visuales puede describir elementos inexistentes en la imagen.
- Sesgos: no se documentan análisis de sesgo; al heredar los pesos del base, arrastra los sesgos de Qwen3.8-27B y de sus datos de preentrenamiento.
- Reproducibilidad: el método training-free descrito en el paper depende de un arnés de inferencia; el uso con otro template de chat o sampling distinto del recomendado puede alterar el comportamiento.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y citar el paper y el repositorio original.
- Madurez: repositorio con pocas descargas (468) y likes (6), creado en noviembre de 2026; no hay garantías de mantenimiento ni de soporte.
- Contexto: al no publicarse la longitud de contexto, no se debe asumir la del modelo base sin verificarla en la configuración del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beita6969/BaseRSI-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper: https://arxiv.org/abs/2611.24578
- Página del proyecto: https://beita6969.github.io/BaseRSI/
- Código: https://github.com/beita6969/BaseRSI
- Conjuntos de evaluación: https://huggingface.co/datasets/beita6969/BaseRSI-Dataset
