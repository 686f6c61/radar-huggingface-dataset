# ClueyLabs/ferdowsi-9b-v1.1-MLX-8bit

## Resumen

Ferdowsi 9B v1.1 MLX-8bit es la variante cuantizada a 8 bits para Apple Silicon del modelo Ferdowsi 9B v1.1 de ClueyLabs, un LLM multimodal (imagen-texto-a-texto) de 9.000 millones de parametros orientado a persian (farsi) e ingles. Se ha cuantizado directamente desde los pesos base `ClueyLabs/ferdowsi-9b-v1.1` con `group_size=64` para su uso con `mlx-lm`, `oMLX` y LM Studio MLX en hardware Apple Silicon. Su pipeline declarado es `image-text-to-text`, por lo que mantiene capacidades de vision heredadas del modelo base.

El modelo base se entrena desde pesos limpios de `Qwen/Qwen3.5-9B` sobre un corpus curado en persian de 15,20 millones de tokens unicos (2,26x mas que la version v1), con 24,43 millones de tokens unicos totales en un calendario de entrenamiento dual de 33,55 millones de tokens. La propuesta de valor es ser el mejor modelo open-weight por debajo de 27B en persian segun la suite publica propia de ClueyLabs (media de 4 benchmarks de 69,51), con soporte de tool calling, modo thinking y vision.

Es relevante para desarrolladores que despliegan modelos en Mac con Apple Silicon y necesitan un modelo bilingue persian/ingles con capacidad de razonamiento, llamadas a herramientas y vision, sin depender de GPU NVIDIA ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B), multimodal imagen-texto-a-texto |
| Parametros totales | 9B (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (`group_size=64`); existe tambien variante 4-bit MLX |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de los pesos limpios de `Qwen/Qwen3.5-9B` y se entrena con un calendario dual de 33,55 millones de tokens, de los cuales 24,43 millones son unicos. El corpus incluye 15,20 millones de tokens curados en persian (2,26x respecto a v1), con 5,00 millones de tokens de dialogos nativos iranies (4,18x respecto a v1) repartidos en 8 dominios cotidianos, 1,73 millones de tokens de cultura creativa y cambio de registro, 952.000 tokens de calibracion de conocimiento persian (7.137 items) y 2,02 millones de tokens de calibracion de incertidumbre y premisas falsas (11.119 items). El autor declara uso exclusivo de corpus abiertos en persian y profesores locales open-weight, sin salidas de modelos propietarios de frontera ni fuga de benchmarks.

La variante MLX-8bit se obtiene cuantizando los pesos base con `group_size=64` para ejecucion en Apple Silicon. La model card indica que los pesos de vision se mantienen bit-identicos al modelo base (333/333 tensores de vision, 30/30 en Vision-30), y que el entrenamiento de v1.1 preserva el comportamiento del modelo base con una divergencia KL de como maximo 0,008 nats en 5 flujos.

## Capacidades

- Generacion de texto y conversacion multi-turno en persian e ingles.
- Razonamiento con modo thinking (etiquetas think).
- Capacidades multimodales de vision (pipeline `image-text-to-text`).
- Tool calling y function calling estructurado; la model card reporta 45/45 (100%) en Tool30 en modo Thinking y una reduccion del 60% en llamadas no autorizadas por inyeccion de prompt.
- Generacion de codigo: 137/164 en HumanEval-164 (+4 frente al modelo base).
- Traduccion ingles a persian (WMT24++ en->fa_IR, chrF++ de 48,70 con 0,0 de contaminacion en arabe).
- Conocimiento persian (Global-MMLU-fa CS de 63,64% y 94,87% en un conjunto held-out de 409 preguntas tipo test).
- Calibracion de incertidumbre y rechazo de premisas falsas (mejora de +14,0 pp en "No Hallucination" frente al modelo base).
- Comprension de proverbios contextuales (MasalBench, 95,3%).
- Capacidades de cambio de registro y escritura creativa en persian.

## Casos de uso

- Atencion al cliente en persian en Mac locales: el modelo gestiona conversaciones multi-turno con registro coloquial y ta'arof irani, adecuado para equipos que despliegan en Apple Silicon sin GPU NVIDIA.
- Asistentes de codigo bilingues persian/ingles: con 137/164 en HumanEval-164 y soporte de tool calling, puede integrarse en editores o pipelines que asistan a desarrolladores iranies.
- Traduccion profesional ingles-persian: el chrF++ de 48,70 en WMT24++ y la ausencia de contaminacion en arabe lo hacen util para localizacion de contenido.
- Sistemas de agentes con herramientas: el 100% en Tool30 en modo Thinking y la reduccion de llamadas no autorizadas permiten construir agentes que invocan APIs de forma fiable.
- Analisis de documentos e imagenes con texto en persian: el pipeline image-text-to-text permite extraer y razonar sobre contenido visual con texto persian.
- Educacion y tutoria en persian: el 94,87% en conocimiento persian y la calibracion de incertidumbre reducen respuestas inventadas en contextos academicos.
- Procesamiento de proverbios y contenido cultural: el 95,3% en MasalBench lo hace adecuado para aplicaciones de comprension cultural y contenido editorial.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de la que solo se dispone parcialmente; los datos disponibles son:

| Modelo | Parametros | Media publica 4-bench | MasalBench | PQuAD-test | WMT24++ (chrF++) | Global-MMLU-fa (CS) |
|---|---|---|---|---|---|---|
| Ferdowsi 9B v1.1 | 9B | 69,51 | 95,3% | no disponible en el extracto | 48,70 | 63,64% |
| Qwen3.5-9B (base) | 9B | 69,25 | no disponible | no disponible | no disponible | 63,64% (0,00 regresion) |
| Ferdowsi 9B v1 | 9B | no disponible | no disponible | no disponible | no disponible | 60,23% (inferido de +3,41 pp) |
| Google Gemma-4-E4B | no disponible | 65,09 (inferido de +4,42) | no disponible | no disponible | no disponible | no disponible |
| OpenAI gpt-oss-20b | 20B | 58,36 (inferido de +11,15) | no disponible | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B | no disponible | no disponible | 93,1% | no disponible | 48,01 | no disponible |

Otros resultados reportados: HumanEval-164 de 137/164 (+4 frente al base), Tool30 de 45/45 (100%) en modo Thinking, Vision-30 de 30/30, preferencia ciega en chat persian multi-turno del 68,3% (8/8 dominios ganados), y +14,0 pp en "No Hallucination" frente al base.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 9,5 GB en disco; en Apple Silicon se carga en memoria unificada, por lo que se recomienda al menos 16 GB de RAM unificada para dejar margen al contexto y al runtime.
- GPU recomendadas: Apple Silicon (series M1, M2, M3 y M4); no es compatible con CUDA ni con GPU NVIDIA, ya que el formato es MLX.
- Cabe en consumer GPU: si, en Mac con Apple Silicon; no en GPU NVIDIA consumer por el formato MLX (para esas plataformas existen las variantes BF16 y GGUF).
- Opciones de despliegue: `mlx-lm`, `oMLX` y LM Studio MLX. Para otras plataformas, el modelo base ofrece BF16 (transformers, vLLM, SGLang) y GGUF (Ollama, LM Studio, llama.cpp).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento persian | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ferdowsi 9B v1.1 MLX-8bit | 9B | no disponible | Media 4-bench 69,51 | Apache 2.0 | Hugging Face (MLX 8-bit) |
| Qwen3.5-9B | 9B | no disponible | Media 4-bench 69,25 | no disponible en la informacion | Hugging Face |
| Ferdowsi 9B v1 | 9B | no disponible | Inferior en +3,41 pp en Global-MMLU-fa CS | Apache 2.0 | Hugging Face (BF16, GGUF, MLX) |
| OpenAI gpt-oss-20b | 20B | no disponible | Media 4-bench 58,36 (inferido) | no disponible en la informacion | Hugging Face |
| Qwen4-35B-A3B | no disponible | no disponible | 93,1% MasalBench, 48,01 WMT24++ | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al estar entrenado principalmente con corpus persian abiertos, puede reflejar sesgos de esas fuentes.
- Riesgo de alucinacion: el autor reporta mejoras en calibracion de incertidumbre, pero sigue siendo un LLM de 9B y puede generar contenido incorrecto, especialmente fuera de los dominios cubiertos.
- Limitaciones de contexto o idioma: solo persian e ingles; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; conviene revisar los terminos del modelo base Qwen3.5-9B.
- Caveats para produccion: el formato MLX-8bit solo es ejecutable en Apple Silicon; para servidores con GPU NVIDIA o entornos Linux con CUDA hay que usar las variantes BF16 o GGUF. La cuantizacion a 8 bits puede introducir degradaciones menores frente al BF16, aunque el autor no reporta metricas especificas de la variante cuantizada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1-MLX-8bit
- Modelo base BF16: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1
- Variante GGUF: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1-GGUF
- Variante MLX 4-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1-MLX-4bit
- Version v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1
- Version v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-GGUF
- Version v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-8bit
- Version v1 MLX 4-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-4bit
- Ferdowsi 4B v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
- Ferdowsi 4B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-GGUF
- Ferdowsi 4B v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-MLX-8bit
- Ferdowsi 2B v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
- Ferdowsi 2B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-GGUF
- Ferdowsi 2B v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-MLX-8bit
- Pagina de organizacion: https://huggingface.co/ClueyLabs
- Sitio web del autor: https://clueylabs.com/
