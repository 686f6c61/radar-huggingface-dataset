# ecogpt/humanizer-mini-27b-GGUF

## Resumen

EcoGPT Humanizer Mini 27B (GGUF imatrix) es un modelo de generacion de texto de 27B parametros, denso, destilado por Karsten Palmer y EcoGPT a partir de EcoGPT Humanizer v195b (122,6B) sobre la arquitectura Qwen/Qwen3.5-27B. Su proposito concreto es reescribir borradores de texto generados por IA para que suenen a escritura humana natural, manteniendo la voz, el registro, la estructura de parrafos y todos los hechos, cifras, fechas, citas y nombres propios del original.

La relevancia del modelo reside en que es una destilacion de un "humanizador" mucho mayor (122,6B) a un tamano de 27B que cabe en una GPU de consumo de 24 GB (o un Mac de 32 GB) en cuantizacion Q4_K_M, con una plantilla ChatML directa sin modo de razonamiento, lo que permite reescrituras en una sola pasada. Se distribuye exclusivamente en formato GGUF con cuantizaciones generadas mediante imatrix especifica del dominio, y su licencia es la Mistral AI Research License (MRL-0.1), de uso no comercial.

El modelo esta orientado a un nicho muy especifico (reescritura estilistica de textos en ingles) y no a tareas generales de razonamiento, codigo o conversacion abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-27B) |
| Parametros totales | 26.895.998.464 (aprox. 26,9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M (GGUF con imatrix de dominio) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Mistral AI Research License (MRL-0.1), uso no comercial / solo investigacion |
| Formato de pesos | GGUF (repo de 115,6 GB con todas las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es una destilacion del modelo profesor EcoGPT Humanizer v195b (122,6B, derivado de mistralai/Mistral-Large-Instruct-2411) hacia el modelo estudiante Qwen/Qwen3.5-27B, de arquitectura transformer densa con licencia Apache 2.0 en su base original. La destilacion se orienta a una tarea unica: reescritura one-shot de borradores para eliminar marcas estilisticas tipicas de texto generado por IA, preservando hechos, estructura y longitud.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La unica informacion tecnica de entrenamiento disponible es la evaluacion sobre un conjunto de 64 documentos AI-draft estrictamente disjuntos, con un surrogado calibrado (dualdet-v3-9b) de detectores comerciales (GPTZero 5.0b y Pangram 4.1) y comprobaciones mecanicas automaticas de fidelidad (retencion de longitud, numeros y fechas, deteccion de bucles). Las cuantizaciones GGUF se generaron con un fichero `imatrix.dat` especifico del dominio, validado con una prueba de humo de 16 documentos.

## Capacidades

- Reescritura estilistica en una sola pasada: convierte borradores con marcas de IA en texto con voz humana natural, manteniendo registro, punto de vista y estructura de parrafos.
- Preservacion de fidelidad factual: el prompt recomendado exige conservar hechos, nombres propios, numeros, fechas, citas literales, URLs, marcadores de posicion, cabeceras de seccion y salvaguardas.
- Preservacion de estructura: mantiene listas numeradas, vinetas y cabeceras del documento original.
- Control de longitud: la evaluacion reporta una mediana de ratio de longitud de 0,823x frente al original.
- Plantilla ChatML directa sin etiquetas think: genera la reescritura de forma inmediata, sin bloque de razonamiento previo.
- Compatibilidad de despliegue: vLLM, llama.cpp, Ollama, LM Studio y MLX.
- Idioma: solo ingles. No hay capacidades multilingues declaradas.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Reescritura de memorandos y correos internos: el modelo recibe el borrador generado por una herramienta de IA y devuelve una version con tono humano, conservando cifras, fechas y nombres propios, lo que lo hace adecuado para comunicaciones corporativas donde la fidelidad factual es critica.
- Edicion de ensayos y prosa academica de estudiantes: con el prompt recomendado, mantiene la estructura de parrafos y las citas literales, por lo que puede usarse como paso de post-procesado estilistico sobre textos ya revisados.
- Explicaciones tecnicas y documentacion: reescribe textos tecnicos generados por IA manteniendo cabeceras, URLs y marcadores de posicion, util en equipos que publican documentacion con voz editorial propia.
- Post-procesado en pipelines de generacion: al soportar llama.cpp y vLLM y no requerir modo de razonamiento, puede insertarse como etapa final de un pipeline que genere texto con otro modelo y lo pase por el humanizador antes de publicar.
- Evaluacion de detectores y estudios de estilo: el modelo se ha evaluado contra surrogados de GPTZero y Pangram, por lo que es util en investigacion sobre deteccion de texto IA y robustez de clasificadores.
- Despliegue local en estacion de trabajo: con la cuantizacion Q4_K_M (15,59 GiB) cabe en una GPU de 24 GB o un Mac de 32 GB, lo que permite procesar documentos confidenciales sin enviarlos a APIs externas.
- Generacion de variantes de voz editorial: al aceptar instrucciones de voz y registro, puede producir versiones de un mismo texto con distintos tonos para pruebas A/B de comunicacion.

## Benchmarks y rendimiento

Evaluacion sobre 64 documentos AI-draft estrictamente disjuntos, una sola pasada (K=1), con `ecogpt/dualdet-v3-9b` como surrogado calibrado de GPTZero 5.0b y Pangram 4.1 (no son puntuaciones de API en vivo):

| Modelo | DualDet GZ5 Pass | DualDet PG41 Pass | DualDet Joint Pass | Fidelidad mecanica | Estricto (Joint + Mech) | Ratio de longitud mediano | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor v195b-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 27B (GGUF imatrix) | 51/64 (79,7%) | 57/64 (89,1%) | 51/64 (79,7%) | 60,9% | 42,2% | 0,823x | 0,911 |

Prueba de humo sobre 16 documentos por cuantizacion:

| Cuantizacion | Tamano | Smoke-16 GZ5 | Smoke-16 PG41 | Smoke-16 Joint | Fidelidad mecanica | Bucles/defectos |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 26,63 GiB | 13/16 | 15/16 | 13/16 | 50,0% | 0 |
| Q6_K | 20,57 GiB | 13/16 | 14/16 | 13/16 | 56,2% | 0 |
| Q5_K_M | 18,0 GiB | 12/16 | 14/16 | 12/16 | 43,8% | 0 |
| Q4_K_M | 15,59 GiB | 12/16 | 15/16 | 12/16 | 37,5% | 0 |
| IQ4_XS | 14,27 GiB | 11/16 | 15/16 | 11/16 | 50,0% | 0 |
| Q3_K_M | 12,58 GiB | 12/16 | 13/16 | 12/16 | 56,2% | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q8_0 26,63 GiB; Q6_K 20,57 GiB; Q5_K_M 18,0 GiB; Q4_K_M 15,59 GiB; IQ4_XS 14,27 GiB; Q3_K_M 12,58 GiB. Hay que anadir overhead de contexto KV (el ejemplo de uso emplea 4096 tokens).
- El autor indica que la variante de 27B "corre en 24 GB de VRAM / 32 GB de Mac". Con Q4_K_M o IQ4_XS cabe en GPUs de consumo de 24 GB como la RTX 4090 o la RTX 3090; en configuraciones de 16 GB habria que usar Q3_K_M con contexto reducido o descarga parcial a CPU.
- Para Q8_0 y Q6_K se recomienda una GPU profesional (A100 40 GB, H100, L40S) o un Mac con 32 GB o mas de memoria unificada.
- Opciones de despliegue documentadas: llama.cpp (`llama-server -hf ecogpt/humanizer-mini-27b-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/ecogpt/humanizer-mini-27b-GGUF:Q4_K_M`), LM Studio, MLX y vLLM.
- Parametros de muestreo recomendados: `temperature=0.95`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.08`, tokens de parada `["<|im_end|>", "<|endoftext|>"]`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer Mini 27B (este) | 26,9B denso | no disponible | Humanizacion de texto en una pasada, solo ingles | MRL-0.1 (no comercial) | GGUF, FP8, MLX |
| EcoGPT Humanizer v195b (profesor) | 122,6B | no disponible | Humanizacion de texto | MRL-0.1 (no comercial) | nvfp4; requiere hardware mucho mayor |
| EcoGPT Humanizer Mini 14B | 14B (familia) | no disponible | Humanizacion de texto | MRL-0.1 (no comercial) | FP8, GGUF, MLX; cabe en 12-16 GB |
| EcoGPT Humanizer Mini 9B | 9B (familia) | no disponible | Humanizacion de texto | MRL-0.1 (no comercial) | FP8, GGUF, MLX; cabe en 8 GB |

No se dispone de datos de benchmarks de los modelos de la familia 9B y 14B en la informacion proporcionada, por lo que la comparativa de rendimiento solo puede hacerse frente al profesor v195b (ver tabla de benchmarks). No se han identificado en la informacion disponible modelos de terceros directamente comparables en la tarea de humanizacion.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso exclusivamente no comercial y de investigacion. Cualquier uso comercial requiere una licencia comercial separada de Mistral AI. La obligacion de atribucion (MRL §2.3) exige citar a EcoGPT con enlaces a ecogpt.com y al repositorio del modelo en cualquier uso, derivado, benchmark o publicacion permitidos.
- Solo ingles: no hay soporte multilingue declarado; el prompt recomendado pide mantener el idioma del borrador, pero el modelo esta entrenado unicamente en ingles.
- Riesgo de deriva factual: aunque el prompt exige preservar hechos, numeros y citas, la retencion de numeros medida es de 0,911 y la fidelidad mecanica estricta es del 42,2% en la evaluacion principal; conviene revisar manualmente cifras, fechas y nombres antes de publicar.
- Reduccion de longitud: el ratio mediano de longitud es 0,823x, es decir, el modelo tiende a acortar el texto entre un 15% y un 20%; puede eliminar matices si el borrador es denso.
- Las metricas de "pass" se obtuvieron con un surrogado calibrado (dualdet-v3-9b), no con las APIs en vivo de GPTZero o Pangram; los resultados frente a los detectores reales pueden diferir.
- Modelo de nicho: no esta disenado para razonamiento general, codigo, matematicas, tool calling ni tareas de agente; usarlo fuera de la reescritura estilistica dara resultados pobres.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; al ser un modelo de reescritura, puede reproducir sesgos presentes en el texto de entrada.
- El repositorio ocupa 115,6 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-27b-GGUF
- Modelo profesor: https://huggingface.co/ecogpt/humanizer-v195b
- Detector surrogado: https://huggingface.co/ecogpt/dualdet-v3-9b
- Familia Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Familia Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Familia Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Flagship 122,6B: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Perfil del autor: https://huggingface.co/karsten-ml
- Web de EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Contacto de licencias comerciales de Mistral AI: https://mistral.ai/contact/
