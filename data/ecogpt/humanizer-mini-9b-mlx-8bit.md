# ecogpt/humanizer-mini-9b-MLX-8bit

## Resumen

EcoHuman Mini 9B (MLX 8-bit) es un modelo de generacion de texto de 9B parametros, denso, especializado en reescritura de textos para que suenen a escritura humana ("humanizer"). Lo desarrolla Karsten Palmer para EcoGPT y se obtiene por destilacion del modelo docente EcoHuman-1 (122.6B, derivado a su vez de Mistral-Large-Instruct-2411) sobre la arquitectura base Qwen/Qwen3.5-9B.

Su proposito es reescribir borradores (memorandos, correos, ensayos, prosa academica, explicaciones tecnicas) manteniendo estructura, hechos, cifras y citas, pero eliminando rasgos estilisticos asociados a texto generado por IA. La version publicada aqui esta cuantizada a 8 bits en formato MLX, pensada para ejecutarse en Apple Silicon (el autor indica 8 GB de VRAM equivalentes / 16 GB de Mac).

Es relevante porque ofrece una alternativa local y ligera frente a servicios de "humanizacion" en la nube, con una evaluacion publicada sobre un conjunto retenido de 64 documentos que compara directamente con el modelo docente. Su licencia es no comercial (Mistral AI Research License), lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-9B), plantilla ChatML sin bloques de razonamiento |
| Parametros totales | 9B (segun nombre y model card; recuento de parametros no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (existen variantes FP8, GGUF y MLX 4-bit en la familia) |
| Idiomas soportados | ingles (en) |
| Licencia | other / MRL (Mistral AI Research License, uso no comercial) |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 9.5 GB |
| Modelo base | Qwen/Qwen3.5-9B y ecogpt/humanizer-v195b |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B parametros construido sobre Qwen/Qwen3.5-9B (arquitectura Apache 2.0) y destilado desde EcoHuman-1 (122.6B, derivado de Mistral-Large-Instruct-2411). La destilacion transfiere el comportamiento de reescritura del docente a un estudiante mucho menor, lo que permite ejecucion local.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card si indica que el modelo usa una plantilla ChatML directa sin etiquetas think, de modo que produce la reescritura de forma inmediata en una sola pasada (one-shot), sin fase de razonamiento intermedia. Esto simplifica la integracion en motores de inferencia como vLLM, llama.cpp, Ollama, LM Studio y MLX.

## Capacidades

- Reescritura de texto para reducir rasgos estilisticos de IA manteniendo voz, registro y punto de vista del original.
- Preservacion de estructura: parrafos, listas numeradas y con viñetas.
- Retencion de hechos, nombres propios, numeros, fechas, citas literales, URLs, marcadores de posicion y encabezados.
- Control de longitud: el autor reporta una ratio de longitud mediana de 0.998x respecto al original.
- Generacion en una sola pasada sin modo de razonamiento (sin etiquetas think).
- Uso en ingles unicamente.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Reescritura de correos y memorandos internos: el modelo recibe el borrador con la instruccion recomendada y devuelve una version con tono mas natural, conservando cifras, fechas y nombres, lo que reduce el riesgo de introducir errores en comunicaciones corporativas.
- Edicion de ensayos y prosa academica: util para estudiantes o editores que quieren suavizar marcas de estilo generado por IA manteniendo la estructura argumental y las citas textuales.
- Limpieza de explicaciones tecnicas: documentacion o articulos tecnicos generados por IA pueden pasarse por el modelo para humanizar el registro sin alterar datos ni URLs.
- Pipeline editorial por lotes: al ser un modelo de 9B en 8 bits, puede ejecutarse en local sobre Apple Silicon y procesar lotes de borradores con coste marginal bajo, sin enviar contenido a servicios externos.
- Prototipado de asistentes de escritura: integrable via MLX o llama.cpp en herramientas de escritorio (por ejemplo, editores o clientes de chat) que necesiten una funcion de "humanizar" bajo demanda.
- Investigacion sobre deteccion de texto IA: sirve como generador controlado para estudiar como cambian las metricas de detectores (el autor evalua con su propio detector surrogate) al aplicar reescritura.

## Benchmarks y rendimiento

Evaluacion del autor sobre 64 borradores generados por IA estrictamente disjuntos (memorandos, correos, ensayos, prosa academica, explicaciones tecnicas), en una sola pasada (K=1). Las metricas EcoSlop se calculan con ecogpt/dualdet-v3-9b, un surrogate calibrado de GPTZero 5.0b y Pangram 4.1 (no son puntuaciones de API en vivo).

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Fidelidad mecanica | Estricto (Joint + Mech) | Ratio longitud mediana | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Docente EcoHuman-1-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 9B (MLX 8-bit) | 34/64 (53.1%) | 52/64 (81.2%) | 34/64 (53.1%) | 67.2% | 32.8% | 0.998x | 0.986 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que la familia 9B corre en 8 GB de VRAM o en un Mac de 16 GB; el repo ocupa 9.5 GB en pesos MLX 8-bit.
- GPU recomendadas: no se especifican modelos concretos; por el formato MLX, el objetivo principal es Apple Silicon (M1/M2/M3/M4). Existen variantes GGUF y FP8 para otros entornos.
- Cabe en GPU de consumo: si, segun el autor, con 8 GB de VRAM en la variante 8-bit; la variante MLX 4-bit reduce aun mas el requisito.
- Opciones de despliegue: MLX (mlx-lm), llama.cpp, Ollama, LM Studio y vLLM (segun la model card).
- Parametros de decodificacion recomendados: temperature=0.95, top_p=0.96, min_p=0.020, presence_penalty=0.08, stop tokens `<|im_end|>` y `<|endoftext|>`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 9B MLX 8-bit | 9B denso | no disponible | Reescritura humanizadora | MRL (no comercial) | Hugging Face (MLX) |
| EcoHuman Mini 9B FP8 | 9B denso | no disponible | Reescritura humanizadora | MRL (no comercial) | Hugging Face |
| EcoHuman Mini 9B GGUF | 9B denso | no disponible | Reescritura humanizadora | MRL (no comercial) | Hugging Face |
| EcoHuman Mini 14B | 14B denso | no disponible | Reescritura humanizadora | MRL (no comercial) | Hugging Face |
| EcoHuman-1 (docente) | 122.6B | no disponible | Reescritura humanizadora | MRL (no comercial) | Hugging Face (NVFP4) |

No se dispone de comparativas con modelos humanizadores de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: los pesos derivan de Mistral-Large-Instruct-2411 y estan sujetos a la Mistral AI Research License (MRL-0.1), que restringe el uso a investigacion; el uso comercial requiere licencia aparte de Mistral AI.
- Obligacion de atribucion (MRL §2.3): cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Solo ingles: no hay soporte documentado para otros idiomas.
- Riesgo de alucinacion: aunque la instruccion pide no inventar detalles, no hay garantia formal; conviene revisar textos con datos criticos.
- Las metricas de "humanizacion" provienen de un detector surrogate propio del autor, no de APIs de terceros en vivo, por lo que pueden no reflejar el comportamiento frente a detectores comerciales.
- Longitud de contexto no documentada: borradores muy largos pueden truncarse o degradar la fidelidad.
- Modelo especializado en una unica tarea (reescritura); no es un asistente general ni soporta tool calling.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; el tamano real de pesos debe inferirse del repo (9.5 GB) y no del nombre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-8bit
- Modelo docente: https://huggingface.co/ecogpt/humanizer-v195b
- Detector surrogate: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variantes de la familia: https://huggingface.co/ecogpt/humanizer-mini-9b , https://huggingface.co/ecogpt/humanizer-mini-9b-FP8 , https://huggingface.co/ecogpt/humanizer-mini-9b-GGUF , https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Flagship NVFP4: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Perfil del autor: https://huggingface.co/karsten-ml
- Web de EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Proyecto de huella de IA: https://www.ecogpt.co/ y https://www.ecogpt.co/about
- Contacto de licencias Mistral AI: https://mistral.ai/contact/
