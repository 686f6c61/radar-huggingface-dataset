# ecogpt/humanizer-v195b-MLX-3bit

## Resumen

EcoGPT Humanizer v195b (MLX 3-bit) es un ajuste fino especializado en reescritura de texto con voz humana, derivado de `mistralai/Mistral-Large-Instruct-2411` y publicado por Karsten Palmer para la plataforma EcoGPT. El modelo es de tipo denso con 122.600 millones de parámetros totales y activos, y su tarea principal es convertir borradores de texto generados por máquina en prosa que suene natural para un lector humano, manteniendo intactos hechos, nombres propios, cifras, citas, URL y estructura de párrafos.

La versión publicada aquí es una cuantización afín de 3 bits para Apple Silicon mediante MLX, con `group_size=64` y un tamaño de repositorio de 53,6 GB. El modelo base impone un contexto y una licencia determinados: la licencia es la Mistral AI Research License (MRL-0.1), de uso exclusivamente no comercial o de investigación, y el modelo está orientado a prompts de una sola pasada (`K=1`) con parámetros de decodificación certificados por el autor.

Su relevancia radica en que aborda un problema concreto de producción: reducir las señales que los detectores de texto generado por IA identifican como artificiales, sin alterar el contenido factual del texto. El autor publica métricas de detección (GPTZero 5.0b y DualDet-v3) para los checkpoints maestro y primarios, lo que permite evaluar el compromiso entre calidad de reescritura y tamaño del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411) |
| Parametros totales | 122,6B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 3-bit afín (`group_size=64`); la familia incluye BF16, FP8, INT8, NVFP4 híbrido y puro, W4A16, AWQ, GGUF y MLX 8/6/4-bit |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MRL-0.1 (Mistral AI Research License), uso no comercial / investigación |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `mistralai/Mistral-Large-Instruct-2411`, un transformer denso de 122,6B parámetros. La model card no detalla la composición del dataset de ajuste fino, el número de tokens empleados ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible. La innovación técnica destacable es la especialización en una tarea de reescritura con restricciones estrictas de preservación factual y estructural, documentada mediante un prompt certificado y unos parámetros de muestreo concretos (`temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`, tokens de parada `["[INST]", "</s>"]`).

La cuantización MLX 3-bit afín con `group_size=64` reduce el checkpoint BF16 maestro (228,4 GiB) hasta aproximadamente 53 GiB, lo que permite ejecutar un modelo de 122,6B en hardware Apple Silicon con memoria unificada. El autor certifica métricas de detección para los checkpoints maestro y primarios, pero no para esta variante MLX 3-bit en concreto.

## Capacidades

- Reescritura de texto en inglés para que suene a escritura humana natural, manteniendo voz, registro y punto de vista.
- Preservación explícita de hechos, nombres propios, números, fechas, citas directas, URL, marcadores de posición, encabezados de sección y salvaguardas requeridas.
- Mantenimiento de la estructura de párrafos y de listas numeradas o con viñetas.
- Generación de texto de una sola pasada (`K=1`) con parámetros de decodificación certificados.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- Reescritura de borradores en inglés para reducir señales de texto generado por IA: el modelo recibe un borrador y devuelve una versión con voz humana, útil en flujos editoriales que necesitan contenido que no dispare detectores automáticos.
- Normalización de documentación técnica: al preservar cifras, nombres de API, URL y encabezados, puede reescribir manuales o notas de versión manteniendo la precisión factual.
- Preparación de borradores de correo y comunicaciones internas: con el prompt certificado, el modelo reescribe textos corporativos manteniendo el registro y la estructura de párrafos.
- Reescritura de artículos de blog y notas de prensa: el modelo conserva citas directas y datos verificables, lo que reduce el riesgo de introducir afirmaciones nuevas.
- Limpieza de transcripciones o borradores de estudiantes: la variante `student_docs_30` del autor sugiere uso en documentos académicos, donde la preservación de citas y referencias es crítica.
- Evaluación comparativa de detectores: el modelo sirve como generador de referencia para probar la robustez de sistemas de detección de texto IA (GPTZero, DualDet-v3) en entornos de investigación.
- Integración en pipelines de publicación: mediante `mlx-lm` en Apple Silicon, puede ejecutarse localmente para reescribir contenido antes de su publicación sin enviar datos a servicios externos.

## Benchmarks y rendimiento

El autor publica métricas de detección para los checkpoints maestro y primarios de la familia v195b. No se han publicado resultados de benchmarks para esta variante MLX 3-bit en concreto.

| Checkpoint | Tamano | GPTZero 5.0b (All-112) | DualDet-v3 All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `humanizer-v195b` (BF16 maestro) | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| `humanizer-v195b-FP8` | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| `humanizer-v195b-nvfp4` (híbrido) | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

En `student_docs_30`, el BF16 certifica 93,3% Live GZ5, 90,0% Live PG41, 86,7% Live Joint y 100% Mech. No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio MLX 3-bit ocupa 53,6 GB, por lo que requiere al menos ~54 GB de memoria unificada en Apple Silicon para cargar los pesos, más margen para el contexto y la caché KV.
- GPU recomendadas: equipos Apple Silicon con memoria unificada de 64 GB o superior (por ejemplo, Mac Studio M2 Ultra o M3 Ultra con 64–192 GB). No es ejecutable en GPUs NVIDIA con el runtime MLX.
- GPU de consumo: no cabe en GPUs de consumo con 16–24 GB de VRAM en esta variante; para esos casos el autor ofrece las variantes Mini 27B, 14B y 9B.
- Opciones de despliegue: `mlx-lm` en Apple Silicon (comando `python -m mlx_lm generate` documentado en la model card). Para otros entornos existen variantes GGUF, AWQ, W4A16, FP8, INT8 y NVFP4 de la misma familia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EcoGPT Humanizer v195b MLX 3-bit | 122,6B denso | No disponible | MRL-0.1 (no comercial) | Hugging Face, MLX |
| EcoGPT Humanizer v195b BF16 | 122,6B denso | No disponible | MRL-0.1 (no comercial) | Hugging Face, 228,4 GiB |
| EcoGPT Humanizer Mini 27B | No disponible | No disponible | No disponible | Hugging Face |
| Mistral-Large-Instruct-2411 (base) | 122,6B denso | No disponible | MRL-0.1 (no comercial) | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros humanizadores de terceros en la información proporcionada.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso exclusivamente no comercial o de investigación. Cualquier uso comercial requiere una licencia comercial separada de Mistral AI.
- Obligación de atribución (MRL §2.3): todo uso permitido, derivado, benchmark o publicación debe acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio del modelo.
- Solo inglés: la etiqueta de idioma es `en`, por lo que el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: aunque el prompt certificado instruye a preservar hechos y no inventar detalles, el modelo es generativo y puede introducir cambios no deseados en textos largos o ambiguos.
- Restricción de ejecución: la cuantización MLX 3-bit solo es utilizable en Apple Silicon con `mlx-lm`; no es portable a otros runtimes sin convertir a otra variante de la familia.
- Sin métricas certificadas para esta cuantización: los benchmarks publicados corresponden al BF16 y a las variantes FP8 y NVFP4, no a la MLX 3-bit.
- Sin datos de contexto: no se especifica la longitud máxima de contexto, lo que limita la planificación de cargas de trabajo con documentos extensos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Checkpoint BF16 maestro: https://huggingface.co/ecogpt/humanizer-v195b
- Variante FP8: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- Variante INT8: https://huggingface.co/ecogpt/humanizer-v195b-INT8
- Variante NVFP4 híbrida: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Variante NVFP4 pura: https://huggingface.co/ecogpt/humanizer-v195b-NVFP4-Pure
- Variante W4A16: https://huggingface.co/ecogpt/humanizer-v195b-W4A16
- Variante AWQ: https://huggingface.co/ecogpt/humanizer-v195b-AWQ
- Variante GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- Variantes MLX 8/6/4-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-8bit, https://huggingface.co/ecogpt/humanizer-v195b-MLX-6bit, https://huggingface.co/ecogpt/humanizer-v195b-MLX-4bit
- Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Perfil del autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- EcoGPT Study: https://ecogpt.com/study
- EcoGPT.co (huella de IA): https://www.ecogpt.co/
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
