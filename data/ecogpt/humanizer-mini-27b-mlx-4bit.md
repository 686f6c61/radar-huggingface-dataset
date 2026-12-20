# ecogpt/humanizer-mini-27b-MLX-4bit

## Resumen

EcoGPT Humanizer Mini 27B (MLX 4-bit) es un modelo de generacion de texto especializado en "humanizar" borradores escritos por IA, es decir, reescribirlos para que suenen a escritura humana natural manteniendo hechos, estructura y voz. Lo desarrolla Karsten Palmer para EcoGPT y se obtiene por destilacion del modelo docente `ecogpt/humanizer-v195b` (122.6B) sobre la arquitectura densa `Qwen/Qwen3.5-27B` (Apache 2.0). La version aqui descrita es la cuantizada a 4 bits en formato MLX, orientada a ejecucion en Apple Silicon.

El modelo resuelve un caso de uso muy concreto: reescritura en una sola pasada ("one-shot") de memorandos, correos, ensayos y textos tecnicos, con instrucciones estrictas de preservar numeros, fechas, citas y nombres propios sin anadir informacion nueva. Usa una plantilla ChatML directa sin modo de razonamiento (sin etiquetas think), de modo que produce la reescritura de inmediato en motores como vLLM, llama.cpp, Ollama, LM Studio y MLX.

Su relevancia radica en que, segun la evaluacion del autor sobre 64 borradores generados por IA, el estudiante de 27B supera al docente de 122.6B en las metricas de deteccion usadas (79.7% frente a 48.4% en el criterio conjunto), lo que ilustra una destilacion de tarea especifica muy agresiva. El repo ocupa 15.2 GB y la licencia efectiva es la Mistral AI Research License (solo investigacion, no comercial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5) |
| Parametros totales | 27B (segun nomenclatura del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica tambien variantes FP8, GGUF y MLX 8-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Mistral AI Research License (MRL-0.1), solo uso no comercial / investigacion |
| Formato de pesos | Safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura base es `Qwen/Qwen3.5-27B`, un transformer denso de 27.000 millones de parametros con licencia Apache 2.0. Sobre esa base se realiza una destilacion desde el docente `ecogpt/humanizer-v195b` (122.6B, derivado de `mistralai/Mistral-Large-Instruct-2411` y distribuido en FP8/NVFP4), transfiriendo la tarea de humanizacion de texto a un modelo mucho mas pequeno. El resultado se publica en varias cuantizaciones; esta ficha corresponde a la version MLX 4-bit.

El entrenamiento se orienta a una tarea de reescritura con restricciones mecanicas: conservar longitud, estructura de parrafos, elementos numerados, cifras, fechas, citas directas, URL, marcadores y encabezados, sin inventar contenido. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La plantilla de chat es ChatML sin bloques de razonamiento, lo que elimina la latencia de un modo de pensamiento y simplifica el despliegue.

## Capacidades

- Reescritura de texto en una sola pasada para reducir marcas estilisticas de escritura generada por IA.
- Preservacion de hechos, nombres propios, numeros, fechas, citas directas, URL, marcadores y encabezados segun las instrucciones del prompt.
- Mantenimiento de la estructura de parrafos y de listas numeradas o con vinetas.
- Control de registro y voz: mantiene el idioma, el tono y el punto de vista del borrador original.
- Generacion de texto conversacional en ingles mediante plantilla ChatML directa.
- No dispone de modo de razonamiento (sin etiquetas think), vision, audio ni tool calling documentados.
- Capacidad multilingue: solo ingles declarado; el prompt pide mantener el idioma del borrador, pero no hay soporte verificado para otros idiomas.

## Casos de uso

- Reescritura de correos y memorandos internos: el modelo recibe el borrador generado por IA y devuelve una version con estilo humano conservando cifras, fechas y nombres; es adecuado porque su prompt recomendado impone retencion literal de datos.
- Edicion de ensayos y prosa academica de estudiantes: permite suavizar el estilo generado por IA manteniendo estructura y citas, con la ventaja de que la evaluacion del autor cubre prosa academica en el conjunto de prueba.
- Redaccion de explicaciones tecnicas: se usa para reescribir documentacion o articulos tecnicos generados por IA preservando URL, marcadores y encabezados de seccion.
- Pipelines de publicacion de contenido: al ejecutarse en MLX sobre Apple Silicon y admitir tambien despliegue en vLLM, llama.cpp u Ollama, puede integrarse como paso de postprocesado en un flujo editorial.
- Evaluacion de detectores de IA: sirve como generador de texto humanizado en estudios comparativos frente a detectores, ya que el autor lo evalua con su propio detector `ecogpt/dualdet-v3-9b`.
- Prototipado local en Mac: la cuantizacion 4-bit MLX permite ejecutar el modelo en equipos Apple Silicon de 32 GB o mas, lo que facilita pruebas sin GPU dedicada.
- Normalizacion de voz de marca: reescribir borradores para que mantengan un registro y punto de vista consistentes en comunicaciones corporativas.

## Benchmarks y rendimiento

Evaluacion del autor sobre 64 borradores generados por IA, en una sola pasada (K=1), puntuada con `ecogpt/dualdet-v3-9b` (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no puntuaciones de API en vivo) y comprobaciones automaticas de fidelidad mecanica:

| Modelo | DualDet GZ5 Pass | DualDet PG41 Pass | DualDet Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher v195b-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 27B (MLX 4-bit) | 51/64 (79.7%) | 57/64 (89.1%) | 51/64 (79.7%) | 60.9% | 42.2% | 0.823x | 0.911 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que la familia 27B "runs on 24 GB VRAM / 32 GB Mac"; el repo MLX 4-bit ocupa 15.2 GB, por lo que se espera un consumo en torno a 16-20 GB en ejecucion, aunque no hay cifra oficial.
- GPU recomendadas: no disponible de forma explicita; por tamano, encaja en GPU de 24 GB (RTX 3090/4090) y en Apple Silicon de 32 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con cuantizacion 4-bit; el autor menciona explicitamente 24 GB de VRAM para la variante 27B.
- Opciones de despliegue: MLX (`mlx-lm`), vLLM, llama.cpp, Ollama y LM Studio, segun la model card; en estas ultimas se usarian las variantes GGUF publicadas por el autor.
- Latencia y throughput estimados: no disponibles.
- Parametros de muestreo recomendados: `temperature=0.95`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.08`, tokens de parada `["<|im_end|>", "<|endoftext|>"]`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer Mini 27B (MLX 4-bit) | 27B | No disponible | 79.7% Joint, 42.2% Strict en suite del autor | MRL-0.1 (no comercial) | Hugging Face, variantes FP8/GGUF/MLX |
| EcoGPT Humanizer v195b (docente) | 122.6B | No disponible | 48.4% Joint, 20.3% Strict en suite del autor | MRL-0.1 (no comercial) | Hugging Face (NVFP4/FP8) |
| EcoGPT Humanizer Mini 9B / 14B | 9B / 14B | No disponible | No disponible | MRL-0.1 (no comercial) | Hugging Face, variantes FP8/GGUF/MLX |
| Qwen/Qwen3.5-27B (base) | 27B | No disponible | No disponible para humanizacion | Apache 2.0 | Hugging Face |

La comparativa con modelos de proposito general no es significativa porque la tarea de humanizacion es especifica; las alternativas directas son las otras variantes de la propia familia EcoGPT.

## Limitaciones y advertencias

- Licencia no comercial: los pesos derivan de `mistralai/Mistral-Large-Instruct-2411` y quedan bajo MRL-0.1 (solo investigacion); el uso comercial exige licencia aparte de Mistral AI.
- Obligacion de atribucion (MRL §2.3): cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Solo ingles declarado; el comportamiento en otros idiomas no esta verificado.
- La evaluacion la realiza el propio autor con su detector `ecogpt/dualdet-v3-9b` como sustituto calibrado, no con APIs de terceros en vivo; los resultados deben interpretarse con cautela.
- Riesgo de alucinacion y de omision pese a las instrucciones: la fidelidad mecanica es del 60.9% y la retencion de numeros del 0.911, lo que indica que en una parte de los casos se pierden o alteran datos.
- La longitud mediana de salida es 0.823x respecto al original, por lo que los textos tienden a acortarse.
- Modelo sin modo de razonamiento ni tool calling; no es adecuado para tareas agenticas o de codigo.
- Uso etico: la finalidad de evadir detectores de IA puede entrar en conflicto con politicas academicas o editoriales; conviene revisar el contexto de aplicacion.
- Recuento de parametros no verificado por la plataforma; el tamano efectivo en memoria depende de la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Modelo docente: https://huggingface.co/ecogpt/humanizer-v195b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Detector usado en la evaluacion: https://huggingface.co/ecogpt/dualdet-v3-9b
- Familia Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b · https://huggingface.co/ecogpt/humanizer-mini-27b-FP8 · https://huggingface.co/ecogpt/humanizer-mini-27b-GGUF · https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit
- Familia Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Familia Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Flagship 122.6B: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/ · https://ecogpt.com/about · https://ecogpt.com/study · https://www.ecogpt.co/
- Licencia comercial de Mistral AI: https://mistral.ai/contact/
