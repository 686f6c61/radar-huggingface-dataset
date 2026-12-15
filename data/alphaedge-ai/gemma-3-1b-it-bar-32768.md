# alphaedge-ai/gemma-3-1b-it-bar-32768

## Resumen

gemma-3-1b-it-bar-32768 es una version recortada (trimmed) del modelo google/gemma-3-1b-it, publicada por el usuario alphaedge-ai. El proceso de trimming reduce el vocabulario del tokenizador de 262.144 a 32.768 tokens, conservando unicamente los tokens relevantes para el bavaro (codigo ISO `bar`), lo que reduce el numero de parametros del modelo de 999.885.952 a 735.644.800 (un 26,43% menos) y el tamano del repositorio a 1,5 GB.

El modelo mantiene la arquitectura y el entrenamiento del Gemma 3 1B instruct original de Google, pero con una matriz de embeddings y una capa de salida mas pequenas. El objetivo es ofrecer una huella de memoria notablemente inferior para despliegues en bavaro, a costa de perder cobertura en otros idiomas cuyos tokens fueron eliminados del vocabulario.

Es relevante para desarrolladores que necesiten un modelo conversacional muy ligero en un idioma de bajos recursos como el bavaro, o como ejemplo practico de la tecnica de trimming aplicada a modelos Gemma 3. El modelo se publica bajo los terminos de uso de Gemma y no esta afiliado ni respaldado por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text), derivado de google/gemma-3-1b-it |
| Parametros totales | 735.644.800 (original: 999.885.952) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | bavaro (`bar`) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-3-1b-it, un transformer decoder-only de la familia Gemma 3 (informe tecnico arXiv:2503.19786). No se ha reentrenado desde cero: la modificacion consiste en reducir el vocabulario del tokenizador de 262.144 a 32.768 tokens mediante la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming". Esto afecta a la matriz de embeddings de entrada y a la capa de proyeccion de salida, que se recortan a las filas correspondientes a los tokens conservados.

La seleccion de tokens se realizo minando 88.675 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas frecuentes en bavaro. El resultado es una reduccion del 87,50% en el tamano del vocabulario y del 26,43% en el numero total de parametros. No se indica en la informacion disponible si hubo ajuste fino adicional tras el recorte, ni datos sobre RLHF/DPO propios (se heredan los del modelo base).

## Capacidades

- Generacion de texto conversacional en bavaro, con plantilla de chat (`apply_chat_template`).
- Razonamiento y generacion de codigo heredados del modelo base Gemma 3 1B instruct, aunque degradados fuera del bavaro por la reduccion de vocabulario.
- Soporte de conversaciones multi-turno mediante mensajes con roles.
- Capacidades multilingues limitadas al bavaro; el autor advierte que el rendimiento en otros idiomas puede ser pobre.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento extendido (etiquetas think) para esta variante trimmed.

## Casos de uso

- Asistentes conversacionales en bavaro: el modelo puede gestionar dialogos multi-turno en bavaro con una huella de memoria reducida, adecuado para aplicaciones locales o de bajo coste donde el idioma objetivo es exclusivamente el bavaro.
- Despliegue en dispositivos con recursos limitados: al tener 735 millones de parametros y un vocabulario de 32.768 tokens, la matriz de embeddings y la capa de salida ocupan mucho menos, lo que facilita la inferencia en CPU o GPU de gama baja.
- Prototipado de tecnicas de trimming: sirve como referencia reproducible para evaluar el impacto de reducir el vocabulario en un modelo Gemma 3, comparando con el original.
- Investigacion sobre idiomas de bajos recursos: util para estudiar como se comporta un modelo recortado especificamente para un idioma regional como el bavaro.
- Generacion de texto y resumenes en bavaro: tareas de procesamiento de lenguaje natural en bavaro con requisitos de memoria estrictos.
- Educacion y demostraciones: ejemplo practico de como el recorte de vocabulario reduce el tamano del modelo sin reentrenar, util en cursos y talleres sobre eficiencia de modelos.
- Integracion en pipelines de transformers: al usar la libreria transformers y safetensors, puede cargarse con `AutoModelForCausalLM` y `AutoTokenizer` en flujos existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,5 GB para los pesos (735 millones de parametros), mas memoria para el contexto y activaciones; en la practica, unos 2-3 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,8-1 GB de pesos; en 4 bits, aproximadamente 0,4-0,5 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo con holgura; tambien GPU de datacenter como A100 o H100, aunque sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-bar-32768 | 735.644.800 | no disponible | bavaro (`bar`) | gemma | Version trimmed de Gemma 3 1B para bavaro |
| google/gemma-3-1b-it | 999.885.952 | no disponible en la informacion | multilingue | gemma | Modelo base original, vocabulario de 262.144 tokens |
| Otros modelos de ~1B para idiomas regionales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa principal es frente al modelo base: el trimmed reduce un 26,43% los parametros y un 87,50% el vocabulario, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- Rendimiento degradado fuera del bavaro: al eliminar tokens no usados en bavaro, el modelo puede fallar o producir resultados pobres en otros idiomas, incluido el castellano.
- Riesgo de alucinacion: como todo modelo de 1B de parametros, puede generar informacion incorrecta o inventada; el recorte de vocabulario puede agravarlo en contextos fuera de dominio.
- Sesgos conocidos: hereda los sesgos del modelo base Gemma 3 1B; no se documentan analisis especificos de sesgo para esta variante.
- Limitaciones de contexto: no se especifica la longitud de contexto en la informacion disponible; el nombre del modelo incluye "32768", que podria referirse al tamano de vocabulario, no al contexto.
- Restricciones de licencia: se rige por los Gemma Terms of Use; es necesario revisar las condiciones de uso comercial y las restricciones de la licencia Gemma antes de desplegarlo en produccion.
- No afiliado a Google: el modelo es una derivacion de terceros y no esta respaldado por Google.
- Datos de evaluacion ausentes: no hay benchmarks publicados que confirmen que el rendimiento en bavaro sea equivalente al del modelo original, pese a la afirmacion del autor.
- Uso en produccion: al ser un modelo de 1B de parametros, su capacidad de razonamiento complejo es limitada; conviene validar en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-bar-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
