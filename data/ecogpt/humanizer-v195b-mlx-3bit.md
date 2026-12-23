# ecogpt/humanizer-v195b-MLX-3bit

## Resumen

EcoHuman-1 (`ecogpt/humanizer-v195b-MLX-3bit`) es una cuantización de 3 bits en formato MLX de un modelo de escritura especializado en "humanizar" textos, desarrollado por Karsten Palmer y EcoGPT como fine-tuning de `mistralai/Mistral-Large-Instruct-2411`. El modelo base es un transformer denso de 122,6B parámetros, y esta variante está pensada para ejecutarse en Apple Silicon mediante MLX con cuantización afín de 3 bits (`group_size=64`), ocupando aproximadamente 53 GiB.

Su propósito concreto es reescribir borradores manteniendo voz, registro, estructura, hechos, nombres propios, cifras, citas y URLs verbatim, con el objetivo declarado de reducir la detección de texto generado por IA (métricas GPTZero y "EcoSlop-9B" en la model card). Es relevante porque muestra una tendencia de fine-tunes verticales sobre modelos frontera abiertos, empaquetados en múltiples formatos de cuantización (BF16, FP8, INT8, NVFP4, AWQ, GGUF, MLX) y con versiones destiladas más pequeñas para consumo.

La licencia es la Mistral AI Research License (MRL-0.1), de uso exclusivamente no comercial y de investigación, lo que condiciona fuertemente su aplicabilidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411) |
| Parametros totales | 122,6B (dato declarado en la model card; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 3-bit afín (`group_size=64`); la familia incluye BF16, FP8, INT8, NVFP4 híbrido, NVFP4 puro, W4A16, AWQ, GGUF y MLX 8/6/4-bit |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Mistral AI Research License (MRL-0.1), uso no comercial / investigación |
| Formato de pesos | safetensors (MLX); librería `mlx` |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `mistralai/Mistral-Large-Instruct-2411`, un transformer denso de 122,6B parámetros. La model card no detalla la composición del dataset de fine-tuning, el número de tokens empleados ni si se aplicaron técnicas de alineación adicionales (RLHF, DPO) más allá de las heredadas del modelo base. No se documentan innovaciones arquitectónicas propias: la variante publicada aquí es una cuantización afín de 3 bits para MLX, con `group_size=64`, diseñada para inferencia en Apple Silicon.

La model card sí especifica un prompt certificado con delimitadores `[INST]` de Mistral y unos parámetros de decodificación concretos (`temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`, stop tokens `["[INST]", "</s>"]`), lo que indica que el fine-tuning se orientó a una tarea única de reescritura con instrucciones muy restringidas sobre preservación de hechos y estructura.

## Capacidades

- Reescritura de texto ("humanización") en una sola pasada, preservando estructura de párrafos, listas numeradas y viñetas.
- Preservación verbatim de hechos, nombres propios, números, fechas, citas directas, URLs, placeholders, encabezados y salvaguardas.
- Generación de texto en inglés; el modelo está etiquetado únicamente para `en`.
- Instrucciones largas y restrictivas en un único turno (formato `[INST] ... [/INST]`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Reescritura de borradores corporativos: el modelo reescribe memorandos y comunicados manteniendo cifras, fechas y citas verbatim, lo que reduce el riesgo de alterar datos sensibles en documentación interna.
- Edición de artículos y notas de prensa: aplicación sobre textos con estructura de listas y encabezados, preservando la organización original gracias a la instrucción explícita de mantener párrafos y elementos numerados.
- Normalización de voz de marca: ajuste de registro y punto de vista en contenidos de marketing manteniendo el mismo idioma y voz declarados en el prompt.
- Procesamiento por lotes en estaciones de trabajo Apple Silicon: al ser una cuantización MLX de 3 bits (~53 GiB), permite ejecutar el modelo en Mac con memoria unificada alta sin depender de GPUs NVIDIA.
- Investigación sobre detección de texto generado: útil como objeto de estudio para evaluar clasificadores tipo GPTZero y analizar la robustez de detectores frente a reescrituras.
- Preparación de documentación técnica: reescritura de guías manteniendo URLs, placeholders y encabezados de sección sin inventar contenido adicional, según las restricciones del prompt certificado.

## Benchmarks y rendimiento

La model card publica métricas de la tarea de humanización para el modelo maestro y cuantizaciones primarias (no para esta variante MLX 3-bit):

| Checkpoint | Tamano | Live GPTZero 5.0b (All-112) | EcoSlop-9B All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `ecogpt/humanizer-v195b` (BF16) | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| `ecogpt/humanizer-v195b-FP8` | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| `ecogpt/humanizer-v195b-nvfp4` | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

En `student_docs_30`, el BF16 se certifica con 93,3% Live GZ5, 90,0% Live PG41, 86,7% Live Joint y 100% Mech. No hay resultados publicados para la variante MLX 3-bit ni benchmarks estándar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM/memoria estimada: ~53 GiB de pesos en MLX 3-bit; se recomienda memoria unificada de al menos 64 GiB para margen de contexto y overhead.
- GPU recomendadas: Apple Silicon con memoria unificada alta (Mac Studio / MacBook Pro con 64-128 GiB); no está orientado a GPUs NVIDIA por el formato MLX.
- Cabe en GPU de consumo: no en GPUs de consumo convencionales de 24 GB; sí en configuraciones Apple Silicon de gama alta.
- Opciones de despliegue: `mlx-lm` (librería oficial indicada); para otros entornos existen variantes GGUF, AWQ, W4A16, FP8 e INT8 en la misma familia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman-1 MLX 3-bit (este) | 122,6B denso | No disponible | Humanización de escritura | MRL-0.1 (no comercial) | Hugging Face, MLX |
| EcoHuman-1 BF16 | 122,6B denso | No disponible | Humanización de escritura | MRL-0.1 (no comercial) | Hugging Face, safetensors |
| Mistral-Large-Instruct-2411 | 122,6B denso | No disponible en la información | Instrucciones generales | MRL-0.1 (no comercial) | Hugging Face |
| EcoHuman Mini 27B / 14B / 9B | 27B / 14B / 9B | No disponible | Humanización destilada | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Licencia MRL-0.1: uso exclusivamente no comercial y de investigación; cualquier uso comercial requiere licencia separada de Mistral AI.
- Obligación de atribución (MRL §2.3): todo uso permitido, derivado, benchmark o publicación debe acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio.
- Solo inglés: el modelo está etiquetado para `en`, por lo que su comportamiento en castellano no está validado.
- Tarea muy restringida: está afinado para reescritura en una sola pasada con un prompt certificado; usarlo fuera de ese patrón puede degradar la calidad.
- Riesgo de alucinación no cuantificado: aunque el prompt exige preservar hechos verbatim, no hay benchmarks públicos de fidelidad factual para esta cuantización.
- La cuantización de 3 bits puede degradar la precisión respecto al BF16; no se publican métricas específicas para esta variante.
- El recuento de parámetros no está verificado y el tamaño del repositorio (53,6 GB) no debe usarse para inferir VRAM sin comprobar los archivos.
- Contexto máximo no documentado: planificar despliegues con validación propia de la ventana efectiva.

## Enlaces

- Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Modelo maestro BF16: https://huggingface.co/ecogpt/humanizer-v195b
- Variantes de la familia: https://huggingface.co/ecogpt/humanizer-v195b-FP8 · https://huggingface.co/ecogpt/humanizer-v195b-INT8 · https://huggingface.co/ecogpt/humanizer-v195b-nvfp4 · https://huggingface.co/ecogpt/humanizer-v195b-NVFP4-Pure · https://huggingface.co/ecogpt/humanizer-v195b-W4A16 · https://huggingface.co/ecogpt/humanizer-v195b-AWQ · https://huggingface.co/ecogpt/humanizer-v195b-GGUF · https://huggingface.co/ecogpt/humanizer-v195b-MLX-8bit · https://huggingface.co/ecogpt/humanizer-v195b-MLX-6bit · https://huggingface.co/ecogpt/humanizer-v195b-MLX-4bit
- Minis destilados: https://huggingface.co/ecogpt/humanizer-mini-27b · https://huggingface.co/ecogpt/humanizer-mini-14b · https://huggingface.co/ecogpt/humanizer-mini-9b
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/ · https://ecogpt.com/about
- Proyecto relacionado: https://www.ecogpt.co/ · https://www.ecogpt.co/about
- Contacto comercial Mistral AI: https://mistral.ai/contact/
