# ecogpt/humanizer-v195b-MLX-4bit

## Resumen

EcoHuman-1 (MLX 4-bit) es una versión cuantizada en 4 bits para Apple Silicon del modelo EcoHuman-1, un fine-tune de tipo denso de 122,6B parámetros derivado de `mistralai/Mistral-Large-Instruct-2411`. Lo desarrolla Karsten Palmer junto a EcoGPT y está especializado en una tarea muy concreta: reescribir textos generados por IA ("humanizer") para que suenen a escritura humana natural, preservando hechos, estructura, citas y vocabulario técnico sin añadir información nueva.

La relevancia de esta ficha radica en que se trata de un modelo de nicho, con una única tarea y un prompt de sistema muy cerrado, empaquetado específicamente con la librería `mlx` y cuantización afín de 4 bits (~69 GiB de repositorio) para ejecutarse en hardware Apple Silicon. El modelo base es Mistral Large Instruct (2411), por lo que hereda la licencia Mistral AI Research License (MRL-0.1), de uso exclusivamente no comercial y de investigación.

Su valor práctico es limitado fuera de ese caso de uso: no es un asistente generalista, sino un reescritor de estilo con parámetros de decodificación certificados por el autor. La model card no publica especificaciones de contexto ni datos de entrenamiento, y los benchmarks reportados son propios del autor (GPTZero, EcoSlop-9B y "RegMech"), no benchmarks estándar de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tune de Mistral Large Instruct 2411); no se detalla variante concreta |
| Parametros totales | 122,6B (dato declarado en la model card; el recuento de parámetros de HF está sin verificar) |
| Parametros activos | No aplica (modelo denso: 122,6B total / 122,6B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit affine (`group_size=64`); la familia incluye BF16, FP8, INT8, NVFP4 Hybrid, NVFP4 Pure, W4A16, AWQ, GGUF y MLX 8/6/4/3-bit |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MRL-0.1 (Mistral AI Research License): solo investigación / no comercial |
| Formato de pesos | Safetensors para MLX (librería `mlx`, tag `mlx`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune denso de `mistralai/Mistral-Large-Instruct-2411`, con 122,6B parámetros totales y activos. La model card no documenta la arquitectura interna (número de capas, dimensiones, mecanismo de atención), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se emplearon técnicas de alineamiento como RLHF o DPO. Tampoco se indica la longitud de contexto soportada.

La innovación declarada es de producto más que de arquitectura: un ajuste fino orientado a "one-shot writing humanizer", es decir, reescribir un borrador en una sola pasada manteniendo voz, registro, punto de vista, estructura de párrafos, listas numeradas, hechos, nombres propios, cifras, fechas, citas literales, URL, marcadores de posición, encabezados y salvaguardas. El autor publica un prompt de sistema concreto con delimitadores `[INST]` de Mistral y unos parámetros de muestreo "certificados": `temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09` y tokens de parada `["[INST]", "</s>"]`. La cuantización MLX 4-bit es affine con `group_size=64`, lo que da un tamaño aproximado de 69 GiB.

## Capacidades

- Reescritura de texto en una sola pasada para reducir rasgos asociados a texto generado por IA ("humanización" de estilo).
- Preservación explícita de hechos, nombres propios, números, fechas, citas directas, URL, marcadores de posición, encabezados de sección, listas numeradas y viñetas.
- Mantenimiento de voz, registro y punto de vista del texto original, así como de la estructura de párrafos.
- Control de longitud: el prompt pide mantener la extensión cercana al original.
- Generación de texto en inglés (único idioma declarado).
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking".
- No se documenta capacidad multilingüe; el prompt pide mantener el idioma original, pero el único idioma soportado declarado es inglés.

## Casos de uso

- Reescritura de borradores en inglés para publicaciones: se pasa el texto con el prompt certificado y se obtiene una versión con estilo más natural, útil para equipos editoriales que quieren reducir marcas de estilo "IA" antes de publicar.
- Normalización de documentación técnica: el modelo conserva verbatim hechos, números, URL y encabezados, por lo que puede reescribir manuales o notas de versión sin alterar datos críticos.
- Preparación de textos para revisión humana en flujos editoriales: al no inventar detalles y mantener la estructura, encaja como paso previo a una revisión final.
- Reescritura de correos y comunicaciones internas en inglés: mantiene registro y punto de vista, adecuado para homogeneizar el tono de comunicaciones corporativas.
- Evaluación de detectores de texto IA: el autor reporta métricas frente a GPTZero 5.0b y EcoSlop-9B, por lo que el modelo sirve como referencia en estudios sobre detectabilidad de texto generado.
- Investigación sobre estilo de escritura: al ser un fine-tune especializado con parámetros de decodificación fijos, es útil como caso de estudio de ajuste fino orientado a estilo.
- Despliegue local en Apple Silicon para pruebas de concepto: al estar en formato MLX 4-bit, se puede ejecutar con `mlx-lm` en equipos Mac con memoria unificada amplia, sin depender de GPUs NVIDIA.

## Benchmarks y rendimiento

Los únicos datos publicados son los del autor, en su propio conjunto "All-112" y `student_docs_30`, con una sola pasada (`K=1`). No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Checkpoint | Tamaño | Live GPTZero 5.0b (All-112) | EcoSlop-9B All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `ecogpt/humanizer-v195b` (BF16 master) | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| `ecogpt/humanizer-v195b-FP8` (`FP8_BLOCK`) | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| `ecogpt/humanizer-v195b-nvfp4` (Hybrid NVFP4+FP8) | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

En `student_docs_30`, el BF16 se certifica con 93,3% Live GZ5, 90,0% Live PG41, 86,7% Live Joint y 100% Mech. No se publican métricas específicas para la variante MLX 4-bit en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 69,0 GB, por lo que se necesita memoria unificada de al menos ~70 GB para cargar los pesos en MLX 4-bit, más margen para el contexto y el runtime.
- GPU recomendadas: hardware Apple Silicon con memoria unificada amplia (Mac Studio o MacBook Pro de gama alta con 96 GB o más). No está pensado para GPUs NVIDIA en este formato.
- ¿Cabe en GPU de consumo? No en GPUs de consumo convencionales (24 GB o menos). En Apple Silicon de 96 GB o superior es viable con MLX.
- Opciones de despliegue: `mlx-lm` (librería declarada). La familia incluye variantes GGUF, AWQ, W4A16, INT8, FP8 y NVFP4 para otros runtimes, pero esta ficha concreta es MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman-1 MLX 4-bit | 122,6B denso | No disponible | Humanización de texto en una pasada | MRL-0.1 (no comercial) | HF, formato MLX |
| Mistral-Large-Instruct-2411 (base) | ~123B denso | No disponible en esta ficha | Asistente generalista | MRL-0.1 | HF |
| EcoHuman Mini 27B / 14B / 9B | 27B / 14B / 9B | No disponible | Destilados de EcoHuman-1 para consumo | No disponible en esta ficha | HF |

No se dispone de datos comparativos de rendimiento frente a alternativas de la misma categoría (herramientas de "humanización" de texto) en la información proporcionada.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso exclusivamente no comercial y de investigación. Cualquier uso comercial requiere licencia aparte de Mistral AI.
- Obligación de atribución (MRL §2.3): todo uso permitido, derivado, benchmark o publicación debe acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio del modelo.
- Idioma: solo inglés declarado; el rendimiento en otros idiomas no está garantizado aunque el prompt pida mantener el idioma original.
- Tarea única: no es un asistente generalista; usarlo fuera de la reescritura de estilo puede dar resultados pobres.
- Riesgo de alucinación: el prompt exige no inventar detalles, pero no hay garantía formal; conviene revisión humana en textos con datos sensibles.
- Dependencia de parámetros de decodificación concretos: el autor "certifica" unos valores específicos; desviarse de ellos puede degradar el resultado.
- Benchmarks propios y no estándar: las métricas publicadas (GPTZero, EcoSlop-9B, RegMech) son del autor y no comparables con benchmarks de comunidad.
- Recuento de parámetros sin verificar en Hugging Face; el dato de 122,6B proviene de la model card.
- Longitud de contexto no documentada: limita el uso en documentos largos sin troceado previo.
- Requisitos de memoria muy altos (~70 GB) incluso en 4-bit, lo que restringe el despliegue a hardware Apple Silicon de gama alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Maestro BF16: https://huggingface.co/ecogpt/humanizer-v195b
- FP8: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- INT8: https://huggingface.co/ecogpt/humanizer-v195b-INT8
- NVFP4 Hybrid: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- NVFP4 Pure: https://huggingface.co/ecogpt/humanizer-v195b-NVFP4-Pure
- W4A16: https://huggingface.co/ecogpt/humanizer-v195b-W4A16
- AWQ: https://huggingface.co/ecogpt/humanizer-v195b-AWQ
- GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- MLX 8-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-8bit
- MLX 6-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-6bit
- MLX 3-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- ecogpt.co: https://www.ecogpt.co/
- Sobre ecogpt.co: https://www.ecogpt.co/about
- Mistral AI (licencia comercial): https://mistral.ai/contact/
