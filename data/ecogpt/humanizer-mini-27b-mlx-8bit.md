# ecogpt/humanizer-mini-27b-MLX-8bit

## Resumen

EcoGPT Humanizer Mini 27B (MLX 8-bit) es un modelo de generacion de texto de 27.000 millones de parametros, de arquitectura densa basada en Qwen3.5, especializado en una unica tarea: reescribir borradores de texto generado por IA para que suenen a escritura humana natural, manteniendo voz, registro, estructura, cifras y citas. Lo desarrolla Karsten Palmer junto a EcoGPT y se obtiene por destilacion del modelo profesor EcoGPT Humanizer v195b (122.600 millones de parametros) sobre Qwen/Qwen3.5-27B.

Su relevancia practica esta en que reduce el coste de inferencia frente al profesor (27B frente a 122,6B) y, segun la evaluacion del propio autor, mejora el resultado: 51/64 aprobados en el test conjunto DualDet frente a 31/64 del profesor. La variante publicada esta cuantizada a 8 bits en formato MLX, pensada para ejecutarse en Apple Silicon con `mlx-lm`, y usa una plantilla ChatML directa sin etiquetas think, lo que permite reescrituras de una sola pasada.

El modelo esta restringido a ingles, no es de proposito general y su licencia (Mistral AI Research License) limita el uso a investigacion y ambito no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5) |
| Parametros totales | 27B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX); la familia incluye variantes FP8, GGUF, MLX 4-bit y pesos sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | Mistral AI Research License (MRL-0.1), uso no comercial / investigacion |
| Formato de pesos | MLX safetensors (repo de 28,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parametros cuya arquitectura base procede de Qwen/Qwen3.5-27B (licencia Apache 2.0). Sobre esa base se ha destilado el comportamiento de EcoGPT Humanizer v195b, un modelo profesor de 122,6B derivado de mistralai/Mistral-Large-Instruct-2411. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica principal es el propio procedimiento de destilacion de una tarea muy concreta (humanizacion de texto en una pasada) sobre un modelo estudiante tres veces menor, con una plantilla ChatML directa sin etiquetas think. El autor reporta que el estudiante supera al profesor en las metricas de evaluacion internas, lo que sugiere que la destilacion captura de forma eficiente la distribucion de la tarea.

## Capacidades

- Reescritura de texto generado por IA para que parezca escritura humana, en una sola pasada.
- Preservacion de estructura de parrafos, listas numeradas y vinetas.
- Retencion de hechos, nombres propios, numeros, fechas, citas directas, URL, marcadores de posicion y encabezados.
- Mantenimiento de voz, registro y punto de vista del original.
- Generacion de texto en ingles (unico idioma soportado).
- No es un modelo de proposito general: no se documentan capacidades de razonamiento, codigo, matematicas, vision ni tool calling.
- Sin modo de razonamiento explicito: la plantilla ChatML es directa y no usa etiquetas think.

## Casos de uso

- Reescritura de memorandos internos: el modelo recibe un memo redactado por IA y devuelve una version con tono humano manteniendo cifras, fechas y encabezados de seccion, gracias a las comprobaciones de retencion de numeros reportadas (0,911).
- Correos profesionales: se usa para eliminar marcas estilisticas de IA en correos de trabajo, respetando el registro y la estructura de parrafos del original.
- Prosa academica de estudiantes: reescritura de ensayos y trabajos manteniendo citas directas y referencias verbatim, un requisito que el modelo declara preservar.
- Explicaciones tecnicas: conversion de explicadores tecnicos generados por IA a un estilo mas natural sin anadir conocimiento externo ni afirmaciones nuevas.
- Pipeline de publicacion editorial: integracion en un flujo donde el borrador se genera con otro modelo y este humanizador actua como etapa final antes de revision humana.
- Evaluacion de detectores: generacion de textos humanizados para probar la robustez de detectores como GPTZero o Pangram en tareas de investigacion, dado que el modelo esta limitado a uso no comercial.

## Benchmarks y rendimiento

Evaluacion del autor sobre 64 borradores de IA estrictamente reservados (memorandos, correos, ensayos, prosa academica, explicadores tecnicos), una sola pasada (K=1), puntuados con el detector ecogpt/dualdet-v3-9b (sustituto calibrado, no API en vivo de terceros) y comprobaciones mecanicas de fidelidad:

| Modelo | DualDet GZ5 Pass | DualDet PG41 Pass | DualDet Joint Pass | Fidelidad mecanica | Estricto (Joint + Mech) | Ratio de longitud mediano | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor v195b-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 27B (MLX 8-bit) | 51/64 (79,7%) | 57/64 (89,1%) | 51/64 (79,7%) | 60,9% | 42,2% | 0,823x | 0,911 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24 GB en cuantizacion de 8 bits (el autor indica que la variante de 27B corre en 24 GB de VRAM o 32 GB de Mac).
- GPU recomendadas: no se especifican modelos concretos; el formato MLX esta orientado a Apple Silicon (Mac con 32 GB o mas de memoria unificada).
- Cabe en GPU de consumo: si, en tarjetas con 24 GB de VRAM (por ejemplo, clase RTX 4090) segun la indicacion del autor para la familia 27B; la variante MLX 8-bit esta pensada para Mac.
- Opciones de despliegue: `mlx-lm` (comando `python -m mlx_lm generate`), y el autor menciona compatibilidad de la plantilla con vLLM, llama.cpp, Ollama y LM Studio para las variantes correspondientes de la familia (FP8, GGUF).
- Parametros de decodificacion recomendados: temperature 0,95, top_p 0,96, min_p 0,020, presence_penalty 0,08, stop tokens `<|im_end|>` y `<|endoftext|>`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Joint Pass) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| humanizer-mini-27b-MLX-8bit | 27B denso | No disponible | 51/64 (79,7%) | MRL-0.1 (no comercial) | Hugging Face, MLX 8-bit |
| humanizer-v195b (profesor) | 122,6B | No disponible | 31/64 (48,4%) | MRL-0.1 (no comercial) | Hugging Face, variante nvfp4 |
| humanizer-mini-14b | 14B denso | No disponible | No disponible | MRL-0.1 (no comercial) | Hugging Face, FP8/GGUF/MLX |
| humanizer-mini-9b | 9B denso | No disponible | No disponible | MRL-0.1 (no comercial) | Hugging Face, FP8/GGUF/MLX |

No se dispone de datos de benchmarks de modelos humanizadores de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso exclusivamente no comercial y de investigacion; cualquier uso comercial requiere licencia separada de Mistral AI.
- Obligacion de atribucion (MRL seccion 2.3): cualquier uso, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Solo soporta ingles; no hay evidencia de funcionamiento en otros idiomas.
- Modelo de tarea unica: no debe usarse como asistente general, para codigo, matematicas o tool calling.
- Riesgo de alucinacion y de omision: aunque el prompt exige no inventar detalles ni omitir puntos, la fidelidad mecanica reportada es del 60,9%, por lo que persisten errores de fidelidad.
- Ratio de longitud mediano de 0,823x: el modelo tiende a acortar el texto respecto al original.
- Las metricas de evaluacion provienen de un detector sustituto calibrado (dualdet-v3-9b) del propio autor, no de APIs en vivo de GPTZero o Pangram; deben interpretarse con cautela.
- El recuento de parametros del repositorio no esta verificado; el tamano del repo (28,6 GB) es consistente con 8 bits pero no debe inferirse VRAM a partir de el.
- Sin datos publicados de contexto maximo, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Modelo profesor: https://huggingface.co/ecogpt/humanizer-v195b
- Detector de evaluacion: https://huggingface.co/ecogpt/dualdet-v3-9b
- Familia 27B: https://huggingface.co/ecogpt/humanizer-mini-27b · https://huggingface.co/ecogpt/humanizer-mini-27b-FP8 · https://huggingface.co/ecogpt/humanizer-mini-27b-GGUF · https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Familia 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Familia 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Flagship 122,6B: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/ · https://ecogpt.com/about · https://ecogpt.com/study · https://www.ecogpt.co/
- Contacto comercial Mistral AI: https://mistral.ai/contact/
