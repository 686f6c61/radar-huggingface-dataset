# ecogpt/humanizer-v195b-MLX-8bit

## Resumen

EcoHuman-1 (MLX 8-bit) es un modelo de lenguaje de 122,6B parámetros en arquitectura densa, especializado en "humanizar" textos: reescribir borradores generados por IA para que suenen a escritura humana natural. Lo desarrolla Karsten Palmer junto con EcoGPT (ecogpt.com) como un fine-tuning de `mistralai/Mistral-Large-Instruct-2411`.

La variante MLX 8-bit está cuantizada con cuantización afín de 8 bits para Apple Silicon (`group_size=64`), ocupando aproximadamente 130 GiB en disco. El modelo resuelve un problema concreto: eliminar las marcas estilísticas típicas de texto generado por IA (patrones de detección como GPTZero) manteniendo hechos, nombres propios, números, citas y estructura del original.

Es relevante porque combina un modelo base grande (Mistral Large Instruct 2411) con un objetivo de escritura muy específico y unos parámetros de decodificación certificados, lo que permite resultados reproducibles. La licencia es la Mistral AI Research License (MRL-0.1), solo para uso no comercial y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Large Instruct 2411) |
| Parametros totales | 122,6B (denso, 122,6B activos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 8-bit afín (group_size=64); la familia incluye BF16, FP8, INT8, NVFP4, W4A16, AWQ, GGUF, MLX 6/4/3-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Mistral AI Research License (MRL-0.1), solo investigacion / no comercial |
| Formato de pesos | MLX safetensors (cuantizacion afín 8-bit) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Mistral-Large-Instruct-2411`, un transformer denso de 122,6B parámetros. Sobre esa base se ha realizado un fine-tuning específico para la tarea de humanización de escritura, con un prompt de sistema fijo en formato `[INST]` que instruye a reescribir manteniendo estructura de párrafos, listas numeradas, hechos, nombres propios, números, fechas, citas, URLs, placeholders y cabeceras literalmente, sin añadir ni omitir información.

La cuantización MLX 8-bit es de tipo afín con `group_size=64`, un formato nativo de Apple Silicon pensado para ejecución en chips M-series mediante la librería `mlx-lm`. No se han publicado detalles del dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO. La model card sí especifica parámetros de decodificación "certificados" (`temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`) lo que sugiere que el ajuste se validó con esa configuración concreta.

## Capacidades

- Generacion de texto orientada a reescritura estilistica: convierte borradores con marcas de IA en texto con voz humana.
- Preservacion literal de hechos, cifras, fechas, nombres propios, URLs, citas y placeholders.
- Mantenimiento de estructura: parrafos, listas numeradas y con vinetas, cabeceras de memo o seccion.
- Instrucciones de control de longitud: mantiene la extension cercana al original.
- Salida solo del texto reescrito (sin comentarios adicionales).
- Formato de prompt Mistral `[INST] ... [/INST]`.
- Idiomas: solo ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Humanizacion de contenido editorial: reescribir borradores de articulos o newsletters generados por IA para su publicacion, manteniendo cifras y citas verificables.
- Reescritura de documentacion tecnica: preserva cabeceras, URLs y placeholders, por lo que encaja en documentacion con enlaces y ejemplos de codigo que no deben alterarse.
- Preparacion de memorandos internos: mantiene estructura de secciones y listas numeradas, util para informes con requisitos formales.
- Adaptacion de textos academicos: para investigadores que necesitan reformular borradores manteniendo terminologia y referencias literales.
- Contenido de marketing con hechos sensibles: al conservar cifras y nombres propios, sirve para copy con datos de producto o testimonios que no pueden cambiar.
- Flujos de post-procesado en pipelines editoriales: integrable como paso final de humanizacion tras la generacion con otro modelo, con parametros de muestreo fijos para reproducibilidad.
- Investigacion sobre deteccion de texto IA: util como referencia para estudiar la evasion de detectores como GPTZero en un entorno controlado y no comercial.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion interna con un regimen de un solo paso (`K=1`):

| Checkpoint | Tamano | Live GPTZero 5.0b (All-112) | EcoSlop-9B All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `ecogpt/humanizer-v195b` (BF16 master) | 228,4 GiB | 89/112 (79,5 %) | 91 / 104 / 91 | 92,9 % |
| `ecogpt/humanizer-v195b-FP8` | 115,0 GiB | 89/112 (79,5 %) | 88 / 105 / 88 | 93,8 % |
| `ecogpt/humanizer-v195b-nvfp4` | 79,64 GiB | 90/112 (80,4 %) | 93 / 104 / 92 | 91,1 % |

En `student_docs_30`, el BF16 esta certificado en 93,3 % Live GZ5, 90,0 % Live PG41, 86,7 % Live Joint y 100 % Mech.

No se publican resultados de esta variante MLX 8-bit en la informacion disponible. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 130 GiB para los pesos en MLX 8-bit (el repo ocupa 130,3 GB). Hay que anadir overhead de contexto y buffers de ejecucion, por lo que el consumo real sera superior.
- Entorno objetivo: Apple Silicon con memoria unificada abundante; no cabe en MacBook consumer tipicos (16-64 GB).
- GPU recomendadas: no aplica directamente, ya que MLX esta disenado para Apple Silicon. Para GPU NVIDIA habria que usar otras variantes de la familia (FP8, NVFP4, INT8, AWQ, GGUF).
- Cabe en GPU consumer: no en su variante MLX 8-bit. Las versiones MLX 4-bit o 3-bit, o las GGUF cuantizadas, son las opciones realistas para hardware consumer.
- Opciones de despliegue: `mlx-lm` (libreria oficial para este formato). Otras variantes de la familia soportan vLLM, llama.cpp, Ollama y TGI segun formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman-1 MLX 8-bit | 122,6B denso | No disponible | Humanizacion de escritura | MRL-0.1 (no comercial) | Hugging Face, formato MLX |
| Mistral-Large-Instruct-2411 | ~123B denso | No disponible | Instrucciones generales | MRL-0.1 | Hugging Face |
| EcoHuman Mini 27B / 14B / 9B | 27B / 14B / 9B | No disponible | Humanizacion (destilados) | MRL-0.1 | Hugging Face |

No se dispone de datos comparativos de benchmarks frente a otros humanizadores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso no comercial y de investigacion unicamente. Cualquier uso comercial requiere licencia aparte de Mistral AI.
- Obligacion de atribucion (MRL §2.3): cualquier uso, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio del modelo.
- Solo ingles: no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion: aunque el prompt exige no inventar detalles, no hay garantia absoluta; conviene revisar hechos y cifras en produccion.
- El modelo esta disenado para evadir detectores de texto IA; su uso etico y legal depende del contexto (educativo, editorial, etc.).
- La cuantizacion 8-bit puede degradar ligeramente la calidad frente al BF16 master.
- El requisito de memoria (~130 GiB) limita su despliegue a equipos Apple Silicon de gama alta.
- No se documentan sesgos especificos, pero hereda los del modelo base Mistral Large.
- Los parametros de decodificacion certificados son especificos; cambiarlos puede alterar el comportamiento esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Variante BF16 master: https://huggingface.co/ecogpt/humanizer-v195b
- Variante FP8: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- Variante NVFP4 Hybrid: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Variante GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Contacto comercial Mistral AI: https://mistral.ai/contact/
