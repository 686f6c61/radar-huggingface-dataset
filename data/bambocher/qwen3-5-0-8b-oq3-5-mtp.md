# bambocher/Qwen3.5-0.8B-oQ3.5-mtp

## Resumen

Qwen3.5-0.8B-oQ3.5-mtp es una cuantización mixta del modelo Qwen3.5-0.8B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos a formatos de precisión reducida mediante la herramienta oQ (oMLX v0.7.3), orientada a la inferencia en Apple Silicon a través de la librería MLX. El checkpoint resultante ocupa 0,559 GiB y aplica una mezcla de cuantizaciones afines de 3, 4, 5, 6 y 8 bits junto con capas en BF16, con un promedio efectivo de 5,494 bits por peso.

El modelo base pertenece a la familia Qwen3.5, de la que este repositorio hereda la arquitectura transformer y, según la model card, incluye un componente de visión (0,101B parámetros) y una cabeza MTP (multi-token prediction, 0,020B parámetros). Los 873.438.784 parámetros totales declarados en los safetensors coinciden con el desglose de la model card (lenguaje 0,752B + visión 0,101B + MTP 0,020B). La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de menos de mil millones de parámetros con decodificación especulativa nativa en equipos de consumo con memoria unificada.

La información pública disponible es muy limitada: el repositorio acumula 23 descargas y ningún "like", no declara licencia, idiomas ni pipeline, y la model card se limita a documentar la distribución de bits y el desglose de almacenamiento. Cualquier dato sobre entrenamiento, benchmarks o capacidades del modelo base no está presente en la información proporcionada y se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con modulo de vision y cabeza MTP (multi-token prediction) |
| Parametros totales | 873.438.784 (0,873B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3-bit (44,419% de los pesos), 4-bit (36,256%), 5-bit (7,072%), 6-bit (0,428%), 8-bit (0,011%) y BF16 (11,815%); grupo 64; promedio efectivo 5,494 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repositorio | 1,2 GB (checkpoint efectivo 0,600 GB / 0,559 GiB) |
| Desglose de almacenamiento | Lenguaje: 0,752B pesos, 0,358 GiB; vision: 0,101B, 0,187 GiB; MTP head: 0,020B, 0,014 GiB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo Qwen3.5-0.8B, no un modelo entrenado por el autor del repositorio. La model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo ajuste por RLHF o DPO; esos datos corresponderian al modelo base y no estan disponibles en la informacion proporcionada.

La innovacion tecnica documentada es el esquema de cuantizacion mixta de oQ (oMLX v0.7.3): asigna 3 bits a la mayor parte de los pesos (44,419%), 4 bits a algo mas de un tercio (36,256%) y mantiene en BF16 el 11,815% de los tensores, presumiblemente capas sensibles a la precision. Ademas, el checkpoint incorpora una cabeza MTP de 0,020B parametros, lo que sugiere soporte de prediccion multi-token, una tecnica de decodificacion especulativa que permite proponer varios tokens por paso y acelerar la generacion. El modulo de vision (0,101B) indica que el modelo base es multimodal, aunque la model card no detalla el encoder ni la resolucion de imagen soportada. El checkpoint fue re-cuantizado el 2026-11-01 y el autor recomienda volver a descargarlo si se tenia una copia anterior.

## Capacidades

- Generacion de texto: el componente de lenguaje (0,752B parametros) es el nucleo del checkpoint.
- Procesamiento de vision: incluye 0,101B parametros dedicados a vision, por lo que el modelo base admite entrada de imagenes; el alcance concreto (captioning, VQA, OCR) no esta documentado.
- Decodificacion especulativa: la cabeza MTP de 0,020B parametros apunta a prediccion multi-token para acelerar la inferencia.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Audio: no disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 0,559 GiB cabe holgadamente en cualquier Apple Silicon con 8 GB o mas, lo que permite ejecutar un modelo multimodal pequeno en un portatil sin GPU dedicada mediante MLX.
- Prototipado rapido de aplicaciones multimodales: al incluir modulo de vision, sirve para validar pipelines de imagen + texto (por ejemplo, descripcion de capturas de pantalla) antes de escalar a modelos mayores.
- Pruebas de decodificacion especulativa: la cabeza MTP permite experimentar con generacion multi-token y medir la ganancia de throughput frente a decodificacion autoregresiva estandar en MLX.
- Educacion e investigacion de cuantizacion: el desglose detallado de bits por componente lo convierte en un caso de estudio util para analizar el impacto de la cuantizacion mixta en un modelo pequeno.
- Asistentes embebidos de bajo consumo: con menos de mil millones de parametros y pesos de 3-4 bits mayoritarios, es adecuado para tareas de clasificacion, resumen corto o respuesta a preguntas simples en dispositivos con recursos limitados.
- Evaluacion comparativa de herramientas de cuantizacion: permite contrastar la calidad de oQ frente a otras tecnicas (GPTQ, AWQ, GGUF) sobre el mismo modelo base en un entorno MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el checkpoint ocupa 0,559 GiB en disco; en ejecucion, con overhead de MLX y cache KV, se estima un consumo de memoria unificado en torno a 1-2 GB, aunque no hay mediciones publicadas.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el formato es MLX y no es compatible con CUDA de forma nativa.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB de memoria unificada o mas.
- Opciones de despliegue: MLX y oMLX (herramienta del autor); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no soportan pesos MLX directamente.
- Latencia y throughput: no disponibles; la presencia de MTP sugiere optimizacion de velocidad, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-oQ3.5-mtp (este) | 0,873B | no disponible | Mixta 3-8 bits + BF16, 5,494 bits/peso | no disponible | Hugging Face, formato MLX |
| Qwen3.5-0.8B (base) | 0,873B (segun desglose) | no disponible | Original (BF16) | no disponible | Hugging Face |
| Alternativas de ~1B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio; antes de cualquier uso comercial debe verificarse la licencia del modelo base Qwen3.5-0.8B, que tampoco aparece en la informacion disponible.
- La cuantizacion a 3 bits en el 44% de los pesos puede degradar la calidad en tareas sensibles a la precision (matematicas, codigo, razonamiento largo); no hay evaluaciones publicadas que cuantifiquen esa perdida.
- El modelo base tiene menos de mil millones de parametros, por lo que su capacidad de razonamiento y su conocimiento factual son limitados en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos: no disponibles; dependeran de los datos de entrenamiento del modelo base.
- Compatibilidad restringida: los pesos estan en formato MLX y solo se ejecutan en Apple Silicon; no son utilizables en GPUs NVIDIA o AMD sin conversion.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento adecuado en castellano.
- El autor recomienda re-descargar el checkpoint tras la actualizacion del 2026-11-01; versiones anteriores pueden tener una distribucion de bits distinta.
- Contexto maximo no documentado, lo que impide planificar cargas con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.5-0.8B-oQ3.5-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
