# elrashid/gemma-2-2b-it-BNB-NF4-4bit

## Resumen

`elrashid/gemma-2-2b-it-BNB-NF4-4bit` es una version cuantizada en 4 bits del modelo instructivo Gemma 2 de 2.000 millones de parametros publicado por Google DeepMind. El autor del repositorio, elrashid, ha aplicado cuantizacion NF4 (NormalFloat 4-bit) mediante bitsandbytes 0.50.2 sobre los pesos originales de `google/gemma-2-2b-it`, guardando una copia persistente de los pesos resultantes en formato safetensors. El objetivo es reducir el peso en disco y en memoria para facilitar el despliegue en hardware con recursos limitados sin reentrenar el modelo.

El modelo base Gemma 2 2B-IT es un transformer decoder-only denso con 2.614.341.888 parametros, disenado para instrucciones y conversacion. Incorpora innovaciones arquitectonicas de la familia Gemma 2 como atencion con ventana deslizante alternada, atencion con logit soft-capping y normalizacion RMSNorm pre y post atencion. La version cuantizada conserva la ventana de contexto original del modelo base (8.192 tokens), aunque este dato no se explicita en la model card del repositorio.

La relevancia de esta ficha radica en que permite ejecutar un modelo instructivo moderno en GPUs de consumo con menos de 3 GB de VRAM, a costa de una perdida de precision respecto al original en bfloat16. No obstante, el repositorio no documenta evaluaciones de calidad tras la cuantizacion, no declara idiomas soportados y presenta cero descargas y cero likes en el momento de la consulta, lo que limita la confianza en su validacion practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 2) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (el modelo base Gemma 2 2B-IT soporta 8.192 tokens) |
| Tipos de cuantizacion | NF4 4-bit (bitsandbytes), aritmetica en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Gemma (heredada del modelo base) |
| Formato de pesos | safetensors (repo de 2,4 GB) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-2-2b-it` es un transformer decoder-only denso de 2.614 millones de parametros. La familia Gemma 2 introduce en su arquitectura atencion con ventana deslizante alternada entre capas, logit soft-capping para estabilizar el entrenamiento y normalizacion RMSNorm aplicada antes y despues de los bloques de atencion y MLP. El modelo instructivo fue ajustado mediante supervised fine-tuning y RLHF sobre el modelo preentrenado, segun la documentacion publica de Google.

Esta version concreta no ha sido reentrenada: el autor aplica cuantizacion NF4 en memoria con bitsandbytes 0.50.2 (torch 2.13.0, transformers 5.20.2) y guarda una copia de los pesos cuantizados. La cuantizacion NF4 distribuye los niveles de cuantizacion segun una distribucion normal, lo que reduce el error en pesos con distribucion aproximadamente gaussiana. La aritmetica de las activaciones se mantiene en bfloat16. No se documenta calibracion con datos, ni evaluacion de perplejidad o benchmarks tras la cuantizacion, ni se especifica el numero de tokens de entrenamiento del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en modo instructivo, heredadas del modelo base Gemma 2 2B-IT.
- Razonamiento basico y respuesta a instrucciones multi-turno.
- Generacion de codigo y matematicas a nivel de modelo pequeno (sin datos de benchmark en este repositorio).
- Capacidades multilingues: no disponibles en la model card; el modelo base declara soporte de varios idiomas, pero este repositorio no lo especifica.
- Tool calling / function calling: no documentado en esta version cuantizada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; Gemma 2 2B-IT es un modelo exclusivamente de texto.

## Casos de uso

- Prototipado local en portatil con GPU de consumo: al ocupar aproximadamente 1,3-1,5 GB en VRAM para los pesos NF4, permite iterar sobre prompts y flujos conversacionales en una RTX 3050 o superior sin necesidad de infraestructura cloud.
- Asistente de texto offline en aplicaciones de escritorio: integrable mediante transformers con bitsandbytes para tareas de resumen, reescritura o clasificacion de textos cortos en entornos sin conexion.
- Generacion de codigo en entornos con recursos limitados: util para autocompletado o explicacion de fragmentos en IDE, aunque sin garantias de calidad medidas en este repositorio.
- Filtrado y clasificacion de contenido en pipelines de datos: el modelo puede etiquetar o resumir lotes de documentos pequenos con bajo coste de memoria.
- Educacion y demostraciones: permite mostrar el funcionamiento de un LLM instructivo en aulas o talleres con hardware modesto.
- Base para experimentos de cuantizacion: sirve como referencia para comparar NF4 frente a otras tecnicas (GPTQ, AWQ, GGUF Q4) sobre el mismo modelo base.
- Chatbot de soporte con contexto moderado: valido para conversaciones de hasta varios miles de tokens, siempre que se valide la calidad tras la cuantizacion en el dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni mediciones de perplejidad tras la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB para los pesos NF4 mas overhead de activaciones y cache KV; en la practica, entre 2 y 3 GB para contexto moderado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3050, RTX 4060, RTX 4090, A100 y H100 son compatibles.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 4 GB o mas (RTX 3050 4 GB, RTX 3060 6 GB, RTX 4060 8 GB).
- Opciones de despliegue: transformers con bitsandbytes (requerido por el formato NF4), vLLM con soporte bitsandbytes, TGI con cuantizacion compatible; llama.cpp y Ollama no son compatibles directamente con pesos NF4 de bitsandbytes (requeririan conversion a GGUF).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/gemma-2-2b-it-BNB-NF4-4bit | 2,61 B | no disponible (base: 8.192) | NF4 4-bit | Gemma | Hugging Face |
| google/gemma-2-2b-it | 2,61 B | 8.192 | bfloat16 | Gemma | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | bfloat16 / GPTQ / AWQ / GGUF | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,24 B | 128.000 | bfloat16 / GGUF | Llama 3.2 Community | Hugging Face |

La comparativa se limita a parametros, contexto y licencia, ya que este repositorio no publica benchmarks que permitan contrastar calidad. Qwen2.5 y Llama 3.2 ofrecen contextos significativamente mayores y licencias mas permisivas para uso comercial en el caso de Qwen2.5.

## Limitaciones y advertencias

- Perdida de precision por cuantizacion NF4: no se documenta la degradacion en calidad respecto al modelo base; es necesario evaluar en el dominio de uso antes de produccion.
- Sesgos conocidos: heredados del modelo base Gemma 2, sin analisis especifico en este repositorio.
- Riesgo de alucinacion: presente como en cualquier LLM de 2B; la cuantizacion puede agravarlo y no se ha medido.
- Limitaciones de contexto e idioma: la model card no declara idiomas ni confirma la ventana de contexto; se asume la del modelo base (8.192 tokens) pero no esta verificado.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso, incluida la aceptacion de terminos y restricciones de uso comercial segun la politica de Google; debe revisarse antes de desplegar.
- Compatibilidad de despliegue limitada: los pesos NF4 de bitsandbytes no son directamente utilizables en llama.cpp u Ollama; requieren conversion a GGUF u otro formato.
- Repositorio sin validacion comunitaria: cero descargas y cero likes en el momento de la consulta, sin issues ni evaluaciones publicas que respalden su calidad.
- Fecha de creacion inusual (2026-12-05) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/gemma-2-2b-it-BNB-NF4-4bit
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Documentacion de bitsandbytes: https://huggingface.co/docs/bitsandbytes
- Paper de cuantizacion NF4 (QLoRA): https://arxiv.org/abs/2305.14314
- Documentacion de Gemma 2: https://ai.google.dev/gemma/docs/gemma-2
