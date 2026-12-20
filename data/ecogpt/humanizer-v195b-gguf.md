# ecogpt/humanizer-v195b-GGUF

## Resumen

EcoGPT Humanizer v195b (GGUF imatrix) es un ajuste fino (fine-tuning) de tipo *one-shot writing humanizer* derivado de `mistralai/Mistral-Large-Instruct-2411`, desarrollado por Karsten Palmer (@karsten-ml) para la plataforma EcoGPT. Su propósito es reescribir borradores de texto para que suenen a escritura humana natural, preservando hechos, estructura, citas y nombres propios sin añadir contenido nuevo. Es un modelo denso de 122.610.069.504 parámetros (122,6B), sin mezcla de expertos, y se distribuye exclusivamente en formato GGUF con cuantizaciones calibradas mediante un `imatrix.dat` específico del dominio.

El repositorio ocupa 647,5 GB e incluye cuantizaciones desde `Q8_0` (121,33 GiB) hasta `IQ2_XXS` (30,2 GiB), con los ficheros superiores a 42 GiB divididos en fragmentos de menos de 40 GiB para respetar el límite de 50 GB por fichero de Hugging Face. El modelo está orientado a un caso de uso muy concreto (humanización de texto en inglés) y su licencia efectiva es la Mistral AI Research License, de uso no comercial, lo que condiciona por completo su despliegue en producción.

La relevancia actual del modelo es limitada pero específica: demuestra un patrón de cuantización GGUF calibrada por dominio con validación mediante *smoke gates* y métricas de detección (GPTZero, DualDet-v3), algo poco habitual en el ecosistema de cuantizaciones. No obstante, su tamaño (122,6B denso) y su licencia restrictiva lo alejan del uso generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411); detalles internos no disponibles |
| Parámetros totales | 122.610.069.504 (122,6B) |
| Parámetros activos | No aplica (modelo denso: 122,6B totales / 122,6B activos) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantización | GGUF: `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`, `IQ4_XS`, `Q3_K_M`, `Q3_K_S`, `IQ3_XXS`, `IQ2_XXS` (calibradas con `imatrix.dat` de dominio); `Q2_K` e `IQ2_XS` excluidas tras colapso en el smoke gate |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` / `mrl` (Mistral AI Research License, MRL-0.1): uso no comercial o de investigación; uso comercial requiere licencia aparte de Mistral AI |
| Formato de pesos | GGUF (con sharding en ficheros de <40 GiB); el modelo base también se publica en BF16, FP8, INT8, NVFP4, W4A16, AWQ y MLX |
| Tamaño del repositorio | 647,5 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `mistralai/Mistral-Large-Instruct-2411`, un transformer denso de 122,6B parámetros. La model card no documenta la arquitectura interna (número de capas, dimensión de atención, tipo de atención) ni el volumen o composición de los datos de entrenamiento empleados en el fine-tuning. Tampoco se indica si hubo RLHF, DPO u otra etapa de alineamiento posterior; no hay información disponible al respecto.

La innovación técnica destacable está en el proceso de cuantización, no en el entrenamiento: las cuantizaciones GGUF se generan con un fichero `imatrix.dat` calibrado al dominio (humanización de texto) y se validan con un *smoke gate* de 16 documentos usando DualDet-v3, midiendo detección en GPTZero 5.0b (GZ5), GPTZero 4.1 (PG41), detección conjunta (Joint) y fidelidad mecánica (Mech Fidelity), además de contar bucles y salidas defectuosas (Loops/Bad). El ajuste fino se describe como *one-shot writing humanizer* y requiere un prompt certificado con delimitadores `[INST]` de Mistral y unos parámetros de muestreo concretos (`temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`).

## Capacidades

- Generación de texto en inglés orientada a reescritura (*humanización*) de borradores, manteniendo voz, registro y punto de vista.
- Preservación explícita de hechos, nombres propios, números, fechas, citas directas, URL, marcadores de posición, encabezados y estructuras de lista o numeración.
- Mantenimiento de la estructura de párrafos y de la longitud aproximada del original.
- Instrucción de no inventar detalles ni conocimiento externo (comportamiento esperado según el prompt certificado, no garantizado).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo *thinking*.
- Capacidad multilingüe: no disponible; el modelo está etiquetado únicamente para inglés.
- No se documentan capacidades de código, matemáticas o razonamiento general más allá de lo heredado del modelo base, que no se evalúa en la model card.

## Casos de uso

- Reescritura de borradores corporativos: el modelo recibe un texto redactado (por ejemplo, un memo o un informe) y devuelve una versión con estilo humano manteniendo encabezados, cifras y citas, gracias al prompt certificado que exige preservar esos elementos literalmente.
- Humanización de contenido editorial antes de publicación: útil para equipos que generan borradores con LLM y quieren reducir la huella estilística detectable, con la advertencia de que las métricas de detección son del propio autor y no una garantía.
- Preparación de textos para evaluación de detectores: investigadores que necesiten un modelo especializado en reescritura controlada para construir conjuntos de prueba de detección de texto generado.
- Normalización de estilo en documentación técnica: reescribir manuales o guías manteniendo listas numeradas, URL y placeholders, con la restricción de que solo funciona en inglés.
- Pipeline de posprocesado en un CMS: integrado vía `llama-server` con los parámetros de muestreo certificados, como paso final antes de revisión humana.
- Estudio de cuantizaciones GGUF calibradas por dominio: el repositorio sirve como referencia metodológica para comparar `Q8_0` frente a `IQ2_XXS` con métricas de fidelidad mecánica y detección.
- Evaluación de licencias en investigación: uso académico permitido bajo MRL-0.1 para estudiar el efecto de la humanización sobre detectores, siempre citando a EcoGPT según la cláusula §2.3.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluación de una sola pasada, `K=1`):

| Checkpoint | Tamaño | Live GPTZero 5.0b (All-112) | DualDet-v3 All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `ecogpt/humanizer-v195b` (BF16 master) | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| `ecogpt/humanizer-v195b-FP8` (`FP8_BLOCK`) | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| `ecogpt/humanizer-v195b-nvfp4` (Hybrid NVFP4+FP8) | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

En `student_docs_30`, el BF16 se certifica con 93,3% Live GZ5, 90,0% Live PG41, 86,7% Live Joint y 100% Mech.

Resultados del *smoke gate* de 16 documentos para las cuantizaciones GGUF:

| Quant | Tamaño total | Smoke-16 GZ5 | Smoke-16 PG41 | Smoke-16 Joint | Mech Fidelity | Loops/Bad |
|---|---:|---:|---:|---:|---:|---:|
| `Q8_0` | 121,33 GiB | 2/8 | 6/8 | 2/8 | 62,5% | 0 |
| `Q6_K` | 93,68 GiB | 3/8 | 5/8 | 3/8 | 62,5% | 0 |
| `Q5_K_M` | 80,55 GiB | 5/8 | 6/8 | 5/8 | 62,5% | 0 |
| `Q4_K_M` | 68,19 GiB | 2/8 | 6/8 | 2/8 | 75,0% | 0 |
| `IQ4_XS` | 60,94 GiB | 1/8 | 4/8 | 1/8 | 75,0% | 0 |
| `Q3_K_M` | 55,04 GiB | 2/8 | 5/8 | 2/8 | 50,0% | 0 |
| `Q3_K_S` | 49,22 GiB | 2/8 | 5/8 | 2/8 | 62,5% | 0 |
| `IQ3_XXS` | 43,78 GiB | 3/8 | 5/8 | 3/8 | 50,0% | 0 |
| `IQ2_XXS` | 30,2 GiB | 3/8 | 5/8 | 3/8 | 75,0% | 0 |

`Q2_K` e `IQ2_XS` se excluyeron tras colapso en el smoke gate (joint 1/8 y 2/8 respectivamente, con bad=0). No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 30,2 GiB para `IQ2_XXS` hasta 121,33 GiB para `Q8_0`, más el espacio de contexto y de caché KV (no cuantificado en los datos disponibles).
- GPU recomendadas: `Q8_0` y `Q6_K` requieren GPUs de 80 GB o superiores (A100 80GB, H100 80GB) o configuraciones multi-GPU; `Q4_K_M` (68,19 GiB) y `IQ4_XS` (60,94 GiB) encajan en una A100 80GB o H100 80GB; las variantes `Q3_K_S` (49,22 GiB) e `IQ3_XXS` (43,78 GiB) caben en GPUs de 48 GB (A6000, L40S).
- En GPU de consumo: ninguna cuantización del modelo cabe en una RTX 4090 (24 GB) ni en tarjetas de 32 GB. La variante más pequeña (`IQ2_XXS`, 30,2 GiB) excede 24 GB; sería viable solo en configuraciones con memoria unificada de 32 GB o superior (por ejemplo, Apple Silicon de gama alta) o con descarga parcial a CPU.
- Opciones de despliegue: `llama.cpp` y `llama-server` (el autor documenta `llama-server -hf ecogpt/humanizer-v195b-GGUF:Q4_K_M -c 4096`); los ficheros fragmentados se cargan automáticamente desde la parte 1. No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.
- Parámetros de decodificación certificados: `temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`, tokens de parada `["[INST]", "</s>"]`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EcoGPT Humanizer v195b (GGUF) | 122,6B denso | No disponible | MRL-0.1 (no comercial) | GGUF en HF; familia completa en BF16/FP8/INT8/NVFP4/AWQ/MLX | Fine-tuning de Mistral-Large-Instruct-2411 para humanización |
| `mistralai/Mistral-Large-Instruct-2411` (base) | 122,6B denso | No disponible | MRL-0.1 (no comercial) | Pesos originales en HF | Modelo generalista; no especializado en reescritura humana |
| EcoGPT Humanizer Mini 27B | 27B (destilado de v195b) | No disponible | No disponible | HF (`ecogpt/humanizer-mini-27b`) | Destilación orientada a consumo |
| EcoGPT Humanizer Mini 14B | 14B (destilado de v195b) | No disponible | No disponible | HF (`ecogpt/humanizer-mini-14b`) | Destilación orientada a consumo |
| EcoGPT Humanizer Mini 9B | 9B (destilado de v195b) | No disponible | No disponible | HF (`ecogpt/humanizer-mini-9b`) | Destilación orientada a consumo |

No se dispone de datos de benchmarks comparativos frente a modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso no comercial o de investigación únicamente; cualquier uso comercial requiere licencia separada de Mistral AI. La atribución a EcoGPT con enlaces a ecogpt.com y al repositorio es obligatoria según la cláusula §2.3.
- Idioma: solo inglés; no hay evidencia de funcionamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinación: el prompt certificado exige no inventar detalles, pero no hay garantía técnica; el modelo puede omitir o alterar contenido en reescrituras largas.
- Métricas de detección autopublicadas: los resultados de GPTZero y DualDet-v3 provienen del autor y no han sido verificados de forma independiente; los detectores cambian con el tiempo, por lo que los porcentajes pueden degradarse.
- Fidelidad mecánica moderada: en el smoke gate, la fidelidad mecánica de las cuantizaciones GGUF oscila entre el 50% y el 75%, lo que indica pérdida de elementos estructurales o factuales en una fracción relevante de los casos.
- Tamaño prohibitivo: ninguna cuantización cabe en GPU de consumo de 24 GB; el despliegue práctico exige hardware de 48-80 GB o memoria unificada de 32 GB o más.
- Repositorio de 647,5 GB: la descarga completa es costosa; conviene descargar solo la cuantización deseada.
- Contexto no documentado: no se especifica la longitud máxima de contexto del modelo; el ejemplo de uso emplea 4096 tokens.
- Sin datos de sesgo, seguridad ni evaluación estándar (MMLU, HumanEval, GSM8K) en la información disponible.
- El modelo está diseñado para evadir detectores de texto generado; su uso puede entrar en conflicto con políticas de integridad académica o editorial según el contexto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Versión BF16: https://huggingface.co/ecogpt/humanizer-v195b
- Versión FP8: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- Versión INT8: https://huggingface.co/ecogpt/humanizer-v195b-INT8
- Versión NVFP4 Hybrid: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Versión NVFP4 Pure: https://huggingface.co/ecogpt/humanizer-v195b-NVFP4-Pure
- Versión W4A16: https://huggingface.co/ecogpt/humanizer-v195b-W4A16
- Versión AWQ: https://huggingface.co/ecogpt/humanizer-v195b-AWQ
- Versión MLX 8-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-8bit
- Versión MLX 6-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-6bit
- Versión MLX 4-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-4bit
- Versión MLX 3-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio de EcoGPT: https://ecogpt.com/study
- EcoGPT.co: https://www.ecogpt.co/
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
