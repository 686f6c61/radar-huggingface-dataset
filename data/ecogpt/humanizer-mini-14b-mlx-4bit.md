# ecogpt/humanizer-mini-14b-MLX-4bit

## Resumen

EcoGPT Humanizer Mini 14B (MLX 4-bit) es un modelo de generacion de texto de tipo denso, destilado a partir del modelo docente EcoGPT Humanizer v195b (122.6B) sobre la arquitectura Qwen3-14B, desarrollado por Karsten Palmer y EcoGPT. Su proposito concreto es reescribir borradores de texto generados por IA para que suenen a escritura humana natural, manteniendo la estructura, los hechos, los numeros, las fechas y las citas del original. No es un modelo conversacional generalista, sino una herramienta especializada de "humanizacion" de una sola pasada.

El modelo se distribuye en formato MLX cuantizado a 4 bits, pensado para ejecutarse en hardware Apple Silicon. Utiliza una plantilla ChatML directa sin etiquetas think, de modo que produce la reescritura de forma inmediata en vLLM, llama.cpp, Ollama, LM Studio y MLX. Su relevancia actual radica en que ofrece, en un tamano de 14B ejecutable en un Mac de 16-24 GB, una parte significativa del rendimiento del docente de 122.6B en tareas de humanizacion, con una fidelidad mecanica superior (75.0% frente a 53.1%).

La licencia es la Mistral AI Research License (MRL-0.1), de uso exclusivamente no comercial y de investigacion, lo que condiciona fuertemente su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 14.8B (segun model card; el recuento de parametros de HF es no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); la familia incluye variantes FP8, GGUF y MLX 8-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Mistral AI Research License (MRL-0.1), uso no comercial / investigacion |
| Formato de pesos | safetensors (MLX); tamano del repo 8.3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso basado en Qwen/Qwen3-14B (arquitectura original de Qwen, licencia Apache 2.0), sobre el que se ha realizado una destilacion desde EcoGPT Humanizer v195b (122.6B, derivado a su vez de mistralai/Mistral-Large-Instruct-2411). La destilacion transfiere el comportamiento de reescritura del docente a un estudiante de 14.8B, cuantizado posteriormente a 4 bits en formato MLX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el modelo usa una plantilla ChatML sin etiquetas think, lo que implica que la reescritura se emite directamente sin fase de razonamiento intermedia. La evaluacion se realizo con un juez sustituto calibrado (ecogpt/dualdet-v3-9b) y comprobaciones automaticas de fidelidad mecanica (preservacion de longitud, retencion de numeros y fechas, deteccion de bucles y basura).

## Capacidades

- Reescritura de texto generado por IA para que suene a escritura humana natural, en una sola pasada.
- Preservacion de estructura de parrafos, listas numeradas y con vinetas.
- Preservacion de hechos, nombres propios, numeros, fechas, citas directas, URL, marcadores de posicion, encabezados y salvaguardas.
- Mantenimiento del idioma, la voz, el registro y el punto de vista del original.
- Control de longitud: ratio de longitud mediano de 0.95x respecto al original.
- Retencion de numeros del 0.936.
- Plantilla ChatML directa sin etiquetas think (salida inmediata).
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Reescritura de memorandos y correos internos: el modelo toma un borrador generado por IA y lo reescribe con voz humana manteniendo encabezados y elementos numerados, gracias a su instruccion de preservacion de estructura.
- Edicion de ensayos y prosa academica: util para estudiantes y editores que quieren reducir la huella de estilo IA en textos manteniendo citas y datos verbatim.
- Humanizacion de explicaciones tecnicas: reescribe documentacion tecnica generada por IA conservando URL, marcadores y cifras, con una fidelidad mecanica del 75.0%.
- Integracion en pipelines de publicacion: al ejecutarse en MLX y con salida inmediata (sin etiquetas think), puede encadenarse en flujos de revision de contenido sobre Apple Silicon.
- Prototipado de investigacion sobre deteccion de IA: sirve como generador de texto humanizado para evaluar detectores como GPTZero o Pangram, dado que su evaluacion se hizo contra sustitutos calibrados de esos sistemas.
- Despliegue local en Mac: con 4 bits y 8.3 GB de repo, cabe en equipos Apple Silicon de 16-24 GB, permitiendo reescritura privada sin enviar borradores a la nube.
- Generacion de variantes de estilo: ajustando temperatura (0.95) y top-p (0.96) se obtienen reescrituras con variacion de registro sobre el mismo borrador.

## Benchmarks y rendimiento

Evaluacion sobre 64 borradores IA estrictamente disjuntos (memorandos, correos, ensayos, prosa academica, explicaciones tecnicas), pasada unica K=1, con el juez sustituto dualdet-v3-9b (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no puntuaciones de API en vivo):

| Modelo | DualDet GZ5 Pass | DualDet PG41 Pass | DualDet Joint Pass | Fidelidad mecanica | Strict (Joint + Mech) | Ratio longitud mediano | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Docente v195b-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 14B (MLX 4-bit) | 24/64 (37.5%) | 44/64 (68.8%) | 24/64 (37.5%) | 75.0% | 28.1% | 0.95x | 0.936 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la model card indica que la variante de 14B corre en 12-16 GB de VRAM o en un Mac de 16-24 GB; el repo pesa 8.3 GB en 4 bits.
- GPU recomendadas: no se especifican modelos concretos; por tamano, encaja en GPUs consumer de gama alta y en Apple Silicon.
- Cabe en GPU consumer: si, segun la model card, en el rango de 12-16 GB de VRAM.
- Opciones de despliegue: MLX (libreria nativa), vLLM, llama.cpp, Ollama y LM Studio, segun la model card.
- Latencia y throughput: no disponibles.
- Parametros de decodificacion recomendados: temperature=0.95, top_p=0.96, min_p=0.020, presence_penalty=0.08, stop tokens ["<|im_end|>", "<|endoftext|>"].

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Joint Pass) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer Mini 14B (MLX 4-bit) | 14.8B | No disponible | 37.5% | MRL-0.1 (no comercial) | Hugging Face, MLX |
| EcoGPT Humanizer v195b (docente) | 122.6B | No disponible | 48.4% | MRL-0.1 (no comercial) | Hugging Face, FP8 / NVFP4 |
| EcoGPT Humanizer Mini 9B | 9B | No disponible | No disponible | MRL-0.1 (no comercial) | Hugging Face, FP8 / GGUF / MLX |
| EcoGPT Humanizer Mini 27B | 27B | No disponible | No disponible | MRL-0.1 (no comercial) | Hugging Face, FP8 / GGUF / MLX |

No hay datos de benchmarks de los modelos Mini 9B y 27B en la informacion disponible. No se identifican alternativas de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso exclusivamente no comercial y de investigacion; el uso comercial requiere licencia separada de Mistral AI.
- Obligacion de atribucion (MRL §2.3): cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Solo ingles: el modelo esta etiquetado unicamente para el idioma en.
- Riesgo de alucinacion: aunque la instruccion prohibe inventar detalles, el modelo puede introducir afirmaciones no presentes en el original; la fidelidad mecanica del 75.0% implica que un 25% de las salidas no supera los controles automaticos.
- Retencion de numeros del 0.936: aproximadamente un 6.4% de numeros podrian no conservarse, lo que es critico en documentos financieros o legales.
- Evaluacion con juez sustituto (dualdet-v3-9b), no con puntuaciones en vivo de GPTZero o Pangram; los resultados pueden no corresponderse con detectores reales.
- Longitud de contexto no documentada; no debe asumirse una ventana amplia para borradores largos.
- Sin soporte documentado de tool calling, agentes ni multimodalidad.
- El recuento de parametros de Hugging Face figura como no verificado; el tamano de 14.8B proviene de la model card.
- Uso etico: la finalidad de humanizar texto IA puede entrar en conflicto con politicas academicas o de integridad editorial; conviene verificar la normativa aplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- Modelo docente: https://huggingface.co/ecogpt/humanizer-v195b
- Juez de evaluacion: https://huggingface.co/ecogpt/dualdet-v3-9b
- Familia Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Familia Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Familia Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Flagship 122.6B NVFP4: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio EcoGPT: https://ecogpt.com/study
- EcoGPT.co: https://www.ecogpt.co/
- Contacto comercial Mistral AI: https://mistral.ai/contact/
