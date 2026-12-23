# ecogpt/humanizer-mini-27b-FP8

## Resumen

EcoHuman Mini 27B (FP8 Dynamic) es un modelo de generacion de texto de 27.356.728.560 parametros, denso, especializado en una unica tarea: reescribir borradores de texto generados por IA para que suenen a escritura humana natural, preservando hechos, estructura y voz. Lo desarrolla Karsten Palmer para EcoGPT (ecogpt.com) y se distribuye en Hugging Face bajo el identificador `ecogpt/humanizer-mini-27b-FP8`.

Se trata de un modelo destilado: parte de la arquitectura `Qwen/Qwen3.5-27B` (dense, licencia Apache 2.0) y se entrena como estudiante a partir del profesor `EcoHuman-1` (`ecogpt/humanizer-v195b`, 122.6B), que a su vez deriva de `mistralai/Mistral-Large-Instruct-2411`. Esta cadena de derivacion es la que determina la licencia final del modelo: Mistral AI Research License (MRL-0.1), solo para investigacion y uso no comercial.

Su relevancia practica es concreta: ofrece un "humanizador" de un solo paso (one-shot, sin modo de razonamiento ni etiquetas think) que cabe en una GPU de 24 GB en FP8 y se puede servir en vLLM, llama.cpp, Ollama, LM Studio o MLX. La model card reporta que el estudiante de 27B supera al profesor de 122.6B en la metrica principal de su suite de evaluacion interna (75.0% frente a 48.4% de Joint Pass), lo que lo convierte en una alternativa barata frente a modelos mucho mayores para esta tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-27B) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de servicio usa `--max-model-len 4096` |
| Tipos de cuantizacion | FP8 Dynamic (formato `compressed-tensors`); la familia Mini incluye variantes GGUF, MLX-8bit y MLX-4bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Mistral AI Research License (MRL-0.1), solo investigacion y uso no comercial |
| Formato de pesos | safetensors (comprimido con `compressed-tensors`), FP8 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27.356.728.560 parametros construido sobre `Qwen/Qwen3.5-27B`. No es un modelo MoE ni un hibrido SSM: toda la capacidad se activa en cada token. El autor describe el proceso como una destilacion del profesor `EcoHuman-1` (122.6B) sobre el estudiante Qwen3.5-27B, lo que produce un modelo especializado de un solo proposito en lugar de un asistente generalista.

La innovacion tecnica principal no esta en la arquitectura sino en el formato de uso: se emplea una plantilla ChatML directa y sin bloques de razonamiento (no hay etiquetas think), de modo que la reescritura se emite de inmediato. Esto reduce latencia y coste por documento frente a modelos que gastan tokens en razonamiento previo. La cuantizacion FP8 Dynamic con `compressed-tensors` reduce el peso del repositorio a 31.9 GB, lo que permite servirlo en una GPU de 24 GB. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles.

## Capacidades

- Reescritura de texto en un solo paso: humaniza borradores generados por IA manteniendo el idioma, la voz, el registro y el punto de vista del original.
- Preservacion de fidelidad mecanica: la instruccion recomendada exige conservar hechos, nombres propios, numeros, fechas, citas directas, URL, marcadores de posicion, cabeceras de memo o seccion y clausulas de cautela de forma verbatim.
- Mantenimiento de estructura: conserva la estructura de parrafos y cada elemento numerado o con vineta.
- Control de longitud: la ratio mediana de longitud reportada es 0.887x, es decir, tiende a acortar ligeramente el texto.
- Generacion de texto general y conversacional, siempre orientada a la tarea de reescritura.
- No soporta tool calling ni function calling (no se menciona en la model card).
- No soporta agentes ni razonamiento multi-paso; el diseno es deliberadamente de un solo paso.
- Capacidades multilingues limitadas al ingles.
- No hay vision, audio ni modo de razonamiento.

## Casos de uso

- Humanizacion de memorandos y correos corporativos: el modelo recibe un borrador generado por IA y devuelve una version con voz humana, conservando cabeceras, cifras y clausulas de cautela, lo que resulta adecuado para comunicaciones internas que deben pasar revision humana sin delatar su origen.
- Reescritura de ensayos academicos: en el contexto de la evaluacion del autor, el modelo se probo con prosa academica de estudiantes; su capacidad para preservar citas directas y numeros lo hace util para revisar borradores antes de entregarlos, siempre que se respete la licencia no comercial.
- Explicaciones tecnicas para documentacion: el modelo mantiene URL, placeholders y terminos tecnicos verbatim, por lo que encaja en la revision de guias y notas de producto donde los datos exactos no pueden alterarse.
- Normalizacion de voz en contenido editorial: un equipo puede fijar un registro y punto de vista y pasar borradores por el modelo para uniformar el estilo sin reescribir manualmente cada parrafo.
- Filtrado previo en pipelines de publicacion: al ser de un solo paso y sin razonamiento, la latencia por documento es baja, lo que permite integrarlo como etapa de un pipeline que humaniza contenido antes de la revision final.
- Evaluacion de detectores de IA: investigadores pueden usar el modelo para generar textos humanizados controlados y medir la robustez de detectores como GPTZero o Pangram, dado el enfoque de investigacion de la licencia.
- Redaccion asistida en productos de chat: el modelo puede integrarse como herramienta interna de un asistente para suavizar respuestas generadas, siempre que el uso sea no comercial.

## Benchmarks y rendimiento

La model card publica una evaluacion sobre 64 borradores escritos por IA, estrictamente disjuntos, puntuados con `ecogpt/dualdet-v3-9b` (un sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no puntuaciones de API en vivo) y con comprobaciones automaticas de fidelidad mecanica.

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher `EcoHuman-1-FP8` (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 27B (`FP8 Dynamic`) | 48/64 (75.0%) | 59/64 (92.2%) | 48/64 (75.0%) | 54.7% | 37.5% | 0.887x | 0.894 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 28-30 GB en FP8 para los pesos (27.356.728.560 parametros a 1 byte por parametro) mas overhead de KV cache; el autor indica que la variante 27B "runs on 24 GB VRAM / 32 GB Mac", lo que sugiere un ajuste muy justo en 24 GB.
- GPU recomendadas: A100, H100, L40S o RTX 4090 con 24 GB para la variante FP8; para las variantes GGUF y MLX-4bit se puede bajar a 16-24 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con FP8 o en GPUs de 16 GB con cuantizacion GGUF/MLX-4bit de la familia Mini.
- Opciones de despliegue: vLLM (`vllm serve` con `--max-model-len 4096 --enable-prefix-caching`), llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Joint Pass en la suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 27B FP8 | 27.356.728.560 | No disponible (ejemplo a 4096) | 75.0% | MRL-0.1 (no comercial) | Hugging Face |
| EcoHuman-1-FP8 (profesor) | 122.6B | No disponible | 48.4% | MRL-0.1 (no comercial) | Hugging Face |
| EcoHuman Mini 14B | No disponible | No disponible | No disponible | MRL-0.1 (no comercial) | Hugging Face |
| EcoHuman Mini 9B | No disponible | No disponible | No disponible | MRL-0.1 (no comercial) | Hugging Face |

La comparativa se limita a la propia familia EcoHuman porque no se han encontrado en la informacion disponible otros modelos humanizadores comparables con datos publicados.

## Limitaciones y advertencias

- Licencia restrictiva: al derivar de Mistral-Large-Instruct-2411 a traves del profesor, los pesos y las salidas estan sujetos a la Mistral AI Research License (MRL-0.1), solo para investigacion y uso no comercial. Cualquier uso comercial requiere una licencia separada de Mistral AI.
- Obligacion de atribucion: la seccion 2.3 de la MRL exige acreditar a EcoGPT con enlaces a ecogpt.com y al modelo en cualquier uso, derivado, benchmark o publicacion permitido.
- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles; el resto de idiomas no esta soportado de forma fiable.
- Riesgo de alucinacion: aunque la instruccion recomendada prohibe inventar detalles, el modelo es un generador de texto y puede introducir contenido no presente en el borrador original; la fidelidad mecanica reportada es del 54.7%, por lo que conviene revisar las salidas.
- Acortamiento del texto: la ratio mediana de longitud es 0.887x, de modo que el modelo tiende a condensar el original; puede perder matices en textos densos.
- Evaluacion interna: los resultados de la model card se obtienen con un detector sustituto (`ecogpt/dualdet-v3-9b`) y no con APIs en vivo de GPTZero o Pangram, por lo que no deben interpretarse como puntuaciones oficiales de terceros.
- Contexto limitado: la model card no declara longitud de contexto y el ejemplo de servicio usa 4096 tokens; documentos largos pueden requerir troceado.
- Sin modo de razonamiento ni tool calling: no es apto para tareas que requieran planificacion multi-paso o integracion con herramientas.
- Uso etico: el modelo esta disenado para evadir detectores de contenido generado por IA; su uso en contextos academicos o profesionales puede contravenir normas de las instituciones correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-27b-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Profesor EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- Detector de evaluacion: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variante 27B sin cuantizar: https://huggingface.co/ecogpt/humanizer-mini-27b
- Variante 27B GGUF: https://huggingface.co/ecogpt/humanizer-mini-27b-GGUF
- Variante 27B MLX-8bit: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit
- Variante 27B MLX-4bit: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Variante 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Variante 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Flagship 122.6B NVFP4: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- EcoGPT AI Wrapped: https://www.ecogpt.co/
- Sobre EcoGPT AI Wrapped: https://www.ecogpt.co/about
- Perfil del autor: https://huggingface.co/karsten-ml
